#!/usr/bin/env python3
"""Build spine: dispatch one headless builder per lane card and watch it. No model in the loop.

  spine.py plan   --repo R --batch DIR [--base SHA]   validate profile + cards, print assignments, launch nothing
  spine.py run    --repo R --batch DIR [--base SHA]   dispatch the ready wave and watch until every lane is ready or parked
  spine.py status --repo R --batch DIR                print the SPINE handoff block from saved state

Each check, per lane (fixed rules, in order):
  1. handoff block in the log and the builder has exited -> ownership check + quick gate on the reported commit
  2. a new commit or new output within the stuck window  -> leave it
  3. builder exited with no handoff, first time            -> resume once with the fixed nudge
  4. anything else (silent too long, denial, exit again)    -> park and ask the owner
Permissions are granted at launch from the profile's allowed list; headless builders never show a prompt.

Exit: 0 all lanes ready, 2 some parked, 3 profile/batch problem the owner must fix. Needs Python 3 + PyYAML.
"""
import argparse
import datetime as dt
import fcntl
import json
import os
import pathlib
import re
import shlex
import subprocess
import sys
import time
import uuid

import yaml

HANDOFF = re.compile(r"^\s*BUILD:\s*(\S+)@([0-9a-f]{7,40})\s*$", re.M)
DENIAL = re.compile(r"permission_denials\"\s*:\s*\[\s*\{|denied by (?:sandbox|policy)|requires approval", re.I)
NUDGE = ("You ended without the build handoff block. Continue the card. When done, or blocked, end with the "
         "handoff block as the last thing you write; if blocked, say why on a DEVIATIONS line.")
REQUIRED = ["roles.lead", "roles.integrator", "roles.reviewer", "builders.hard", "builders.medium",
            "builders.easy", "machines", "harnesses", "spine.check_every_minutes",
            "spine.stuck_after_minutes", "spine.allowed", "spine.notify", "gate.quick"]


class OwnerNeeded(Exception):
    pass


def now():
    return dt.datetime.now(dt.timezone.utc).timestamp()


def sh(cmd, cwd=None, check=False, capture=True):
    r = subprocess.run(cmd, cwd=cwd, shell=isinstance(cmd, str), text=True,
                       stdout=subprocess.PIPE if capture else None, stderr=subprocess.STDOUT if capture else None)
    if check and r.returncode != 0:
        raise OwnerNeeded(f"command failed ({r.returncode}): {cmd}\n{r.stdout}")
    return r


def deep_merge(a, b):
    out = dict(a)
    for k, v in (b or {}).items():
        out[k] = deep_merge(out[k], v) if isinstance(v, dict) and isinstance(out.get(k), dict) else v
    return out


def get(d, dotted):
    for part in dotted.split("."):
        if not isinstance(d, dict) or part not in d:
            return None
        d = d[part]
    return d


def load_profile(repo):
    user = pathlib.Path.home() / ".claude" / "build-profile.yaml"
    proj = pathlib.Path(repo) / ".claude" / "build-profile.yaml"
    prof = {}
    for p in (user, proj):
        if p.exists():
            prof = deep_merge(prof, yaml.safe_load(p.read_text()) or {})
    missing = [k for k in REQUIRED if get(prof, k) in (None, [], {})]
    if missing:
        raise OwnerNeeded("build profile is missing " + ", ".join(missing) +
                          f" (looked in {user} and {proj}). The spine never fills a gap; ask the owner.")
    for tier in ("hard", "medium", "easy"):
        for opt in prof["builders"][tier]:
            if opt["harness"] not in prof["harnesses"]:
                raise OwnerNeeded(f"builders.{tier} names harness {opt['harness']} with no command template")
    return prof


def front_matter(path):
    _, fm, body = path.read_text(encoding="utf-8").split("---", 2)
    return yaml.safe_load(fm) or {}, body


def git(repo, *a, check=True):
    return sh(["git", "-C", str(repo), *a], check=check).stdout.strip()


class Spine:
    def __init__(self, repo, batch, base=None):
        self.repo = pathlib.Path(repo).resolve()
        self.batch = pathlib.Path(batch)
        self.prof = load_profile(self.repo)
        brief, _ = front_matter(self.repo / self.batch / "brief.md")
        self.brief = brief
        self.batch_id = brief["batch"]
        # The batch is whatever was committed: cards are read at the commit that last touched the batch dir.
        self.batch_sha = git(self.repo, "log", "-1", "--format=%H", "--", str(self.batch))
        if not self.batch_sha:
            raise OwnerNeeded("batch is not committed; commit brief, cards and contracts first")
        self.base = base or self.batch_sha
        common = pathlib.Path(git(self.repo, "rev-parse", "--git-common-dir"))
        common = common if common.is_absolute() else self.repo / common
        self.run_dir = common / "spine" / self.batch_id
        self.run_dir.mkdir(parents=True, exist_ok=True)
        self.state_path = self.run_dir / "state.json"
        self.state = json.loads(self.state_path.read_text()) if self.state_path.exists() else {"lanes": {}}
        self.cards = {}
        for f in sorted((self.repo / self.batch / "cards").glob("*.md")):
            fm, _ = front_matter(f)
            fm["path"] = str(self.batch / "cards" / f.name)
            self.cards[fm.get("id") or f.stem] = fm

    # ---- assignment: fixed rules ----
    def pick_harness(self, card):
        options = self.prof["builders"][card["tier"]]
        if card.get("harness", "any") != "any":
            options = [o for o in options if o["harness"] == card["harness"]] or \
                [{"harness": card["harness"], "model": options[0].get("model")}]
        used = {}
        for lane in self.state["lanes"].values():
            used[lane["harness"]] = used.get(lane["harness"], 0) + 1
        return min(options, key=lambda o: (used.get(o["harness"], 0), options.index(o)))  # least used, then order

    def pick_machine(self, card, harness):
        running = {}
        for lane in self.state["lanes"].values():
            if lane["status"] in ("running", "checking"):
                running[lane["machine"]] = running.get(lane["machine"], 0) + 1
        for name, m in self.prof["machines"].items():
            if card.get("machine", "any") not in ("any", name):
                continue
            if harness not in m.get("harnesses", []):
                continue
            if running.get(name, 0) < m.get("slots", 1):
                return name
        return None

    def deps_merged(self, card):
        for dep in card.get("after") or []:
            lane = self.state["lanes"].get(dep)
            if not lane or lane["status"] != "ready":
                return False
            r = sh(["git", "-C", str(self.repo), "merge-base", "--is-ancestor", lane["sha"], self.base])
            if r.returncode != 0:
                return False  # dep is ready but not yet merged into the base: integration comes first
        return True

    # ---- machine access ----
    def on(self, machine, cmd, cwd):
        m = self.prof["machines"][machine]
        full = f"cd {shlex.quote(cwd)} && {cmd}"
        if m.get("kind", "local") == "local":
            return sh(full)
        return sh(["ssh", "-o", "BatchMode=yes", m["host"], full])

    def worktree_for(self, machine, lane_id):
        m = self.prof["machines"][machine]
        root = m.get("worktree_root") or str(self.repo.parent / f"{self.repo.name}-wt")
        return f"{root}/{self.batch_id}-{lane_id}", m.get("clone", str(self.repo))

    # ---- dispatch ----
    def dispatch(self, lane_id, card, harness_opt, machine):
        wt, clone = self.worktree_for(machine, lane_id)
        branch = f"lane/{self.batch_id}/{lane_id}"
        remote = self.prof["machines"][machine].get("kind", "local") != "local"
        if remote:
            # The base must be reachable from the remote clone; the spine never pushes.
            r = self.on(machine, f"git fetch origin && git cat-file -e {self.base}^{{commit}}", clone)
            if r.returncode != 0:
                raise OwnerNeeded(f"{machine} cannot see base {self.base[:10]}; push the batch first")
        r = self.on(machine, f"git worktree add -b {branch} {shlex.quote(wt)} {self.base} && "
                             f"test \"$(git -C {shlex.quote(wt)} rev-parse HEAD)\" = {self.base}", clone)
        if r.returncode != 0:
            raise OwnerNeeded(f"worktree for {lane_id} failed on {machine}: {r.stdout}")
        h = self.prof["harnesses"][harness_opt["harness"]]
        session = str(uuid.uuid4())
        prompt = self.prof.get("builder_prompt", "Read {card} and {brief} at commit {base}. Follow {build_skill}. "
                               "Your branch is {branch}; commit your owned paths there.").format(
            card=card["path"], brief=str(self.batch / "brief.md"), base=self.base,
            build_skill=self.brief.get("build_skill", "the build skill"), branch=branch)
        log_remote = f"{wt}/.lane/log.jsonl"
        cmd = h["run"].format(wt=shlex.quote(wt), model=harness_opt.get("model") or "", session=session,
                              prompt=shlex.quote(prompt), allowed=" ".join(shlex.quote(a) for a in self.prof["spine"]["allowed"]))
        launch = f"mkdir -p .lane && nohup bash -lc {shlex.quote(cmd)} > {shlex.quote(log_remote)} 2>&1 & echo $!"
        pid = self.on(machine, launch, wt).stdout.strip().splitlines()[-1]
        self.state["lanes"][lane_id] = {
            "card": card["path"], "tier": card["tier"], "harness": harness_opt["harness"],
            "model": harness_opt.get("model"), "machine": machine, "worktree": wt, "branch": branch,
            "base": self.base, "session": session, "pid": pid, "log": log_remote, "status": "running",
            "started": now(), "last_activity": now(), "last_size": 0, "last_head": self.base,
            "nudges": 0, "gate_attempts": 0, "sha": None, "asked": None}
        self.save()

    # ---- the check ----
    def alive(self, lane):
        return self.on(lane["machine"], f"kill -0 {lane['pid']} 2>/dev/null", "/").returncode == 0

    def read_log(self, lane):
        return self.on(lane["machine"], f"cat {shlex.quote(lane['log'])} 2>/dev/null", "/").stdout or ""

    def head(self, lane):
        return self.on(lane["machine"], "git rev-parse HEAD", lane["worktree"]).stdout.strip()

    def resume(self, lane, message):
        h = self.prof["harnesses"][lane["harness"]]
        cmd = h["resume"].format(wt=shlex.quote(lane["worktree"]), model=lane.get("model") or "",
                                 session=lane["session"], prompt=shlex.quote(message),
                                 allowed=" ".join(shlex.quote(a) for a in self.prof["spine"]["allowed"]))
        launch = f"nohup bash -lc {shlex.quote(cmd)} >> {shlex.quote(lane['log'])} 2>&1 & echo $!"
        lane["pid"] = self.on(lane["machine"], launch, lane["worktree"]).stdout.strip().splitlines()[-1]
        lane["status"], lane["last_activity"] = "running", now()

    def ask(self, lane_id, lane, reason):
        lane["status"], lane["asked"] = "parked", reason
        msg = f"[spine {self.batch_id}] lane {lane_id} ({lane['harness']} on {lane['machine']}): {reason}"
        with open(self.run_dir / "asks.md", "a") as f:
            f.write(f"- {dt.datetime.now().isoformat(timespec='seconds')} {msg}\n")
        sh(self.prof["spine"]["notify"].format(message=shlex.quote(msg)))

    def gate(self, lane_id, lane, sha):
        """Ownership check, then the quick gate on the reported commit. Exit code captured directly."""
        card = self.cards[lane_id]
        allowed = list(card.get("owns") or []) + list(card.get("touches") or [])
        wt = lane["worktree"]
        if self.head(lane) != sha or self.on(lane["machine"], "git status --porcelain -- . ':!.lane'", wt).stdout.strip():
            return False, f"reported {sha[:10]} is not a clean HEAD of {lane['branch']}"
        changed = self.on(lane["machine"], f"git diff --name-only {lane['base']} {sha}", wt).stdout.split()
        stray = [p for p in changed if not any(p == a or (a.endswith('/') and p.startswith(a)) for a in allowed)]
        if stray:
            return False, "changed paths outside the card: " + ", ".join(stray)
        evidence = self.run_dir / f"{lane_id}-gate-{lane['gate_attempts'] + 1}.log"
        with open(self.run_dir / "gate.lock", "w") as lock:  # one gate at a time on this host
            fcntl.flock(lock, fcntl.LOCK_EX)
            for cmd in (card.get("check"), self.prof["gate"]["quick"]):
                if not cmd:
                    continue
                r = self.on(lane["machine"], f"{cmd}; echo \"exit=$?\"", wt)
                evidence.open("a").write(f"$ {cmd}\n{r.stdout}\n")
                code = re.findall(r"exit=(\d+)\s*$", r.stdout or "")
                if not code or code[-1] != "0":
                    return False, f"gate failed: {cmd} (evidence {evidence})"
        return True, str(evidence)

    def check(self, lane_id, lane):
        window = self.prof["spine"]["stuck_after_minutes"] * 60
        running = self.alive(lane)
        log = self.read_log(lane)
        found = HANDOFF.findall(log)
        if found and not running:  # rule 1
            sha = self.on(lane["machine"], f"git rev-parse {found[-1][1]}", lane["worktree"]).stdout.strip()
            lane["status"] = "checking"
            ok, info = self.gate(lane_id, lane, sha)
            lane["gate_attempts"] += 1
            if ok:
                lane.update(status="ready", sha=sha, evidence=info)
            elif lane["gate_attempts"] < 2:
                self.resume(lane, f"The spine checked your commit {sha[:10]} and it failed: {info}. Fix it on "
                                  "your branch and end with a new handoff block.")
            else:
                self.ask(lane_id, lane, f"second failed check: {info}")
            return
        head = self.head(lane)
        if len(log) > lane["last_size"] or head != lane["last_head"]:
            lane.update(last_size=len(log), last_head=head, last_activity=now())
        if running and now() - lane["last_activity"] < window:  # rule 2
            return
        if DENIAL.search(log[lane.get("denial_seen", 0):]):
            lane["denial_seen"] = len(log)
            self.ask(lane_id, lane, "a builder action was denied (not on the allowed list); see " + lane["log"])
            return
        if not running and lane["nudges"] < 1:  # rule 3
            lane["nudges"] += 1
            self.resume(lane, NUDGE)
            return
        self.ask(lane_id, lane, "no handoff and no commit or output for "  # rule 4
                 f"{int((now() - lane['last_activity']) // 60)} min" + ("" if running else ", builder exited"))

    # ---- loop ----
    def save(self):
        tmp = self.state_path.with_suffix(".tmp")
        tmp.write_text(json.dumps(self.state, indent=1))
        os.replace(tmp, self.state_path)

    def assignments(self):
        rows = []
        for cid, card in self.cards.items():
            if cid in self.state["lanes"]:
                continue
            if not self.deps_merged(card):
                rows.append((cid, None, None, "waits for " + ", ".join(card.get("after") or [])))
                continue
            opt = self.pick_harness(card)
            rows.append((cid, opt, self.pick_machine(card, opt["harness"]), "ready"))
        return rows

    def run(self):
        every = self.prof["spine"]["check_every_minutes"] * 60
        while True:
            for cid, opt, machine, why in self.assignments():
                if why == "ready" and machine:
                    try:
                        self.dispatch(cid, self.cards[cid], opt, machine)
                    except OwnerNeeded as e:
                        self.state["lanes"][cid] = {"status": "parked", "asked": str(e), "harness": opt["harness"],
                                                    "machine": machine}
                        self.ask(cid, self.state["lanes"][cid], str(e))
            for lid, lane in self.state["lanes"].items():
                if lane["status"] in ("running", "checking"):
                    self.check(lid, lane)
            self.save()
            active = [l for l in self.state["lanes"].values() if l["status"] in ("running", "checking")]
            startable = [r for r in self.assignments() if r[3] == "ready"]
            if not active and not startable:
                break
            time.sleep(every)
        print(self.block())
        return 0 if all(l["status"] == "ready" for l in self.state["lanes"].values()) else 2

    def block(self):
        lanes = self.state["lanes"]
        ready = [f"{k}@{v['sha'][:12]}" for k, v in lanes.items() if v["status"] == "ready"]
        parked = [f"{k}: {v['asked']}" for k, v in lanes.items() if v["status"] == "parked"]
        waiting = [c for c in self.cards if c not in lanes]
        return "\n".join([
            f"SPINE: {self.state_path}",
            f"LANES: {len(self.cards)} ready={len(ready)} parked={len(parked)} waiting={len(waiting)}",
            f"READY: {', '.join(ready) or 'none'}",
            f"PARKED: {'; '.join(parked) or 'none'}",
            f"WAITING: {', '.join(waiting) or 'none'}",
            f"NEXT: {'owner' if parked else 'integrate' if ready else 'run'}"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["plan", "run", "status"])
    ap.add_argument("--repo", default=".")
    ap.add_argument("--batch", required=True)
    ap.add_argument("--base")
    a = ap.parse_args()
    try:
        s = Spine(a.repo, a.batch, a.base)
        if a.cmd == "plan":
            for cid, opt, machine, why in s.assignments():
                print(f"{cid:20} {why:30} {opt['harness'] + '/' + str(opt.get('model')) if opt else '-':30} "
                      f"{machine or ('no free machine' if opt else '-')}")
            return 0
        if a.cmd == "status":
            print(s.block())
            return 0
        lock = open(s.run_dir / "spine.lock", "w")
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print("another spine is already running for this batch", file=sys.stderr)
            return 3
        return s.run()
    except OwnerNeeded as e:
        print(f"OWNER NEEDED: {e}", file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())

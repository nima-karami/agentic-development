---
name: build-spine
description: Use when a committed batch of lane cards has to be dispatched to builder agents and watched until each lane hands off — "start the builders", "dispatch the lanes", "run the spine", "watch the lanes", "a builder is stuck", "which machine runs this card", build profile, headless builders, remote builders over SSH, lanes stalled, watchdog died, cron watcher missed a stuck lane.
allowed-tools: Read, Glob, Grep, Bash
---

# Build Spine

Start one builder per lane card, on the harness, model and machine the build profile
names, and watch every lane with a script until it hands off or needs the owner.

## Core principle

**Watching is not a judgment, so no model does it.** Every question the watcher asks
has a fixed answer: is there a handoff block, did the gate pass on that commit, did
anything move inside the stuck window, is this action on the allowed list. A script
answers them the same way at minute five and at hour nine. A model-run watcher forgets,
gets killed under memory pressure, or only wakes when its session is idle.

The spine never decides what to build, never reviews, never merges. It reports which
lanes are ready, with their gated commits, and which are parked, with the reason.

## When to use

- A batch (brief, cards, contracts) is committed and the next step is building.
- Lanes are running and one looks stuck, or the watcher stopped.

## When NOT to use

- One small change the session can build inline: the dispatch overhead buys nothing.
- No committed batch, or cards with open decisions. The script refuses both.
- Reviewing or merging finished lanes. The spine stops at "ready".

## Hard rules

- **Never leave a decision to an agent that a script or a fixed rule can make.** The
  check loop, machine choice and harness choice are the script's rules. A missing
  profile entry stops the run and asks the owner; nothing fills the gap.
- **Never accept a builder's "done".** A lane is ready only when the spine has found
  its handoff block, confirmed the reported commit is the clean head of the lane
  branch, confirmed it changed only the card's paths, and run the card's check and the
  quick gate on it with the exit code captured.
- **Gate integrity.** Never weaken, narrow, mock out, skip, or defer a gate to get
  green. Gates are development discipline, not production-only. A gamed gate is a
  failed task.
- **Permission decisions belong to the owner.** Builders get the profile's allowed
  list at launch and nothing more. The spine never adds a bypass flag, never widens the
  list mid-run, and sends every denial to the owner.
- **Concurrency hygiene.** Never run the full gate under concurrent subagent load.
  Never share temp or browser-profile directories across sessions. Never kill processes
  by image name. Verify a worktree's base commit before building on it. Never install
  dependencies in a directory you have not verified is the intended one.
- **Two failed checks park the lane.** The first failure goes back to the same builder
  with the evidence. The second asks the owner. No third try on the spine's own say.
- **Touch only your own lanes.** Stop, resume or remove only what the run's state file
  records.

## Steps

1. **Check the profile.** `python3 scripts/spine.py plan --repo <repo> --batch <dir>`
   loads `~/.claude/build-profile.yaml` with the project's `.claude/build-profile.yaml`
   on top, validates it, and prints each card's harness, model and machine without
   launching anything. Exit 3 means something the owner must supply; pass the message
   on verbatim.
2. **Canary each harness and machine once per profile change**: one trivial headless
   turn per harness on each machine, writing a handoff block. It catches login, path,
   sandbox and model-name problems before a lane burns an hour on them.
3. **Start the run as a detached process**, not inside an agent turn:
   `python3 scripts/spine.py run --repo <repo> --batch <dir>`. It survives the session
   that started it. State lives in the repository's git directory under
   `spine/<batch>/`, so a restarted spine picks up where it stopped.
4. **Leave it alone.** The session that started it goes back to the owner or other
   work. Owner questions arrive through the profile's notify command and in `asks.md`.
5. **When it exits**, read its last lines: the handoff block below. Ready lanes go on
   to integration. Each parked lane goes to the owner with its reason. A wave whose
   cards wait on unmerged lanes is started again after integration, with
   `--base <integration commit>`.

## The check (every few minutes, each lane)

| Order | Condition | Action |
|---|---|---|
| 1 | Handoff block in the log, builder exited | ownership check + card check + quick gate on the reported commit. Pass: `ready`. Fail: back to the builder once with the evidence; a second fail parks it |
| 2 | New output or a new commit inside the stuck window | leave it |
| 3 | Builder exited with no handoff, first time | resume once with a fixed message asking for the handoff block |
| 4 | Anything else: silent past the window, an action denied, exited again | park the lane and ask the owner |

Machine choice: the card's pin if it has one, else the first machine in profile order
that runs the chosen harness and has a free slot. Harness choice: the least-used option
in the profile's list for the card's tier, ties broken by list order.

## Handoff

```
SPINE: <path to state.json>
LANES: <n> ready=<n> parked=<n> waiting=<n>
READY: <lane>@<sha>, ...           # handoff found and gate green on that sha
PARKED: <lane>: <reason>; ... | none
WAITING: <lanes that need an earlier lane merged first> | none
NEXT: integrate | owner | run      # run: nothing ready yet
```

## Common mistakes

- **An agent watching the lanes.** A model-run watchdog died to memory pressure in the
  field, and a timer-driven one fires only while its session is idle.
- **Interactive builders.** A terminal UI shows prompts only a screen-reader can answer,
  and reading screens needs a model. Run builders headless with permissions granted at
  launch.
- **Reading the builder's GATE line as the gate.** It is a claim. The spine runs the
  gate.
- **Starting a dependent lane from an unmerged sibling.** Waiting cards start from the
  integration commit after their dependency merges.
- **Parallel launches of one harness racing on its config file.** Start lanes of one
  harness a few seconds apart.

## Gotchas

- Headless builders cannot be watched by eye. Their log is in the lane worktree under
  `.lane/`. Some harnesses can also attach to a background session; see the reference.
- A remote machine needs the batch commit reachable from its clone. The spine never
  pushes; it stops and asks.
- A worktree in a small temp filesystem fills it. Keep worktrees on disk and remove each
  one after its lane merges.
- A usage limit looks like silence. The lane parks after the stuck window; reassigning
  it is the owner's call or a later profile rule.

## Reference files

- `references/build-profile.md`: profile schema, an example, and how it merges.
- `references/harness-commands.md`: headless command templates per harness, remote
  dispatch, and what was and was not confirmed on this machine.
- `scripts/spine.py`: the spine. Python 3 with PyYAML; uses git, ssh and the harness
  CLIs.

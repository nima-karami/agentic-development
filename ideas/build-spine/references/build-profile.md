# Build profile

One YAML file at user level, `~/.claude/build-profile.yaml`, with an optional project
override at `<repo>/.claude/build-profile.yaml`. The override is merged key by key on
top (maps merge, lists replace). Every role and tier must resolve; a missing one stops
the spine with exit 3 and the owner fills it.

The orchestrator reads `roles`; the spine reads `builders`, `machines`, `harnesses`,
`spine`, `gate` and `builder_prompt`.

```yaml
roles:                                   # strong model for judgment
  lead:       { harness: claude, model: opus }
  integrator: { harness: claude, model: opus }
  reviewer:   { harness: codex,  model: gpt-6.1-terra }   # must differ from a lane's builder harness

builders:                                # by card tier; the spine balances across each list
  hard:   [ { harness: claude, model: opus }, { harness: codex, model: gpt-6.1-terra } ]
  medium: [ { harness: codex, model: gpt-6.1-terra }, { harness: cursor, model: grok-4.7-medium } ]
  easy:   [ { harness: cursor, model: composer-2.5 }, { harness: claude, model: sonnet } ]

machines:                                # order is preference
  local:
    kind: local
    slots: 3
    harnesses: [claude, codex, cursor]
    worktree_root: /home/me/projects/.wt/myrepo
  vm:
    kind: ssh
    host: vm                             # an ssh config alias; BatchMode, so keys only
    clone: /home/conduit/src/myrepo      # its own clone; must be able to fetch the batch commit
    slots: 2
    harnesses: [codex]
    worktree_root: /home/conduit/wt

harnesses:                               # {wt} {model} {session} {prompt} {allowed}; see harness-commands.md
  claude:
    run:    claude -p --model {model} --session-id {session} --permission-mode dontAsk --allowedTools {allowed} --output-format stream-json --verbose {prompt}
    resume: claude -p --resume {session} --permission-mode dontAsk --allowedTools {allowed} --output-format stream-json --verbose {prompt}
  codex:
    run:    codex exec -C {wt} -m {model} -s workspace-write --json {prompt}
    resume: codex exec resume --last {prompt}
  cursor:
    run:    cursor-agent -p --trust --workspace {wt} --model {model} --output-format stream-json {prompt}
    resume: cursor-agent -p --trust --workspace {wt} --continue --output-format stream-json {prompt}

spine:
  check_every_minutes: 5
  stuck_after_minutes: 20
  allowed: [Read, Edit, Write, Glob, Grep, "Bash(git:*)", "Bash(npm run verify:quick)", "Bash(npx vitest:*)"]
  notify: notify-send "build spine" {message}     # any shell command; {message} is pre-quoted

gate:
  quick: npm run verify:quick                       # project override sets this

builder_prompt: >-
  Read {card} and {brief} at commit {base}. Follow {build_skill}. Your branch is {branch};
  commit only your card's owned paths there and end with the build handoff block.
```

All model and harness values above are placeholders; the owner sets real ones.

## Notes

- `allowed` is the only permission a builder gets. For harnesses whose permission
  model is a sandbox rather than a tool list (Codex), the sandbox flag and the
  harness's own config carry it; record which in the profile comments.
- `reviewer` is read by integration: it must not be the harness that built the lane.
  When it is, integration uses the next role-capable harness and says so.
- Nothing in the profile is a secret. Logins stay in each harness's own config.

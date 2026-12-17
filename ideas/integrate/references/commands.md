# Integration commands

```sh
# 1. temporary integration worktree at main's current commit, outside the repo
base=$(git -C <repo> rev-parse main)
git -C <repo> worktree add -b integrate/<batch> <wt-root>/integrate-<batch> "$base"
test "$(git -C <wt> rev-parse HEAD)" = "$base"

# lanes built on a remote machine: fetch the gated commit first
git -C <repo> fetch ssh://<host>/<clone> lane/<batch>/<lane>

# 2. lane review range (give the reviewer this, the card, contracts, design, spec)
git -C <repo> diff <batch-sha>..<lane-sha>

# 3. merge one lane by its gated commit
git -C <wt> merge --no-ff -m "merge <lane> (<harness>/<model>)" <lane-sha>
cd <wt> && <quick gate>; echo "exit=$?"          # never through a pipe or pager

# 4. full gate on the merged tree, idle machine
cd <wt> && <full gate>; echo "exit=$?"
git -C <wt> diff <batch-sha> -- <gate definition paths>   # any narrowing is red

# 7. advance main only by fast-forward
git -C <repo> merge --ff-only integrate/<batch>    # run from the main checkout
git -C <repo> rev-parse main                       # read it back

# 8. cleanup, only what this run created
git -C <repo> worktree remove <lane-wt>            # no --force unless status is verified clean
git -C <repo> branch -d lane/<batch>/<lane>        # -d refuses an unmerged branch
git -C <repo> worktree remove <wt>
git -C <repo> branch -d integrate/<batch>
```

If the main checkout has a dirty tree, `merge --ff-only` from there can fail; use
`git -C <repo> update-ref refs/heads/main <new> <old>` only when main is not checked out
anywhere, and read it back.

On Windows with a junctioned `node_modules`, remove the junction before
`worktree remove`; `--force` follows it and empties the shared install.

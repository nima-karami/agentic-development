# The audit run record

This review consumes the record a `codebase-audit` run leaves behind. The contract is
the file layout, not the tool that wrote it: any record with these files and shapes
works.

## Layout

```
<audits dir>/baseline.json            numbers from the last audit
<audits dir>/<date>-<mode>/
  manifest.json                       audit date, mode, depth, commit
  profile.md                          identity, load and constraints, stakes, dominant attributes, scope
  report.md                           merged findings, three-architectures table, decisions needed, not covered
  work/
    intent.md                         the claim ledger: declared rules and decisions with authority and anchors; conflicts
    facts/                            extractor outputs
    findings/                         raw judge output per dimension × slice
    verdicts/                         verifier output per serious finding
    scope*.json                       the scope fingerprint
```

## What each piece is used for

| Piece | Required | Used by | If missing |
|---|---|---|---|
| commit (`manifest.json`, `profile.md` scope) | yes | step 0 | refuse: nothing ties the record to the tree |
| scope fingerprint | no | step 0 | the commit match is the check; a record that holds several differing fingerprints is noted under `NOT_COVERED` |
| `profile.md` | yes | drivers | refuse: no stakes, no dominant attributes |
| file-level edge list (in `work/facts/`: a list of `from`, `to`, `kind`, `test_only`) | yes | brief, critic, challengers | refuse or ask for the graph extraction to be rerun; never rebuild it by hand |
| history facts: churn, hotspots, co-change pairs | yes | brief, drivers (revealed scenarios) | as above |
| coupling roll-up: module matrix, mutual pairs, co-change without an edge, clusters | no | brief | compute it from the edge list and history with the audit's own roll-up script if available, saving the command; otherwise `NOT_COVERED` |
| inventories: abstractions per concern, ingestion points, single-implementation interfaces | no | brief | `NOT_COVERED` for parallel-mechanism learnings |
| function or section spans per file | no | brief (cutting large files for readers) | cut at top-level declarations found by search |
| `work/intent.md` | yes | brief (designed versus grown), challengers | refuse: without it every structure looks grown |
| `work/findings/*`, `work/verdicts/*` — all dimensions | yes | learnings | use `report.md` rows and mark the learnings `from summary` |
| `report.md` decisions needed and not covered | yes | step 0, learnings | — |
| `baseline.json` | no | report (what the next audit can measure) | skip |

## The commit check

```
git -C <tree> rev-parse HEAD            must equal the record's commit
git -C <tree> status --porcelain        uncommitted changes outside the record's own directory are listed
```

If HEAD has moved on: `git diff --name-only <record commit>..HEAD` gives the changed
paths. Either stop and ask for a fresh record, or review at the record's commit, or
proceed and list every changed path under `NOT_COVERED` — say which.

## Reading large facts files

Facts files can be tens of megabytes. Never read one into context. Query it with a
short script (saved under this review's `work/scripts/`) that prints only the rows a
question needs: the edges into one file, the co-change partners of one path, the top
rows of a matrix. The script is a reader of the record, not a second extractor.

## What the record's own limits mean here

The record's `NOT_COVERED` list bounds this review. A slice the audit did not read, a
flow outside its profile, load it marked unknown — each is carried into this review's
`NOT_COVERED` and into any design element that depends on it.

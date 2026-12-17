# Notion binding

How cards and docs map onto Notion. The skill body stays store-agnostic; everything
Notion-specific is here.

## Locating the databases

- Tasks data source: `<tasks-data-source>`
- Docs data source: `<docs-data-source>`
- Projects data source: `<projects-data-source>`

The repository copy keeps placeholders. The installed copy fills them in with the
workspace's `collection://` URLs. Fetch a data source before writing to it and use the
property names and options it returns; if they no longer match this file, stop and
report the drift.

## Tasks properties

| Card field | Property | Type | Notes |
|---|---|---|---|
| title | `Name` | title | Short, imperative |
| type | `Type` | select | `Feature` · `Bug` · `Task` · `Decision` |
| status | `Status` | status | See the status map |
| size | `Size` | select | `S` · `M` · `L` |
| project | `Project` | relation → Projects | Required |
| priority | `Priority` | select | `High` · `Medium` · `Low` — set by the human unless told otherwise |
| key | `Key` | text | `<PREFIX>-<n>`, one prefix per project |
| owner | `Owner` | select | `Me` · `Agent` |
| release | `Release` | text | Set at close |
| parent / children | `Parent item` / `Sub-item` | relation (self) | Split L cards here |
| linked docs | `Docs` | relation ↔ Docs `Task` | Two-way; set it from either side |
| deadline | `Deadline` | date | Only when the human gives one |
| claim | `Claimed by` | text | `<machine>/<session>` while a card is worked; see Claims |

Leave `Assign` alone. Card pages show their linked docs inline under the body.

## Projects properties

| Field | Property | Type | Notes |
|---|---|---|---|
| repo | `Repo` | url | Git remote; the same on every machine |
| key prefix | `Key prefix` | text | Used for card keys |
| plugin | `Plugin` | select | `None` · `Bootstrapped` · `Active` |
| runs on | `Runs on` | multi-select | `Linux` · `Windows` · `macOS`; empty = any |

Where a repo sits on disk is not in Notion. Each machine keeps
`~/.config/nimbus/machine.json`: `machine`, `os`, `checkout_root`, and `repos` (remote →
path overrides). A repo with no override lives at `<checkout_root>/<repo name>`; clone
it from `Repo` when absent. A machine without that file stops and says so.

## Docs properties

| Doc field | Property | Type | Notes |
|---|---|---|---|
| title | `Name` | title | `Spec: <card name>`, `QA report: <card name>`, … |
| kind | `Kind` | select | `Spec` · `Report` · `Note` |
| cards | `Task` | relation ↔ Tasks `Docs` | One or more |
| project | `Project` | relation → Projects | Same as the card |

Docs carry Notion-flavored Markdown: images as `![caption](url)`, recordings as
`<video source="url">caption</video>`. A file produced locally (a screenshot, a
recording) must be uploaded to Notion first and referenced by the upload; never point
at a local path.

## Status map

| Skill status | Notion `Status` |
|---|---|
| backlog | `Backlog` |
| to-do (ready) | `Todo` |
| development (includes code review) | `In development` |
| waiting on the human | `Needs you` |
| blocked on anything else | `Blocked` |
| testing (runtime QA) | `Testing` |
| done | `Done` |
| canceled | `Canceled` |

## Card templates

The Tasks database has one page template per type (`Feature`, `Bug`, `Task`,
`Decision`), listed in the data source's `page_templates`. The listing may show them
as "Untitled"; fetch each to read its `Type`. Create cards with the matching template
as `template_id` and the human's words as the Intent, set in the same call or in one
targeted replacement of the template's placeholder line immediately after the template
content arrives. Template content arrives asynchronously — fetch and wait until it
exists before that replacement. After that the card body is never written again.

## Writing

- Card body: written once at creation, as above. Never again.
- Card properties: any agent may set them.
- Card comments: short status, hand-offs, and the reason for a move to `Needs you`.
- Docs: create with `Kind`, `Task`, and `Project` set; revise a Spec doc in place
  until approval; add `## Deviations` at its end at close if needed.
- Before closing, fetch the card and compare its body with the text recorded at
  creation.

## Claims

Pick up only an unclaimed `Todo` card whose project's `Runs on` includes this machine's
OS (or is empty). Set `Claimed by` to `<machine>/<session>`, then fetch the card again;
if a different claim is there, leave the card. Clear `Claimed by` when the card moves to
`Needs you`, `Blocked`, `Done`, or `Canceled`.

## Keys

Query the Tasks data source for the highest `Key` with the project's prefix, add one,
and query again just before writing.

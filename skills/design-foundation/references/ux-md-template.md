# UX.md template

No colours, fonts, sizes or pixel values. Mark load-bearing lines
`[evidence: pointer]`, `[owner, date]` or `[assumption]`. Delete sections the
scope doesn't need.

```markdown
# UX: <product or feature>

## 1. Product
- What it is, and its heart:
- Posture: sovereign | transient | background (per feature where mixed)
- Platforms (primary first):

## 2. Users
| User type | Human or agent | Expertise | Accessibility | Context and state | Jobs, in their words |
|---|---|---|---|---|---|

## 3. Interfaces
| Interface | Who uses it | Implication |
|---|---|---|
| pointer / keyboard / touch / voice / agent | | e.g. keyboard path for every core action; no hover-only actions; stable names for agents |

## 4. Feature register
| Feature | Frequency | Importance | Trigger | Input | Arrives unasked | Cost of a miss | Users | Place |
|---|---|---|---|---|---|---|---|---|

## 5. Places
Each region has one job.
| Place | Its job | What lives here | How you get here |
|---|---|---|---|

## 6. Flows
### <Flow>
- Trigger:
- Steps: 1. sees → does → what changes
- Done when:
- Failures → what the user sees → recovery:

## 7. States
| Place | Empty | Loading | Error | Too much | Stale or offline | No permission |
|---|---|---|---|---|---|---|

## 8. Words
| Concept | Name in the UI | Never call it |
|---|---|---|
Copy rules:

## 9. Rules for this product
- <rule> (<principle>)

## 10. Decisions and open questions
| Date | Decision | By | Why |
|---|---|---|---|
Open questions, most blocking first:
```

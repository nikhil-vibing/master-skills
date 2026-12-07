# State matrix template

Copy one block per module. Delete rows for states the module's data class doesn't need (see the class table in SKILL.md, step 2). Every remaining row must have content or an explicit "collapse".

---

## Module: [name]

- **Screen:** [home / course / profile / …]
- **Data source:** [what feeds it]
- **Who produces the data:** [admin / creator / members / system / AI]
- **Data class(es):** [authored / user-generated / scheduled-live / presence / counts / personal / search / AI]
- **Has meaningful content when:** [rule, e.g. "a session is live, starting soon, scheduled, or a replay exists from the last 30 days"]
- **Thresholds:** [e.g. hide attendee count below 5]

| State | Trigger | Member view | Admin / creator view | Copy | Primary action |
|---|---|---|---|---|---|
| Ideal | | | | | |
| Loading | | | | | |
| Error / offline | | | | | |
| Locked | | | | | |
| First use | | | | | |
| Partial / low density | | | | | |
| Stale | | | | | |
| Cleared | | | | | |
| No results | | | | | |
| Not live: starting soon | | | | | |
| Not live: scheduled | | | | | |
| Not live: ended, processing | | | | | |
| Not live: ended, replay | | | | | |
| Nothing scheduled | | | | | |
| Nobody around | | | | | |
| You're first | | | | | |

**Notes:** [edge cases, time-zone rules, notifications promised, AI involvement and its label]

---

## Home-screen fall-through

| Level | Module that fills the hero | Condition |
|---|---|---|
| Now | | |
| Next | | |
| Earlier | | |
| You | | |

## Collapse rules

| Module | Collapses when | Replaced by |
|---|---|---|
| | | |

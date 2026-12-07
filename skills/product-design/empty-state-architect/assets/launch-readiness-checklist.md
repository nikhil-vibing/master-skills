# Launch-readiness checklist: non-ideal states

Do not invite users until every box is ticked.

## States designed
- [ ] A state matrix exists for every module on the home screen and every primary tab
- [ ] "Nothing scheduled" and "nobody around" are designed, not just "live" and "busy"
- [ ] Member and admin/creator variants exist wherever they differ
- [ ] Every state has one clear action matched to its cause (or an explicit collapse)
- [ ] Copy reviewed against the banned-phrase list; no "0 online", "No data", "Nothing to see here"

## Screen behaviour
- [ ] Hero fall-through implemented: Now → Next → Earlier → You; the hero can never be empty
- [ ] Modules below threshold collapse; no zero is visible anywhere on the home screen
- [ ] Density thresholds documented as config and agreed by design, engineering and growth
- [ ] Loading shows skeletons and never flashes the empty state first
- [ ] Errors and offline show cached data or a clear recovery, and are never displayed as "empty"

## Proven with data
- [ ] Day 0 fixture reviewed and approved in member and admin roles
- [ ] Week 2 (sparse) fixture reviewed
- [ ] Stress fixture checked (long text, 1-item lists, 999+ counts, missing images)
- [ ] QA run across time, network, role and locale (see process-and-qa.md)

## Liveness programmed
- [ ] First 2–4 weeks of sessions scheduled before invites go out
- [ ] 5–10 seed posts published in the creator's or team's real voice
- [ ] Start Here space or onboarding checklist live
- [ ] Reminder flow wired for scheduled sessions on the channels users actually read
- [ ] Replays and recaps attach automatically to ended sessions
- [ ] Admin/creator "empty health" card shows what's empty and offers one-tap fixes

## AI and honesty
- [ ] No synthetic members, fake presence, inflated counts or fake "live" badges
- [ ] AI-generated recaps, summaries and starter posts are labelled
- [ ] Digests skip sending when there is too little to say

## Measurement
- [ ] `empty_state_viewed` and `empty_state_cta_tapped` events live for every module
- [ ] A weekly review of empty-state data is on the calendar for the first 8 weeks

---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - A reaction that follows another starts from the pose the body is in, as the kick of the picture does, held by a test
  - A stopped blow shows on the attacker from each of the four ways
  - A press costs the picture no more than before, on the processor, by more than the spread of the runs
  - The owner has seen a stopped blow on its attacker from each of the four ways, before and after
awaiting: owner
awaiting_since: 2027-01-01
---

# task/body-goes-on-from-where-it-is

## Purpose
In a press blows come so close on each other that a body is often struck again while it still gives way to the last one. It then stands upright for one frame and starts over, which reads as a twitch and not as two blows. And who struck from the side and was stopped gives way as one who struck from above, so the player cannot tell from the body which blow it was.

## Scope
In: the reactions of bodies to hits, stopped and checked blows (`client/reactions.pmr`, `content/render/reactions.json`, where `client/pose.pmr` asks for them); the angles of a checked blow by the way it was struck.
Out: when a body reacts and to what (D-MHBKBKCYZ3WV3V3R), the kick of the picture, the angles of hits and blocks, which the owner has approved, marks, sound.

## Context & constraints
- The owner keeps the bodies' reactions as they are (`bodies-read: keep`, drive-calls/2026-12-30-hits-on-bodies, 2026-12-31). Going on from where the body is changes no reaction that stands alone. New angles for a checked side blow change what the owner has approved, so they are made and filmed but do not land before the owner has seen them.
- `client/kick.pmr` already goes on from where the picture is: what was left fades as the new one rises.
- A guard that keeps clear of man and mount lets only the head turn, and straight back (`reactions::head_back`); what is left over may not turn anything else there either.
- How far a body may reach against the culling is worked out from the content (D-T35VGH4NM46SFMPL), so what is left and what is new may not add up to more than that allows.
- The pose of thousands of bodies is a hot loop, and a body that does not react pays nothing today.

### Origin
Promoted from backlog: B-62254HR2KX2H67IT Reactions to a blow start from where the body stands, and a stopped side blow shows on the attacker. From the reviews of the hits on bodies: the jump is about 16 degrees in one frame, in 29 % of the reactions in a press.

## Next
Hold: The owner looks at the stopped blows and at a man struck twice: /opt/coding/share/horse-and-sword/drive-calls/2027-01-01-stopped-blows/stopped-blows.ask.json on gpc21, http://10.11.1.21:8765/_/s/t4dcp5td36

Going on from where the body is has landed. The new angles wait on the branch `stopped-side-blows` (`c17a48d8`).

- `stopped-left`, `stopped-right`: with "new" for both, merge main into that branch and land it after a check, smoke and a Windows run; with "new" for one, its two commits are taken apart by way first; with "today" for both the branch goes.
- `struck-twice`: with "keep" nothing is left to do; "change" comes back as work on `client/reactions.pmr`.
- Then harvest, close, and remove the branch and the folders scratch/U-JLPVKBQWPXNNWI3J-coder and -lead.

## Evidence
- A reaction goes on from where the body is: `test_a_reaction_that_cuts_another_short_goes_on_from_it` (every pair of reactions that a man can give, and three in a row), and in the battle `crush_1k` the most that a part turned at such a cut went from 12.1 degrees (half of them) and 21.4 (the worst of 1976) to 1.4 and 9.0 (of 1983). A reaction alone turns a part up to 17.3.
- The cost: eight rounds of `render_gate_crush` a build, 4.200 ms of processor a frame before and 4.188 after at the median, 7.322 and 7.291 at p99. Measured before the mends of the review, which add work only as a reaction begins.
- On the merge `4ed6201b`, landed as `19949364`: `mise run check`, and Windows run 53166136101. Smoke on the same client code before the merge.
- Reviews: the shelf, body-goes-on/reviews/. Figures: body-goes-on/trial/.
- The clips of the sheet were made before those mends, after which 1170 of 1983 follow-ups are slowed in place of 1142.
- Not looked at: a follow-up on horseback or in first person, in pictures.

## Harvest
- [x] decision: D-KEXZLCRFPHGPVK2B
- [x] backlog: B-CWRWVXR6MVOKHEER

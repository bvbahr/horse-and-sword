---
phase: finalize
owner:
  - BR
  - Astra
created: 2026-12-20
success_criteria:
  - Play a complete shelf session blind; switch to an observer of the same state and rewind.
  - Test unaided activity, local knowledge, missed and fulfilled expectations, and a delayed decision that depends on remembered conduct.
---

# task/living-ford

## Purpose
Test whether independent village lives and remembered actions or omissions create rapport through later choices.

## Scope
In: independent village tasks, a playable flood and its aftermath, local memories, inspection and branching time.
Out: production game, networking, persistent campaigns, changes to Seven Blankets.

## Context & constraints
Use the original rapport shelf portraits and valley art. Test the hypothesis from L-FFLTFOSBEMC6BDU7 on rapport-study: a specific kindness can be remembered through another witness. BR also wants omissions to matter when someone expected help. No global reputation or privileged information in the rider view.


## Next
Close the player/observer experiment. Further worldbuilding direction remains an owner choice.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Shelf 7ac3b94: High-Water.html, high_water_test.py and high-water.ask.json. Chromium on local HTML passed blind travel, no intervention, delayed testimony vs confidence, broken and kept word, redirection affecting another household, blame, aid, no state changes on inspection, rewind and pin restore. Checked 1060 and 360 px layouts and inspected screenshots. Dert URLs resolved, sheet sound; fresh browser on served URL stops at operator login, so owner play is pending.
- BR reports friendships forming and some emotional stake, and wants to analyse play histories together.
- Shelf 64b1602 adds explicit JSON histories (including pinned branch) and rider-only TXT. Local Chromium tests verified both downloads, JSON fallback, legacy capture data, omission of hidden testimony in TXT, no simulation change and desktop/mobile play. Dert history attachment sheet checked.
- Shelf 63974e9 three-voices.md: BR chose rider-only analysis. Pip, Eda and Orin reported three interventions; Renn and Jory later explained theirs directly. No explicit promise appears before Renn credits one. Private world export left unread.
- BR confirmed that discovering three people stood up for the rider meant something. This does not isolate why, or imply every service should create gratitude. BR flagged the difference between routine paid or ordered work and exceptional action.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 Built a single clock and local memories on the shelf. Orin can transmit testimony, and both hearings use the same recall rule. Next: connect player actions, inspect and branch from the same clock.
- 2026-12-20 phase execute → finalize

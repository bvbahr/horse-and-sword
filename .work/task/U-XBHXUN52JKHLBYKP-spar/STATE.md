---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-22
success_criteria:
  - One command opens a fight of the player's avatar against one soldier who strikes and guards by the battle's own rules, and neither ever falls
  - Each blow of the player's, and each that reaches them, is listed on screen as it lands with its kind and whether it went through, was blocked or missed, and counted
  - 'Battles that do not ask for it play as before: net:hash ends 0x657a9f6485ec381b'
  - The owner has fought in it and can tell which blows are blocked and which go through
awaiting: owner
awaiting_since: 2026-12-22
---

# task/spar

## Purpose
The owner asked for a fight against one soldier in which neither can fall and which shows clearly which blows are blocked and which go through. The four ways to strike and to guard (U-WHTJLQCFA5OJYVJM) are to be tuned against it, so it comes first.

## Scope
In: a battle that asks for no one to fall, the `spar` battle, a readout of the newest blows as a level of the battle HUD, the task `run:spar`.
Out: settings for the soldier (weapon, how often they strike or guard), any change to the rules of the fight.

## Context & constraints
- The host judges every blow and tells the player what became of it, not whose guard stopped it (`core/net/fight.pmr`), so the readout claims nothing about the soldier's guard.
- A soldier's blow that misses the player is not told, so none is listed.
- What the player guarded as a blow landed is found from the guards as the host was told of them.

## Next
Hold: the owner fights in `mise run run:spar` and says whether blocked blows and those that go through can be told apart

Checks and review, then merge; then the owner fights in it.

## Evidence
- Neither falls: `test_blows_wound_but_bring_no_one_down_in_an_unkillable_battle` in `core/battle/sim_test.pmr`.
- Each blow is listed: seen on the GPU offscreen at 60 frames a second (`--scenario spar --hud practice --shots <folder>`) and by hand on a virtual screen at 1920x1080 and 800x600. With the guard high every chop was blocked and every thrust went through, with it low the other way round.
- A blow the screen never showed wound up, as when a frame takes longer than the wind-up, is listed as one the player did not see.
- Every gate passes on 15b274b: check, net:hash 0x657a9f6485ec381b, save:resume and the parts of the smoke. Side by side at load 60 two tests of check ran into their 10 s limit and the spectate and strike parts failed; one at a time at load 76 they passed.
- Independent review of the branch: merge after five named fixes, all made. Misses are counted for the player's own blows alone, since the host tells of no other; the readout stays inside its panel at 800 pixels with counts of 200 and a blow the screen never showed (hud_test); a blow from an agent the battle does not have is skipped; decisions D-7LCWA7KD7QU5TNI7 and D-S472IJSU3DWRUARW name the practice level and the formation of one. Looked at in the optimised client at 800x600 and 1280x720.
- Every gate passes on 2abe6f3, whose tree is what main gets (main has not moved since the branch began): check, net:hash 0x657a9f6485ec381b on 1 and 4 threads, save:resume, and every part of the smoke test. The verification of the fixes says merge; its two remarks on wording are followed.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

---
phase: finalize
parent: U-52SSQNBTD6VKASUS
owner:
  - BR; agent2's lead
created: 2026-12-31
success_criteria:
  - With contact_hits on, a soldier's blow that something other than a raised guard stops (a shield at rest, any weapon, a comrade, whatever it starts inside) is drawn stopping where its weapon is at the tick of the touch, within one tick, and springs back from there
  - The player's own blow stops on their screen at the first thing their drawn weapon touches, without waiting for the host, and in a staged grid and a crush that agrees with the host's verdict as often as is measured and told; where the host rules otherwise the picture mends without a jump
  - A blow drawn back and let go quickly is drawn at the facing of its release, by which it is judged
  - A weapon that guards still goes out to meet the slash it stops (D-2SOAG5C5F64A75TA), and with contact_hits off a filmed scenario is the same byte for byte
  - The wire format does not change, and the frame gate stays in its limits
---

# task/client-non-guard-stops

## Purpose
Once blows are decided by what the drawn weapon touches (D-ENMXGY6ZVKDLQPSP), a blow is often stopped by something that is no raised guard. Today the client draws such a blow swinging on through whatever stopped it, since it only knows how to stop a blade at a guard.

## Scope
In: `client/{stops,served,pose}.pmr` and their tests, what the client needs of `core/net/fight.pmr` to judge the player's own blow as the host will; two gaps in the tests of `core/net/fight_test.pmr` that the review of Task 5 left.
Out: switching `contact_hits` on, and counting hits in `client/observer.pmr` (Task 7); aiming a blow up and down (`B-3KDWCCLV7T4LXUMF`); any new sign on the screen.

## Context & constraints
- Step 6 of the slice's PLAN; the design is section 3.4 of the shelf's `m2-drive-handoff/s-contact-hits-plan-REPORT.md`, whose version numbers are old.
- A soldier's stop is told on the tick of the touch and never foreseen (D-JKE3RIV6OCL5YGON), so the client learns of it with no time to prepare, but the picture runs behind the news by the delay of the view.
- A player's quick blow is judged by the facing at its release (D-2TVDGNTQUKDEOZSP), while the client's blade follows the camera.
- Built on `player-rewind-contact`, which has `reaction-flashes-gate` in it.

## Next
Done: on main as `9b9ac6e6`, off with `contact_hits`.

## Evidence
By the coder (films, logs and tools in `gpc21:/scratch/agent2/horse-and-sword/U-2NEBK3IGDBHIVDC3-coder1/`):
- Contact off is main's picture: press in third person, press in first person, the horse charge and the pair of blows are each 480 of 480 frames the same, and so is a staged pair in which the stop is told from the first frame (without the mend 307 of 480). `net:hash` is main's.
- Contact on, soldiers' stops: at 0 and 100 ms the blade stops in the middle case on the tick of the touch and at most 1.00 tick past it; at 200 ms two lie further, 1.51 and 1.22 ticks. One stop came 3.60 ticks short.
- Contact on, the player's own blows in a crush at 100 ms against what the host ruled, 89 blows: same end by the same one 84.3 %, same end by another 5.6 %, by the same one on another tick 3.4 %, shown as a hit and ruled stopped 4.5 %, shown stopped and ruled a hit 2.2 %.
- Cost on deb38: placing 5,000 soldiers takes what it took (2.21 to 2.22 ms, before the mends 2.25); each tick looked at for the player's own blow takes 0.15 to 0.18 ms, and a blow has at most six.
- Review: one high (a new blow inherited the stop of the one before, so off was not off, up to 2.48 m), two medium (what the client reads of others hardly tested, 19 of 30 breakages unseen; a ruling lost when it came before the landing), and lows, all mended. The new tests play the same scenes to the client and to the real judge, and found one fault more: one felled in the tick of the strike was met as if facing east.
- Verified by the reviewer on `727090d9`: with contact off 1,200 random runs of five blows are drawn bit for bit as on main, all 29 breakages of the review's list that still apply are caught, views are placed bit for bit as before in 839,076 comparisons. Left for Task 7, contact on only: where one who falls on the move is met (the slice's PLAN.md).
- Gates on `727090d9` (`gpc21:/scratch/agent2/horse-and-sword/U-2NEBK3IGDBHIVDC3-lead/gates-727090d9/`): mise run check, pomar check for linux, macos and windows, fmt, line starts, reuse, dp check, net:hash, save:resume, and the smoke on deb19.
- Frame gate on `727090d9`, all within (limits 16.67 and 33.30 ms at p50 and p99): 2.82 / 4.12, following 8.30 / 12.76, crush 9.50 / 14.42.
- On the merged code `dd227597`: mise run check, pomar check for the three hosts, net:hash and save:resume pass.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: a stop that may lie in either of two ticks is drawn at the end of the first tick of the strike
- [x] learning: a fresh clone needs `mise trust` before any task of it runs (dropped: mise says so itself)
- [x] learning: the states a client gets do not say which way the fallen face, so whatever asks how one stood in the tick they fell takes it from the state before

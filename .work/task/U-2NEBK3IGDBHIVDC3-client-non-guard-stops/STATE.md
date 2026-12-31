---
phase: execute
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
Built on `client-non-guard-stops`, main merged in (`4332b86c`), and under review. Then the gates and the frame gate, and it lands with `contact_hits` off.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - A man who steps back into his place at a halt is drawn stepping back, not turning about
  - A company sent the other way still turns and marches
  - The owner has seen a company halt and step back into place, and is content with it
awaiting: owner
awaiting_since: 2026-12-26
---

# task/steps-back-at-a-halt

## Purpose
TODO: why this unit exists, in one or two sentences.

## Scope
In: TODO
Out: TODO

## Context & constraints
TODO: what is already true, what must stay true, resources available.

### Origin
Promoted from backlog: B-5HYVYFPPBBFSAUWV A company that steps back into place at a halt turns about and round again

### Why
A company that runs past its place at a halt steps back to it, and its men are drawn turned about and round again within half a second, front ranks and all. A soldier on foot is drawn facing the way he moves above `turn_above_mps`, also when he only steps back. It looks like a flinch at every halt in battle, and it hides the settle that follows a halt.

Seen on 2026-12-26 in army_refused_flank at 26 s, the owner's company of swords, on main at 404a338 as well as after the settle was moved.

### Done-when
- A man who steps back into his place at a halt is drawn stepping back, not turning about
- A company sent the other way still turns and marches

### Notes
- The same rule turns a standing horse about when a foe pushes it (B-6MMXGWCM22E2MNNM).
- Whether the company should run past its place at all is a question of its own, and one of the rules.


## Next
Hold: The owner looks at the step back (drive-calls/2026-12-26e-steps-back/steps-back.ask.json on the dert shelf).

Written, reviewed and within the frame limits: branch steps-back-at-a-halt, 94545df with main in it. On the owner's yes: merge, record, close, mark the sheet applied, and remove the worktree, its builds and scratch/steps-back. If they want men to turn sooner: gives_ground_m in content/render/units.json.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Fix round, dae0028 (2026-12-26), the author's figures: a man gives ground for at most 2 m (content), then turns and stays turned; no limit of speed any more; his legs keep their way for 0.25 s. A company sent 40 m to the rear: backwards for 4.2 s at most (2.1 m at 0.5 m/s) and never twice, nine in ten turned after 19.8 s as on main (13.8 s backwards at 16ac014). At the halt of army_refused_flank nobody turns about. Men seen turning to and fro 2.6, 3.6 and 8.9 a second in three battles. check, net:hash as main's, save:resume and smoke pass. Still open: some men give ground for more than the 2 m, up to 4.6, and the halt's clip is not in step with main's; both with the author.
- Second look (2026-12-26, Claude Fable, own runs, main against dae0028): may be merged once the owner is content; nothing above low. 40 m to the rear: backwards for 4.2 s at most, nobody twice, nine in ten turned after 19.8 s as on main; 12 m: 0.48 s against 0.3. The halt at 24 to 30 s: turned man-frames 3,683 to 0 watched and 3,177 to 3 played. Legs that reverse twice within 0.2 s: 12,678 to 1 in four_tiers. Low, left as it is: each raised weapon or guard begins the 2 m anew, so a man who fights may back up to 4.6 m (main 2.6); legs swing backwards in 2.6 % of the moving man-frames drawn going forward. 81 lines beside the tests where the brief allowed 60; the player's own reversed legs, about 13 of them, are kept, since a player who walks backwards is seen to walk forwards without them.
- Frame times on rob1, 5,000 soldiers at 1920x1080, 94545df (main in it) against main cc1bf2f, limits 16.67 and 33.3 ms (2026-12-26), p50 / p99: render-tiered 3.08 / 4.70 against 3.02 / 4.61, render-gate-follow 6.13 / 14.93 against 5.89 / 14.63, render-gate-crush 12.57 / 18.73 against 12.51 / 17.91, all far inside. Placing the soldiers of a battle that is played takes 0.21 to 0.31 ms a frame more, plainly beyond what runs of one build differ (0.05). Log: gpc21:/scratch/agent1/horse-and-sword/scratch/steps-back/gate/compare.log.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

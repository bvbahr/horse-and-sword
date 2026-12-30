---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent2's lead
created: 2026-12-26
success_criteria:
  - A man who steps back into his place at a halt is drawn stepping back, not turning about
  - A company sent the other way still turns and marches
  - The owner has seen a company halt and step back into place, and is content with it
awaiting: owner
awaiting_since: 2026-12-30
---

# task/steps-back-at-a-halt

## Purpose
A man on foot who steps back into his place, or gives ground, is drawn stepping back instead of turning about and round again.

## Scope
In: how the client draws a man's facing and legs, watched and played (`client/gait.pmr`, `client/observer.pmr`, `client/served.pmr`, `content/render/gait.json`), their tests, and clips for the owner.
Also in: one bit for each company in the snapshot, whether it stands, since a client cannot tell (`core/net/`).
Out: where men stand and how fast they go (`core/battle/`).

## Context & constraints
- The owner said yes to 2 m of stepping back before a man turns about (`to-the-rear: two`).
- What the owner wanted changed at the halt is on main since 2026-12-29 (`U-F6JCLFMVXRIZWWKT`): slower men, who ease into their place over the last 0.5 m. It may have cured the fault too, so that is measured first.
- The old branch `origin/steps-back-at-a-halt` (`94545df0`) is some 670 commits behind and conflicts in six files: it is a model, not to be merged.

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
Hold: The owner answers the sheet drive-calls/2026-12-30-company-wheels: what the men do on the side that swings back when a company wheels

The branch (`steps-back-again`, `7aa1b010`) is verified and passes all gates, but it is not to land before the owner has answered a sheet of one question, `drive-calls/2026-12-30-company-wheels/` on the dert shelf (reviewed, given to the owner on 2026-12-30): what the men do on the wing that goes back when a company wheels.
- By the rules too (recommended): the branch is dropped, and a small task in `core/battle/sim.pmr` turns them, beside what `formation.shifting` does already. Only in a company under an order to march that has not finished its wheel: one that wheels to face a foe follows a foe that moves, and its men would turn to and fro. It needs the angle left, kept for each company, one content value and tests; the reviewer's list of what would make it large is in the sheet's `review.md`.
- As now: the branch is dropped and this unit closes, since main meets the first criterion.
- Only drawn: the branch lands as it is.
In each case `origin/steps-back-at-a-halt` goes.

## Evidence
- What is left for the branch to do (2026-12-30, the lead). Since `c9fbb074` (2026-12-29) main draws a man on foot as the rules have him face, which with the slower feet and the 0.5 m ease cured the halt; the owner approved that halt on `2026-12-29-foot-speed-net-ease` (`approve-05m`). A step backwards looks like one forwards with today's bodies (the reviewer: no difference in all 36 walking bodies on foot). So the branch adds one thing that can be seen: men drawn from behind who face front by the rules, in 0 man-frames on main and 166,479 on the branch when a company is sent 40 m to the rear. On main 93 stretches of that march go back more than 4 m; the farthest is 38.7 m, the longest 32.8 s.
- Verification of the fix round, `22d91fc1` (2026-12-30): approved. All four findings mended; the "171 against 11" was a fault of the probe. The longest way back is 6.1 m, not 4.4. Low: no test has the man in question in another company than the first, so six breakages pass. Logs in `gpc21:/scratch/agent2/horse-and-sword/U-P7FA2GQGFM5AUHLE-review1/round2/`.
- Gates on `7aa1b010` (main merged in, records only; 2026-12-30): all pass, the smoke on deb19 (ten parts); `gpc21:/scratch/agent2/horse-and-sword/U-P7FA2GQGFM5AUHLE-lead/gates/`.
- The company in the clip `wheel-both-ways.mp4` is ordered to engage and to march back in turn (2026-12-30, the lead's probe): a fault of the commander, B-OMKOCPOH2KZEVVCC.
- Fix round `664f470e..22d91fc1` (2026-12-30, the coder's figures, being verified; clips and logs in `gpc21:/scratch/agent2/horse-and-sword/U-P7FA2GQGFM5AUHLE-coder1/`): in the opening of `army_refused_flank` nobody of the standing company turns about, watched, played and at 100 ms (186, 185 and 170 before). Longest way back 31.5 m on main, now 4.4; turned and back within 1 s 104 on main, now 146; no turn faster than 720 degrees a second (4,900 before). A company sent 40 m to the rear: 38.7 m back on main, 2.1 now. 47 breakages each fail a test. The wire carries which companies stand, 3 bytes a snapshot in that battle, VERSION 29. Frame on rob1 as main's; placing the soldiers +0.10 ms at the median. All gates pass.
- Review of `664f470e` (2026-12-30): changes needed; scripts and logs in `gpc21:/scratch/agent2/horse-and-sword/U-P7FA2GQGFM5AUHLE-review1/`. High: in the opening of `army_refused_flank` company 8, which stands, steps 0.5 to 6 m into its places, and 186 of its 240 men are drawn turned about and back within 3 s (main: nobody). Of the 174 short turns, 103 are the rules' own as on main, 52 come from the turned state alone, 17 from both. With men of a standing company held to their front it is 0 of 240, and a company sent 40 m to the rear still turns. Medium: a company that wheels on the spot shows the backs of about half its men, who turn back whenever the wheel reverses; seven of twelve breakages pass the tests. Low: the turn peaks at 2520 degrees a second against the rules' 360 to 450.
- `664f470e` against main `1d79a4a9` (2026-12-30, the coder's figures, under review; clips and logs in `gpc21:/scratch/agent2/horse-and-sword/U-P7FA2GQGFM5AUHLE-coder1/`): on main nobody turns about at a halt any more, but nearly every man who goes backwards has legs that walk forward, for up to 38.7 m in a wheel. On the branch such man-frames go from 284,738 to 3,907 in `army_refused_flank` watched and from 272,916 to 3,771 played, and nobody goes back more than 3.2 m before he is drawn turned about. A company sent 40 m to the rear goes back 2.0 m and then marches. Men who turn about and back within a second: 104 to 174 watched, 66 to 120 played, mostly a company that wheels to and fro. Placing the soldiers +0.15 ms at the median, +0.20 ms at p99 on rob1. All gates pass.
- Fix round, dae0028 (2026-12-26), the author's figures: a man gives ground for at most 2 m (content), then turns and stays turned; no limit of speed any more; his legs keep their way for 0.25 s. A company sent 40 m to the rear: backwards for 4.2 s at most (2.1 m at 0.5 m/s) and never twice, nine in ten turned after 19.8 s as on main (13.8 s backwards at 16ac014). At the halt of army_refused_flank nobody turns about. Men seen turning to and fro 2.6, 3.6 and 8.9 a second in three battles. check, net:hash as main's, save:resume and smoke pass. Still open: some men give ground for more than the 2 m, up to 4.6, and the halt's clip is not in step with main's; both with the author.
- Second look (2026-12-26, Claude Fable, own runs, main against dae0028): may be merged once the owner is content; nothing above low. 40 m to the rear: backwards for 4.2 s at most, nobody twice, nine in ten turned after 19.8 s as on main; 12 m: 0.48 s against 0.3. The halt at 24 to 30 s: turned man-frames 3,683 to 0 watched and 3,177 to 3 played. Legs that reverse twice within 0.2 s: 12,678 to 1 in four_tiers. Low, left as it is: each raised weapon or guard begins the 2 m anew, so a man who fights may back up to 4.6 m (main 2.6); legs swing backwards in 2.6 % of the moving man-frames drawn going forward. 81 lines beside the tests where the brief allowed 60; the player's own reversed legs, about 13 of them, are kept, since a player who walks backwards is seen to walk forwards without them.
- Frame times on rob1, 5,000 soldiers at 1920x1080, 94545df (main in it) against main cc1bf2f, limits 16.67 and 33.3 ms (2026-12-26), p50 / p99: render-tiered 3.08 / 4.70 against 3.02 / 4.61, render-gate-follow 6.13 / 14.93 against 5.89 / 14.63, render-gate-crush 12.57 / 18.73 against 12.51 / 17.91, all far inside. Placing the soldiers of a battle that is played takes 0.21 to 0.31 ms a frame more, plainly beyond what runs of one build differ (0.05). Log: gpc21:/scratch/agent1/horse-and-sword/scratch/steps-back/gate/compare.log.

- The owner on drive-calls/2026-12-26e-steps-back (2026-12-27): `to-the-rear: two` (keep `gives_ground_m = 2.0`), `halt: change` — "the soldiers are unnaturally eased back into the target position. let's try: 1) overall tuning down foot soldier speeds by approx 50% 2) let the soldiers decrease speed the last 3 meters and ease _into_ the target position". Opened `U-F6JCLFMVXRIZWWKT` (`task/foot-speed-and-halt-ease`) to address the underlying overshoot and foot speed before re-filming the halt.

## Harvest
- [ ] decision: values of drawing alone live in a document of their own (`gait.json`), as the rules read `units.json` and take it into their digest
- [ ] backlog: at walking speeds under 0.7 m/s the feet cover less than half the ground, as the swing shrinks with the speed and the stride does not: men slide in a fight, and sideways
- [ ] backlog: a slower turn about, with a step
- [ ] backlog: a walk that lifts a foot; until then a step backwards cannot be told from one forwards, since every leg only swings
- [ ] backlog, if the branch lands: a man of the second company in the two tests of a company that stands, with the first doing the opposite
- [ ] backlog: the half of a wheeling company that falls back could face the way it goes in `core/`; company 6 of `army_refused_flank` wheels to and fro

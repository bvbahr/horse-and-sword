---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-22
success_criteria:
  - A design on paper says how a player picks one of four ways to strike and to guard, how it reads on the bodies, what soldiers do, what a fighter without a shield guards with, and what the wire and the save carry; the owner has answered its open questions
  - A sword strikes high, low, from the right and from the left, each a blow of its own with a guard that stops it; the spear keeps its two
  - A fighter without a shield can guard, and the bodies show it
  - Soldiers strike and guard in all the ways their weapon has, drawing among the open ones alike, so no side is struck far more often
  - A slash that is stopped is drawn stopping at the guard, and one struck in the ranks does not pass through the comrade beside
  - check, net:hash (renewed), save:resume and smoke pass on the merged result, and the tick stays within its budget at 5,000 soldiers
  - 'Feel (owner): in the playtest they can read and stop blows from all four ways, or say what to change'
---

# slice/s-four-aims

## Purpose
Let a sword strike high, low, from the right and from the left, each with a guard that stops it, for players and soldiers alike, as the owner chose on drive-calls/2026-12-22e-elbows (2026-12-22).

## Scope
In: the design and its sheet; the melee's rules and content for four aims; the player's input for picking a side; what soldiers strike and guard; guards without a shield; the slashes' poses and the four guards' poses; the wire and the save.
Out: a side blow for the spear (the owner: no); a slash that hits two foes; blows that hurt only what they touch (B-OWVAOEYG3K3XGGDS); items and their qualities (B-5VK4R2P7MUIQW2X3), whose design says who carries a shield.

## Context & constraints
- The owner's answer: "four-ways", with "we must take into account that sometimes the combatants might not have shields".
- What the sheet told them: four ways to strike and four guards; the side is picked with the key you step sideways with, held as you strike; blows slower, about 450 ms instead of 300.
- The first four directions failed: the owner stopped 0 of 19 blows, which took 200 ms, showed as bars and were guarded with the arrow keys. They then asked for chop and thrust only (D-PJ3KAXDGXPFP5N3U, superseded by D-4M2QJZLUTD2U3WPN).
- Today W, A, S and D also strafe while a blow is drawn back or a guard is up (D-2TVDGNTQUKDEOZSP), so the same key would both step and pick a side.
- core/battle/melee.pmr#pick strikes at the first aim a guard leaves open; with more than two it must draw among the open ones, or one side is struck far more often.
- A slash as the study draws it goes on through the shield and the face behind it when it is stopped, and the one from the right passes through the comrade beside in the ranks.
- The study's headless trial of four aims for all (pace.log in the study's folder): in the first 600 ticks about 2,020 fallen against 1,840 today, and 1,850 with a wind-up of 450 ms. That study gave the spear four ways too; DESIGN.md's 1,927 and 1,761 leave it its two, so both are right.
- From behind, the player's own figure hides a foe's low blow (B-5QZSLGYWTIX552OL).

## Next
Step 4's one fix round, on the review's four faults, and one look at the fixes. Then the rest of step 5: a spar without a shield, the player's guards without one with a sword, and the words the practice list uses for a blow that passes a narrow guard. Then step 6: the benches, what lost is deleted, and the decisions amended. The owner sees the stopped blow's strips on the next sheet.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- The design on paper: DESIGN.md (2026-12-22). An independent review found 18 points, 2 of them high, and its second look found them settled and named five more, one medium; those are worked in, in its words, and it has not looked again. The review stands beside the sheet. No game code has changed.
- Headless trials on a patched copy of the rules, seeds 20261220 to 20261222, no players; scripts and logs in /scratch/agent2/horse-and-sword/U-WHTJLQCFA5OJYVJM/study/trial. The two cases the elbows study also ran give its numbers exactly.
  - Fallen of 5,000 in 600 ticks (20 s), mean: today 1,839; four ways at 300 ms 1,927; at 450 ms 1,761; at 600 ms 1,667. Co-op battle over 3,600 ticks: 3,211 today, 2,977 at 450 ms.
  - The sword's ways with today's `pick`: high 36 %, left 28 %, right 18 %, low 18 %; drawn among the open ones: 25 % each.
  - Blows stopped: 32 % today, 27.5 % with four ways at 450 ms.
  - One side without shields, its fallen against the other's in 600 ticks: guard 90° wide ×1.08, 60° ×1.20, 40° ×1.27; a quarter of a blow leaks ×1.13, half ×1.27; no guard ×1.48. In 1,800 ticks: 60° ×1.34, a quarter ×1.21. All with four ways at 450 ms (the log's shares per way on the "west arc" lines are mislabelled).
  - Processor time a tick, least of seven runs, one thread: 3.05 ms today, 3.03 with four ways at 450 ms. The host was busy, so this says only that no cost shows.
- Geometry of the slash from the right, a comrade 1.0 m beside and standing still: 72 % of the blade passes through them when it swings wide, none when it goes over the head (22 % at 0.9 m).
- The review's angle checked against the code (`client/follow.pmr#view`, `content/render/cameras/follow_avatar.json`): a foe 1.1 m away under the crosshair stands 35° aside of the avatar's facing at the starting zoom and 39° at the closest; at 1.7 m 22° and 24°. Computed, not played.
- Pictures looked at one by one, in the sheet's folder: the four guards without a shield with sword and spear, close by and from the starting camera, the left and right guards with a shield, the four ways at mid wind-up, the ranks. The right guard with a shield sits before the chest instead of at the side. From the starting camera the stab and both low guards are almost hidden behind the own figure.
- The owner on drive-calls/2026-12-22f-four-aims (2026-12-22): the way is picked by a small movement of the mouse, relative and not absolute, for guards as well, as in Bannerlord; a blow can change until it is let go, to be tried; stepping goes on while guarding; no shield is a narrower guard; the slash from the right goes over the comrade. DESIGN.md follows it.
- Step 1 (rules), 42f6842 and 94a97ed (2026-12-22): sideways ways in the format, soldiers draw alike among the open ones, one throw of the die a blow with change_grace_ms and read_change_chance; protocol and save 13. mise run check passes. Tests: test_the_way_let_go_is_the_way_that_lands, test_a_foe_answers_a_blow_alike_until_it_is_held_long_or_changed (core/net/room_test.pmr, content core/net/testdata/sideways). Four ways, one throwaway run of 40,000 draws: unguarded 24.6 to 25.3 % each, against a seen guard 33.3 % each of the other three. net:hash unchanged (0x25cb7bb161a21dee, 0x1247f3872c66507a, 0x5d87eeff54b56581): nobody falls in its 1200 ticks. save:resume: 300 of 300 ticks and the saves agree. bench-battle 1 thread before and after: same digests; coop 3965 of 5040 alive, p50/p99 0.871/1.540 then 0.878/1.206 ms; crush 3808 of 5000, 2.170/3.010 then 2.174/2.968 ms (shared host, load 6 to 16). The trial fights of the design were not rerun.
- Trial fights rerun on e742fba with company-brains and the halved cadence, by content alone (gpc21:/scratch/agent2/horse-and-sword/U-WHTJLQCFA5OJYVJM/step1/trial/run.sh, 11 s). Fallen with two ways at 300 ms, then four at 300, 450 and 600 ms: co-op, 4,800 ticks, 1,958, 1,975, 1,800, 1,737 of 5,040; crush, 1,200 ticks, 2,397, 2,447, 2,354, 2,335 of 5,000. So 450 ms costs 2 to 8 % of the pace, and no tick time shows.
- Step 2, host half, and the review's two fixes (commits 3ce5f45, 5b06e0f, 57821d6): busy, committed and dropped-blow cases, the way-changed event and the one-screen judgement, each with a test in core/net/room_test.pmr; protocol and save 14; net:hash unchanged, save:resume 300 of 300. The client half and play are not covered here.
- Step 2, client half (fd1475e, 81f2661, 96e4bb2, e849065, merged with the host's half in 67be5c5): the flick, the crosshair's longer arm, the card's words, the turn to the foe while guarding; tests client/pick_test.pmr and client/avatar_test.pmr. Smoke runs of looking, melee and striking pass on the merged build (host load 14 to 40); pictures in gpc21:/scratch/agent2/horse-and-sword/U-WHTJLQCFA5OJYVJM/pick. How the flick feels is not judged.
- Step 2 after its reviews (2026-12-23). Each half had one fix round and a look at the fixes; both looks left a fault open, so the design was narrowed with its measure named first, and the code taken on that measure:
  - The flick (e5d3ed9, 11da02e, d79e75c): the table in DESIGN.md section 1, met; `bash /scratch/agent2/horse-and-sword/U-WHTJLQCFA5OJYVJM/pick/tool/measure.sh` on gpc21 prints it.
  - The read blow (e2de0b5), 3000 blows each: stopped 1023 plain, 631 with one redraw on seeing a guard, 622 with a draw at nobody in between (0 before); a redrawn blow let go as it was read is stopped by a foe free to strike 1, 3 or 5 ticks later, 6 of 6 (0 before). net:hash and save:resume as before.
- - A blow let go in the frame the guard goes up now swings (B-ZLELNEALH4RR2PQR): the same script of four such blows on a loaded host (about 0.8 s a frame) struck 0 before and 3 after. No unit test: the order lies in client/served.pmr#melee, which needs a joined host.
- The joined tree eeaf04a (2026-12-23): mise run check, net:hash (1 and 4 threads agree), save:resume, smoke join and resume pass side by side; look, strike and stub-b pass one at a time, having failed side by side at load 40 to 50 with HostSilent and OrdersLost, as main does (B-QSCQIX5LHZMABM4G); spectate passed 5 of 6 with the shorter hold (B-PCDNZZMLTQOVWUWB).
- - Step 3's bodies, reviewed at ef10cdd (2026-12-23, an independent look): no mirror error, each blow, guard, wound and result bar on its proper side; the chop and both slashes read by 135 ms of 450, the thrust shows almost nothing; nothing vanishes at the tier borders. Two medium faults went to a fix round: the arm jumps up to 2.1 m in a frame when the way changes, where DESIGN.md promises a glide, and the slash from the right passes through the shield of a comrade who guards to their left.
- - The fix round on the bodies (f207b84, 9aef010, joined in 4ee7795; 2026-12-23): the limbs fade from where they were drawn into the new pose over glide_ms (200), so no point of a weapon moves farther than 31 cm in a frame at 60 fps, the chop's fastest (up to 208 before); the left guard's board stands 11 cm nearer its bearer and the slash from the right touches no raised shield beside it. By the author's measure, gpc21:/scratch/agent2/horse-and-sword/U-WHTJLQCFA5OJYVJM/bodies/work/clear.py and glides.py; the look at the fixes is under way. Guards turn the shield from the front by 46 degrees to the left, 23 to the right, 38 and 22 on horseback, at most 13 high and low (lead/faces.py there). On 4ee7795: mise run check (105, 89 and 1 tests), save:resume 300 of 300, smoke look, spectate, join, resume, stub-a pass, strike and stub-b alone; net:hash as before the fixes at 1 and 4 threads (0xfff6064e4c2afc8b, 0x72d9d05ddd832236, 0xd035b951ca1db381; they left 0x25cb7bb161a21dee in eeaf04a, which turned on the four ways and the 450 ms wind-up and swapped the co-op battle's first two troops). Side by side at load 50, three room tests ran out of their 10 s; alone they take 1.2 to 2.7 s.
- - The second look at the bodies (at 9aef010, 2026-12-23): both faults mended, the slash from the right touches no raised shield beside it; it named one new medium fault, the glide running on past the landing of a blow whose way changed as it was let go. After one fix round and one look the design was narrowed with its measure named first (DESIGN.md, What the glide promises), and the fade now ends at the landing. Measured with the review's own scripts, 1,792 cases let go 0 to 8 frames after the change and landing 168 to 199 ms later: off its pose at the landing 59.7 cm at worst before, 0.00 after; no case moves more than 4.2 cm farther in a frame; held changes, guards turned and blows dropped move as before, to 0.01 cm (gpc21:/scratch/agent2/horse-and-sword/U-WHTJLQCFA5OJYVJM/lead/landing/compare.py). client/glide_test.pmr takes the soonest landing, and fails on the fade as it was.
- - Gates at ca7585c, which holds main whole (2026-12-23, host load 45 to 75): build, smoke stub-a, stub-b, join and resume, net:hash (1 and 4 threads agree: 0xfff6064e4c2afc8b, 0x72d9d05ddd832236, 0xd035b951ca1db381, as before the glide's mend) and save:resume (300 of 300 ticks, equal saves) pass side by side; smoke look, strike and spectate and `mise run check` failed there and pass when each runs alone (B-QSCQIX5LHZMABM4G). Not run: the render gate, which needs a quiet host (s-m2-gates).
- bench:battle runs to its end on main again (2026-12-23, load 32): every p99 within the 8 ms, the highest 6.4 ms (crush, 1 thread), co-op as a host serves it 6.0 ms with 384 blows struck and 383 ruled. The last part had crashed since the four ways merged, as only the parts before it were run then: its script asked for the guard against a way a spear does not have. The host checks every way a player sends against the weapon, so a battle cannot get there.
- The owner played the four ways (drive-calls/2026-12-23a-four-ways-playtest, 2026-12-23): go on with four; the flick feels right; 0.45 s stays; no movement was hard to read; no movement is to be drawn differently; changing and dropping a blow stay as they are. For later: skill levels, so that a rabble and a retainer strike at different cadences and speeds and block differently well (B-LAUSP74POXC4JWN3), and chopping with two-handed axes and swords.
- Step 4 (3d548ca, 3c84653, 8870b4f, 2026-12-23, by its author's measure, not yet reviewed): the swing's fourth bit says whether a guard stops the blow; handshake 17, save 16. A stopped weapon halts where it first touches the drawn shield and springs back (spring_share 0.4, spring_ms 150 in content/render/poses.json). No weapon point moves more than 31 cm in a frame at 60 fps; blows that are not stopped are drawn bit for bit as at bef800d; every net:hash tick line equals the base's. Not met as the brief put it: close in, the raised poses already put some weapons behind the shield before the strike (up to 74 % of the overarm spear's stands), and the stop leaves them no farther behind. check, net:hash, save:resume, net:udp and smoke pass. Strips in gpc21:/scratch/agent2/horse-and-sword/U-WHTJLQCFA5OJYVJM/stopped-blow.
- Step 4's review (at 8870b4f, 2026-12-23): the fight is unchanged (3,600 ticks, 1 and 4 threads) and the forecast missed 4 % of stops three ticks before the landing and falsely promised about 2 %. One high fault: 63 % (crush_1k) and 65 % (coop) of the stopped blows never strike, as the raised weapon counts as at the shield already, the overarm spear's 749 of 753; the arm freezes and recoils. Three medium: a blow at a comrade is judged by the player's guard when the player stands nearer (13 to 22 % of the soldiers' blows have a nearer foe than their target); riders are judged by the horse's heading where the host takes the torso; after the spring the weapon returns to rest through the shield, 10 cm or more in 61 and 44 % of stopped blows. All four are in the one fix round. Tables and strips in gpc21:/scratch/agent2/horse-and-sword/U-WHTJLQCFA5OJYVJM/stopped-review.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: the flick picks the way: D-4M2QJZLUTD2U3WPN
- [ ] decision: amend the feint of D-2TVDGNTQUKDEOZSP once the owner has played
- [x] decision: a guard without a shield stops whole blows on a narrower front: in D-2TVDGNTQUKDEOZSP, built by U-KD2GBWCGPD2HRS3W
- [x] learning: from the starting camera the own figure covers a foe's body, so a blow or a guard is told only by what stands above or beside the helmet: in B-5QZSLGYWTIX552OL
- [x] learning: a soldier that strikes at the first open aim prefers it twofold once there are four; draw among the open ones: dropped, core/battle/melee.pmr#pick says and does it
- [x] learning: the camera stands to the avatar's right, so a foe under the crosshair within a sword's reach is 35 to 39° aside of the avatar's facing; an arc narrower than that misses the foe aimed at: L-ZKYKMZM6FVFJ3LAG
- [x] learning: a blow read at the draw and again at the release is answered 58 times in 100 at a chance of 35; asking with the draw's tick again gives the same answer: in D-BO75YJHZJRGPGLYU
- [x] backlog: guard, facing and place judged by different screens: settled by 57821d6
- [x] backlog: a foe's stab and low guard cannot be read from behind the own figure; four ways make it matter more (belongs to B-5QZSLGYWTIX552OL): in B-5QZSLGYWTIX552OL
- [x] learning: a chop that does not fall in the middle plane reads as a slash: in L-A7GTHJXKVVCEZZMC
- [x] learning: solve a blow's whole path against the comrades beside in every guard they hold, not only at rest: in L-A7GTHJXKVVCEZZMC
- [x] learning: a scripted blow struck inside the cooldown or as a guard goes up strikes nothing, and the run still ends well: check how many blows were struck; shots every 0.1 s stall the client so far that blows miss: L-7UCZAJLFVZFNEGPY
- [x] backlog: `pick_px` counts raw mouse steps, so the same hand movement picks sooner on a finer mouse, and no option sets it; the way-changed event fills the last code of `EventKind`'s two bits, and `AIMS_MOST` is 8 where only four flicks exist: the flick is B-55P6REEGCJ64CSZI; the rest dropped, since whoever adds a fifth event or a ninth aim meets the limit in the code
- [x] learning: measure a pose against a thin thing by the share of the part inside it, not by depth, which stops at half the thing's thickness (a board is 5.6 cm): in L-A7GTHJXKVVCEZZMC
- [x] learning: when a blow cannot clear a neighbour, look at the neighbour's pose first: in L-A7GTHJXKVVCEZZMC
- [x] learning: a fade between poses that keeps the way it was off and lets it shrink evenly over the moving pose stays within a strike's speed; turning the shortest way or easing did not; the angles chosen for a pose also choose the path to it: L-CNGSU6V2JNFSMX5Q
- [x] learning: a time that is cut to a tick lasts up to a tick less than its constant says, so a test of what fits into it takes the shortest case: in L-CNGSU6V2JNFSMX5Q
- [ ] backlog: with the sparring fight without a shield, ask the owner for the words of a blow that passes a narrow guard: the practice list says 'your guard faced away' of one from 35 degrees off the front (content/render/hud.json)

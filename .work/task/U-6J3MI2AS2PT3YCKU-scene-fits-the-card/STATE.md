---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-25
success_criteria:
  - In a played run whose card cannot draw the window's every pixel at 60 fps, the scene is drawn with fewer pixels until it can, and gets them back once the card has room; never fewer than a 1920x1080 window's, and the interface and the pointer always go by the window
  - On gpc21 at 3840x2160, with the card's time per pixel made so large that crush misses 16.67 ms at p99 with every pixel, it holds 16.67 ms at p99 once the scene has settled
  - No change of the scene's size costs a frame; while the battle on screen stays alike the size goes back and forth only to try for more, after about one, three and seven minutes and then every four (the owner, drive-calls/2026-12-25k-picture-size, 2026-12-25)
  - Benches, pictures and scripted runs draw every pixel, as before, and so does a played run whose card has room
  - A minimised client spares the card and still hears its host
---

# task/scene-fits-the-card

## Purpose
A played window fills the player's display since U-J6YUO5JNI74I3YRN, and a 4K one asks four times the pixels of the card. Players of the next playtest bring cards weaker than the one it was measured on, and must not pay for a large display with a battle that stutters.

## Scope
In: the size the scene is drawn at in a played run, by what the card takes; a minimised client's drawing.
Out: a setting for it on the options screen, which has no room for another row on small windows (B-OKKAZNC6PQCZLVJI); fewer pixels than a 1920x1080 window's, which the owner has not judged; how thick ink, grain and hatching are drawn, which is the owner's; the processor's share of a frame.

## Context & constraints
The scene's targets have a size apart from the frame's (client/render.pmr#fit, D-5MU2ALP7WVSC6ZMJ). Making them takes about a frame's time at 4K, so a scene drawn smaller had better use a part of them. The branches own-arms, selected-standard, fall-prompt and guard-elbows wait for the owner and change client/render.pmr, client/stage.pmr and client/main.pmr: keep the change there small.

### Origin
Promoted from backlog: B-RQO5HUIRAK3NIXM3 Give the scene a size of its own on large displays, and judge its lines there

### Why
A played window now fills the display, and a 4K one takes four times the pixels. On gpc21 (RTX 3080 Ti, load 14 to 19) the card's time for render-gate-crush was 7.29 ms at the median and 14.61 at p99 at 3840x2160, against 4.40 and 7.98 at 1920x1080: almost no room under 16.7 ms on a card stronger than most players'. The ink's outline is one pixel thick, and grain and hatching go by the pixel, so all three look finer there than in the pictures the owner judged.

### Done-when
- A player on a 4K display with a middling card keeps 60 fps in the thick of the battle
- The owner has judged ink, grain and hatching at 4K

### Notes
From U-J6YUO5JNI74I3YRN. The scene's targets have a size of their own since then, apart from the frame's and the interface's, so a scale for the scene alone is a small step (client/render.pmr#fit). A minimised client goes on drawing at full speed, which is as easily spared.


## Next
The frame times beside main on rob1 are running (scratch/scene-size/gate/compare-5a93ca6.log). Within the limits: merge, harvest, close, and tidy the worktree, its builds and the two scratch folders.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 2026-12-25, bea6bb1 on scene-size, by its author, not yet reviewed: a played scene is drawn with fewer pixels while the card is late, never under 1920x1080, and gets them back; a minimised client draws nothing and still hears its host. Pictures, benches and a card with room draw as main, to the byte. Not met: under a load that crush does not hold even at the smallest size, the settled p99 is 17.0 to 18.2 ms, and once the size went 1920, 2095, 1920 within 1.6 s. check, net:hash, save:resume and smoke pass. Runs and pictures: gpc21:/scratch/agent1/horse-and-sword/scratch/scene-size.
- Second round, 22a277d on scene-size (pushed, 2026-12-25), by its author, bounds written before the runs (gpc21:/scratch/agent1/horse-and-sword/scratch/scene-size/bounds-2.txt): crush at 3840x2160 under a load chosen by every pixel (p99 18.27 ms) and a control fixed at 1920x1080 (12.00), six rounds in turns, one void since the control missed as well: settled p99 under the rule 13.93 to 15.46 ms, every pixel 23.10 to 37.26, control 12.07 to 13.15; 5 to 7 changes a minute, none taken back; a change +0.11 ms at the median. The turn back of the first round came from the card: with 44 to 62 ms of processor a frame it idled at 450 to 500 MHz and its time doubled; its time no longer counts as tight while the processor works over twice as long. A growth taken back waits 60 s. The whole scene kept through 18 to 29 ms of card was right: the processor held those frames, and a quarter of the pixels changed nothing. With the card as it is the size never moves; 14 of 14 pictures as main's to the byte; a minimised client keeps its seat with the card at 0 %. Weak: one first change came after 9.1 s of late frames. check, net:hash, save:resume and smoke pass.
- Independent review of 211e8e4 (main beca2c5 in it; check, net:hash as main's, save:resume, smoke pass), 2026-12-25, fable, bounds first (gpc21:/scratch/agent1/horse-and-sword/scratch/scene-size-review/bounds.txt): the five criteria met on gpc21; on render_gate_melee and render_gate_command, which the author had not used, settled p99 13.07 to 14.16 ms with 2 changes and the first after 1.1 to 1.4 s, every pixel 22.7 to 43.5. Two findings at medium, by a simulated card: with one frame in 20 late the first change takes 8 s on average and 25 at worst, since only late stretches in a row count; a card whose clock falls with its load may never read under room_below and stays small for the session. Below: creeping by a few percent, what the tests let through.
- Fix round, e9cd6a1 on scene-size (pushed, 2026-12-25), by its author, bounds first (gpc21:/scratch/agent1/horse-and-sword/scratch/scene-size/bounds-3.txt), not yet looked at: late stretches add up and seven in time make up for one; after a minute without trouble the scene tries a step up without clear room; 85 % of the pixels is the least step. Simulated: one frame in 20 late, first change after 3.1 s on average and 4.8 at worst (8 and 25 before); a card resting at a low clock has every pixel back within 23 s. On the card, crush at 41 skies, three rounds that count: settled p99 14.32 to 15.07 ms, every pixel 19.8 to 26.3, control 12.7 to 13.8, 7 to 10 changes; three more do not count, since the control missed on a crowded host. Failed: in two of these a growth was taken back after 2.6 and 3.2 s, the battle having grown harder, without a late frame. Not shown: that the rule helps on the brink (5 skies, first change after 8.8 s). Worse: a battle that swings every 20 s gives 16 to 29 changes in 4 minutes, 7 to 14 before. check, net:hash, save:resume and smoke pass.
- One look at the fixes, e9cd6a1, 2026-12-25, fable, by a simulated card with other seeds (gpc21:/scratch/agent1/horse-and-sword/scratch/scene-size-review/logs/look-*.out): the slow first change, the scene that stays small and the creeping are mended, the first shown in simulation only. Opened by the fixes, medium: a card at its limit gets a step up and back once a minute for as long as a battle lasts, 1.9 to 2.0 changes a minute where there were none, which the third criterion forbids; no frame is late from it. In a battle that swings, 5.1 to 6.8 changes a minute against 2.2 to 2.9, and fewer pixels. Tried in a scratch copy: with the wait doubled after each step taken back, up to four times, and with clear room given all at once, 0.8 to 0.9 changes a minute and falling, and a resting card still whole 63 s after the battle eases. Low: the seven stretches that make up for a late one hold for 60 fps only and are a value for content; one frame in 3 hitching gives 5 to 6 changes in the first minute.
- The owner on drive-calls/2026-12-25k-picture-size (2026-12-25): the picture may try to get sharper in a battle, but more rarely each time it fails; the softest picture is good enough to play.
- The round the owner asked for on 2026-12-25 (tries more rarely each time they fail), branch scene-size at 5a93ca6, was looked at once more on 2026-12-26: nothing above low, may be merged. In simulation the tries of a steady battle come 63, 187, 430, 674 and 920 s after it settled; each of the three changes taken out fails a test. Of the bounds written before the runs three were missed, all judged low: 4 of 16 swinging battles change size more often than the reviewer's variant, by at most 0.35 a minute, while all 16 together change less (24 against 30); at 120 frames a second a card with 1 frame in 400 late shrinks once within two minutes in 1 of 100 runs, before the round in 11; and under an even load that has this host's card clock itself down to 780 MHz it rests at the softest picture without a try, as it did before the round. Mending that was tried: a little more of the picture for some 900 late frames. On the card a lighter even load had its tries at 1.0 and 3.1 minutes and no frame late from them. Logs: gpc21:/scratch/agent1/horse-and-sword/scratch/scene-size/logs and scene-size-review/logs.
- Merged on 2026-12-26 as 5a93ca6, whose code is what main now has: check, save:resume and smoke pass there, net:hash is main's. Frame times on rob1's processor beside main, 5,000 soldiers, two interleaved runs each, p50 and p99 in ms, main in brackets: render-tiered 3.10 and 4.78 (3.06, 4.70); render-gate-follow 5.84 and 14.49 (5.87, 14.61); render-gate-crush 12.32 and 17.58 (12.27, 17.70): every difference within the spread between runs. Log: gpc21:/scratch/agent1/horse-and-sword/scratch/slashes-gate/compare-5a93ca6.log.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] backlog: the owner judges how fine ink, grain and hatching are on a 4K display, from pictures beside 1920x1080's (from B-RQO5HUIRAK3NIXM3): B-2A73XU7ZSCEM3PCQ
- [x] learning: a card saving power runs at a low clock until it is almost busy, so its time tells how slow it is only near a full load; a frame the card holds shows in the buffer upload: L-BM6U7JG3HRE555LW
- [x] backlog: a minimised client on Wayland goes on drawing, since Wayland does not say that it is minimised: B-N2QQWUT4TCM2RR7Z
- [x] learning: runs that draw pictures and runs that time the card disturb each other; look who else is on it before and during a timing run: L-BM6U7JG3HRE555LW
- [x] learning: a count of bad stretches in a row is blind to late frames that come sparsely: L-BM6U7JG3HRE555LW
- [x] backlog: the scene's size aims at 60 frames a second whatever the display's refresh: at 50 Hz it gives pixels away, at 144 Hz it settles for 60: B-N2QQWUT4TCM2RR7Z
- [x] backlog: the picture tries to get sharper only once the battle itself has eased, by what the game counts to draw: B-N2QQWUT4TCM2RR7Z
- [x] decision: the rule itself, with the owner's word on the tries: D-2AMWX7FM7RTPTJS3
- [x] process: a merge that commits by itself runs no check: B-2DBFYYYSY7FWJRYD

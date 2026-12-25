---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-25
success_criteria:
  - In a played run whose card cannot draw the window's every pixel at 60 fps, the scene is drawn with fewer pixels until it can, and gets them back once the card has room; never fewer than a 1920x1080 window's, and the interface and the pointer always go by the window
  - On gpc21 at 3840x2160, with the card's time per pixel made so large that crush misses 16.67 ms at p99 with every pixel, it holds 16.67 ms at p99 once the scene has settled
  - No change of the scene's size costs a frame, and the size does not go back and forth while the battle on screen stays alike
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
Main is brought in (one clash in client/stage.pmr), then an independent review (brief gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-scene-size-review.md), the frame gate with the card on gpc21 and the processor on rob1.lan, and the merge.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 2026-12-25, bea6bb1 on scene-size, by its author, not yet reviewed: a played scene is drawn with fewer pixels while the card is late, never under 1920x1080, and gets them back; a minimised client draws nothing and still hears its host. Pictures, benches and a card with room draw as main, to the byte. Not met: under a load that crush does not hold even at the smallest size, the settled p99 is 17.0 to 18.2 ms, and once the size went 1920, 2095, 1920 within 1.6 s. check, net:hash, save:resume and smoke pass. Runs and pictures: gpc21:/scratch/agent1/horse-and-sword/scratch/scene-size.
- Second round, 22a277d on scene-size (pushed, 2026-12-25), by its author, bounds written before the runs (gpc21:/scratch/agent1/horse-and-sword/scratch/scene-size/bounds-2.txt): crush at 3840x2160 under a load chosen by every pixel (p99 18.27 ms) and a control fixed at 1920x1080 (12.00), six rounds in turns, one void since the control missed as well: settled p99 under the rule 13.93 to 15.46 ms, every pixel 23.10 to 37.26, control 12.07 to 13.15; 5 to 7 changes a minute, none taken back; a change +0.11 ms at the median. The turn back of the first round came from the card: with 44 to 62 ms of processor a frame it idled at 450 to 500 MHz and its time doubled; its time no longer counts as tight while the processor works over twice as long. A growth taken back waits 60 s. The whole scene kept through 18 to 29 ms of card was right: the processor held those frames, and a quarter of the pixels changed nothing. With the card as it is the size never moves; 14 of 14 pictures as main's to the byte; a minimised client keeps its seat with the card at 0 %. Weak: one first change came after 9.1 s of late frames. check, net:hash, save:resume and smoke pass.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] backlog: the owner judges how fine ink, grain and hatching are on a 4K display, from pictures beside 1920x1080's (from B-RQO5HUIRAK3NIXM3)
- [ ] learning: a card saving power runs at a low clock until it is almost busy, so its time tells how slow it is only near a full load; a frame the card holds shows in the buffer upload
- [ ] backlog: a minimised client on Wayland goes on drawing, since Wayland does not say that it is minimised
- [ ] learning: runs that draw pictures and runs that time the card disturb each other; look who else is on it before and during a timing run

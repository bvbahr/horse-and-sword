---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-25
success_criteria:
  - On the build the playtest gets, the sim gate, the frame gate, the campaign benches, the netcode benches, save and resume, and the smoke run hold their limits
  - What a hundred of each kind are worth in the next is measured on that build and reported; no band holds it (the owner, 2026-12-26)
  - What is red is mended or on the owner's sheet, and nothing is judged on a loaded or a wrong host
---

# slice/s-m2-gates

## Purpose
The playtest judges how a battle feels, so whatever a machine can judge must be known to hold before the owner calls people together.

## Scope
In: step 6 of the milestone's plan: M0's and M1's gates and the trials of the four troop tiers, a first time on the main of 2026-12-25, and again on the build the playtest gets.
Out: new limits, which are the owner's; work on speed beyond what a red gate asks for.

## Context & constraints
Changes to the slashes, the weapons' lengths, the standards, the picture's size and a player's dropped link still wait on the owner. The first pass is there to find early what is red or no longer runs; only the second one counts. Each gate is measured on the host D-BVLTGV3LTDOXIAG7 names.


## Next
The first pass is complete and nothing in it is red any more, since the owner has dropped the bands of the troops' worth. The pass that counts waits for what comes to main before the playtest: the slashes, the turning body, the weapons' lengths, the standards, the picture's size and the dropped link. For the owner's laptop, not a gate: the 1,000-agent bench on turd1, mise run build:client-release and then client-release --bench --scenario crush_1k.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- First pass, main e5c44c7 (2026-12-25), limits written down before the runs (gpc21:/scratch/agent1/horse-and-sword/scratch/m2-gates/). Sim gate on deb19, p99 against 8 ms: crush 5.41 ms on 1 thread and 1.92 on 4, paced co-op 3.03 (4.78 and 2.27 for the first and last at b800275940). Campaign: tick 3.05 of 50 ms, rules 16.75 of 1 million conditions a second, frame 0.153 of 2 ms. Netcode over 40 seeds: order delay p99 244 of 250 ms, upload 1.01 of 3 Mbit/s in the worst second; melee: no own verdict later than two frames, a blow at an avatar told in 172 of 200 ms. Server on deb19 with 8 seated clients: 7030 ticks, 0 late. save:resume, net:hash, net:udp, smoke and check pass.
- Red in the first pass: 100 guards equal 140 retainers (138 to 141) and 100 levies 147 rabble (146 to 149), both under the 150 of their band; 100 retainers equal 175 levies, which holds. Both were 155 up to d04baf5 and 139 and 144 at 18c205e, the merge of the fluid formations, whose trials covered only retainers against levies. Length after the first fallen: co-op 102 s (99 to 105), four_tiers 68 s.
- Windows: server and client build and run, and the battle's digests and hash are Linux's, on main e1c197f (2026-12-25, https://github.com/bvbahr/horse-and-sword/actions/runs/51855350276), the first green run there since the scheduled one of 2026-12-21 failed.
- Frame gate on main b7e8b18 (2026-12-25), 5,000 soldiers at 1920x1080, limits 16.67 and 33.3 ms: render-tiered 2.90 / 4.53, render-gate-follow 8.50 / 16.18, render-gate-crush 12.37 / 17.36 at p50 / p99, all within. The processor on rob1 is the slower part in every scene; the card on gpc21 was measured under load 39 to 78.
- The owner, in the session (2026-12-26), asked whether M2 must wait until 100 retainers are worth about 180 levies and the other steps hold: "yes, drop it and just report the numbers"; before that: "this is a pre-pre-alpha game ; we owe no balance to anyone / the battles are too fast anyways".

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] learning: a change to how soldiers come into contact moves every step between the troops, so all three worth trials are run before it merges, not one
- [ ] backlog: serving without late ticks has no task and leaves no record: headless players that take 8 seats, and a line in gate.jsonl. In the first pass it was run by hand, with clients drawn by software on a loaded host, and every seat was silent for 3 s once at the start

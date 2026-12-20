---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - 'One battle on a LAN: players on two machines join by address, each to their own seat, and the battle ends when one side is beaten; the net bench''s bot clients prove 8 seats'
  - 'Orders keep M0''s budgets: a player orders only their own formations; under M0''s link (8 players, a 100 ms round trip, 20 ms jitter, 1 % loss) an order shows within 250 ms at p99 and the upload is at most 3 Mbit/s a player (D-SI2UIL3H3IARI4KM)'
  - 'Melee answers in time: the own swing shows in the frame its input is read, and a blow''s result within 2 frames of the blade landing at p99, under the same link (D-FGZVB444O5T66XOK)'
  - 'M0''s gates hold with avatars, the AI and directional melee in the tick, on the new scenario: sim within 8 ms at p99 on deb19 at 1 thread; render on gpc21 with its own host within 16.7 ms at p50 and 33.3 ms at p99 (D-BL4EQ7G7ZG3F3M3I); and serve in real time on deb19 with 8 seated bot clients on another host counts 0 late_ticks over the gate''s window'
  - 'Save and resume: a battle saved mid-order, with avatars in it, resumes to the uninterrupted run''s state hash and the players get their seats back; a save made under other content is refused unless the host agrees (B-SC6LYDIAIAVD5UTK)'
  - 'Feel (owner): after playing on two machines, the owner calls acceptable, or says what to change in the crowd correction, directional melee, or giving orders while fighting'
  - 'Look (owner): at placeholder art, a player can tell their own avatar, their own troops, their allies and the enemy apart'
---

# milestone/m1-coop-battle

## Purpose
By the end of M1, two or more players on separate machines join one battle. A player's client or the headless server hosts it. Each player is an avatar on foot who fights in the melee and orders their own formations against an AI side. The battle plays to a result and can be saved and resumed. The players command side by side; the hierarchy between them (D-4V36OLH2HLC3LFL4) is deferred. The owner judges the avatar cornerstone by playing, as M0's numbers could not. The aim is the owner's choice `playable-coop-battle` (drive-calls/2026-12-20a).

## Scope
**In:** a headless server, joining by address, avatar control and directional melee, each player's own troops, an AI side, saving and resuming a battle, and a LAN playtest.

**Out:**
- sieges (B-PGOMK73LLTWDPNRV);
- ranged weapons, the owner's next step after M1 (B-SBNZEFSBKX2VOGZY);
- the campaign, and the loop from the campaign into a battle;
- art beyond placeholder;
- LOD distances, which wait for the look (B-VZDKRZFTAPB4UMOX);
- avatars on horseback;
- a command hierarchy and succession order between players (B-E43CZ2ZHDL4HD5PK);
- the mod-pack layout;
- saves that move forward across versions;
- determinism across platforms, which snapshots do not need;
- play over the internet with a Windows client (B-665L75EVPCBA3PMO).

## Context & constraints
The owner's calls, each a decision record:
- melee is directional, every blow with a wind-up and a direction, resolved one way for avatars and agents: D-FS6BUG4M7H6CJYBH;
- own melee is predicted by the client and rewound by the host, its result within 2 frames of the blade landing at p99, a block shown at once: D-FGZVB444O5T66XOK;
- each seat owns a fixed set of formations (the scenario has at least 8 a side): D-LKWEVU5MVMZVUFT5;
- a fallen avatar keeps ordering, then takes over a soldier on foot: D-RB4TO5AOHJ4AFRBW.

Today the sim has only a cooldown, no wind-up (content/battle/units.json). The wind-up must stay at least about 200 ms for a blow's result to arrive as the blade lands; its length is content, and the owner judges it. The sim has no random numbers today, so the draws of D-FS6BUG4M7H6CJYBH are pure functions of battle seed, tick and agent id. The new `late_ticks` check matters because every player shares a late tick, and the host's one thread already spends 4.11 ms on the sim and 2.89 ms on snapshots for 7 clients at p99 (s-net, an earlier deb19 run). Real-time UDP bots are built in slice 9.

**Risks**
- **Melee misses its budget.** *Trigger:* a blow's result trails the blade landing by more than 2 frames at p99. *Then:* the sheet carries both the numbers and the felt version, and the fallback is avatars out of melee at first.
- **Per-agent melee state costs too much.** Each of 5,000 agents gains a wind-up and a direction, and all of it goes into every snapshot. *Trigger:* slice 9 finds the sim over 8 ms at p99, snapshots over criterion 2's 3 Mbit/s a player, or the host's 2.89 ms on snapshots causing `late_ticks`. *Then:* trim the state or what agents read.
- **Directional melee is unreadable or fiddly.** *Trigger:* the owner says so on slice 4's sheet (telegraph legibility, input mapping, the number of directions). *Then:* change the direction set in content.
- **The crowd correction reads as lag** (B-BWNEQS5TR7ZCYDG4). *Trigger:* the owner says so on slice 4's sheet. *Then:* add a bigger separation model on the client, which costs client CPU.
- **No second machine.** *Trigger:* slice 10 is ready and there is no second host on the LAN. *Then:* ask the owner; playing with a friend on Windows brings in the internet work and a GPU driver M0 did not prove (B-G44T4S34LIATDSAX).

## Next

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Criterion 1, LAN battle: the owner's playtest 2026-12-20 (host deb19, turd1 steered in seat 0, gpc21 in seat 1), the battle played until one side was beaten at 145.6 s; the serve gate's 8 bot clients on gpc21 took seats 0-7 on deb19 (s-m1-gates U-6GEQ4JTVNLF2YXAQ, s-playtest U-IHCBWQMH5KNNSSZY).
- Criterion 2, orders: a seat orders only its own formations (test_a_seat_orders_only_the_formations_it_commands); under M0's link, bench:net orders p50 185 / p99 244 ms against 250 (4 of 540 over, worst 260), p99 238 ms after s-headless-host; upload per player mean 0.94, worst second 1.51 Mbit/s against 3 (s-own-troops U-3ZFYSTONISS7QVXW, s-melee-in-client U-57PWOSZSND7VL2EG).
- Criterion 3, melee in time: bench:melee under M0's link, 950 own blows, the swing starts in the frame its input is read; blade landing to verdict p99 -30.4 ms, worst +1.7 ms, so the result shows in the landing's frame (s-melee-in-client).
- Criterion 4, M0's gates: sim on deb19, 1 thread, coop with 8 avatars striking and the AI, ticks back to back p99 1.80 ms against 8 (paced to 30 Hz 8.3 ms at the powersave governor's 800 MHz, 1.85 ms with the clock held up; the owner asked for deb19 held at full speed, B-K3CCTGBU6B5WV3FL); render on gpc21 with its own host frame p50 0.84, p99 1.27 ms; serve on deb19 with 8 seated bot clients 0 late ticks of 6,366 (s-m1-gates).
- Criterion 5, save and resume: a coop save mid-order with avatars resumes to the uninterrupted digest (save:resume, test_a_battle_continued_from_its_save_plays_on_the_same), players get their seats back by key, and a save under other content is refused unless the host passes --accept-edited-content (s-battle-save U-V4KWMU3NJXZ2N7HM).
- Criteria 6 and 7, feel and look: the owner played on two machines (drive-calls/2026-12-20g-playtest): feel, only ordering should change (a charge order, B-WDA3IJZQTZNOHIOK), and the melee rework went to M2; look, only the own avatar could not be found, which the avatar mark (t-avatar-mark U-XQ3TSCUAXBXYOJSN) answers; the owner closed M1 on it (drive-calls/2026-12-20i-avatar-mark).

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
- 2026-12-20 owner (drive-calls/2026-12-20d): the session layer is built per slice (5: header, join, player key; 7: timeout and leave; 8: key in the save); the cookie, a datagram budget and encryption wait for internet play in B-ZKFYLQWY6ML4LXL5; the drive fixes the owner's udp-hardening and net-session-backlog branches
- 2026-12-20 phase execute → finalize

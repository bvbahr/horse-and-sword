---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - 'One battle on a LAN: players on two machines join by address, each to their own seat, and the battle ends when one side is beaten; the net bench''s bot clients prove 8 seats'
  - 'Orders keep M0''s budgets: a player orders only their own formations; under M0''s link (8 players, a 100 ms round trip, 20 ms jitter, 1 % loss) an order shows within 250 ms at p99 and the upload is at most 3 Mbit/s a player (D-SI2UIL3H3IARI4KM)'
  - 'Melee answers in time: the own swing shows in the frame its input is read, and a blow''s result within 200 ms at p99, under the same link (D-FGZVB444O5T66XOK)'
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
- play over the internet: port forwarding, NAT, a Windows client (B-665L75EVPCBA3PMO). The playtest is on a LAN, where slice 4's simulated link recreates M0's conditions; at a 200 ms round trip orders already miss their budget (D-HIF5COZLUTITDA4D).

## Context & constraints
The owner's calls, each a decision record:
- melee is directional, every blow with a wind-up and a direction: D-FS6BUG4M7H6CJYBH;
- own melee is predicted by the client and rewound by the host, within 200 ms at p99: D-FGZVB444O5T66XOK;
- each seat owns a fixed set of formations: D-LKWEVU5MVMZVUFT5;
- a fallen avatar keeps ordering, then takes over a soldier on foot: D-RB4TO5AOHJ4AFRBW.

How directional melee works here:
- A blow has a direction. The set of directions, and which block direction stops which blow, are content (default: four directions), rejected at load if bad. The player picks the direction during the wind-up; the input mapping is a feel matter.
- The wind-up shows the direction to everyone (the telegraph); a block is a held stance with a direction. Today the sim has only a cooldown, no wind-up (content/battle/units.json).
- Every melee blow in the sim, the agents', gets a wind-up and a direction: one rule for all, no special case for avatars. An agent picks a direction from content weights through the sim's RNG and reads an incoming blow's direction with a chance set in content. So the avatar's block means something against agents, and agents have a defence against the avatar.
- Blocks are judged at the player's view tick. The defender sees the whole telegraph about 116 ms late (50 ms on the way down plus 66 ms of interpolation), and the block is judged against what they saw, so the 50 ms upload eats nothing from their window. That favours the player both ways, which hurts only human opponents; the game is co-op only (D-56PH74KVVMEHJP6V).
- The own swing starts at once on the client, and the host rewinds its targets to the tick the player was drawing. Without that, in the 116 to 150 ms the view lags, a target on foot moves up to about 0.6 m and a horseman more than 1 m, against a reach of 1.1 to 1.7 m; waiting for the host takes about 233 ms (D-HIF5COZLUTITDA4D).
- Build cost: each input carries the tick it was drawn at, the host's history grows facing, block stance and blow direction, and players' blows land in a second place beside `resolve`, a clean-code cost.
- Budget: a blow's result shows within 200 ms at p99 under M0's link. With a wind-up of about 300 ms set in content, the result arrives as the blade lands. The number is a guide; the owner's play is the real test.

Troops: the bench's west side is three formations of 1,000, 1,000 and 500 agents, which 8 seats cannot share, so M1 needs a scenario with at least 8 formations a side, and the gates run on it. With two players each holds about 312 agents and the AI runs the other 75 % of their side. An empty seat is "held by AI or frozen, as the host's settings say" (D-Y2CTB5SOQUWWXMAL).

The new `late_ticks` check matters because every player shares a late tick, and the host's one thread already spends 4.11 ms on the sim and 2.89 ms on snapshots for 7 clients at p99 (s-net, an earlier deb19 run). Real-time UDP bots are built in slice 9.

**Risks**
- **Melee misses its budget.** *Trigger:* slice 1 measures more than 200 ms at p99. *Then:* the sheet carries both the numbers and the felt version, and the fallback is avatars out of melee at first.
- **Per-agent melee state costs too much.** Directional melee gives each of 5,000 agents a wind-up and a direction. *Trigger:* slice 9's gates miss the sim's 8 ms. *Then:* trim the state (direction packed into the wind-up counter) or cut what agents read.
- **Directional melee is unreadable or fiddly.** *Trigger:* the owner says so on slice 4's sheet (telegraph legibility, input mapping, the number of directions). *Then:* change the direction set in content, which is why it is content.
- **The crowd correction reads as lag** (B-BWNEQS5TR7ZCYDG4). *Trigger:* the owner says so on slice 4's sheet. *Then:* add a bigger separation model on the client, which costs client CPU.
- **No second machine.** *Trigger:* slice 10 is ready and there is no second host on the LAN. *Then:* ask the owner; playing with a friend on Windows brings in the internet work and a GPU driver M0 did not prove (B-G44T4S34LIATDSAX).

## Next
Start slices 0–2 (parallel 3; slice 0 is support work)

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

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

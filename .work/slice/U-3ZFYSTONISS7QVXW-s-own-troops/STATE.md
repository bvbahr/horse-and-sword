---
phase: finalize
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - A new co-op scenario has at least 8 formations a side and names, for each of 8 seats, the formations that seat owns (D-LKWEVU5MVMZVUFT5); the formations of empty seats are frozen until s-ai-side (slice 7) runs them
  - A player gives orders to their own formations from the client, and the host refuses an order for any formation the seat does not own
  - 'Orders from the client keep M0''s budget under M0''s link: an order shows within 250 ms at p99 and the upload is at most 3 Mbit/s a player (D-SI2UIL3H3IARI4KM)'
  - A fallen avatar keeps giving orders and, after a delay set in content, takes over a living soldier on foot of its own formations, which the client then steers and follows (D-RB4TO5AOHJ4AFRBW)
---

# slice/s-own-troops

## Purpose
Each player commands their own formations from the client on a co-op scenario, and a fallen avatar keeps commanding and then takes over one of their soldiers

## Scope
In: the coop battle and its host; seats in battle content naming the formations they command; the host refusing orders for formations a seat does not command; march and hold orders from the client, with markers; a fallen avatar's take-over, which the client follows.
Out: the AI side and the frozen formations' release (s-ai-side, slice 7); seating and the join protocol (s-join); melee input (slice 4).

## Context & constraints
s-join changes the join protocol in parallel; this slice keeps to which formations a seat commands and the order path, and merges what s-join has merged before it reports. The sim stays pure: the take-over is a serial phase at the start of the tick.

## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
Review: the owner's feel calls on the order controls (Harvest), then finalize.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- `mise run check` (23 core tests), `mise run smoke` and `dp check` pass after the merge of main. The smoke's render_gate_command selects formation 0 and marches it from the client. The snapshots show the formation closing on its flag: `client: the last march's formation stood 13.2 m from its flag when ordered, 11.6 m at the end`. The client also prints `the host acknowledged 1 of the 1 orders given`; an ack does not mean the order was taken, since the host acks refused orders too.
- coop: 8 block formations of 290 and 2 horse wings of 100 a side, 5,040 agents; 8 seats name their formations in content/battle/scenarios/coop.json; content/net/hosts/coop.json hosts it. Commanded formations hold until ordered; seats that are empty keep theirs held.
- Refused order: `test_a_seat_orders_only_the_formations_it_commands`. Seat 1 sends orders for seat 0's formation, then for an enemy formation, then for its own; the host takes only id 3, its own, and acks it as the latest.
- Take-over: `test_a_fallen_avatar_takes_over_the_same_soldier_every_run` (seat 7 keeps ordering while it is down; after take_over_s it takes a soldier of its own that is standing and on foot; two runs pick the same soldier). In the client: `client: at 25.2 s the fallen avatar took over agent 11` (render_gate_take_over).
- Shots at 1600×900 on gpc21 (llvmpipe under xvfb; load 5.7; GPU 0 %):
  - `/scratch/agent2/horse-and-sword/U-3ZFYSTONISS7QVXW/shots/command/shot-3.0s.png`: the formation is selected, with plates, and has the march flag;
  - `off_field_refused.png`: a march asked for off the field is not given; there is no flag and the plates turn the refusal colour (one-off run: 3 of 4 marches off the field were not given, with no panic);
  - `command/shot-6.0s.png` and `command/shot-12.0s.png`: it moves toward the flag;
  - `take_over/shot-22.0s.png`: the avatar falls inside the enemy block;
  - `take_over/shot-26.0s.png`: the new body steps out of the front rank of its held formation;
  - `take_over/shot-28.0s.png`: the player steers it.
- State hash on coop after 3600 ticks: 0xa29676e89677cdc6 at 1 thread and at 4, on gpc21 and on deb19. It is the same before and after t-still-corpses. That run seats no players.
- `mise run net:hash` seats 8 players on coop, gives their orders, steers them, and fells every avatar at tick 300. 8 take-overs; hash at tick 1200 is 0xc73684dd809c32ca at 1 thread and at 4, equal at ticks 300 and 600 too (gpc21).
- bench:battle coop on deb19 (i5-7500, load 0.26), 3600 ticks:
  - 1 thread: tick p50 0.829 / p99 2.200 ms (steer 0.679 / 2.047);
  - 4 threads: tick p50 0.396 / p99 0.768 ms;
  - against 8 ms: within.
- bench:net on deb19 (load 0.3 to 0.6), eight on coop over M0's link, snapshot model, 5 seeds pooled:
  - orders p50 185 / p99 244 ms against 250: within, but 4 of 540 over, worst 260. This is bench/net/client.pmr, which sends an order in the step it is cued, and does not run the real client's frame;
  - the real client now gives an order before the frame's take, which sends it: it adds no frame to that figure;
  - upload mean 0.86 to 0.91 Mbit/s a player, worst client 1.01, worst second 1.50, against 3.0: within;
  - lockstep, 1 seed: orders p99 239 ms.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] backlog: hooks for slice 7 (s-ai-side):
  - the AI drives a formation through `orders::apply` and `session::may_order`, with a commander of -1 for an AI formation;
  - `session::hold_commanded` holds only seats' formations; releasing an empty seat's formations means clearing `held` and handing them to the AI;
  - `Formation.commander` is where an AI or a player takes a seat's formations over.
- [x] backlog: seats are numbered by their index in the scenario's list. A seat named in content, and owned formations that the accept carries, would let a host reorder seats without breaking clients. For now the client reads its formations from the battle content, which the digest pins.
- [x] backlog: the net bench's pilot does not follow its avatar into a new body: the bench avatars never fall in 40 s, and a take-over would leave the pilot steering a corpse.
- [x] backlog: order p99 is 244 ms against 250 on deb19 (4 of 540 over). M0 had 233; the coop field puts more formations far from the avatar.
- [x] backlog: the avatar's "error stood on screen" p99 is 2.7 to 3.6 s in bench:net on coop. It is within the snap gate, but look at it with slice 4's melee.
- [x] owner: feel points on the order controls:
  - 1 to 8 select, F marches to the ground under the mouse cursor, H holds in place;
  - a march off the field (or into the sky) is not given: no flag, and the plates turn magenta for 0.6 s;
  - the selection is shown as plates over heads, and the target as a flag on a pole (march) or a cross (hold);
  - commanded formations hold until their first order;
  - the take-over delay is 4 s (`take_over_s`);
  - the nearest soldier is chosen, which can be in the front rank of a formation already in contact.
- [x] backlog: an order's id is a u16 on the wire and the client numbers orders from 1 without wrapping; past 65,535 orders in one battle it cannot be said.
- [x] learning: in pomar, `own` is a keyword: no variable or field can be called that.
- [x] learning: pomar has no struct update syntax (`..base`): build the struct from locals.
- [x] learning: a client render scenario's script, including `script_orders`, runs only under `--bench` or `--shots`. A plain run reads the keyboard, so a smoke that must give an order runs with `--bench`.

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 seats command formations in battle content; the host admits a seat's orders for its own formations only; march and hold orders; the take-over in the sim; the coop battle and host, and the net bench's eight on it
- 2026-12-20 the client orders its formations (select, march under the cursor, hold) with markers, and follows its avatar into the soldier it takes over; the snapshot names the avatar's agent
- 2026-12-20 merged s-join: the client's seat and formations come from the host's accept and the content both ends hold; the smoke gives an order from the client (render_gate_command)
- 2026-12-20 evidence: screenshots, deb19 benches and the hash on coop; merged main again (t-still-corpses, t-quick-fuzz), the tiny fixture's groups get ids and a seat
- 2026-12-20 review fixes: no march off the field, and the encoder refuses a place 16 bits cannot say; the order leaves in the frame it is read; the smoke reports the march's progress; net:hash runs threads and take-overs; the cross's ground height in content
- 2026-12-20 phase execute → finalize

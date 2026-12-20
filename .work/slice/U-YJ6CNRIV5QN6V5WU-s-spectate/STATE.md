---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
awaiting: owner
created: 2026-12-20
success_criteria:
  - After the avatar falls the player chooses, by a key the controls card names, between taking over a soldier (as now) and a free camera; they can switch later
  - The free camera flies with WASD, Space up and C down (content keys), looks with the mouse, cannot go under the ground, and orders still work from it
  - smoke covers a fallen avatar's free camera in a scripted run; check, smoke, net:hash and save:resume pass
  - The owner's feel call on a real display
---

# slice/s-spectate

## Purpose
A player whose avatar has fallen keeps playing the way they choose: on in a soldier, or watching the battle from a free camera

## Scope
In: the choice between a soldier and a free camera after a fall, carried to the host; the free camera and its keys, card rows and scripted run
Out: a camera for a player whose avatar still stands; spectating other players' soldiers

## Context & constraints
The sim hands a fallen avatar's player a soldier after `take_over_ticks` (D-RB4TO5AOHJ4AFRBW); that must stay deterministic and the same on every run. The host alone moves soldiers, so a player who watches must be known to the host, or the sim gives them a soldier who then stands idle.


## Next
Held on the owner's feel call on a real display (criterion 4): after a fall the camera flies at once, F3 takes the next soldier once the cooldown the prompt counts has run and gives it back, Left Alt held frees the cursor, and the free camera flies level (WASD) and rises and sinks only with Space and C. The last Harvest line (free camera speed, keys, the pause) is answered by the same play.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- The choice: Tab (content key `free_camera`, on the controls card) toggles between a free camera and a soldier once the avatar has fallen; a scripted run asking for it while the avatar stands fails with `CameraRefused`. `render_gate_spectate` shows the avatar falling, a free camera over the battle, a soldier taken at 11 s and given up for the camera again at 12 s (log: "the player's avatar became agent 25", then "agent 0").
- The camera: WASD along the look direction, Space up, C down (content keys), speed `free_speed_mps` in `follow_avatar.json`, never under `ground_clear_m`; an order (the march at 9 s, from the free camera) is acknowledged by the host. Shots in `/scratch/agent2/horse-and-sword/U-YJ6CNRIV5QN6V5WU/shots`.
- Host side: `room_test` `test_a_watching_player_takes_no_soldier_and_can_give_one_up` (no soldier while watching, one after choosing, given back on watching again, then none); `net:hash` runs players that watch from tick 500 and give soldiers up, identically on every run; `save:resume` has a watching seat, whose stance rides in the saved `Inputs`.
- smoke runs `render_gate_spectate`, which fails (`SoldierKept`) if the player flew a free camera from a living soldier and the host had not given it back within 3 s; a soldier that died first is not held against it. The room test also delivers an overtaken stance on the newest input's number and sees it decide nothing.
- save:resume has a seat (6) that takes a soldier before the fall tick and gives it up 50 ticks after the save, asserted held at the save and given back after, in the whole run and the resumed one, so `body` rebuilt on resume is exercised.
- The free camera is kept over the field plus `free_margin_m` and under `free_ceiling_m` (content numbers).
- Merged 1b3c2d8 after an Opus review, one fix round and a verification; check, smoke, net:hash and save:resume pass on merged main (gpc21:/scratch/agent2/horse-and-sword/U-YJ6CNRIV5QN6V5WU/merged-checks.log). Split off: smoke does not yet require that a give-back happened (task t-spectate-giveback).
- Owner on drive-calls/2026-12-20k-spectate: 'i'm not getting the option - i'm automatically put into control of another actor'. Tab works only after the fall and nothing on screen offered it; t-fall-prompt (U-RHTVIPFWZJPYBELA) shows the choice.
- Since t-fall-prompt (8ad398f) render_gate_spectate takes the soldier at about 7.8 s and gives it up at 8.5 s, so the hand-back is proven before the melee reaches it; each give-up is judged from the host's alive flag at the ask.
- 732aba0 fixes CameraSlow on the served gate runs: on gpc21 the served render-gate run now measures (voided as noisy, frame p50 varied 0.17 over its mean, load ~12 from parallel work), where 6cbc7a3..dca9ba2 stopped with CameraSlow before measuring; the full gate ran out of its 50 min limit before the crush run

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision (D-A77VNO3LBZW6OKDP): the choice lives host-side as a per-player `watching` stance carried by every command (a state, so loss-tolerant; numbered by its own count of the player's changes of mind (`uplink::Stance.number`), so a reordered older command cannot decide, whatever input number it shares with a newer one). A client-only choice was rejected: the sim would still give the player a soldier, who stands idle under their name. Protocol and save format versions are 6.
- [x] decision (D-A77VNO3LBZW6OKDP): `watching` is kept in `Inputs` (saved) not in the world's players: it is input, like the steer, and the world is advanced from it each tick.
- [x] decision (D-PQ6D7VC7AEH45S56): a player who watches while holding a soldier releases it to the AI and is the fallen avatar again (`Player.body`); leaving a soldier restarts the take-over delay (the clock runs while the player flies, so switching back after it has run takes a soldier at once), so the toggle cannot be used to hop between soldiers instantly.
- [x] learning (L-RCTGY2O7TGMZAWRW): a soldier taken over late in a melee often dies within seconds, so a scripted give-up must come soon after the take-over to exercise the release.
- [ ] backlog: the free camera's speed and keys, and the 4 s pause after switching back, are the owner's feel call.

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 free camera, host-side watching stance, smoke scenario, tests
- 2026-12-20 t-free-camera-first merged (a9de079) and closed; harvest recorded; held on the owner's feel call
- 2026-12-20 owner's playtest of origin/main: Alt back on freeing the cursor, F3 takes a soldier, the free camera flies level

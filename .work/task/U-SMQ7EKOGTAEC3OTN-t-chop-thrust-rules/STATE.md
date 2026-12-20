---
phase: finalize
parent: U-5JVKJNCUZX2FWDCV
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - 'A blow aims high or low (content names them); each weapon in content offers some of them as its blow kinds: a sword chops high and thrusts low, a spear thrusts high (overarm) and low (underarm), an axe without a spike only chops high; the four old directions are gone'
  - Looking up past a content threshold aims the next strike or guard high, otherwise low; the direction keys are gone from controls.json and the card
  - A blow winds up 300 ms (content); a guard is held only while its input is held and drops when it is let go
  - Soldiers see the guard they face and, by a content chance, strike the open aim; the kill pace is content
  - check, smoke, net:hash and save:resume pass (with protocol and save versions bumped if their layouts change), and melee's tests cover the new aims, the weapon offers and a dropped guard
---

# task/t-chop-thrust-rules

## Purpose
The melee rules and controls become chop and thrust aimed by the view's pitch, with a 300 ms wind-up and guards that drop, so s-chop-thrust's bodies have the new blows to draw

## Scope
In: the aims, weapons' blow kinds, aim by pitch, the guard button, the 300 ms wind-up, soldiers reading guards, protocol and save versions, the telegraph bars and poses keyed by the two aims.
Out: poses and bodies for chop and thrust, removing the bars and plates (t-chop-thrust-bodies).

## Context & constraints
The host judges and the client predicts as before (D-KSMQEL3N5LEDM44G, D-FGZVB444O5T66XOK). The sim and the snapshots carry an aim (0 high, 1 low) for a blow and a guard; the blow kind is the attacker's weapon's offer at that aim, so judging needs no extra state.


## Next
Review, then t-chop-thrust-bodies.

## Evidence
- Aims and weapon offers: content/battle/melee.json (`aims` high above 6 deg, low; `kinds` chop, thrust, overarm, underarm; `weapons` sword, spear, axe, each unit in units.json names one); core/battle/melee.pmr. core/battle/melee_test.pmr `test_the_view_aims_high_or_low_and_weapons_offer_their_blows`, on its own fixture (core/battle/fixture/melee.json): the pitch picks the aim, a weapon offering both aims and one offering only one, and each kind stopped by its guard. The four directions are gone from melee.json, telegraph.json, poses.json and the scenario scripts.
- Pitch aims, no direction keys: client/controls.pmr `read` takes the aim client/main.pmr `Driving.aim` gets from the chase's pitch (`melee::aim_at`); `guard` array removed from content/render/controls.json (now `guard_button: 3`) and the guard rows from content/render/card.json.
- Wind-up 300 ms: melee.json `wind_up_ms`. A guard is held while the guard button is: `Controls.guard` is some only then and the client lowers it each frame; core/net/room_test.pmr `test_a_guard_drops_when_the_player_lets_go` (client Fighter and host judge agree).
- Soldiers: `see_chance` (0.35) in melee.json; `melee::pick` strikes the open aim by it; core/battle/melee_test.pmr `test_a_soldier_reads_the_guard_it_faces_by_its_chance` (chance 1: always the open aim; chance 0: both aims; an axe facing a high guard chops). Agents still turn their own guard by `read_chance` as before. Kill pace stays content (cooldowns, read_chance, see_chance, damage).
- `mise run check:static` passes (hook on the commit: 39 core tests, 19 client tests, fmt, lints). `mise run check` passes in full once D-PJ3KAXDGXPFP5N3U superseded D-3U5QR3BGKJDHHMYP and D-WOWQJTKSWEBSLYAT. `mise run smoke` passes (an avatar's 8 blows: 3 hit, 5 stopped; blows at avatars judged); `mise run save:resume`: 300 of 300 ticks equal and the saves the same 2145752 bytes at 1 and at 4 threads; `mise run net:hash`: 1 thread and 4 agree, tick 300 0xe7071fb841a47681, tick 600 0x75f840706e2cc576, tick 1200 0xc47beb1dadc456c0 (alive 5030; it moved from 0xa6bbf88244f0b8f1 when soldiers facing no guard stopped always striking high); `mise run bench:melee` runs (629 blows at avatars shown, 0 over 200 ms). Handshake VERSION and save header VERSION are 8.
- Review (Opus): one high (check:records red), two mediums (a restored unoffered aim crashed; soldiers facing no guard struck high 67.5 %), lows; one fix round (55e12a7) and the records commit; the verification found all fixed and one low, a seat's pending blow judged with the weapon of a soldier taken over since (a host panic with a take_over_s under the rewind). The lead fixed it: a pending blow keeps the agent that struck it and is a miss once the seat steers another (verified sound; defend keeps no silent fallback, so a future unoffered aim still panics loudly). After it, gpc21: mise run check (39 + 19), smoke, net:hash (unchanged, 0xc47beb1dadc456c0 at tick 1200, 1 and 4 threads agree), save:resume (300 of 300 ticks at 1 and 4 threads, 2145756 bytes: 4 more for the pending blow's striker) all rc 0; logs /scratch/agent2/horse-and-sword/U-SMQ7EKOGTAEC3OTN/lead-fix*.log.
- Merged to main as c3afbf7 over the owner's horse-variety merge (81e855a; one conflict in client/main.pmr, main's side kept with the comment's 'aims'). On the merged result, gpc21: mise run check (39 + 19), smoke, net:hash (0xc47beb1dadc456c0 at tick 1200, 1 and 4 threads agree), save:resume (300 of 300 at 1 and 4 threads, 2145756 bytes) all rc 0; log /scratch/agent2/horse-and-sword/U-SMQ7EKOGTAEC3OTN/merge-main.log.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision (D-PJ3KAXDGXPFP5N3U): Melee has two aims, high and low, chosen by the view's pitch (above a content threshold is high), replacing four directions and arrow-key guards; the guard is one mouse button held, dropping when let go. Supersedes D-3U5QR3BGKJDHHMYP (its ref client/controls.pmr#guarded is gone, `dp check` errors on it until it is superseded) and D-WOWQJTKSWEBSLYAT, and amends D-FS6BUG4M7H6CJYBH, D-7CAS6HOYCL2TESCZ (poses keyed by aim for now).
- [x] decision (D-PJ3KAXDGXPFP5N3U): A weapon offers a blow kind per aim in content (melee.json weapons, kinds with `stopped_by`); the sim and the wire carry only the aim, and the kind is the attacker's weapon's offer at it. A weapon that lacks the aim asked strikes its first offered aim (an axe chops whichever way the player looks); the host refuses a blow aimed where the weapon offers nothing.
- [x] decision (D-PJ3KAXDGXPFP5N3U): Soldiers strike by `see_chance` the aim the guard they face leaves open, else any aim they offer; they still turn their own guard by `read_chance` when struck (D-PHKQF4NDUH5N6FDD stands). The per-direction weights are gone.
- [x] decision (D-PJ3KAXDGXPFP5N3U, Consequences): Protocol and save are version 8: the layouts are the same but an aim is 0 or 1 now and the saves' guards and blows mean aims.
- [x] learning (L-H23GIKLAHTHL3X34): A struct field and an imported module may not share a name with the module's functions (client/served.pmr has `fn melee`, so the module is imported as battle_melee and the field is `rules`).
- [x] backlog (B-Z3H55VK3ITTU6OMK): the guard follows the pitch while held (the aim is sampled every frame); the owner may want it fixed at the raise ("the next action"); a content flag would do.
- [x] backlog (B-HY7ZIQASQB6GN7SE): an axeman unit (a unit carrying the axe weapon, with its render entries) is not in content; only the weapon is.
- [x] backlog (B-Z3H55VK3ITTU6OMK): the aim reads the chase's own pitch, without the third-person zoom's tilt; the owner may find the threshold wants a different angle in third person than in first.
- [x] backlog (B-XWXSEDBSHOOZEP64): no regression test for a pending blow judged after the seat took a soldier (room_test with a short take_over_ticks); the room test for an unoffered aim sets offers[1] = -1 on shipped rules but leaves `offered` at 2, which breaks if it ever steps the sim

## Log
- 2026-12-20 built the aims, weapons, pitch aiming, guard button and soldiers' reading; tests, check, smoke, net:hash, save:resume green
- 2026-12-20 review round: restored blows at an unoffered aim are refused with a reason, `stops` cannot index a missing kind, soldiers facing no guard pick alike, melee tests on their own fixture, one way to seed, nits fixed
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 phase execute → finalize
- 2026-12-20 merged c3afbf7; harvested

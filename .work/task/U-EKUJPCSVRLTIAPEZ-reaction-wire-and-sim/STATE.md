---
phase: execute
parent: U-6SKE3CVEM5GY7IKZ
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - core/battle/world.pmr and core/battle/sim.pmr record a 6-bit sticky-latched transient w.react word ((gen:2 in {1..3}) | (blocked:1) | (aim:3)) in sim::land for non-fatal hits (including unkillable-restored blows) and blocks with same-tick Hit-over-Blocked priority, zero fatal-blow or already-dead writes, clear on death in clear_dead_combat, zero gameplay/AI/combat changes, and bit-identical net:hash (w.react/w.react_tick excluded from world::digest and core/save/battle.pmr)
  - core/net/{agent_code,snapshot,handshake}.pmr encode/decode the 6-bit react word inside stanced (whole) and fought (delta) with strict decode validation (rejecting out-of-range react or non-zero react with gen == 0), worst_bits <= 203 (passing check_blocks on both p32 and p128), zero delta bits for non-fighting agents, exposed via snapshot::Held.react, and protocol VERSION bumped 25 -> 26
  - core/net/{fight_code,fight,fighter}.pmr and core/save/header.pmr add Verdict.victim (u32 on wire with 0xFFFFFFFF = -1, exposed on fighter::Ruled.victim with bounds checking), pack Struck.aim (3 bits) into Struck's fate wire byte (+0 B, strict unused-bit validation), emit PvP Struck to victim seats in judge_blows, persist Verdict.victim and Struck.aim in fight::put/get with strict bounds/content_changed validation, bump save VERSION cleanly, and keep DOWN_FRAMED_WORST_BYTES == 1071 <= 1200
  - Unit tests in core/battle/sim_test.pmr, core/net/{snapshot,content,fight,fighter}_test.pmr, core/save/host_test.pmr, and compile-updated client/served_test.pmr prove every invariant above; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, bit-identical mise run net:hash, mise run save:resume, and mise run bench:net (upload <= 3.0 Mbit/s, delta <= +0.10 Mbit/s vs baseline) all pass
---

# task/reaction-wire-and-sim

## Purpose
Add pure `core/` simulation and network/save signal plumbing for Step 1 of `slice/s-body-reactions`: 6-bit sticky-latched `world.react` in snapshots and low-latency `Verdict.victim` / packed `Struck.aim` / PvP `Struck` in `fight::Down`, with zero gameplay/determinism drift and zero `content/` edits.

## Scope
In: `core/battle/{world,sim,sim_test}.pmr`, `core/net/{agent_code,snapshot,snapshot_test,content_test,handshake,fight_code,fight,fight_test,fighter,fighter_test}.pmr`, `core/save/{header,host_test}.pmr`, and compile-only struct-literal updates in existing test suites (`client/served_test.pmr`).
Out: Client reaction state/dedup/observer feeds (Step 2 `task/reaction-client-feeds`), `content/render/reactions.json` and `client/pose.pmr` kinematics (Step 3), 1P camera-kick/filming (Step 4), and result flash removal (Step 5).

## Context & constraints
- Design report: `/scratch/agent1/horse-and-sword/scratch/s-body-reactions-plan/REPORT.md` (§1.1–§1.4, §5.1, §5.2 Task 1).
- `w.react` and `w.react_tick` are transient visual telemetry: excluded from `world::digest` (`net:hash` stays bit-identical `0x96d4ee2f53ebfc43` 1t == 4t) and `core/save/battle.pmr`.
- Snapshot worst-case stays `<= 203` of `277` max bits/agent (passing `check_blocks` on both `p32` and `p128`); `DOWN_FRAMED_WORST_BYTES == 1071 <= 1200`; `bench:net` upload stays `<= 3.0 Mbit/s` (delta `<= +0.10 Mbit/s`).
- `L-I6L7KUHTO5SBYI4E`: bounds-check untrusted `fight::Down` agent IDs and aims before mutating `fighter.heard`.


## Next
Implement Step 1 (`core/` reaction sim, snapshot codec, `fight::Down` victim/aim/PvP Struck, save persistence, and unit/bench proofs) in worktree `/scratch/agent1/horse-and-sword/reaction-wire-and-sim`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

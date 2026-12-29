---
phase: finalize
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

## Evidence
- Commits `d9257ba7` + `26af843e` on `reaction-wire-and-sim` (rebased cleanly onto `ad6882c7`, Save `VERSION = 29`, 18 files, zero `content/`/`.work/` diff), merged `--no-ff` onto `main` at `9d03ca3f`.
- `astra` Verification Pass 1 (`gpc21:/opt/coding/share/horse-and-sword/agent-herder/horse-and-sword.reaction-wire-and-sim-review.01MB1XHP3APYWVNR4FWHQ1R9EN.10.md`): **APPROVE — 0 High, 0 Medium, 0 Low** across all 4 criteria (`Fate.Miss` on `Struck` rejected across wire encode/decode, save put/get, and `fighter::hear` before dedup; stamped `net-hash-parity.log` identical across all 3 ticks & AI hashes on 1t/4t; stamped `bench-net-parity.log` `+0.001 Mbit/s` on `eight`, `+0.002 Mbit/s` on `five`, `0` late orders, `0` decode diffs).
- Post-merge gates on `9d03ca3f` (`gpc21:/scratch/agent1/horse-and-sword/scratch/m2-drive/reaction-wire-merge-gates.log`): cross-OS `pomar check . --os linux|macos|windows --deny-warnings` PASS, `dp check` + `reuse lint --quiet` PASS, `mise run check` PASS (`354.12 s`), `mise run net:hash` PASS (`1t == 4t == 0x34a5b8fbf1cdd8de`, ai `0x6e834ee0324c23ea`, bit-identical to `main`), `mise run save:resume` PASS (`4/4` byte-identical in `32.21 s`), `mise run bench:net` PASS (`eight` mean `0.470 Mbit/s`, worst 1s `0.743 <= 3.0`, `108/108` orders `0` late `p99 242.0 ms`, `0` decode diffs; `five` `0.291 Mbit/s`, `0` decode diffs; lockstep `0.038 Mbit/s`, `0` stalls, `0` desyncs).

## Harvest
- [x] learning: `sim::resolve` calls `sim::land` at `w.tick` (prior tick) while `fight::judge_*` calls `sim::land` after `w.tick` increments; pass resolved tick `w.tick + 1` from `sim::resolve`. -> L-SVGA6QUO4YEGAPAJ
- [x] learning: Enforce narrower wire/save enum subsets (`valid_struck_fate`) at decode, restore, and `fighter::hear` before deduplication. -> L-4PU2EAKHZNNTO6MJ
- [x] learning: Verify `core/save/header.pmr#VERSION` explicitly after rebasing across concurrent save bumps to prevent silent `N -> N+1` collisions. -> L-C2GBSAM7VDN2D43G

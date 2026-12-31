# Plan

## Steps
- [x] Step 1 — `task/reaction-wire-and-sim` (`U-EKUJPCSVRLTIAPEZ`, merged `9d03ca3f`): transient 6-bit sticky-latched `world.react` in `sim::land`, 6-bit snapshot codec (protocol v26), `fight::Down` `Verdict.victim` + 0-byte packed `Struck.aim` + PvP `Struck` + `fight::put`/`get` persistence (Save v29), bit-identical `net:hash`, and `bench:net` verification.
- [x] Step 2a — `task/reaction-view-and-observer` (`U-SJPNU3FFZCIYED74`, merged `60aacea2`): `battle_view::Reaction` contract (`ReactKind`, `Reaction`, wrapping `u16` `seq`, `Hit > Blocked > Checked` rank) across `AgentView`, mechanical call sites, and `client/observer.pmr` direct in-process feeds with `begin_frame()`-scoped frame priority.
- [x] Step 2b-i — `task/reaction-served-snapshot-and-checked` (`U-3PC7TV7FEJ2TCYK6`, merged `2b325b83`): `client/served.pmr` authoritative snapshot `state.react` edge feed (gated on monotonic `react_told_at`), universal attacker `Checked` (`Verdict.Blocked` + post-`show_stops` `detect_checked` + strictly monotonic `checked_land` watermarks), fresh join/stale/handover/death silence, and end-to-end loopback `served::take()` proofs.
- [x] Step 2b-ii — `task/fight-down-judge-tick` (`U-POPJFRFRL3DPNOJ5`, merged `840b4171`): carry exact host `judge_tick` (`u32`) and 2-bit `react_gen` (0 extra bytes packed in existing `fate`/`packed` bytes) on `fight::Verdict` & `fight::Struck`, `fighter::Ruled`, Protocol v27, and Save v30 (`VERDICTS_MOST = 24`, `STRIKES_MOST = 52`, `PENDING_STRIKES_MOST = 64`, `DOWN_FRAMED_WORST_BYTES = 1163 <= 1200`), removing client-side judgement-window guessing.
- [x] Step 2b-iii-a — `task/reaction-corr-tables` (`U-2KQYPHRPMFYVIP6X`, merged `55632c68`): preallocated, zero-post-init-allocation per-victim correlation tables (`client/react_tables.pmr` + `client/react_tables_test.pmr`) with exact per-victim active counters, O(1) dead/inactive zero-scan cleanup, forward coalescing & retirement, exact `early_matches_state`, live-window `SettledTick` dominance/idempotence, and `PendingBlocked` storage.
- [x] Step 2b-iii-b — `task/reaction-correlator` (`U-MH3GTHCKXZS7C66M`, merged `f96436ff`): pure, zero-I/O snapshot-interval correlation and visible-track state machine (`client/react_corr.pmr` + `client/react_corr_test.pmr`) on top of `client/react_tables.pmr` (`SnapReact` refutable reverse, forward-covered, baseline-covered, and floor-fenced bindings, `fence_snap_hist` handover & stale-reset fencing, visible `react_tick` + same-frame `Blocked` provenance, and exhaustive 24×5 interleaving & mod-3 wrap suites).
- [x] Step 2b-iii-c — `task/reaction-served-early-wiring` (`U-6RB2WN5N4HL76TDF`, merged `1227db26`): thin integration of `client/react_corr.pmr` into `client/served.pmr` (`fight::Verdict` & 2-phase `PendingStruck`, `ReactBuffers.make()`, alive-to-dead transition pruning, handover/stale hooks) + end-to-end loopback `Served.join()` UDP tests in `client/served_test.pmr`.
- [x] Step 3 — `task/reaction-schema-and-pose` (`U-J6HJXFI5URRIX3N6`, merged `151894ec`): standalone `content/render/reactions.json` + `client/reactions.pmr`, post-layer waist/neck/shield/weapon kinematics in `client/pose.pmr` (all 24 humanoid bodies, `trunk_yaw`, `Rig.pin` IK after waist reaction, bearer banner damping, `stand_again` death continuity), exhaustive `reach_of` culling proof, 1P `clear_m` clearance tests, and 5,000-agent `bench:render` verification.
- [x] Step 4 — `task/reaction-1p-tune-and-film` (`U-HCAH2C5FOJRTMMII`, closed): pure-visual `first_person_kick` comparison variant (`0°` default, zero aim mutation), tuning pass, and filmed 1P/3P (gore OFF & ON) comparison clips on an independently reviewed `dert` sheet for owner sign-off.
- [x] Step 5 — `task/reaction-flashes-gate` (`U-FCZFIEJBEGJVIQZO`, merged `f428c486`): what the owner chose on drive-calls/2026-12-30-hits-on-bodies: the stronger jolt with a switch in the options, no marks in third person, the camera nearer at the start (`D-XA3RHNWSWGJBM7UD`).

## Children
- `U-EKUJPCSVRLTIAPEZ` `task/reaction-wire-and-sim` (closed, merged `9d03ca3f`)
- `U-SJPNU3FFZCIYED74` `task/reaction-view-and-observer` (closed, merged `60aacea2`)
- `U-3PC7TV7FEJ2TCYK6` `task/reaction-served-snapshot-and-checked` (closed, merged `2b325b83`)
- `U-POPJFRFRL3DPNOJ5` `task/fight-down-judge-tick` (closed, merged `840b4171`)
- `U-2KQYPHRPMFYVIP6X` `task/reaction-corr-tables` (closed, merged `55632c68`)
- `U-MH3GTHCKXZS7C66M` `task/reaction-correlator` (closed, merged `f96436ff`)
- `U-6RB2WN5N4HL76TDF` `task/reaction-served-early-wiring` (closed, merged `1227db26`)
- `U-J6HJXFI5URRIX3N6` `task/reaction-schema-and-pose` (closed, merged `151894ec`)
- `U-HCAH2C5FOJRTMMII` `task/reaction-1p-tune-and-film` (closed, merged `a2955947`)
- `U-FCZFIEJBEGJVIQZO` `task/reaction-flashes-gate` (closed, merged `f428c486`)

## Verification
- Criterion 1 (Hit vs Blocked vs Miss readable in 1P and 3P by bodies alone, gore OFF & ON): Steps 1–4 unit/kinematic proofs + owner sign-off on Step 4 filmed clips.
- Criterion 2 (Owner approves retiring result flashes): Step 4 `dert` sheet answer + Step 5 execution.
- Criterion 3 (Big battle holds frame and net limits): `bench:net` (upload `<= 3.0 Mbit/s`, delta `<= +0.10 Mbit/s`) in Step 1 and 5,000-agent `bench:render` (`pose` p99 delta `<= +0.15 ms`, frame p99 `<= 16.67 ms`) in Steps 3 and 5.

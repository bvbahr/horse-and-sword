# Plan

## Steps
- [x] Step 1 — `task/reaction-wire-and-sim` (`U-EKUJPCSVRLTIAPEZ`, merged `9d03ca3f`): transient 6-bit sticky-latched `world.react` in `sim::land`, 6-bit snapshot codec (protocol v26), `fight::Down` `Verdict.victim` + 0-byte packed `Struck.aim` + PvP `Struck` + `fight::put`/`get` persistence (Save v29), bit-identical `net:hash`, and `bench:net` verification.
- [x] Step 2a — `task/reaction-view-and-observer` (`U-SJPNU3FFZCIYED74`, merged `60aacea2`): `battle_view::Reaction` contract (`ReactKind`, `Reaction`, wrapping `u16` `seq`, `Hit > Blocked > Checked` rank) across `AgentView`, mechanical call sites, and `client/observer.pmr` direct in-process feeds with `begin_frame()`-scoped frame priority.
- [ ] Step 2b — `task/reaction-served-feeds` (`U-3PC7TV7FEJ2TCYK6`, active): `client/served.pmr` low-latency `Verdict`/`Struck` activation (`L-WVA6SLHCGAFXVGKN`, pre-eclipse priority), bounded landing-ordered bidirectional `Verdict`/`Struck`-vs-snapshot correlation tables, strictly monotonic `checked_land` watermarks, and end-to-end `served::take()` proofs.
- [ ] Step 3 — `task/reaction-schema-and-pose` (after Step 2b): standalone `content/render/reactions.json` + `client/reactions.pmr`, post-layer waist/neck/shield/weapon kinematics in `client/pose.pmr` (all 24 humanoid bodies, `trunk_yaw`, bearer banner damping, `stand_again` death continuity), exhaustive `reach_of` culling proof, 1P `clear_m` clearance tests, and 5,000-agent `bench:render` verification.
- [ ] Step 4 — `task/reaction-1p-tune-and-film` (after Step 3): pure-visual `first_person_kick` comparison variant (`0°` default, zero aim mutation), tuning pass, and filmed 1P/3P (gore OFF & ON) comparison clips on an independently reviewed `dert` sheet for owner sign-off.
- [ ] Step 5 — `task/reaction-flashes-gate` (owner-gated on Step 4 sheet): apply owner tuning & 1P kick choice, retire owner-approved flash surface(s) (`client/results.pmr` and/or 1P crosshair hit/blocked strokes), and record decision amending `D-F5DKX2I3LIIYXQX3` if flashes retire before sound.

## Children
- `U-EKUJPCSVRLTIAPEZ` `task/reaction-wire-and-sim` (closed, merged `9d03ca3f`)
- `U-SJPNU3FFZCIYED74` `task/reaction-view-and-observer` (closed, merged `60aacea2`)
- `U-3PC7TV7FEJ2TCYK6` `task/reaction-served-feeds` (active)
- `task/reaction-schema-and-pose`
- `task/reaction-1p-tune-and-film`
- `task/reaction-flashes-gate`

## Verification
- Criterion 1 (Hit vs Blocked vs Miss readable in 1P and 3P by bodies alone, gore OFF & ON): Steps 1–4 unit/kinematic proofs + owner sign-off on Step 4 filmed clips.
- Criterion 2 (Owner approves retiring result flashes): Step 4 `dert` sheet answer + Step 5 execution.
- Criterion 3 (Big battle holds frame and net limits): `bench:net` (upload `<= 3.0 Mbit/s`, delta `<= +0.10 Mbit/s`) in Step 1 and 5,000-agent `bench:render` (`pose` p99 delta `<= +0.15 ms`, frame p99 `<= 16.67 ms`) in Steps 3 and 5.

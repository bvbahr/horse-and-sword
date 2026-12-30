---
phase: finalize
parent: U-6SKE3CVEM5GY7IKZ
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - Standalone content/render/reactions.json and client/reactions.pmr load and strictly validate moddable reaction parameters against melee.aims with zero changes to poses.json, bodies.json, core/battle/forms.pmr, or dev/fit_arms
  - client/pose.pmr applies a Tier-0 post-layer kinematic reaction system (fixed 16-byte Track.react, 1-branch inactive fast path, outlined cold math, anchor-local transforms, Rig.pin solved after waist reaction, all humanoid bodies including head limb=-1, bearer_* banner damping, both_hands, mounted trunk_yaw leans, Idle.off fallback, and stand_again frozen-reaction death continuity) and wires reactions.json load in client/main.pmr and client/main_test.pmr
  - client/reactions_test.pmr and client/pose_test.pmr prove strict schema rejection, exhaustive reach_of 8-corner culling soundness across all kinds x reactions x aims x phases x fight/idle/blend x trunk_yaw, directional Hit/Blocked/Checked visual grammar (including strike_least==none blows), shield/banner attachment and stationary lower body, 1P clear_m+bob_m (0.0733m) near-plane clearance across all 4 guard aims, death continuity zero-snap, and 100 km anchor-local parity
  - A reaction is drawn only near the moment it happened - one that is old when a body is first drawn, or drawn again after frames that were not (a minimised window, a late join, a battle past its scene's length), is not played, and a test of each fails when it is
  - mise run check, cross-OS pomar check --deny-warnings --time, pomar fmt --check, check-line-starts, reuse lint --lines, dp check, and 5,000-agent bench:render (pose p99 delta <= +0.15 ms, frame p99 <= 16.67 ms) all pass
---

# task/reaction-schema-and-pose

## Purpose
Deliver Step 3 of `slice/s-body-reactions` (`U-6SKE3CVEM5GY7IKZ`): add the standalone moddable `content/render/reactions.json` schema and `client/reactions.pmr` loader/evaluator, integrate the Tier-0 post-layer kinematic reaction system into `client/pose.pmr` across all humanoid bodies (including mounted `Rig.pin` IK, `trunk_yaw`, `bearer_*` banner damping, and `stand_again` death continuity), wire `reactions.json` loading in `client/main.pmr` and `client/main_test.pmr`, and prove culling soundness, visual directional grammar, 1P near-plane clearance, death continuity, 100 km anchor-local parity, and 5,000-agent `bench:render` budget compliance.

## Scope
In:
- `content/render/reactions.json` (new standalone render content document)
- `client/reactions.pmr` & `client/reactions_test.pmr`
- `client/pose.pmr` & `client/pose_test.pmr`
- `client/main.pmr` & `client/main_test.pmr` (and any other client binary/render harness entrypoints that construct `pose::Rig` with loaded melee aims)
Out:
- `core/` (zero simulation/net/save changes)
- `content/render/poses.json`, `content/render/bodies.json`, `content/render/idle.json`, `content/render/results.json`, `content/render/crosshair.json`
- `dev/fit_arms/`
- Step 4 (`first_person_kick` camera impulse in `client/follow.pmr` and owner comparison filming) and Step 5 (retiring `results.pmr` / crosshair hit-blocked flashes).

## Context & constraints
- Builds on Steps 1, 2a, 2b-i, 2b-ii, 2b-iii-a, 2b-iii-b, and 2b-iii-c (all landed on `main` through `66f74c00`); `battle_view::AgentView.react: Reaction` (`ReactKind`, `aim`, `seq`) is already live across `observer.pmr` and `served.pmr`.
- Must follow `L-2HJFWTKKJ7S5XTJE` (anchor-local transforms through idle, blending, and IK for 0.0 deg 100 km parity), `L-Q6YLI5KWYQJF77DR` (outlined cold reaction builders so `pose_standing` stack & plain-part hot loop stay compact), `L-5REH3S6WUC66HPSC` (1-branch fast-path bypass when inactive), `D-T35VGH4NM46SFMPL` (exact `reach_of` upper bound covering `fought`, `idled`, `pin_idled`, `bearer_*` `waist_joint`, and `shift_most`), and `D-HOOPSH2WKQNBULBC` (shield/limb attachment).
- `Rig.pin` 2-bone IK (`poses::solve_pin`) must run AFTER `waist_spin` so pinned off-arms stay locked to their fixed grip even while the rider's torso flinches.
- Must work cleanly both with `idle::Idle.load(...)` and with `idle::Idle.off(...)` / `--idle-mode off` (fallback waist/neck joints when `body.idle_ref == None`).
- Reference design doc: pushed on `dert` shelf at `m2-drive-handoff/s-body-reactions-plan-REPORT.md` (original copy `gpc21:/scratch/agent1/horse-and-sword/scratch/s-body-reactions-plan/REPORT.md`, §2–§3, §5.2 Task 2).

## Next
On main as `151894ec`. Close, then `5n` Step 4 (`task/reaction-1p-tune-and-film`).

## Evidence
- Old reactions are not played (`19f9ce37..e8f0fdac` after the review, on main as `151894ec`):
  - A body reacts only within 0.3 s of its blow, counted as the oldest it can be, and not to what came while it was not drawn. After stalls of 400 to 2,900 ms nothing older plays; in the first frame after a late join 0 bodies react, where 37 to 242 did; an honest link loses none, at 1,000 and 5,000 men and up to 10 % loss.
  - The reviewer ran it beside the matching without the limit: 4,000 random battles, 934,456 calls, the same hits, blocks and tables after each, no blow shown twice and no fresh one lost.
  - Tests fail when a stall, a join or an undrawn frame plays an old blow. Two lines that hand the join's agents to the stage have none, as they need a window (backlog).
  - All gates, net:hash and smoke pass on the merged code `5b09fb81`; the review found nothing above low.
- Branch `origin/reaction-schema-and-pose` at `32da1f4a` (`1055d6c6..32da1f4a`, 6 commits, strict 7-file scope: `content/render/reactions.json`, `client/{reactions,reactions_test,pose,pose_test,main,main_test}.pmr`, `+4153 / -64`, zero edits in `core/`, `dev/fit_arms/`, `.work/`, or other `content/render/*.json`).
- Targeted verbose proofs (`m2-drive-handoff/U-J6HJXFI5URRIX3N6-proofs-fix1.log`, `53 passed, 0 failed, 0 warnings`):
  - Replay/reset & backward seek (`High 1`): `battle1 == battle2_seq1 = 344.81 mm`, `rewind_forget_err = 0.0 m`, `rewind_direct_err = 0.0 m`.
  - Pinned arm lock & zero-spin cross-agent isolation (`High 2`): `worst_pin_err = 0.00037 mm <= 0.1 mm` during `238.4 mm` torso flinch, `cross_agent_bleed = 0.0 m` under `Idle.off` across all-zero config, expiring tail, and `off_arm`-only pin.
  - Death continuity (`Medium 1`): `stand_again = 0.0 m` for both rigged (`swordsman`, `horse`) and unrigged humanoids (`farmer`, `torchbearer` under `Idle.load` and `Idle.off`) with zero `track.react` mutation.
  - Two-handed branching-carrier detection & rigid grip (`Medium 2`): `poses::carries_branch` matches `both_hands` only among shipped rigs (`balanced_1h = false`, `halberd = true`), `max_grip_drift = 0.00037 mm <= 1.0 mm`, `min_shaft_recoil = 280.6 mm`, `block/checked_head = 2.2e-6 deg < 1.0 deg`.
  - Shield grip & calm braced head (`Medium 3`): `off_arm_shift_m` keeps `grip_sep = 0.00035 mm <= 1.0 mm`, `neck_sep = 0.00037 mm`, world `head = 2.7e-7 deg < 1.0 deg`, `shield = 513.7 mm`.
  - 1P clearance across all 22 fighting kinds with eyes (`Medium 4`): `eye_min = [shield 97.40 mm, weapon 95.72 mm]`, `held_min = [shield 108.82 mm, weapon 134.37 mm]` (above dynamic lens + `bob_m` bound `43.30 mm + bob_m`), `0` weapon/shield blocks hidden.
  - Exhaustive culling sweep (`Medium 5`): `19,152` cases (`fight=2400`, `idle=528`, `blend=528`, `yaw=288`, `turning=24`, `unrig=72`), onset peaks `w == 1.0`, independent guard aims, extreme `±60° / ±0.15 m` moddable config, `worst_over = -0.0191 m <= +1e-4 m`, tight reach deltas (`foot <= +0.045 m`, `mounted <= +0.038 m`, `bearer 0.0 m`, `nonhuman 0.0 m`).
  - Non-finite timing guard (`Low 1`): `+inf`/`NaN`/zero/overflow inputs fail closed returning `0.0` / `NO_EVAL`.
- Repo gates (`m2-drive-handoff/U-J6HJXFI5URRIX3N6-gates-fix1.log`): `mise run check`, cross-OS `pomar check . --os {linux,macos,windows} --deny-warnings --time`, `pomar fmt . --check`, `toolchain/check-line-starts.sh`, `reuse lint --lines`, `dp check` all PASS.
- 5,000-agent performance (`m2-drive-handoff/U-J6HJXFI5URRIX3N6-bench-fix1.log` & `U-J6HJXFI5URRIX3N6-bench-gate-fix1.jsonl`, `High 3`):
  - Quiet `rob1.lan` `bench:gate --compare` (`32da1f4a` vs `1055d6c6`, `load1 0.11–0.64`): `render-tiered` `pose p99` `+0.04 ms` (`3.71` vs `3.67 ms`), `render-gate` (`reactions: on`) `+0.05 ms` within spread (`4.42` vs `4.37 ms`), `render-gate-crush` (`reactions: on`, dense Tier-0) `-0.88 ms` within spread (`9.30` vs `10.18 ms`) — all `<= +0.15 ms`.
  - Official combined `mise run bench:gate` (`rob1` CPU + `gpc21` RTX 3080 Ti): `render-tiered` `within` `2.67 / 4.08 ms`, `render-gate` `4.85 / 7.22 ms`, `render-gate-crush` `within` `8.86 / 13.57 ms` (all p99 `<= 16.67 ms`).
  - Low-contention `gpc21` `render_bench --detail full` paired A/B (`load 5.56–12.12`): Round 1 Fix1 `frame 7.52 / 11.83 ms`, `pose p99 +0.06 ms`; Round 2 Fix1 `frame 8.42 / 12.16 ms`, `pose p99 -0.33 ms` (both `<= 16.67 ms` and `<= +0.15 ms`).
- Full detail on rob1 (`render-gate-full`, `4d9b2b97` against main at `c0e5803a`, two runs each): the processor's frame p99 17.58 against 17.62 ms, spread between runs of one build 0.81 ms; pose p99 13.57 against 14.11 ms, spread 1.65 ms. The reactions cost nothing that can be told from the noise. The bound of 16.67 ms set beforehand for the judged frame p99 is missed, at 18.69 ms (p50 13.37), and it is not theirs: main alone measures 17.62 ms. The game draws this scene in tiers, whose gates have limits; at full detail it only reports.

## Harvest
- [x] learning: Keep large inactive structs off `pose_standing`'s stack (`L-Q6YLI5KWYQJF77DR` extension) — per-frame `Limbs` scratch storage and outlined cold helpers eliminate the 352-byte zero-struct copy on inactive Tier-1/2 agents.
- [x] learning: Two-handed rig detection should use `poses::carries` + `poses::carries_branch` on `parry.limb` (matching `dev/fit_arms/spec.pmr#is_two_handed_parry_rig`) rather than scanning blow `off_arm` motion, and route two-handed weapon/check recoil through the branching carrier to preserve 0.0 mm hand-to-haft grip.
- [x] learning: Right-arm weapon recoil under `poses::Spin.of` (`+x` left, `+z` forward) must rotate outward (`-yaw`) so long shafts clear the 1P camera eye (`>= 95.7 mm`) instead of swinging across the centerline.
- [x] learning: `render_bench.json` is a fightless `Army` feed (`reactions: off`); performance verification of battle reactions requires reaction-enabled `render_gate` / `render_gate_crush` (`reactions: on`) and quiet-CPU `mise run bench:gate --compare` on `rob1.lan` when `gpc21` has concurrent build load.
- [x] decision: a body reacts only to a blow that is fresh and that it was drawn to show
- [x] backlog: small rests of when bodies react

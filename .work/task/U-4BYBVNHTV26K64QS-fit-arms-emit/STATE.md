---
phase: finalize
parent: U-L5JVO24JSLOH7FUS
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Pure-Pomar dev/fit_arms/emit.pmr emits valid poses.json and bodies.json (with detached like-rigs matching core weapon_guards parry inheritance, symmetric core-f32 waist_y torso/hips reclassification, zero-turn precision preservation, and in-memory core-reader pre-write validation via bodies::Bodies.read and poses::Poses.read) with zero checker, OS filesystem commit, or C-helper dependencies
  - Automated pure-Pomar in-memory tests in dev/fit_arms/emit_test.pmr (zero temp-dir/write/remove filesystem mutations, every individual debug test <= 3s) prove zero-turn identity, full-turn emission across all 4 rig families, detached like-rig parry inheritance + core-reader pre-write validation, invalid-output rejection, and the core-f32 waist_y 20 mm boundary (e.g. 0.81999997 vs 0.84)
  - Cross-OS pomar check (linux/macos/windows --deny-warnings), ./toolchain/check-line-starts.sh, reuse lint, and mise run check all pass with zero changes outside dev/fit_arms/
---

# task/fit-arms-emit

## Purpose
Layer the pure-Pomar JSON emitter and in-memory core-reader validator (`dev/fit_arms/emit.pmr`) cleanly on top of `task/fit-arms-foundation` (`U-P4MSIZDI7FMGO55K`) and `task/fit-arms-solver` (`U-WS2XRFHPKQ5AKWWZ`), isolating JSON emission from the post-fit drift/melee checker (`U-6PNXODFDCMQSQFLQ`) and cross-platform atomic filesystem I/O and CLI (`U-C3BQ5M7AICXEEFR6`).

## Scope
In:
- `dev/fit_arms/emit.pmr`: pure in-memory emitters and pre-write validators (`emit_poses_json` with detached non-turning `"like"` rigs matching `core/shapes/poses.pmr:298-317` `weapon_guards` parry inheritance and unrounded precision preservation for untouched zero-turn rows; `emit_bodies_json` with symmetric `waist_y` torso/hips/skirt/cape tagging normalized to core `f32` precision; `validate_prepared_pair` and `PreparedOutputs.prepare_fit_outputs` validating emitted pairs via `reader::Reader.open`, `bodies::Bodies.read`, and `poses::Poses.read`).
- `dev/fit_arms/emit_test.pmr`: fast pure-Pomar in-memory tests (`<= 3 s` each, zero temp-dir/write/remove I/O) covering zero-turn precision, all 4 rig families, detached `like`-rig parry inheritance, core-reader pre-write rejection, and core-`f32` waist classification boundary.
Out: Post-fit drift & melee/tuning parity checker (`check.pmr`, split to sibling `U-6PNXODFDCMQSQFLQ`); OS-split filesystem helpers (`fs*.{pmr,c}`), path canonicalization, atomic multi-file commit/rollback (`io.pmr`), and the `fit-arms` CLI (`main.pmr`) (sibling `U-C3BQ5M7AICXEEFR6`); editing shipped `content/render/*.json`, filming clips, changing battle rules.

## Context & constraints
- Rescoped from `task/fit-arms-emit-and-check` (`65d55409`) after `astra` Verification Pass 1 confirmed all 7 Round 1 findings fixed and `emit.pmr` had 0 High / 0 Medium findings (only a Low `f64`-vs-`f32` waist classification precision mismatch, addressed directly here), while 2 Medium findings remained exclusively in `check.pmr`'s melee/tuning parity layer (split to `U-6PNXODFDCMQSQFLQ`).
- Zero files touched outside `dev/fit_arms/`.

## Next
Finalize and close `U-4BYBVNHTV26K64QS`, push `main`, clean up the `fit-arms-emit` worktree/branch, and advance sibling `U-6PNXODFDCMQSQFLQ` (`task/fit-arms-check`).

## Evidence
- **Commits:** `64040dcf` (pure-Pomar `dev/fit_arms/emit.pmr` 926 lines + pure in-memory `dev/fit_arms/emit_test.pmr` 2,681 lines with core-`f32` waist classification), `6507fcca` (Fix Round 1: reject forward `"like"` rig references and `"without"` arrays exceeding `poses::LIMBS_MOST`), merged `--no-ff` onto `main` at `f8c5b7ff`. Zero files modified outside `dev/fit_arms/`; zero filesystem mutations (`mkdir`/`write_text`/`write_bytes`/`remove`/`rename`) in emitter or tests.
- **Independent review (`astra`):** Verification Pass 1 (`horse-and-sword.fit-arms-emit-review.01MAZNJ7HNJZW100T86PZ8HS8N.8.md`) returned `Verdict: APPROVE` (0 High, 0 Medium, 0 Low).
- **Post-merge verification on `f8c5b7ff`:**
  - `pomar test dev -v --deny-warnings --timeout 3s`: `57 passed, 0 failed` (17 `emit_test.pmr` tests, slowest emit test `1.827s`, slowest dev test `2.386s`, all `<= 3s`).
  - Cross-OS `pomar check . --os {linux,macos,windows} --deny-warnings`: exit 0 (`321`/`321`/`318` modules).
  - `pomar fmt --check .`, `./toolchain/check-line-starts.sh`, `reuse lint --quiet`, `dp check`: exit 0.
  - `mise run check`: exit 0 (`195.71s`, all static and record checks passed).

## Harvest
<!-- No new durable records needed; pure emitter patterns follow existing core reader/poses conventions. -->

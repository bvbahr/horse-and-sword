---
phase: finalize
parent: U-52SSQNBTD6VKASUS
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - 'core/battle/forms.pmr splits mounted kinds into 2-DOF frames: Form.mounted, Form.seat (horizontal rider mount offset), Form.still_core_m, and Form.still_arm_m keep limb < 0 solids (horse and unparented saddle/banner blocks) in the horse-heading frame and limb >= 0 solids/shafts/edges in the rider-facing frame with only vertical mount.offset.y baked in; agent-origin bounds (Form.core_m, Form.far_m, widest_m, farthest_m, blow_reach_m) and per-span Span.far_m / Forms.span_far_m soundly include seat radius under L-SAG26UYNULBIZRSI while BAKE_BYTES_MOST <= 16 MiB holds'
  - core/battle/contact.pmr extends Stand (with Stand.foot, Stand.of, Stand.aligned helpers) and seen_horse_by so mounted defenders transform stills in the horse frame and moveds+shafts in the rider frame while unmounted footmen keep the exact zero-overhead single loop; overlaps_start uses start-of-tick (-went_x, -went_z) offsets matching follow(step=0) bit-for-bit; sooner breaks exact (when, along) ties deterministically by who < best.who; core/battle/reach.pmr uses Stand.aligned (and horse_seen for mounted targets if queried) preserving drawn-reach validation parity
  - 'Unit and proof tests in core/battle/{forms,contact,reach}_test.pmr and client/pose_test.pmr prove: >= 2,000 randomized and adversarial 2-DOF mounted (+/-60 deg rider yaw, moving horse/rider, turning-in-place seat motion, non-zero went overlaps_start, exact (when, along) tie-break order independence, wide-field coordinates) contact::touch and contact::overlaps_start cases with 0 mismatches against un-pruned brute force; Span.far_m soundness across all shipped forms/blows/ticks; and client/pose_test.pmr removes pivot_relative_origin / 84.5 mm seat-lever exceptions and proves true same-origin <= 5.0 mm agreement across every form and pose (including synthetic full-lean horse_standard)'
  - Zero content/ edits; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint, dp check, bit-identical mise run net:hash (0x34a5b8fbf1cdd8de), and mise run save:resume all pass
---

# task/contact-2dof-and-bounds

## Purpose
Upgrade `core/battle/{forms,contact,reach}.pmr` to exact 2-DOF mounted horse-heading + rider-facing frames (`Form.seat` + `stills`/`moveds` split) with tight per-span `Span.far_m` bounds, fix start-of-tick `-went` motion in `overlaps_start` and deterministic `who < best.who` tie-breaking in `sooner`, and eliminate the 1-DOF `pivot_relative_origin` / `84.5 mm` seat-lever workaround in `client/pose_test.pmr`.

## Scope
In: `core/battle/{forms,contact,reach}.pmr`, `core/battle/{forms,contact,reach}_test.pmr`, and 2-DOF same-origin proof updates in `client/pose_test.pmr` (mid-file `L2640-3800` only; do not touch the tail of `client/pose_test.pmr`).
Out: `core/battle/{strikes,world,runner,session,sim}.pmr` (Tasks 3–4); `core/net/` (Task 5); `client/glide.pmr` (Slot 1 `U-QXY6QBTMGTFNAXWR`); `client/{stops,parry,served,pose}.pmr` (Task 6); any `content/` edits.

## Context & constraints
- Task 1 of `slice/s-contact-hits` (`U-52SSQNBTD6VKASUS`); design report at `/scratch/agent1/horse-and-sword/scratch/s-contact-hits-plan/REPORT.md` (§1.3, §2.2, §3.2).
- On mounted kinds (`kind.mounts.len() > 1`), all `limb < 0` blocks (`form.stills`: horse blocks + unparented rider saddle/leg/banner blocks) ride on the horse-heading frame with full `mount.offset` baked in, while all `limb >= 0` blocks (`form.moveds`), `form.shafts`, and `form.spans`/`edges` ride on the rider-facing frame at `(horse_x, horse_y) + R_y(horse_heading) * form.seat` with only vertical `(0, mount.offset.y, 0)` baked in.
- Zero footman overhead: when `not form.mounted`, `contact::follow` and `contact::overlaps_start` keep the existing single `0..stills+moveds` loop.
- Obeys `L-SAG26UYNULBIZRSI`, `L-NJCR3ADE2KWHCG3O`, `L-UIQMKCKPG6YEG36L`, `L-PYHS3RO4WOLFFFI2`, `L-MFJOWMT6VETCYCFU`, `D-ENMXGY6ZVKDLQPSP`.


## Next


## Evidence
- Implemented 2-DOF mounted `Form.seat` + `stills`/`moveds` split, tight per-span `Span.far_m` / `Forms.span_far_m` bounds, `Stand` separate-seat wide-field subtraction (`seen_by` / `seen_horse_by`), `overlaps_start` start-of-tick `-went` offsets, deterministic `sooner` `who < best.who` tie-break, `reach.pmr` `Stand.aligned` rounding parity, `bake_bytes_needed` `Array[Form]` accounting, and same-origin `client/pose_test.pmr` proofs across commits `16408216` + `af457e12`, merged `--no-ff` into `main` at `b2f2f3f4`.
- Independent `astra` review (`horse-and-sword.contact-2dof-and-bounds-review`): Round 1 returned `CHANGES_REQUESTED` (1H/2M/1L); Fix Round 1 (`af457e12`) resolved all 4 findings; Verification Pass 1 returned **`APPROVE` (0H/0M/0L)**.
- Proofs & gates on merged code (`6080a158` → `b2f2f3f4`): `forms_test` 11/11, `contact_test` 17/17 (including wide-field `±100,000 m` 2,000-trial 2-DOF fuzz with 0 violations and 0 brute-force mismatches, `steps_against` unequal-step seeded-best assertions), `reach_test` 9/9, `pose_test` 32/32 (true same-origin `<= 5.0 mm` without `pivot_relative_origin` / `84.5 mm` workaround), `mise run check` PASS, cross-OS `linux/macos/windows` `--deny-warnings` PASS, bit-identical `mise run net:hash` (`0x34a5b8fbf1cdd8de` 1t==4t), `mise run save:resume` 4/4 PASS, zero `content/` edits.

## Harvest
- [x] learning: Keep `Stand` seat offsets separate from agent origins so wide-field contact frames subtract origins first (`L-S6J4ZZFS5XLTAQFI`)
- [x] learning: Reach query `Stand` frames must match `farthest_box_z_bound` rounding order and `bake_bytes_needed` must include `Form` array bytes (`L-3CQYTIGH7DLIUSIV`)

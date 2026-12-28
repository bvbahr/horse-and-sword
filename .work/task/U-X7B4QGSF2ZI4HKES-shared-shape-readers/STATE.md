---
phase: finalize
parent: U-TZCXE3DR6OJFWGIB
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - core/shapes/bodies.pmr, core/shapes/poses.pmr, and core/shapes/units.pmr provide the single pure shape-schema types and strict JSON readers (optional digest::Digest hashing, LIMBS_MOST = 10, like+without inherited guard/parry validation per L-ZYXE7VKDL2AMKPT2, parry.limb/carries_branch/arm_of, through, optional guards_with, and cross-document weapon/shield-to-rig checks) with zero client/SDL/OpenGL/face/corpse/palette deps and zero circular dep on core/battle/content.pmr
  - client/bodies.pmr, client/poses.pmr, and client/units.pmr delegate all JSON parsing and shared schema validation to core/shapes/*, retaining only client-only checks (look tiers/coats, faces groups, surface_code, corpses far_of) and battle_view::Fight animation sampling, with zero duplicated shape parsers
  - Cross-OS pomar check (linux/macos/windows), ./toolchain/check-line-starts.sh, mise run check, check:traps, net:hash (1T and 4T unchanged), save:resume, and smoke all pass
---

# task/shared-shape-readers

## Purpose
Extract the pure shape-schema data types and strict JSON readers for `bodies.json`, `poses.json`, and `units.json` into `core/shapes/` so `client/{bodies,poses,units}.pmr`, `core/battle/forms.pmr`, and offline tools share one parser with zero schema drift.

## Scope
In:
- `core/shapes/bodies.pmr`, `core/shapes/poses.pmr`, `core/shapes/units.pmr` (plus dedicated unit tests `core/shapes/*_test.pmr`): pure schema types, strict `reader::Reader` / `Reader.load_hashed` loaders, cross-document validation (`bodies` <-> `poses` <-> `units`, including `LIMBS_MOST = 10`, `like`+`without` inherited guard/parry checks per `L-ZYXE7VKDL2AMKPT2`, `parry.limb`/`carries_branch`/`arm_of`, `through`, optional `guards_with`, and weapon/shield-to-rig checks), and pure pose helpers (`Spin.of`, `on_strike`, `blend`, `guards_by`, `parry_limb`, `strikes`, `rig_of`, `unstruck`, `unshielded`, `shift_most`).
- `client/bodies.pmr`, `client/poses.pmr`, `client/units.pmr` (and client import/type updates as needed): delegate all JSON reading and shared schema validation to `core/shapes/*`, layering only client-only checks (`look::Look` tiers/coats, `faces::Faces` face groups, `surface_code`, `corpses::Corpses` `far_of`) and `battle_view::Fight` animation sampling.
Out: `core/battle/forms.pmr`, `core/battle/contact.pmr`, hashing render shapes into `Content.digest`, and client-vs-sim contact agreement tests (child task `U-5B3A6BLC23677VOT`); any battle rule, save format, or content JSON changes.

## Context & constraints
- First vertical child of `U-TZCXE3DR6OJFWGIB` (`slice/s-contact-shapes`, M2 `PLAN.md` Step `5l`), and also unblocks `slice/s-body-turns` Step 2 (`task/body-turns-arm-fitter` in Pomar).
- Must have an acyclic dependency graph: `core/content/{reader,digest}` -> `core/shapes/bodies` -> `core/shapes/poses` (with `core/battle/melee`) -> `core/shapes/units` (taking pure troop/carried views, zero circular dependency on `core/battle/content.pmr`, zero SDL/OpenGL/face/corpse/palette deps).
- Watch Pomar UFCS method-shadowing hazard when free functions share names across imported modules.
- Existing client behavior, battle verdicts, and `net:hash` must remain bit-for-bit unchanged.

## Next
Finalized and ready to close after post-merge verification passed on `db03c237`.

## Evidence
- Commits `c5ca4357` (extract `core/shapes/{bodies,poses,units}{,_test}.pmr`) and `792bfbcc` (thin `client/{bodies,poses,units}.pmr` + 27 callers + 5 moved `.work/` `#symbol` refs), merged `--no-ff` onto `main` at `db03c237`.
- Independent `astra` Round 1 review (`openai-codex/gpt-6.3-astra`, pane `%88`): `VERDICT: APPROVE` (0 High, 0 Medium, 1 Low CRLF fixture finding recorded in `B-G6Y2D324XHD3KM2Y`).
- Post-merge verification on `main` (`db03c237`, log `gpc21:/scratch/agent1/horse-and-sword/scratch/m2-drive/postmerge-shared-shape-readers.log`):
  - Cross-OS `pomar check . --os linux/macos/windows --deny-warnings`: exit 0.
  - `./toolchain/check-line-starts.sh` and `reuse lint --quiet`: exit 0.
  - `mise run check`: exit 0 (`dp check` `ok (1 root)`; `core` 367/367, `client` 270/270, `server` 2/2, `dev` 3/3, `bench/trials` 2/2, `bench/runner` 3/3, `bench/save-resume` 4/4).
  - `mise run check:traps`: exit 0 (`core` 367/367 debug with memory traps).
  - `mise run net:hash`: exit 0 (1T == 4T exact; tick 3600 `0x556aa9448a79741c`, `ai 0x9b34fba64ea0ecc`, unchanged).
  - `mise run save:resume`: exit 0 (all 4 scenarios 300/300 ticks exact, identical final save bytes).
  - `mise run smoke`: exit 0 (`163.03s`, all scenarios + `smoke-resume`).

## Harvest
- [x] learning: Preserve JSON record ordering when a pure reader scatters into canonical order so post-load client diagnostics match file indices — `L-DNKQECVPZJ576IG5`
- [x] backlog: Make `poses_test` through-bend fixture CRLF-safe (`astra` Low finding) — `B-G6Y2D324XHD3KM2Y`
- [x] process: Task briefs that relocate `#symbol`-referenced declarations out of existing modules should note upfront whether the worker may atomically repoint affected `.work/` `refs:` lines — dropped (one-line brief habit, no repo process change needed)

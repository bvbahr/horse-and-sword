---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Only the newest blow's verdict is shown in first and third person
  - Crosshair.read checks strokes across UI sizes and names the failing sign and stroke on refusal
---

# task/newest-blow-verdict

## Purpose
Ensure first- and third-person blow feedback only ever shows the verdict of the player's newest released blow (never letting a late verdict from an earlier blow masquerade as the next blow's verdict), and harden `Crosshair.read` so stroke-overlap checks run across all UI sizes and name the failing sign and stroke on refusal.

## Scope
In: `core/net/fighter.pmr` / `client/served.pmr` (tie displayed verdict `Flash` to the newest released blow's id and reset cleanly on embodiment/new release so stale verdicts never show for a newer blow in first or third person, plus verify miss vs pending-verdict handling and regression tests), and `client/crosshair.pmr` (check `hit` and `blocked` strokes against arms/gap at every shipped UI scale, naming the failing sign and stroke index on refusal, plus `client/crosshair_test.pmr`).
Out: redesigning crosshair art or third-person verdict bar visuals (`D-CCUSDF3KVZWTDFSK`, `D-F5DKX2I3LIIYXQX3`), wire protocol changes unless genuinely required, body reactions/sound (`B-VIBGCA6F5CZFJUB4`).

## Context & constraints
- `D-CCUSDF3KVZWTDFSK`: in first person, the player's own blow verdict is shown at the crosshair (red wedges for hit, pale shield for blocked, nothing for miss); third person keeps its bar over the avatar (`D-F5DKX2I3LIIYXQX3`).
- `core/net/fighter.pmr`: `Fighter` already stamps each released blow with its event id (`Awaited.id`) and returns `Ruled.id` in `News.verdicts`; `client/served.pmr#heed` currently unconditionally overwrites `served.ruled` with any arriving verdict without checking whether a newer blow has already been released, and `served::ruling` only hides `served.ruled` while `winding` is true.
- `client/crosshair.pmr#Crosshair.read`: currently validates `under(&hit)` / `under(&blocked)` only at scale `1.0` (`sized_px` rounding at other UI scales can still overlap arms/gap) and prints a generic error naming neither sign nor stroke. Check all supported UI sizes (`client/main.pmr` / `client/options` / UI size module).
- Preserve all existing verdict telemetry (`fought.hit/blocked/missed/early`, `ruled_ns`, `stops.rule`, `judged` log) for every verdict that arrives even when an older blow's late verdict is suppressed from the HUD flash!

### Origin
Promoted from backlog: B-S3YUMHQXR7HPCYRF Tell only the newest blow's verdict and check Crosshair.read strokes

### Why
A verdict arriving while the next blow swings is currently shown as that blow's once it lands (in first and third person), a miss cannot be distinguished from a verdict not yet received, and the stroke check in Crosshair.read checks size 1 only and names neither sign nor stroke.

### Done-when
- Only the newest blow's verdict is shown in first and third person
- Crosshair.read checks strokes across UI sizes and names the failing sign and stroke on refusal

### Notes
Harvested from U-6UJJ33QGIXOEAF2H (task/own-blow-told).


## Next
Finalize and close `U-TZK66A6Z54FORP6Q` after full verification gates on merged `main` (`79b1900`).

## Evidence
- Merged `--no-ff` into `main` at `79b1900` (commits `122f027`, `1f7c31e`, `126ae09`):
  - `Fighter` tracks `newest_blow_id` and originating `agent` on `Awaited`/`Ruled`, preserving pending blows across `embody` so delayed prior-body verdicts still update `fought.*` telemetry, `ruled_ns`, `stops.rule`, and `served.judged`/blow log against `verdict.attacker` without displaying in `served.ruled` (`fate_told` or `mark_results`). `Served.melee` and `embody_avatar` clear `served.ruled`, `tells` enforces `newest_blow > 0 and ruled.blow == newest_blow`, and `Stops.rule` rejects out-of-order older landing ticks.
  - `Crosshair.load`/`read` accepts `options::Config.offered_sizes` (`[1.0, 1.25, 1.5, 1.75, 2.0]`), validates every `hit` and `blocked` stroke using shared draw-time `stroke_box` rounding and empty-box-safe `meets`, and names the failing sign, stroke index, and UI size on refusal; shipped `content/render/crosshair.json` passes untouched across all 5 offered UI sizes.
- Independent `astra` review (`pi` / `openai-codex/gpt-6.3-astra`):
  - Round 1 caught 2 Medium findings (`embodied_at`/clearing `struck` losing genuine new-body hits across delayed takeover snapshots; `Fighter.embody` clearing `awaiting` dropping prior-body telemetry).
  - Fix Round 1 (`126ae09`) resolved both regressions; Verification Pass 1 confirmed Medium 2 resolved and new-body `struck` preserved across both packet orders; the remaining pre-existing lack of `victim` identity on wire `fight::Struck` is out-of-scope wire/save work harvested to `B-3WEHI4LB2KXWV4V3`.
- Full verification gates directly on merged `main` (`79b1900`):
  - `mise run check`: PASS (`dp check` ok, `pomar check . --deny-warnings` 0 errors/0 warnings, `core` 305/305, `client` 215/215, `dev` 3/3, `bench/trials` 2/2, `bench/runner` 3/3, `pomar fmt --check`, `reuse lint`, `shellcheck` clean).
  - `mise run check:traps`: PASS (`core` debug traps 305/305).
  - `mise run net:hash`: PASS (1t/4t agree, bit-identical to baseline `0x9794cfeb499a165c`).
  - `mise run save:resume`: PASS (4 suites × 300/300 ticks bit-identical with byte-identical final saves).
  - `mise run smoke`: PASS on identical tree `126ae09` (all 5 render gates + `smoke-resume`).

## Harvest
- [x] backlog: `B-3WEHI4LB2KXWV4V3` — Carry victim identity on `fight::Struck` so prior-body incoming hits never flash over a new body
- [x] learning: `L-K4ORGQRDSNXFN6FV` — Single-slot client ruling caches must guard verdict tick order and retain awaiting blows across embody
- [x] learning: `L-Z4S765XWFLNDV26Q` — Crosshair pixel-grid checks must validate every offered UI size with empty-box safe overlap

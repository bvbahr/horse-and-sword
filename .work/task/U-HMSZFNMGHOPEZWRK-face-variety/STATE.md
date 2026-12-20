---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - agy
created: 2026-12-20
success_criteria:
  - content/render/faces.json supports arbitrary tile counts (up to 256), named face groups, soft skin/lip/cheek/iris roles, and per-tile hair wrap and hair colour sets, while preserving all 18 weathered warrior tiles pixel-for-pixel.
  - bodies.json binds bodies to explicit validated face_groups, client/pose.pmr resolves pools per body using SplitMix64 hash mixing (resolving B-26H5EQYEHPIMCVJP), and Surface.Hair matches per-agent hair colour and hair_set.
  - Three new non-gruff face families (female, youth boys & girls, and non-gruff male / bard) read cleanly across multiple skin tones and hair colours in both 2D studies and live 3D gritty_lowfi renders without looking gruff, uncanny, or cartoony.
  - All checks pass (mise run check, pomar test client, mise run smoke, Mesa llvmpipe render check), GPU overhead on 1k/5k benchmarks is negligible, and visual review sheet is published on dert.
---

# task/face-variety

## Purpose
Extend the 16x16 face atlas and renderer with an extensible, content-driven face-group architecture and non-gruff face families (female, youth, and non-gruff male / bard), while keeping the existing 18 weathered warrior faces intact and fixing pose seed collision.

## Scope
In:
- Extensible 2D `GL_R8UI` face atlas (`1..256` tiles packed in 16×17 cells) in `content/render/faces.json`, `client/faces.pmr`, `client/render.pmr`, `client/shaders.pmr`.
- Named `face_groups`, per-tile `hair_wrap` (`short|tousled|long|tied`) and `hair_set` (`adult|youthful|elder`), soft natural palette roles (`c` contour, `p` muted lip, `r` soft blush, `e` muted iris), content-driven `iris_palette` and `hair_palettes`.
- Explicit validated `face_groups` per body in `content/render/bodies.json` & `client/bodies.pmr`; `Surface.Hair` (code 16) matched to per-agent hair colour and `hair_set`; SplitMix64 per-agent hash mixing in `client/faces.pmr` & `client/pose.pmr` resolving `B-26H5EQYEHPIMCVJP`.
- 28 new non-gruff 16×16 faces: 8 female (`female`, `civilian_female`), 8 gentle male / bard (`gentle_male`, `bard`, `civilian_male`), 6 youth boys (`youth`, `youth_boy`), 6 youth girls (`youth`, `youth_girl`), preserving all 18 weathered warrior tiles pixel-for-pixel.
- 5 new showcase civilian bodies & kinds (`townswoman`, `bard`, `townsman`, `youth_boy`, `youth_girl`) and 6-angle `face_variety` showcase scenario & camera path.
Out:
- Modifying the 18 existing weathered warrior tiles (`D-C56RD5VX7RJ525IP`) or `baseline` untextured mode.
- Re-binding existing military or civilian bodies (`peddler`, `farmer`, `craftsman`, etc.) until owner reviews direction on the dert sheet.
- Elders, nobles, regional sub-sets, or merging into `main` (stays on `face-variety` pending owner review).

## Context & constraints
- Branched off `art-style-sketches` (`f7e99a4`) in worktree `/scratch/agent2/horse-and-sword/face-variety`.
- `pose::Instance` stays at 60 bytes: `Surface.Face` (0) and `Surface.Hair` (16) pack the CPU-selected `face_tile` (`0..255`) into bits `16..23` of `meta` (which faces and hair never use for `side_u`), so zero vertex-attribute or memory overhead.
- All values live in content (`faces.json`, `bodies.json`) with zero silent fallbacks (`core/content/reader.pmr`).

## Next
Await owner review on dert sheet `face-variety/` for art direction on the female, youth, and non-gruff male / bard faces, whether existing civilians (`farmer`, `craftsman`, `peddler`) should also mix in `gentle_male` faces, and which next groups (elders, nobles, etc.) to add.

## Evidence
- `mise run check` passes (`dp check`, `pomar check . --deny-warnings`, `pomar test core`, `pomar fmt --check`, `reuse lint`, `shellcheck`).
- `mise x -- pomar test client --deny-warnings` passes 6/6 tests (46-tile atlas landmarks & exact preservation of all 18 warrior tiles, youthful non-grey hair invariant, SplitMix64 uniformity and anti-clustering, `Surface.Hair` code 16, all 5 new kinds, `face_variety` scenario, bard cap eye clearance).
- `mise run smoke` and Mesa 25.0.7 `llvmpipe` render check (`--scenario face_variety --style gritty_lowfi --frames 3`) pass cleanly.
- 3D 1080p renders visually inspected and refined (fixed female/youth-girl upper-lid shading, tied-hair framing, youth-boy lip shape, connected bard lute & townsman tankard, balanced 6-man camera) across `gritty_lowfi`, `gritty_sunbreak`, `gritty_dark_iron`, `painted_diorama`, `baseline`, and `gritty_closeup` warrior regression check.
- Matched RTX 3080 Ti GPU benchmarks (`--bench --style gritty_lowfi`, 1080p 4× MSAA, tiered): `gfx_bench_5k` GPU `2.05 / 2.95 ms` (`526 / 220 fps`, parity with `art-style-sketches` `2.05 / 2.92 ms`); `gfx_bench_1k` GPU `1.10 / 1.72 ms` (`845 / 554 fps`).
- Resolved `B-26H5EQYEHPIMCVJP` with SplitMix64 mixing in `client/faces.pmr` and `client/pose.pmr`.

## Harvest
- [ ] decision: Record face-group architecture & non-gruff face family look once owner approves direction on dert sheet.
- [ ] backlog: Decide whether existing civilian bodies (`farmer`, `craftsman`, `peddler`, `beggar`, `thrall`) should draw from `gentle_male` / `female` pools alongside `warrior`.

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 built 2D pixel-art studies (3 passes), extended atlas to 46 tiles with 2D 16x17 GL_R8UI packing, added face_groups, Surface.Hair, SplitMix64 hashing (resolved B-26H5EQYEHPIMCVJP), 5 new folk bodies, and face_variety scenario; verified checks, Mesa/NVIDIA renders, visual polish pass, and 1k/5k GPU parity.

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
- Named `face_groups`, per-tile `hair_wrap` (`short|tousled|long|tied|tonsure|bald`) and `hair_set` (`adult|youthful|elder`), soft natural palette roles (`c` contour, `p` muted lip, `r` soft blush, `e` muted iris), content-driven `iris_palette` and `hair_palettes`.
- Explicit validated `face_groups` per body in `content/render/bodies.json` & `client/bodies.pmr`; `Surface.Hair` (code 16) matched to per-agent hair colour and `hair_set`; SplitMix64 per-agent hash mixing in `client/faces.pmr` & `client/pose.pmr` resolving `B-26H5EQYEHPIMCVJP`.
- 52 new non-gruff 16×16 faces (70 tiles total, preserving all 18 weathered warrior tiles pixel-for-pixel):
  - Round 1: 8 female (`female`, `civilian_female`), 8 gentle male / bard (`gentle_male`, `bard`, `civilian_male`), 6 youth boys (`youth`, `youth_boy`), 6 youth girls (`youth`, `youth_girl`).
  - Round 2 (applying owner feedback from `face-variety/`): removed all lower-cheek/jawline hair pixels (`rows 7..15`) across all female face families and tucked 3D `long` side hair behind cheekbones; toned down `male_young_scribe`'s mouth; gave `male_jolly_innkeeper` 3D `bald` wrap; added 6 `elder_male`, 6 `elder_female`, 4 `noble_male`, 4 `noble_female`, and 4 `clergy_male` (with 3D `tonsure` halo).
- 12 showcase folk/elder/noble/clergy bodies & kinds (`townswoman` with reshaped back bun, `townswoman_kerchief`, `townswoman_wimple`, `bard`, `townsman`, `youth_boy`, `youth_girl`, `elder_man`, `elder_woman`, `noble_lord`, `noble_lady`, `monk`), mixed `["gentle_male", "warrior"]` pools on existing `farmer`, `craftsman`, and `peddler` (keeping `beggar`, `thrall`, and soldiers on `warrior`), and 8-angle `face_variety` showcase scenario & camera path.
Out:
- Modifying the 18 existing weathered warrior tiles (`D-C56RD5VX7RJ525IP`) or `baseline` untextured mode.
- Expanding the atlas past 256 tiles (70/256 used, 186 slots free; deferred to Harvest backlog until roster approaches ~200+ tiles).
- Regional sub-sets or merging into `main` (stays on `face-variety` pending Round 2 owner sign-off).

## Context & constraints
- Branched off `art-style-sketches` (`f7e99a4`) in worktree `/scratch/agent2/horse-and-sword/face-variety`.
- `pose::Instance` stays at 60 bytes: `Surface.Face` (0) and `Surface.Hair` (16) pack the CPU-selected `face_tile` (`0..255`) into bits `16..23` of `meta` (which faces and hair never use for `side_u`), so zero vertex-attribute or memory overhead.
- All values live in content (`faces.json`, `bodies.json`) with zero silent fallbacks (`core/content/reader.pmr`).

## Next
Await owner review on Round 2 dert sheet `face-variety-r2/` covering the sideburn-free female faces & medieval headwear (`kerchief`, `wimple`), toned-down scribe mouth, elders (`elder_male`/`elder_female`), nobles (`noble_lord`/`noble_lady`), and tonsured clergy (`monk`), then record the decision and finalize `U-HMSZFNMGHOPEZWRK` or apply any final polish.

## Evidence
- `mise run check` passes (`dp check`, `pomar check . --deny-warnings`, `pomar test core`, `pomar fmt --check`, `reuse lint`, `shellcheck`).
- `mise x -- pomar test client --deny-warnings` passes 6/6 tests (70-tile atlas landmarks & exact preservation of all 18 warrior tiles, zero `b`/`t` hair pixels on rows `7..15` across all `female`/`youth_girl`/`elder_female`/`noble_female` tiles, youthful non-grey hair & elder grey-white hair invariants, `tonsure` wrap on `clergy_male`, mixed `["gentle_male", "warrior"]` on `farmer`/`craftsman`/`peddler`, SplitMix64 uniformity and anti-clustering, `Surface.Hair` code 16, all 33 bodies/kinds, 8-angle `face_variety` scenario, and eye clearance `bottom >= 0.19` on all headwear including kerchief, wimple, elder shawl, noble cap, and noble lady veil/circlet).
- `mise run smoke` and Mesa 25.0.7 `llvmpipe` render check (`--scenario face_variety --style gritty_lowfi --frames 3`) pass cleanly.
- 3D 1080p renders visually inspected across all 8 angles of `face_variety` (`gritty_lowfi` and `gritty_sunbreak`) plus `cloth_and_folk` (`gritty_lowfi`), and polished (monk wool habit without burlap patches, clearer 3D tonsure halo, tighter noble lady circlet/veil, slimmer noble lord brass mantle chain/clasps, 2D atlas symmetry typos fixed).
- Matched RTX 3080 Ti GPU benchmark (`--bench --style gritty_lowfi`, 1080p 4× MSAA, tiered, warm-P0): `gfx_bench_5k` GPU `1.99 / 2.83 ms` (`533 / 351 fps`, parity with Round 1 `2.05 / 2.95 ms` and `art-style-sketches` `2.05 / 2.92 ms`).
- Resolved `B-26H5EQYEHPIMCVJP` with SplitMix64 mixing in `client/faces.pmr` and `client/pose.pmr`.

## Harvest
- [ ] decision: Record face-group architecture & non-gruff/elder/noble/clergy face look once owner approves Round 2 dert sheet.
- [ ] backlog: Expand face atlas capacity past 256 tiles (e.g. `16-bit` tile index or packed per-group texture slices) if the face roster ever grows near ~200+ tiles (currently 70 / 256 used).

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 built 2D pixel-art studies (3 passes), extended atlas to 46 tiles with 2D 16x17 GL_R8UI packing, added face_groups, Surface.Hair, SplitMix64 hashing (resolved B-26H5EQYEHPIMCVJP), 5 new folk bodies, and face_variety scenario; verified checks, Mesa/NVIDIA renders, visual polish pass, and 1k/5k GPU parity.
- 2026-12-20 Round 2 (from owner answers on face-variety/): stripped lower-cheek/jawline hair across all female face families and tucked 3D long side hair behind cheekbones, reshaped townswoman back hair into a neat bun, calmed male_young_scribe's mouth, added HairWrap.Tonsure and HairWrap.Bald, expanded atlas to 70 tiles (+6 elder_male, +6 elder_female, +4 noble_male, +4 noble_female, +4 clergy_male), added 7 folk/headwear/elder/noble/clergy bodies (townswoman_kerchief, townswoman_wimple, elder_man, elder_woman, noble_lord, noble_lady, monk), mixed gentle_male+warrior on farmer/craftsman/peddler, expanded face_variety to 8 angles, and verified tests, Mesa/GPU renders, and 5k GPU parity (1.99/2.83 ms).

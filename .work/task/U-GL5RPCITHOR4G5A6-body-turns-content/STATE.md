---
phase: finalize
parent: U-L5JVO24JSLOH7FUS
owner:
  - BR; agy lead
created: 2026-12-29
success_criteria:
  - Tracked turn specs dev/fit_arms/specs/{sword,spear,bare_sword,lance}.json encode the owner's choices (strength=1.0, guard_strength=0.5, use_hips=true on foot rigs and false on lance) and fit content/render/poses.json + content/render/bodies.json via fit-arms fit --write-bodies for all 4 rigs (12 bodies) while keeping both_hands, bearer_sword, and bearer_lance unturned (<= 0.01 mm / <= 0.01 deg drift vs pre-turn main ba47a699)
  - dev/fit_arms/emit.pmr writes lies_as='cape' when tagging an idle='cape' block without lies_as, all 11 turned bodies with capes carry lies_as='cape' and map to corpse part 'cape' (covered by tests in dev/fit_arms/emit_test.pmr and client/corpses_test.pmr)
  - Visual mends in content/render/bodies.json resolve the mail-hood/collar notch, collar corner over chin in full thrust, skirt corner through belt in right guard/turns, and rider seated-skirt clearance, verified with close-up rendered screenshots across sword, spear, bare_sword (including blade-parry guards), and lance
  - core/net/testdata/sideways/render/poses.json and dev/fit_arms test suite stay green (retaining unturned-baseline and like-detachment coverage via compact dev/fit_arms/testdata/base_poses.json plus a shipped-content check against dev/fit_arms/specs/*.json), and mise run check, fit-arms check vs ba47a699, net:hash (battle sim unchanged; expected render digest update), save:resume, smoke, and comrade-beside / own-body contact measurements all pass
  - Independent astra review passes (0 High / 0 Medium); branch stays unmerged until owner approves before/after clips on an astra-endorsed dert review sheet
---

# task/body-turns-content

## Purpose
Land the turned body poses, tracked fit-arms specs, body limb/cape tags, and visual mends across all four M2 turning rigs (`sword`, `spear`, `bare_sword`, `lance`) so the owner can judge the finished blows and guards as clips before M2 playtesting (`slice/s-body-turns` Steps 4–7).

## Scope
In:
- Tracked specs `dev/fit_arms/specs/{sword,spear,bare_sword,lance}.json` (`strength = 1.0`, `guard_strength = 0.5`, `use_hips = true` on foot rigs and `false` on `lance`, matching `DESIGN.md` and the owner's `drive-calls/2026-12-25m-turning-body` choices).
- Fitting `content/render/poses.json` and `content/render/bodies.json` through `fit-arms fit --write-bodies` across all 4 rigs (12 turned bodies), detaching `bearer_sword` and `bearer_lance` unturned and leaving `both_hands` unturned.
- Updating `dev/fit_arms/emit.pmr` (and `dev/fit_arms/check.pmr` parity + tests in `emit_test.pmr`, `check_test.pmr`, `client/corpses_test.pmr`) so tagging an `idle == "cape"` block without `lies_as` writes `"lies_as": "cape"` and all 11 turned caped bodies map to corpse part `"cape"`.
- In-place visual mends in `content/render/bodies.json` for the `DESIGN.md` "Looks to mend" items (mail-hood/collar notch, collar corner over chin in full thrust, skirt corner through belt in right guard/turns) plus checking and resolving rider seated-skirt clearance at full turn, verified by close-up screenshots across all 4 rigs (including `bare_sword` blade-parry guards).
- Keeping `core/net/testdata/sideways/render/poses.json` (whose `bodies.json` is a symlink to `content/render/bodies.json`) and the `dev/fit_arms` test suite green (preserving unturned-baseline and `"like"`-detachment coverage via compact `dev/fit_arms/testdata/base_poses.json` + in-memory stripped `bodies.json`, plus a shipped-content drift check against `dev/fit_arms/specs/*.json`).
- Re-measuring comrade-beside and own-body contact numbers on the final poses (`DESIGN.md` "(again)" figures) and verifying `client/pose.pmr:2045` rearing-rider comment accuracy.

Out:
- Turning `both_hands` guards or standard bearers (`bearer_sword`, `bearer_lance`).
- Changing combat rules, reach, timing, or which guard stops which blow (battle sim hash must stay unchanged).
- Merging to `main` before owner approval on an independently reviewed dert review sheet (owner-only art/look gate).

## Context & constraints
- Prerequisite Steps 1–3 (`task/body-turns-groundwork` `a82c3bf8`, `task/fit-arms-cli` `7ce6e6d0`, Step 3 fallen `2f35683`, and `task/sideways-slashes` `7faed0e2`) are all on `main` (`ba47a699`).
- `weapon-lengths-enable` (`d341a8ea`) only touches `content/render/units.json`, so there is no merge conflict with `content/render/{bodies,poses}.json`.
- `dev/fit_arms/fitter.pmr` applies `hand_back` and shield `ride_yaw` additively onto base poses, so fitting must run once from the pre-turn baseline (`ba47a699` / `dev/fit_arms/testdata/base_poses.json`), never iteratively on already-turned poses.
- Preserve block counts and indices in `content/render/bodies.json` (adjust existing collar/skirt/belt blocks in place) so `fit-arms check` against `ba47a699` and `check_test.pmr` block-index helpers remain intact.
- Relevant durable records: `D-KL6F76ZSPTU6PUUV`, `D-T35VGH4NM46SFMPL`, `D-Q5PD33QU5E6QN6YP`, `D-ENMXGY6ZVKDLQPSP`, `D-LNZ4VMVM7D3GNOV5`, `D-HOOPSH2WKQNBULBC`, `D-2SOAG5C5F64A75TA`, `L-YXW7URKPW652WP5L`, `L-KZF5JD25AWK3BWXF`, `L-A7GTHJXKVVCEZZMC`, `L-ZYXE7VKDL2AMKPT2`, `L-I4XRN336TI6FNGIL`, `L-O2NXIHSLQ7GMAQW4`, `L-JI7UFG3OVUNCVU6V`, `L-5REH3S6WUC66HPSC`.

## Next
Finalizing and closing `U-GL5RPCITHOR4G5A6` and parent `U-L5JVO24JSLOH7FUS` after owner approval (`merge`) and green post-merge gates on `3af82f3d`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Branch body-turns-content (300de4c0, pushed to origin/body-turns-content, unmerged): 4 tracked specs (strength=1.0, guard_strength=0.5, use_hips=true on sword/spear/bare_sword and false on lance), 12 turned bodies fitted from ba47a699 with in-place collar/hood/waist/rider-skirt mends, 11 caped bodies with lies_as=cape (client/corpses_test.pmr 3/3 PASS), both_hands/bearer_sword/bearer_lance untouched (0.00 mm / 0.00 deg). fit-arms check --spec-dir PASS (101/101), dev/fit_arms tests 95/95 PASS, cross-OS check (linux/macos/windows) + pomar fmt PASS, mise run check (225.66 s), net:hash bit-identical to main (tick 3600 alive 3477 hash 0x556aa9448a79741c ai 0x9b34fba64ea0ecc), save:resume (28.70 s), smoke (293.66 s), reuse lint, dp check all PASS. rob1 bench:gate --compare frame (5,000 agents, limits 16.67 / 33.3 ms): render-tiered 3.49/5.12 vs 3.51/5.14 ms, render-gate-follow 6.12/15.83 vs 6.20/14.94 ms (49,327 vs 48,495 blocks), render-gate-crush 13.70/18.97 vs 12.74/17.59 ms (76,016 vs 75,984 blocks; pose +0.85/+1.31 ms). Independent astra code review APPROVE (0H/0M/1L FIFO in load_spec_dir, recorded in Harvest); 13 before/after clips and close-ups + astra-endorsed sheet published at drive-calls/2026-12-29-body-turns/body-turns.ask.json (logs: gpc21:/scratch/agent1/horse-and-sword/scratch/U-GL5RPCITHOR4G5A6-coder/logs/{final_gates.txt,contacts_before_after.txt}, gpc21:/scratch/agent1/horse-and-sword/scratch/m2-drive/{body-turns-bench-frame.log,body-turns-lead-checks.log}).
- Owner approved `merge-body-turns: merge` on `drive-calls/2026-12-29-body-turns/body-turns.ask.json` (2026-12-29T16:46:44Z). Merged `--no-ff` onto `main` at `3af82f3d`. Full post-merge gates passed on `3af82f3d` (`gpc21:/scratch/agent1/horse-and-sword/scratch/m2-drive/post-merge-body-turns.log`): cross-OS `pomar check` (`linux`/`macos`/`windows`), `pomar fmt --check`, `check-line-starts.sh`, `reuse lint`, `dp check`, `mise run check` (`405/275/2/99/2/3/4`), `net:hash` (`1t == 4t == 0x556aa9448a79741c`, `ai 0x9b34fba64ea0ecc`, bit-identical to pre-merge `main`), `save:resume`, and `smoke` (`255.83 s`, PASS).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] backlog: dev/fit_arms/main.pmr#load_spec_dir accepts non-regular non-directory .json entries such as FIFOs that can block os::read_text indefinitely (astra code review Low on 300de4c0) — B-6NOMNCMHTWEPBVBX
- [x] backlog: dev/fit_arms/main.pmr --spec-dir missing-argument error wording polish (coder harvest note on 300de4c0) — B-6NOMNCMHTWEPBVBX

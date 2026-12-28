---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Each of the six gaps in B-CUMQVMB6LIMDOYZB is mended with regression tests or explicitly documented as dropped/unverifiable on Linux with rationale
  - mise run check passes with zero wire or save version bump
---

# task/options-and-save-durability

## Purpose
Close the six small durability and options-screen interaction gaps recorded in `B-CUMQVMB6LIMDOYZB` so multi-client option saves, multi-host saves, mod-rebound Shift keys, and held-mouse options openings all behave cleanly without losing changes or surprising players.

## Scope
In:
1. Serialize `options.json` read-modify-write across concurrent clients with a lock beside `options.json` (like `client/player_key.pmr`).
2. Make `look_share` and `flick_share` optional (`?f32`, like `ui_size`) so `options.json` writes them only when the player explicitly sets them, while keeping backward-compatible loading of existing files.
3. Give lasting battle/host/writer saves per-process partial filenames (`core/save/disk.pmr#Place.apart` + cleanup on failure) so two hosts saving to one path never collide on `${path}.partial`.
4. Prevent mod-rebound Shift keys on `hud` or `options` from firing on Shift+Tab inside the options screen (`client/controls.pmr`, `client/ui/input.pmr`).
5. Prevent a primary mouse button already held when the options screen opens and then moved onto a slider from dragging that slider (`client/ui/options.pmr` / `client/ui/layout.pmr`).
6. Address concurrent-reader rename safety for `options.json` (via the shared lock) and record honestly what Windows open-file rename behavior cannot be executed on this Linux host.
Out: Wire or save format version bumps, UI layout redesign, or running Windows binaries on Linux.

## Context & constraints
- Must honor `D-T4TFBEYAMAZWVY4N`, `D-E43ITKXDJEPB4LEE`, `D-KLPWWUPW4RO6SENQ`, and `L-Z4S765XWFLNDV26Q`.
- Shipped `content/render/controls.json` binds `walk` to `Left Shift` (`SCANCODE_LSHIFT`) — do not reject shipped controls.
- Keep `core/save/writer.pmr` worker thread allocation-free when writing saves (`disk::Place` precomputed on start).

### Origin
Promoted from backlog: B-CUMQVMB6LIMDOYZB Small gaps left in how options and saves are kept

### Why
Small gaps left when the options came to be kept safely. None hurts a player today.

### Done-when
- Each line below is mended or dropped on purpose

### Notes
- Two clients that change an option within the same few milliseconds can lose one's change; client/player_key.pmr has a lock to copy.
- The look and flick shares are written even when the player never picked them, as the interface's size was before. It matters once their defaults change.
- Two hosts that save to one path share its unfinished file (core/save/disk.pmr, `Place.of`).
- Controls changed by a mod that bind the battle HUD or the options to a Shift key would act on Shift with Tab in the options.
- The mouse button held while the options screen opens and then moved onto a slider drags it.
- Whether a rename over a file that another client holds open fails on Windows has not been tried.
- From U-TV7QONJRF4TGHK2V and its review, 2026-12-25.


## Next
Finalize, close, push to origin/main, and remove the `options-and-save-durability` worktree and branch.

## Evidence
- Branch commits `b0d8938..a64ffa0` (Round 1) + `caf0422`, `f2f7195` (Fix Round 1 addressing all 4 `astra` Round 1 findings: read-only legacy load, first-time `.lock` creation race on `OpFailed`, atomic `File.create_new` partial protection, and pre/post-rename failure doc distinction) merged `--no-ff` into `main` at `6f9e485` after `astra` Verification Pass 1 returned `APPROVE` (0 High, 0 Medium, 0 Low).
- All 6 gaps from `B-CUMQVMB6LIMDOYZB` accounted for with dedicated regression tests:
  1. Concurrent `options.json` writes/reads serialized via `client/c/choices.c` + `client/choices.pmr` (`choices_test.pmr`: 9/9 passed including 2-writer 20-round contention, 12×6 barrier cold-start race, and read-only folder legacy/corrupt/unreadable/symlink checks).
  2. Optional `?f32` `look_share` & `flick_share` omitted until picked, backward-compatible load, `controls::fitted` fallback to `1.0` (`choices_test.pmr`, `controls_test.pmr`, `options_test.pmr`).
  3. Exclusive unique `disk::Place.apart` (`PID + atomic counter`, `File.create_new`, post-create discard, zero-alloc `writer.pmr`) (`disk_test.pmr`: 3/3, `writer_test.pmr`: 2/2).
  4. `SCANCODE_LSHIFT`/`SCANCODE_RSHIFT` in `input::KEYS` and load-time refusal on `hud`/`options` while shipped `walk = Left Shift` loads cleanly (`controls_test.pmr`: 4/4).
  5. `Settling { frames, held }` strips held LMB across options opening until release/fresh click (`options_test.pmr`: 6/6).
  6. Windows open-file rename prevented by design via shared/exclusive lock serialization across `Choices.stored` and `Kept.write`; Windows runtime execution tracked honestly in `B-2SIP66DRWMHPXGSL`.
- Post-merge full 5-gate verification PASS on `6f9e485`: `mise run check` (321 core + 226 client + 3 dev + 2 trials + 3 runner + 4 save-resume, `dp check` ok, `reuse lint` ok), `mise run check:traps` PASS, `mise run net:hash` PASS, `mise run save:resume` PASS (4/4), `mise run smoke` PASS (`315.10s`). Zero wire or save format version bumps.

## Harvest
- [x] decision: recorded `D-IKDENXIJMUHXGM4Z` superseding `D-T4TFBEYAMAZWVY4N`
- [x] learning: recorded `L-3VYBH3HVTY6L5URN` (Pomar `std/os` Windows sharing lacks `FILE_SHARE_DELETE` and failed open races return `OpFailed`)
- [x] backlog: recorded `B-2SIP66DRWMHPXGSL` (verify Windows `LockFileEx` and concurrent `options.json` read/rename on a Windows runner)

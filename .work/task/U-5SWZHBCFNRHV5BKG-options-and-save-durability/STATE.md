---
phase: execute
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
Dispatch neon-xhigh coder in worktree `/scratch/agent1/horse-and-sword/options-and-save-durability` to mend the six gaps with unit/regression tests, then run independent `astra` review.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

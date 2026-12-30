---
phase: execute
parent: U-52SSQNBTD6VKASUS
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - core/bytes.pmr adds strict 1-byte bool codecs (put_bools/get_bools rejecting bytes outside 0..1 under both SameContent and EditedContent) and core/save/header.pmr bumps Save VERSION 30 -> 31
  - core/save/battle.pmr serializes landed (1 B) + spent (1 B) for +2 B/agent (131 B/agent exact, verified by independent byte-length assertion in core/save/battle_test.pmr), resets transient contact scratch on load, enforces world::can_hold_spent under SameContent, and reconciles already-spent blows under EditedContent without ever re-arming a blow for a second contact (preserving suppression inside a valid adjusted strike window or cancelling the blow when none exists)
  - core/save/battle_test.pmr proves exact Save v31 byte length, corrupt byte/strike-window rejection, EditedContent timing-shrink reconciliation with post-restore sweep regression confirming zero repeat strike, and 25-tick restore -> advance -> save -> restore lifecycle parity; mise run check, net:hash (0x34a5b8fbf1cdd8de), save:resume (4/4), cross-OS pomar check --deny-warnings --time, fmt, check-line-starts, reuse lint --lines, and dp check all pass
---

# task/contact-save-v31

## Purpose
Deliver `5m` Task 3b under `slice/s-contact-hits` (`U-52SSQNBTD6VKASUS`): persist `World.landed` (1 B) and `World.spent` (1 B) in Save v31 (`+2 B/agent`, 131 B/agent exact) via strict 1-byte bool codecs, enforce `world::can_hold_spent` under `SameContent`, and reconcile already-spent blows under `EditedContent` without ever re-arming a blow for a second contact.

## Scope
In: `core/bytes.pmr`, `core/save/header.pmr`, `core/save/battle.pmr`, `core/save/battle_test.pmr`, plus version-constant test updates in `core/net/fight_test.pmr`, `core/net/room_test.pmr`, and `core/save/host_test.pmr` if needed.
Out: `core/battle/{strikes,runner,sim,world,melee}.pmr` (landed first in prerequisite `U-ABGZPVLRYKNDBM25` `task/strikes-and-runner`), Task 4 combat resolution (`touch_lands`, `foresee_stops`), Tasks 5–7.

## Context & constraints
- Queued immediately after prerequisite `U-ABGZPVLRYKNDBM25` (`task/strikes-and-runner`) lands on `main`.
- Read-only reference branch `strikes-and-world-state` (`c59807c5`) holds the verified 1-byte `put_bools`/`get_bools`, exact 131 B/agent layout, `SameContent` validation, and 25-tick lifecycle test; fixes `astra` VP1's 1 Medium finding at `core/save/battle.pmr:853–857` so `EditedContent` timing shrinkage NEVER clears `spent` while leaving `wind > 0` eligible for a second sweep (either preserve suppression by clamping `wind` into a valid adjusted strike window `1 <= wind < strike` when `strike >= 2`, or cancel the blow `wind = 0, spent = false` when no valid adjusted strike window exists, proved with a post-restore sweep regression).
- Follows `D-ENMXGY6ZVKDLQPSP` (Rule 4 single contact per blow), `L-C2GBSAM7VDN2D43G`, `L-WOHG5J7H6X2YY4HE`, `L-PH7W7YTRVO6ZH7UF`.

## Next
Unblocked (`U-ABGZPVLRYKNDBM25` landed at `46cf04f8`); read-only Save v31 reference branch is pushed at `origin/strikes-and-world-state` (`c59807c5`) so any host can extract cleanly. Also fold in `astra` Low finding from `U-ABGZPVLRYKNDBM25` (`core/battle/world_test.pmr:451-464` seed nonzero `landed`/`spent` before calling `begin_swap`) and fix `core/save/battle.pmr:853-857` `EditedContent` timing-shrink reconciliation so a `spent` blow never re-arms (with post-restore sweep regression). Delete local/remote reference branch `strikes-and-world-state` once this task lands, then advance `5m` (`U-52SSQNBTD6VKASUS`) to Task 4 (`sim-contact-resolution`).

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

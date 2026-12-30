---
phase: finalize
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
Delivered; close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Landed as 17c60a10 (db4043f0, dd56ba43, ed30989e). 131 bytes a soldier, summed apart from the writer (test_a_save_holds_the_contact_and_the_recovery_of_a_blow_in_two_bytes_a_soldier); 12 impossible states refused; the clamped and the called-off blow strike nobody again, and both tests fail on the reference's code; a battle restored at each of 25 ticks equals the one never saved, contact on and off. The core/net tests needed no change.
- Every gate passed on ed30989e and on c75185ed with main in it; net:hash 0x34a5b8fbf1cdd8de; save:resume 4 of 4. An independent Claude review approved it: five lows, no path to a second strike in 51 saves of real battles with 1722 spent blows under five edits.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: D-LNJPTNUS33QTGKEP, with `spent` for soldiers only in it
- [x] learning: L-SFYNECDBUBP6POPY
- [x] backlog: the test gaps of the review; the same fault in `world::retune` and `world::arm` goes into the slice's Task 4

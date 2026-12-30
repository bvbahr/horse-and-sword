---
created: 2026-12-30
---

# B-3V5RTYB2P57CWHWZ Tighten react_tables_test before_tick boundary and non-oldest saturated retirement assertions

## Why
`astra` Round 1 review of `U-2KQYPHRPMFYVIP6X` (`task/reaction-corr-tables`, merged `55632c68`) approved with 0 High / 0 Medium and flagged two Low test-strength gaps in `client/react_tables_test.pmr`:
- `client/react_tables_test.pmr:475-479`: FIFO `pop_pending_blocked_before` test never places a notice at exact `before_tick`, so changing `<` to `<=` could pass while prematurely releasing an ambiguous same-tick Blocked notice.
- `client/react_tables_test.pmr:259-265`: saturated retirement test upgrades tick 100 and immediately evicts it as the oldest entry, so a skipped upgrade would pass the same assertion.

## Done-when
- `client/react_tables_test.pmr` includes a `pending_blocked` notice at exact `before_tick` and asserts `pop_pending_blocked_before` leaves it held.
- `client/react_tables_test.pmr` saturated retirement test upgrades a non-oldest entry and asserts its retained Hit `aim_mask`.

## Notes
Harvested from `U-2KQYPHRPMFYVIP6X` (`task/reaction-corr-tables`, `55632c68`). Low priority; can fold into a future `client/react_tables_test.pmr` touch.

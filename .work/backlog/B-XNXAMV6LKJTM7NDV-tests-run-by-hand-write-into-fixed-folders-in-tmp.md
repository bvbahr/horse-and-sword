---
created: 2026-12-30
---

# B-XNXAMV6LKJTM7NDV Tests run by hand write into fixed folders in /tmp that another user of the host may own

## Why
Without `HAS_OUT`, which `mise run check` sets, tests such as `client/style_test.pmr`, `client/tier_hold_test.pmr` and `client/ui/options_test.pmr` write to `/tmp/style-test`, `/tmp/tier-hold-test` and `/tmp/options-test`. On gpc21 those belong to another user, so `mise x -- pomar test client` fails on three tests at once with nothing wrong in the code, and it reads like a broken merge (2026-12-30).

## Done-when
- `mise x -- pomar test client` passes for a second user of a host, by a folder of the run's own as `client/bodies_test.pmr` makes with its process number, removed at the end

## Notes

---
date: 2026-12-29
read_if:
  - validating a subset of fields from a content JSON file outside core readers
  - parsing battle/tuning.json or render JSON with std/json in dev tools or tests
refs:
  - dev/fit_arms/check.pmr#parse_tick_hz_json
  - core/content/reader.pmr#Reader.open
---

# L-UIE774XGJG5MJK53 Use Reader.open for partial JSON checks because std/json keeps duplicate keys

## Observation
`std/json` retains duplicate keys in an object and returns the last value on lookup, whereas `core/content/reader::Reader.open` rejects duplicate keys before reading fields. Partial validators that only inspect a subset of fields (such as `dev/fit_arms/check.pmr#parse_tick_hz_json` reading `tick_hz` from `battle/tuning.json`) keep core duplicate-key rejection parity by opening through `Reader.open` and omitting `root.finish()` when unrelated keys are allowed.

## Why it matters
Using raw `std/json` in tools or checkers lets a malformed content file with duplicate keys pass validation while the game's core loader refuses it. Opening through `Reader.open` aligns tool checks with core fail-closed semantics until `std/json` itself rejects duplicate object keys by default.

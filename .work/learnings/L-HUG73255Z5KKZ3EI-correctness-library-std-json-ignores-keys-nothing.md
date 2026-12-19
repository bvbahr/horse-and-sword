---
date: 2026-12-19
read_if:
  - you are decoding content with pomar's std/json
refs:
  - core/campaign_content/raw.pmr
---

# L-HUG73255Z5KKZ3EI Correctness (library): std/json ignores keys nothing reads, so the loader checks for them itself

## Observation
A typo in an optional key passes load. In U-YXL6UXBTDOJOZX52 the loader writes the decoded value out again and diffs the keys, which needs no list of keys beside the structs.

## Why it matters
Content validation is a pillar, and the library alone does not give it; the round-trip check does at little cost.

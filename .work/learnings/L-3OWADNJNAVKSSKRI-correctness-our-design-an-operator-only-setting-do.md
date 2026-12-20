---
date: 2026-12-20
read_if:
  - you add a setting to content that a save's digest covers
refs:
  - core/save/header.pmr
---

# L-3OWADNJNAVKSSKRI Correctness (our design): an operator-only setting does not belong under the content digest

## Observation
A content digest that covers every setting makes an operator-only setting, such as how often a host saves, refuse the saves it tunes.

## Why it matters
Such settings belong in the hosting record, which the digest leaves out; the digest stays for what changes the battle.

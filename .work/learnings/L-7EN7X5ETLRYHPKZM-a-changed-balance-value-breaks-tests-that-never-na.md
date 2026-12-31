---
date: 2026-12-31
read_if:
  - you change a value in content/battle or content/campaign
  - you write a test that expects a number of ticks, health or metres
refs:
  - client/skill_readout_test.pmr
  - core/save/host_test.pmr
---

# L-7EN7X5ETLRYHPKZM A changed balance value breaks tests that never name it, so look for the figures it leads to

## Observation
Three numbers changed in `content/battle/skills.json`, and a search for their names found no test. Seven test files and a script expected the ticks that the old numbers led to, and failed or, worse, went on passing while they proved nothing any more.

## Why it matters
A test that takes the expected number from the loaded content goes on testing the rule. One test alone states the figures a player meets, so a change of balance is noticed once and in one place.

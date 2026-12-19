---
phase: initialize
parent: U-XXRNP3EOL6VJ6M6X
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - "The restricted CEL subset the spike implements is written down in the spike's report"
  - "A CEL evaluator and a typed effects vocabulary run in pomar, and bad content is rejected by content validation at load"
  - "A daily tick at the campaign size meets the owner-set size and budget in D-… (pending; sheet question `campaign-target`)"
  - "The rules evaluator meets the owner-set throughput on deb19 on one thread in D-… (pending; sheet question `rules-throughput`)"
  - "Party movement between daily ticks costs at most 2 ms per frame for all parties"
  - "Pomar's lack of a CEL library is recorded as evidence for the evaluation"
  - "Findings are recorded as learnings on the evaluation dimensions (toolchain, friction, FFI, correctness, performance), each attributed to the language, a library or our design"
---

# slice/s-campaign-tick

## Purpose
Show that a campaign daily tick (AI parties pathing on the map, with the effects and events vocabulary and a restricted CEL evaluator evaluating rules) fits a budget, since pomar has no CEL today. It merges the former campaign throughput spike (D-QXUL6AZECWKWIQO5).

## Scope
In: Pathing on a campaign map, rule and effect evaluation, and the daily tick's throughput.
Out: Campaign design (time model, party model) and any scripting beyond CEL.

## Context & constraints
CEL exists only in skelly (TypeScript) and mork (Rust), so pomar needs its own evaluator, and a Rust path would not. That is evidence the evaluation weighs. If the time box is tight, this spike is reduced, not dropped, because the rule vocabulary is a pillar.

## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: the owner sets the campaign size and daily-tick budget (pending)
- [ ] decision: the owner sets the rules evaluator throughput (pending)

## Log
- 2026-12-19 initialized
- 2026-12-19 rescoped slice/s-rules → slice/s-campaign-tick

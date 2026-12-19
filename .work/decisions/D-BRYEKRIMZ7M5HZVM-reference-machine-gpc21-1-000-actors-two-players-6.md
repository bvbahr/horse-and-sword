---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are setting or judging a performance budget, or sizing a battle
refs:
supersedes:
  - D-GNP67C2JXGFGSIK6
---

# D-BRYEKRIMZ7M5HZVM Reference machine gpc21; 1,000 actors, two players, 60 fps

## Context
Owner's kickoff answer `reference-machine`, 2026-12-19, then revised by the owner the same day in chat. The first pick was the owner's laptop turd1, and the owner said in chat on 2026-12-19 that turd1 runs with lower values. The owner moved the reference to gpc21 (the dev host) because agents can run benches there whenever needed. The owner's design target of about 5,000 agents per battle (D-OMKHUH23DAJ3PO62) is separate, and how it relates to the budget is open. gpc21 is shared and loaded, so the bench protocol is pending the owner's input.

## Decision
The reference machine is gpc21. The owner's starting target is 1,000 actors with two players at 60 fps, with a p99 of at least 30 fps. Actual target values are measured and decided on gpc21, by the bench runner that records the host's spec. The laptop turd1 runs with lower values.

## Why
Budgets that agents can measure on demand get measured; a machine they cannot reach would leave budgets unchecked.

## Consequences
Every budget is measured on gpc21, and its load makes a bench protocol (quiet-host rules, repeat counts) necessary; that protocol is not decided yet. The spikes must resolve the relation between the 1,000-actor budget and the 5,000-agent design target.

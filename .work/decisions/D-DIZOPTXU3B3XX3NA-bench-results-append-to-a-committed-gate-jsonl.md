---
status: accepted
date: 2026-12-19
read_if:
  - you change where bench results go, or merge, squash or rebase commits that hold gate records
refs:
  - bench/results/gate.jsonl
  - .gitattributes
---

# D-DIZOPTXU3B3XX3NA Bench results append to a committed gate.jsonl

## Context
The gate runs periodically, not on each merge, on hosts that differ, so each run has to be kept with the commit it measured.

## Decision
Results append to the committed bench/results/gate.jsonl, and raw output stays under /scratch/<user>/horse-and-sword/<hash>/gate/raw. The file merges as a union of lines.

## Why
The trend across commits is the record the periodic gate exists for. Each record cites the commit it ran on.

## Consequences
Integration must keep those commits: merge, never squash or rebase, or a record cites a commit that is gone.

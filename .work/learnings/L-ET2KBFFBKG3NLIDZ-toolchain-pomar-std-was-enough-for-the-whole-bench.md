---
date: 2026-12-19
read_if:
  - you write a tool or script in pomar, or judge whether pomar suffices for tooling
refs:
  - bench/runner/main.pmr
  - core/content/reader.pmr#texts
---

# L-ET2KBFFBKG3NLIDZ Toolchain (pomar): std was enough for the whole bench runner

## Observation
Pomar: std/process, std/json, std/flag and std/os covered the runner (ssh and scp as plain argv, waitfor spawned, content read through the content reader, records written as JSON), so tooling can be pomar. The gaps were small: the reader had no list of texts (added), Output.capture needs two allocators, and a flag set stops at the first positional, so flags go before the host.

## Why it matters
It counts for pomar on the toolchain and friction dimensions of the language gate, and the gaps are the ones to expect when writing the next tool.

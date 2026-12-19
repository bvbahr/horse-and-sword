---
date: 2026-12-19
read_if:
  - you weigh pomar against Rust, or ask pomar upstream for std additions
refs:
  - docs/m0-evaluation.md
---

# L-MHF2K35BZTR73L4Y Friction (library): of the std gaps M0 met, Rust would have closed UDP, flush, swap, tuples, a strict decode and a CEL starting point, but not signals or file-named JSON errors

## Observation
Library, set against Rust's std and common crates (not measured: M0 did not build anything in Rust). Rust's std has UDP sockets, a line-buffered stdout with flush, swap, tuples and a binary heap; serde can refuse unknown keys; CEL crates exist (D-LRKL7YDBLC24CA6T). Those are the gaps behind our UDP shim (L-PQ22PYD7BFSTAY45), the stderr convention (L-GDSGKC43TNDNTCXZ), the hand heap and result structs (L-CLSPHBMBMESCAZSF), the strict reader and key diff (L-LWAZIIKS3D3XNEP3, L-HUG73255Z5KKZ3EI) and the evaluator (L-T6SFZE6KIAQNHZAJ). Rust's std has no signal handling either (L-23CA2RHMCKIAM2L7), and serde_json's errors name a line and column, not the document (L-L7M6IKQHQ7FZMTYG).

## Why it matters
Only the first group counts against pomar in the gate, and all of it is already written and passing. Signals and file-named errors are not a reason to switch, since Rust would need a crate or our own wrapper for them too.

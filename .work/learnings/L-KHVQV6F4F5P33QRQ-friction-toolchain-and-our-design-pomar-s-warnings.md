---
date: 2026-12-19
read_if:
  - you are judging the pomar toolchain's day-to-day friction
refs:
  - mise.toml
---

# L-KHVQV6F4F5P33QRQ Friction (toolchain and our design): pomar's warnings, failing under our --deny-warnings, forced many renames and restructurings

## Observation
In U-YXL6UXBTDOJOZX52 the compiler's warnings (short names, bare `true` arguments, `let mut` settled early) forced many renames and restructurings. They fail the check only because our check:static passes --deny-warnings, as the static-analysis pillar asks. Some made the code better; some only moved it.

## Why it matters
Strict diagnostics are a cost to weigh against the readability they buy; part of that cost was churn with no gain. Rust's lints made to fail the same way would cost rounds too, so it does not count against pomar.

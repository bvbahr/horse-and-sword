---
date: 2026-12-19
read_if:
  - you are judging the pomar toolchain's day-to-day friction
refs:
---

# L-KHVQV6F4F5P33QRQ Friction (toolchain): pomar's failing warnings forced many renames and restructurings

## Observation
In U-YXL6UXBTDOJOZX52 warnings that fail the check (short names, bare `true` arguments, `let mut` settled early) forced many renames and restructurings. Some made the code better; some only moved it.

## Why it matters
Strict diagnostics are a cost to weigh against the readability they buy; part of that cost was churn with no gain.

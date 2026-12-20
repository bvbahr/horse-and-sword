---
date: 2026-12-19
read_if:
  - you judge pomar's friction dimension
  - you need clean server shutdown
refs:
  - server/main.pmr
---

# L-23CA2RHMCKIAM2L7 pomar's errors teach; std lacks signal handling

## Observation
Language. Compiler errors name line, column and usually the fix, so each mistake of a first program took one pass; the call-site mutability rules (`&mut x` to pass, `mut x` to call a mutating method) are the main learning cost.

Library. std has no way to catch a signal (std/process only sends SIGTERM or SIGKILL to a child), so a server cannot shut down cleanly on a signal; the empty server logs and exits. Rust's std has none either, so this does not count against pomar.

## Why it matters
Friction evidence for the evaluation; a long-running host server will need a signal hook through FFI or from pomar upstream.

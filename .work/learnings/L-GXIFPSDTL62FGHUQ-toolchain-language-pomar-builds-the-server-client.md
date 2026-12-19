---
date: 2026-12-19
read_if:
  - you judge pomar's toolchain dimension
  - you change the Windows workflow or its compiler setup
refs:
  - .github/workflows/windows.yml
---

# L-GXIFPSDTL62FGHUQ Toolchain (language): pomar builds the server, client and release sim bench on a hosted Windows runner unchanged

## Observation
Language. pomar 0.1.2 built the debug server and client and the release bench on windows-2025-vs2026 with MSVC 14.52 and no source change, in about 6 to 7 s cold in debug.

## Why it matters
The skeleton's Windows build claim now holds at runtime too, so Windows is a CI-checked target and not a hope; the remaining Windows risk sits in drivers and libraries, not the compiler.

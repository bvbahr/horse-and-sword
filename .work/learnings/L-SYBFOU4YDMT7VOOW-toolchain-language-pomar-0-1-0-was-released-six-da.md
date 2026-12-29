---
date: 2026-12-19
read_if:
  - you bump the pomar pin
  - you judge the risk of staying on pomar
refs:
  - mise.toml
---

# L-SYBFOU4YDMT7VOOW Toolchain (language): pomar 0.1.0 was released six days before M0's evaluation, with two fix releases since, so the pin is what keeps upstream churn out

## Observation
Language. pomar's CHANGELOG dates 0.1.0 to 2026-12-13, 0.1.1 to 2026-12-16 and 0.1.2 to 2026-12-18; 0.1.2 fixed a Linux release link failure, a crash writing through a constant list and nondeterministic parallel code generation (L-EOXN2QQK25MEQHQW). Its version is 0.x, so a minor release may change the language. 0.1.3 came on 2026-12-25, six days after the owner's first report, and fixes it; it refuses code 0.1.2 took, though none of ours. 0.2.0 came four days later with a dozen breaking changes; one of them refused 61 of our lines, and two of those hid a test that ignored a refused datagram.

## Why it matters
Upstream fixes arrive fast, which favours asking for the fixes M0 found. The same youth is the main risk of staying: every bump of the pin needs the gates and the Windows run again, and a stalled upstream would leave us owning the compiler's bugs. The frame gate can be spared when the optimised programs built from one folder with the old and the new compiler hold the same code, which `cmp -l` shows in a minute: from 0.1.2 to 0.1.3 only the build id and the compiler's version in three paths differ. From 0.1.3 to 0.2.0 the machine code differs, so the gates ran again. The release notes do not say as much, since debug builds come from another code generator than optimised ones.

---
date: 2026-12-19
read_if:
  - you are reading /proc or other size-0 files from pomar
refs:
  - bench/campaign/main.pmr
---

# L-67JM3XTFZF6VASZG Toolchain (library): std/os whole-file reads find nothing on procfs files

## Observation
In U-YXL6UXBTDOJOZX52 a whole-file read of /proc/loadavg returned nothing because procfs files report size 0, so reading it needs a read-until-end loop.

## Why it matters
Any host-probing code (load, memory, cpu) will hit this.

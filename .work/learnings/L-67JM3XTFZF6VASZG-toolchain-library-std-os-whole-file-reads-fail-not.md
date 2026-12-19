---
date: 2026-12-19
read_if:
  - you are reading /proc or another file that refuses a seek from pomar
refs:
  - bench/campaign/main.pmr
---

# L-67JM3XTFZF6VASZG Toolchain (library): std/os whole-file reads fail NotFound on procfs files, which refuse the seek that sizes the read

## Observation
Library. In U-YXL6UXBTDOJOZX52 a whole-file read of /proc/loadavg failed. In pomar 0.1.2 `os::read_file` and `os::read_text` size the read by seeking to the file's end (pomarlang std/os_unix.pmr#file_bytes), procfs refuses that seek (EINVAL), and the read reports NotFound for a file that exists. `os::read_all` on an open File reads to the end and works. Rust's whole-file read reads to the end, so the gap is pomar's, and small.

## Why it matters
Any host-probing code (load, memory, cpu) will hit this.

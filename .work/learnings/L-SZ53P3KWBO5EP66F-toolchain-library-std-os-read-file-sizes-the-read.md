---
date: 2026-12-19
read_if:
  - you read /proc or another file that refuses a seek from pomar
  - you ask pomar upstream for fixes
refs:
  - bench/campaign/main.pmr
---

# L-SZ53P3KWBO5EP66F Toolchain (library): std/os read_file sizes the read by seeking to the end, which procfs refuses, while File.read_all reads to the end, so the procfs bug's fix is already in std

## Observation
Library. In pomar 0.1.2 `os::read_file` takes a file's length by seeking to its end (pomarlang std/os_unix.pmr#file_bytes), which procfs refuses, so for /proc/loadavg it reports NotFound for a file that exists (tried with 0.1.2; L-67JM3XTFZF6VASZG saw the same failure). `os::read_all` on an open File reads until a read returns 0, and the campaign bench reads /proc/loadavg through it. The workaround is three lines of std's own API, not our code.

## Why it matters
The cost to us was one surprise; the upstream fix is small, since std already has the loop read_file needs. Rust's whole-file read reads to the end, so this gap is pomar's alone, but too small to weigh in the exit call.

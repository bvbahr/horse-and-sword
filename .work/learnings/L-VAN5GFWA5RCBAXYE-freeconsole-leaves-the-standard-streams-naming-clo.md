---
date: 2027-01-01
read_if:
  - you let go of, attach to or make a console on Windows
  - lines of a log turn up in another file on Windows
refs:
  - core/console_windows.pmr#let_go_if_alone
---

# L-VAN5GFWA5RCBAXYE FreeConsole leaves the standard streams naming closed handles, which later files are given

## Observation
`FreeConsole` closes the handles of the console, but the standard handles and the C runtime's descriptors 0 to 2 go on naming their numbers. Windows gives those numbers to the next files that are opened, and what is then written to the output lands in them. Seen on Windows Server 2022, 2025 and Windows 11 in a trial that opened files after letting go.

A program that never had a console is safe: its standard handles are empty, the C runtime keeps the three descriptors back, and a write fails.

## Why it matters
A game that saves keys, options and battles would write its log into one of them. The streams are closed before the console goes and point at `NUL` after, in this order and no other.

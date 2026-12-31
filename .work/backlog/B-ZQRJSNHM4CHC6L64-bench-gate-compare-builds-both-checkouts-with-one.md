---
created: 2026-12-31
---

# B-ZQRJSNHM4CHC6L64 bench:gate --compare builds both checkouts with one compiler

## Why
`mise run bench:gate -- --compare <checkout>` builds both checkouts with the compiler and flags of the one it is started from, so two checkouts that differ in `toolchain/env.sh` are measured as if they did not, and nothing says so.

## Done-when
- Each side of a comparison is built with the compiler its own checkout names, unless the host sets `CC`.

## Notes
Found while the flag against slow loop places was measured. A shim that gave each side its own `CC` got round it.

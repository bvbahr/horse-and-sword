---
created: 2026-12-30
---

# B-GQ5YQQ3M6X5EQBAK Bench records should name the compiler's version

## Why
A record names the compiler as CC has it, `clang` and its flags, not its version, so an upgrade of the host's clang shows as a step in the figures that nothing explains.

## Done-when
- a gate record holds the first line of the compiler's `--version`, and dev/bench-gfx.sh and `bench:render` print it

## Notes
The same gap elsewhere, each small: the packed SDL is kept under a key without the version (toolchain/pack-linux.sh), pomar's cache of our own C files does not notice an upgrade behind the same name, and `run:observe` goes by file times, so it keeps a program that another compiler built until the source changes.

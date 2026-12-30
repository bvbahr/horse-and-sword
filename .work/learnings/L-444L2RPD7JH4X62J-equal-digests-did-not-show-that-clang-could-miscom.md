---
date: 2026-12-30
read_if:
  - you change the C compiler or its flags
  - a release build goes wrong and a debug build does not
  - you judge pomar's correctness or toolchain dimension
refs:
  - toolchain/env.sh
  - toolchain/aliasing_test.pmr
  - toolchain/float_cast_test.pmr
---

# L-444L2RPD7JH4X62J Equal digests did not show that clang could miscompile pomar's C, which gives one struct another name in each file

## Observation
Toolchain. pomar 0.2.0 splits a release build into many C files and numbers the structs anew in each, so one type is `tyg_r0` here and `tyg_r3` there. Link-time optimisation inlines across the files, and clang 19 then takes accesses through the two names for different memory: a value written through one pointer is not seen through another to the same object. pomar's spec allows such pointers (doc/spec/ffi.md, on aliasing). It depends on how the functions fall into files: a 20-line case goes wrong with `-j 4` and `-j 8` and right with `-j 2`. gcc compares structs by their build across files, not by name, and gets it right, though its manual does not promise that.

A second case, which our code does not meet today: `#cast` of a float that the integer type cannot hold is a bare C cast, undefined in C, and with clang the number is then not equal to itself. pomar's own test of it (test/ok/cast_float_unchecked.pmr) fails there. With both flags of toolchain/env.sh all 615 of pomar's test programs give what gcc gives, and the undefined-behaviour and memory sanitizers find nothing else that matters in the net hash and the battle.

Before a reviewer found the first, the whole test suite, the battle digests, the net hash over 3,600 ticks, the save/resume cases and the screenshots had all come out equal to gcc's.

## Why it matters
Equal digests show that nothing went wrong in what was run, not that a compiler is safe. For a new compiler or flag, look at what pomar's C asks of it and write the case that would break, as toolchain/compiler-test.sh holds for these two. pomar's own test programs, run with both compilers, are the cheapest wide look. A `pomar build --release` by hand with a plain clang is still exposed.

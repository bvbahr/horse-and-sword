---
date: 2026-12-19
read_if:
  - you judge pomar's friction dimension
  - you write a new module in pomar
refs:
  - core/save/bytes.pmr
  - pomarlang:src/check/calls.c#check_ptr_arg
---

# L-RHUDYI4JCJ4XKOUH Friction (language): the lint and the checker cost a compile round on new modules

## Observation
Language: the lint warns on a name of one or two letters for a `pub` function's parameter, a field or a global (a short list such as x, y, lo and hi is allowed; a private function's parameters are not checked), and the gate's `--deny-warnings` makes the warning fail. The checker wants the call-site mark to match the argument: `mut p` for a pointer, `&mut x` for a value, and the wrong mark is an error that names the right one only for a value passed with `mut` ("total is not a pointer, write &mut total"; pomarlang src/check/calls.c#check_ptr_arg, tried with 0.1.2). For a pointer passed with `&mut` the errors do not name `mut p`: a pointer parameter gets "cannot take &mut of count: parameters are read-only; take count: *mut *mut int and pass it on", and a local gets "declare it let mut" and then a type mismatch. The short-name lint is pomarlang src/parse.c#said_name. Each cost a compile round when writing a new module. Library: std/bin's append functions push byte by byte, which costs nothing measurable at 140 KB (the save writes in 0.6 to 3 ms, U-QVGJ2XANLGIFBTHU's Evidence).

## Why it matters
Friction evidence for the evaluation; the byte-wise append is not a reason to write a faster path.

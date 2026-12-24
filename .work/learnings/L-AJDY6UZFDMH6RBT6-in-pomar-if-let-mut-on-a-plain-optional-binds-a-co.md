---
date: 2026-12-24
read_if:
  - you take a pointer to what an if let binds
  - you hand a thread or a struct a pointer to something held in an optional
refs:
  - server/main.pmr
---

# L-AJDY6UZFDMH6RBT6 In pomar, if let mut on a plain optional binds a copy, and a pointer to it may outlive the block

## Observation
In pomar 0.1.2 `if let mut inside = held` binds a copy when `held` is a plain optional, also when what it holds is an own type, and `&mut inside` may be stored in a struct that outlives the block without a word from the compiler. The server handed its host thread the save's writer that way: a pointer to a copy on the stack of a block already left. It ran, 44 saves in a row, because nothing had taken that piece of stack yet, and neither the coder, the reviewer nor a race checker saw it (U-5SPO34SGB3JLCZ5N, 2026-12-24).

With `if let mut inside = &mut held` the binding is a pointer into the optional itself, as doc/spec/mutation.md says.

## Why it matters
The fault shows as a save written from another variable's bytes, on some later build. The client's many `if let mut x = stage.y` are sound because those fields hold pointers.

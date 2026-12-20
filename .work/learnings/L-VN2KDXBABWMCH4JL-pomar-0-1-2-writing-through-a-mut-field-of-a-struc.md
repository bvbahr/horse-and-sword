---
date: 2026-12-20
read_if:
  - writing through pointer fields in pomar closures or functions
refs:
  - client/main.pmr
---

# L-VN2KDXBABWMCH4JL pomar 0.1.2: writing through a *mut field of a struct passed by value needs a mut parameter

## Observation
A `*mut` field of a struct passed by value reads as read-only; the parameter must be `mut`, and a block's parameter `{ mut moment => }`, to write through it.

## Why it matters
The compiler's refusal names the field, not the missing `mut` on the parameter, which costs a search each time.

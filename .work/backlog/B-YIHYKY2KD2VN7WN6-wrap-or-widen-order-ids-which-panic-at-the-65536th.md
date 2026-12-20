---
created: 2026-12-20
---

# B-YIHYKY2KD2VN7WN6 Wrap or widen order ids, which panic at the 65536th order

## Why
TODO: the need or problem, and who has it.

## Done-when
- a battle with more than 65535 orders neither panics nor confuses two live orders

## Notes
Order ids are u16 on the wire, so put_u16 panics on the 65536th order of a battle. Found in U-XQ27E345DQWXPVL2.

---
created: 2026-12-24
---

# B-56WUKLIEEPZJKQEI The client reads what each soldier does twice a frame

## Why
Reading what each soldier does for a frame costs 2.5 to 3.0 ms in the crush on deb15.lan, against 1.7 at 2d7f59f, in every scene and even when nothing is drawn: `fight_of` reads again the states that `view` has just read, three to four reads of ten arrays each a soldier. By the reviewer's estimate one reading saves 0.7 to 1.2 ms a frame at 5,000.

## Done-when
- A soldier's states are read once a frame, and the time saved is measured

## Notes
- From the review of the cheaper frame (2026-12-24). The next ones, placing and turning limbs, would give 0.5 to 1 ms. The two together do not bring the crush back to what it cost at 2d7f59f; whether it must is for the gate to say (U-7AEHCJFH7PQATUOG).

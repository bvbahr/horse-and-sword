---
created: 2026-12-26
---

# B-IFEPCWULJUKSSAG7 Replace O(P^2) linear duplicate person-ID scans before 5,000-person campaign rolls

## Why
Fixture validation in core/battle/skills.pmr and save validation in core/save/battle.pmr scan previously seen person IDs linearly, taking roughly 50 ms on a 5,040-unique-person save read. Fine for small bout fixtures, but needs an O(P log P) sort or hashed set before persistent 5,000-person campaign rolls ship. Harvested from U-2HTHZVYAUZKES26M.

## Done-when
- Duplicate person-ID detection in fixture loading and Save v23 restore runs in O(P log P) or O(P) time
- 5,040-unique-person save read time drops to single-digit milliseconds without changing fail-closed semantics

## Notes
Measured ~50.1 ms load time at 5,040 unique IDs on deb15.lan during U-2HTHZVYAUZKES26M benchmarking (neutral load was 7.3 ms).

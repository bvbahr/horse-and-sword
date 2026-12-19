---
created: 2026-12-19
---

# B-K3GRPA7UU44GYTSH Make mise run check refuse a pomar line that continues the line before with a leading - or &

## Why
pomar 0.1.2 silently starts a new statement at such a line, even under --deny-warnings (L-QOMVWHCSGFUU5BKG); the evaluation names this check as what closes that risk until upstream warns.

## Done-when
- mise run check fails on a line whose first token is - or & continuing the line before
- it accepts a & argument of a call split over lines (the line before ends in ( or ,), as in core/campaign/rules.pmr

## Notes
None such is in the code today.

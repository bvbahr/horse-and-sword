---
created: 2026-12-31
---

# B-GALVD2MFVPCBNIXA Lint the workflows and actions in the static checks

## Why
No check reads `.github/workflows/` and `.github/actions/`: a mistake there shows only when GitHub runs it, for the release at the next tag. `actionlint` was run by hand for U-YCHDRDLEPPVKEOPG and found nothing.

## Done-when
- `mise run check:static` runs a pinned `actionlint` over the workflows, and fails on one with a mistake put in

## Notes
- It reads no composite actions, so their shell steps would need another way.

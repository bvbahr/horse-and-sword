---
created: 2026-12-27
---

# B-TLVAT4YFSSOJ3UIO A player's own horse stands 0.9 s when stopped by a spear

## Why
When a spear stops a soldier's horse, the horse rears and stands for 0.9 s before riding on. A player's horse currently loses its speed but sets off immediately if the drive key is held, skipping the rear (and still snapping up to 114 degrees on crowd push in 2 of 25 staged key-held stops). The owner answered own-horse-stands: stand on drive-calls/2026-12-26g-spear-and-blow (2026-12-27): the same 0.9 s stand as a soldier's horse, while still letting the rider strike and guard.

## Done-when
- A player's horse stopped by a spear stands for 0.9 s even while the drive key is held, matching soldiers, and rears cleanly
- The rider can still strike and guard while the horse stands
- Client prediction and host agree on the halted stand window and the key-held crowd-push snap is gone

## Notes
Promoted from owner answer own-horse-stands: stand on drive-calls/2026-12-26g-spear-and-blow (2026-12-27) and replaces the key-held snap harvest note from U-UW6NPEEBB6R3ZIVY.

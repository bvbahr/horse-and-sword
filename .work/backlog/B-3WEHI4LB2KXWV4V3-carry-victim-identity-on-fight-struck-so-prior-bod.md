---
created: 2026-12-28
---

# B-3WEHI4LB2KXWV4V3 Carry victim identity on fight::Struck so prior-body incoming hits never flash over a new body

## Why
Incoming blow notifications (`fight::Struck`) carry only attacker, landing tick, and fate, not the victim agent id or authoritative takeover tick. Because the host switches bodies during simulation and sends fight datagrams before snapshots, gating incoming flashes by snapshot tick loses genuine hits on the new body, while gating only by `NEWS_S` allows a delayed prior-body incoming hit to flash briefly over the newly embodied avatar.

## Done-when
- `fight::Struck` carries authoritative victim identity (or takeover fencing) across wire and host saves
- Incoming hits on a prior body never flash over a newly embodied avatar, while genuine hits on the new body before or after a delayed takeover snapshot are preserved in both packet orders

## Notes
Harvested from `U-TZK66A6Z54FORP6Q` (`task/newest-blow-verdict`, `astra` Round 1 and Verification Pass 1 review findings). Requires wire (`core/net/fight.pmr`, `handshake::VERSION`) and host-save (`fight::put`/`get`) updates, which were out of scope for `task/newest-blow-verdict`.

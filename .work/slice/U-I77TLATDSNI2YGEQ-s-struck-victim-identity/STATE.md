---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - fight::Struck carries authoritative victim agent id across wire (encode_down/Down.decode, handshake::VERSION 23->24) and host saves (fight::put/get, header::VERSION 25->26)
  - Incoming hits on a prior body never flash over a newly embodied avatar, while genuine hits on the new body arriving before or after a delayed takeover snapshot are preserved and rendered in both packet orders
  - mise run check, mise run check:traps, mise run net:hash, and mise run save:resume pass
---

# slice/s-struck-victim-identity

## Purpose
Carry authoritative victim agent identity on `fight::Struck` across the wire and host saves so delayed incoming-hit notifications for a prior body can never flash over a newly embodied avatar, while preserving genuine incoming hits on the new body regardless of fight-vs-snapshot packet order.

## Scope
In: Split into two ordered child tasks after Round 1 + Fix Round 1 review (`576fe2f`) showed the wire/save/dedup/MTU foundation is clean while the client flash lifecycle in `client/served.pmr` needs a clean two-phase post-`view.now_s()` architecture:
1. `U-SJVAEIJ2WPWBIOXW` (`task/struck-victim-wire-and-save`): `fight::Struck.victim`, `header_code::AvatarState.owned_since`, `handshake::VERSION` 23 → 24, `header::VERSION` 25 → 26, `core/net/fight_code.pmr` 943 B MTU enforcement in `Wire.read` and `content::fit`, and bounds-checked `(attacker, victim, land)` dedup in `fighter::hear`.
2. `U-YFMMWZAGVEEPDFCB` (`task/struck-flash-lifecycle`, runs after `U-SJVAEIJ2WPWBIOXW` merges): two-phase incoming-hit flash lifecycle in `client/served.pmr` separating raw intake in `receive()` from post-`view.now_s()` activation in `take()`, preserving departing-body entries with `land > tick` across reordered spectate snapshots, verified end-to-end through `Served.take()`.
Out: Visual changes to hit-flash geometry/colors, own-blow verdict mechanics (already landed in `U-TZK66A6Z54FORP6Q`), or non-melee systems.

## Context & constraints
- Must honor `D-KSMQEL3N5LEDM44G`, `D-F5DKX2I3LIIYXQX3`, `L-K4ORGQRDSNXFN6FV`, `L-H5BXNV5745ZCP2GS`, `L-WB6SSS4YZYPVMLDN`, and `L-5VE4ZPVFYXVXSS47`.
- Wire `handshake::VERSION` is currently `23` (`core/net/handshake.pmr`) and Save `header::VERSION` is currently `25` (`core/save/header.pmr`).
- Avoid touching `client/served.pmr` lines near `1426` (`steps-back-at-a-halt`) unless needed.
- Preserved reference branch `struck-victim-identity` (`576fe2f`) holds the stopped combined attempt; remove its worktree/branch once both split children land.

### Origin
Promoted from backlog: B-3WEHI4LB2KXWV4V3 Carry victim identity on fight::Struck so prior-body incoming hits never flash over a new body

### Why
Incoming blow notifications (`fight::Struck`) carry only attacker, landing tick, and fate, not the victim agent id or authoritative takeover tick. Because the host switches bodies during simulation and sends fight datagrams before snapshots, gating incoming flashes by snapshot tick loses genuine hits on the new body, while gating only by `NEWS_S` allows a delayed prior-body incoming hit to flash briefly over the newly embodied avatar.

### Done-when
- `fight::Struck` carries authoritative victim identity (or takeover fencing) across wire and host saves
- Incoming hits on a prior body never flash over a newly embodied avatar, while genuine hits on the new body before or after a delayed takeover snapshot are preserved in both packet orders

### Notes
Harvested from `U-TZK66A6Z54FORP6Q` (`task/newest-blow-verdict`, `astra` Round 1 and Verification Pass 1 review findings). Requires wire (`core/net/fight.pmr`, `handshake::VERSION`) and host-save (`fight::put`/`get`) updates, which were out of scope for `task/newest-blow-verdict`.


## Next

## Evidence
- **Child 1 `U-SJVAEIJ2WPWBIOXW` (`task/struck-victim-wire-and-save`)**: merged `--no-ff` at `4decacb`, closed at `b152e6a` (`astra` Round 1 `APPROVE`, all 5 post-merge gates green) — Wire v24 `fight::Struck.victim`, `header_code::AvatarState.owned_since`, Save v26 `fight::put`/`get` validation, shared `core/net/fight_code.pmr` 943 B MTU enforcement, and `(attacker, victim, land)` dedup in `fighter::hear`.
- **Child 2 `U-YFMMWZAGVEEPDFCB` (`task/struck-flash-lifecycle`)**: merged `--no-ff` at `3b9eb9f` (`astra` Verification Pass 1 `APPROVE` 0/0/0, all 5 post-merge gates green: `check` 582/0, `check:traps` 337/0, `net:hash` 1t=4t `0x9794cfeb499a165c`, `save:resume` 4/4 `300/300`, `smoke` pass) — two-phase post-`view.now_s()` flash lifecycle in `client/served.pmr`, `owned_since` fencing across body switches & dropped-spectate re-embodiment, preserved already-shown clocks, and E2E loopback UDP `Served.take()` tests.

## Harvest
- [x] learning: `L-NUZEWPWU4VYC2KFS`, `L-I6L7KUHTO5SBYI4E` (Child 1), and `L-WVA6SLHCGAFXVGKN` (Child 2).

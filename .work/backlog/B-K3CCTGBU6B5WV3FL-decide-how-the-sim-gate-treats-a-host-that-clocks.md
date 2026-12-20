---
needs: owner
created: 2026-12-20
---

# B-K3CCTGBU6B5WV3FL Decide how the sim gate treats a host that clocks down between ticks

## Why
On deb19's default power setting a paced 30 Hz tick runs at 800 MHz, so the co-op tick is 8.3 ms paced against 1.8 ms back to back; which one the 8 ms bar judges is the owner's call.

## Done-when
- the sim gate's definition on a clocking-down host is decided and recorded
- the gate entries follow it

## Notes
From s-m1-gates (U-6GEQ4JTVNLF2YXAQ). Sheet: drive-calls/2026-12-20f-gate-clock/2026-12-20f-gate-clock.ask.json on the shelf. Until answered the gate times ticks back to back, as M0 did; `--paced` exists on bench-battle.

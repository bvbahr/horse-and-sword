---
date: 2026-12-21
read_if:
  - you count starvation or judge how a client's run ended
refs:
  - client/felt.pmr
---

# L-RA3SLEQ6FVUAMMSJ Only the host's silence at the end of a run is not starvation

## Observation
A host keeps sending snapshots after the battle is decided. A client whose view runs out at the end of a run is starved unless the run ended in HostSilent.

## Why it matters
Taking the decided battle for the end of sending would hide real starvation, and counting the final silence would invent five seconds of it.

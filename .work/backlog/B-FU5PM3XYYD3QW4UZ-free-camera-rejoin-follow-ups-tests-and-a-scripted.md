---
created: 2026-12-20
---

# B-FU5PM3XYYD3QW4UZ Free-camera rejoin follow-ups: tests and a scripted-verdict gap

## Why
TODO: the need or problem, and who has it.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
Lows from t-free-camera-first's last verification (U-IFB4WWOZOUN4QXQQ), none of which changes play today:
- client/main.pmr: on a rejoin that holds a soldier, the home the scripted run judges from is the soldier, so render_gate_spectate's verdicts would be wrong for a scenario that rejoins holding one (none does yet).
- No test runs a full join/accept round trip carrying `holds`, and none refuses an accept whose holds byte is 2.
- The serve/client half of `holds` (the server filling it, client/served.pmr reading it) is covered only by smoke-resume, not by a test that fails on its own.
- Nits: core/net/handshake.pmr's layout comment does not list the new bytes; core/battle/sim.pmr:60 runs past the line length.

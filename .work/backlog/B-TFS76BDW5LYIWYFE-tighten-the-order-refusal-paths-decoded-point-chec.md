---
created: 2026-12-20
---

# B-TFS76BDW5LYIWYFE Tighten the order refusal paths: decoded-point check, refusal counts, shot timing, a compared thread hash

## Why
TODO: the need or problem, and who has it.

## Done-when
- the client checks the decoded place, counts refusals by cause, times the sign of a refusal by frame time, and net:hash fails when the thread hashes differ

## Notes
Low findings from the verification of s-own-troops (U-3ZFYSTONISS7QVXW):
- The client checks `orders::on_field` on the float place and the host on the place decoded from steps (client/command.pmr, core/battle/orders.pmr); a field size that is not whole in steps would flag an order the host refuses. Latent: every field today is whole metres at 32 steps/m.
- A march refused before any frame or into the sky counts as "asked for off the field" even with nothing selected (client/main.pmr).
- The sign of a refusal on the standard is timed by the wall clock, not the frame's time, so a `--shots` run catches them or not by host speed (client/marks.pmr).
- `mise run net:hash` prints the 1- and 4-thread hashes but does not compare them, and is not in `mise run check`; smoke does not check the order line either.

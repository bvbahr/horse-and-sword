---
created: 2026-12-28
---

# B-DHISWUTNWZAZ2CJZ Audit remaining client wall-clock UI flash and stale stepped comments

## Why
During `task/stepped-shots-determinism` (`U-3B2VXP2Y5URSWIVK`), independent review noted two minor out-of-scope follow-ups outside the script-to-host path: stale comments in `client/served.pmr:225,798` and the wall-clock refused-order flash timer in `client/command.pmr:358` / `client/marks.pmr:246`. Separately, two non-script wall-clock reads (`client/served.pmr:816,1166` `Reach.send` telemetry and `core/net/serve.pmr:600-602,621-623` UDP packet-loss outcome retransmission) remain outside the deterministic stepped path and only need attention if UI-flash repeatability or lossy-loopback replay ever requires them.

## Done-when
- Stale comments in `client/served.pmr:225,798` accurately describe stepped `--bench` and hosted `--shots` pacing
- Refused-order flash timing in `client/command.pmr` / `client/marks.pmr` uses scene time when running under a stepped scene clock

## Notes
TODO

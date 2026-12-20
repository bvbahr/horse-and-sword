---
created: 2026-12-20
---

# B-2TCIV6THOJZVEHAM Set new bench bars once M1 adds its load

## Why
Loose bars catch a regression only once it is large.

## Done-when
- New bars, measured with M1's load and chosen by the owner, are in content/bench/benches.json

## Notes
D-BL4EQ7G7ZG3F3M3I promises to tighten the gates once measurements show headroom. They beat the bars 1.9x to 22x (sim 3.49 ms against 8 ms p99 on deb19; render 0.92 / 1.48 ms against 16.67 / 33.3 ms on gpc21), and loose bars catch a regression only once it is large. Today's numbers come from a spike scene, so bars set on them would be reset once real content lands: set them after M1 adds its load. The targets are the owner's (D-SI2UIL3H3IARI4KM); propose bars on a drive-calls sheet. The bars live in content/bench/benches.json.

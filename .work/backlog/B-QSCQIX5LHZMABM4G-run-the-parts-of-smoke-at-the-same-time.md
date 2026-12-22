---
created: 2026-12-22
---

# B-QSCQIX5LHZMABM4G Run the parts of smoke at the same time

## Why
`mise run smoke` takes about 260 s, since its runs follow each other. On gpc21 under load 50 the same runs in seven parts, four at a time, each took under a minute (2026-12-22). Each part needs a display number and a port of its own: xvfb-run fails when it reuses a display that has not closed yet.

## Done-when
- `mise run smoke` makes every run it makes now, in under 90 s on gpc21, with the same exit code when any part fails

## Notes
TODO

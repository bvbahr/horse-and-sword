---
status: accepted
date: 2026-12-19
read_if:
  - running or changing the render gate; choosing a bench's camera
refs:
  - content/render/scenarios/render_gate_crush.json
  - content/bench/benches.json
---

# D-4RELTDOUQEOXWSWY The render gate stands on the crush's own camera path

## Context
The criterion named s-battle-render's march path, built for a wide army, but the gate's battle is the crush, which fills 200 by 160 m.

## Decision
The 5,000-agent render gate of record is render-gate-crush, on the crush_close path; the march path stays a periodic bench.

## Why
Owner's call (sheet 2026-12-19d): the path made for the crush looks at the battle it measures, so it is the truer reading; s-battle-render's march path shows the crush only as a strip.

## Consequences
Re-taking the gate means render-gate-crush; a change to the crush's camera path changes the gate and needs its run again.

---
date: 2026-12-20
read_if:
  - a smoke or scripted client run must give orders or move the camera
refs:
  - client/main.pmr
  - mise.toml
---

# L-4PD26NVFJFFLTTBW A client render scenario's script runs only under --bench or --shots

## Observation
A render scenario's script, `script_orders` included, runs only when the client is started with `--bench` or `--shots`; a plain run reads the keyboard, so the smoke step that gives an order runs with `--bench`.

## Why it matters
A scripted check started without either flag passes while doing nothing it was meant to.

---
date: 2026-12-19
read_if:
  - you add a client module or a build task
  - you judge pomar's friction dimension
refs:
  - client/main.pmr
---

# L-7YZAA2G2DMCQ5WP5 Friction (language): pomar's import root and build output path each cost a round: bare imports resolve from the checkout root, and build -o does not make its folder

## Observation
Language. `pomar check .` from the repo root resolves a project's bare imports against the root, not the main file's folder, so the client's modules import with a leading dot; `pomar check client` accepts either. `pomar build -o dir/file` does not create `dir`, and tinygen fails with only "cannot open … for writing". Both extend the root-relative import finding of the battle sim.

## Why it matters
Each cost a compile round with a message that did not point at the cause.

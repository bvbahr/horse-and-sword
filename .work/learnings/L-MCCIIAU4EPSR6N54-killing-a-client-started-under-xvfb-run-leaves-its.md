---
date: 2026-12-20
read_if:
  - running the client under xvfb-run, then stopping it
refs:
  - mise-tasks
---

# L-MCCIIAU4EPSR6N54 Killing a client started under xvfb-run leaves its Xvfb running

## Observation
When a client run under `xvfb-run` is killed rather than left to exit, the Xvfb display server it started stays running, orphaned, with its folder in /tmp; this session found three left for eight hours by a subagent's runs.

## Why it matters
Each one holds memory and a display number until someone kills it; after stopping such a client, stop its Xvfb and remove its xvfb-run folder too.

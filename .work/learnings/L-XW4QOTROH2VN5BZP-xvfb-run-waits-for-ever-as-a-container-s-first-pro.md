---
date: 2026-12-31
read_if:
  - you run the client in a container without a display
refs:
  - .github/scripts/play-packed.sh
---

# L-XW4QOTROH2VN5BZP xvfb-run waits for ever as a container's first process

## Observation
Started as the first process of a container, `xvfb-run` never starts its program and says nothing: it does not hear its X server's signal that it is up. Under a shell that stays its parent it works. Seen on Ubuntu 24.04 (2026-12-31).

## Why it matters
It looks like a game that hangs at its start. A shell that ends in `exec xvfb-run`, or a `docker run` of it alone, meets it; a job on GitHub does not, since its container has another first process.

---
date: 2026-12-23
read_if:
  - you add an [env] entry to mise.toml or a host setting the tasks derive from
refs:
  - toolchain/env.sh
---

# L-66APUMUT27XCUHKW mise works out mise.toml's [env] templates before mise.local.toml, so a value set there never reaches what is derived from it

## Observation
A HAS_BUILD set in mise.local.toml never reached a HAS_OUT that mise.toml's [env] derived from it; the host's user-scope mise config loads first, and its value did. An XDG_CACHE_HOME in [env] also reached mise's own tool installs: `uv tool install reuse` failed on deb19, where the folder it named cannot be made.

## Why it matters
Host settings belong in the user-scope mise config, and derived paths in toolchain/env.sh, where only the commands that need them see them.

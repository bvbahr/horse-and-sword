---
date: 2026-12-20
read_if:
  - you start a long run on deb19 or another host over ssh
refs:
  - mise.toml
---

# L-N4NZT6QUMRC4V7JR Friction (toolchain): ssh host 'nohup cmd &' hangs until the command's output is redirected

## Observation
`ssh host 'nohup cmd &'` keeps the ssh session open until the background command ends, because its stdout and stderr still hold the session's channel; redirecting both (and stdin from /dev/null) lets ssh return at once.

## Why it matters
Starting a host on deb19 for a LAN run otherwise blocks the shell that should start the client.

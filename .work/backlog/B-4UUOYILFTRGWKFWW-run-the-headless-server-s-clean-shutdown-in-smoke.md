---
created: 2026-12-20
---

# B-4UUOYILFTRGWKFWW Run the headless server's clean shutdown in smoke

## Why
Smoke ends the headless server with kill, so the clean shutdown (stop, join, the "down" report) never runs in CI; a hang or crash at shutdown would go unseen (s-headless-host review, 2026-12-20).

## Done-when
- Smoke ends the server through its own shutdown and fails on its exit status, without a fixed wait

## Notes
A short --seconds run waited on, or a signal the server handles.

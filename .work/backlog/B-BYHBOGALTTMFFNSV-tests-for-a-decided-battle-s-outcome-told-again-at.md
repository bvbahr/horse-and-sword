---
created: 2026-12-25
---

# B-BYHBOGALTTMFFNSV Tests for a decided battle's outcome told again at a join, and for what the client hands the prompt

## Why
Two breaks made on purpose in the review of the fall prompt failed no test: a player who joins a decided battle is no longer told its outcome (core/net/serve.pmr), and client/main.pmr hands the prompt a wrong value.

## Done-when
- A test fails when a join does not have the outcome told again
- A test, or the smoke run, fails when the prompt is given another value than the host's word

## Notes
- Goes well with B-RMOEWMKPQVWWENRO.
- uplink's excuse_tick is untested too: broken, a runner's avatar would stand through the ticks a host makes up after a hold-up, and be set back each time (review of U-7RSEOZ3QHHILUSDS).

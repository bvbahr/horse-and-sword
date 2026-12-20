---
status: accepted
date: 2026-12-20
read_if:
  - changing how far the host trusts a player's blow
refs:
  - content/net/net.json
  - core/net/fight.pmr
---

# D-JDH7BADN6R2JFRAF The host trusts a player's screen within 1 m and 500 ms

## Context
The host judges a player's blow from where their own screen had the avatar, which can differ from where the host had it.

## Decision
The host trusts where a player's screen had their avatar within `melee.trust_m` (1.0 m), and rewinds at most `melee.rewind_ms` (500 ms).

## Why
Co-op only, so trusting the player hurts no human opponent; 1 m is about one reach, so a blow cannot land on someone the player could not have reached.

## Consequences
Not measured: how many blows the trust turns from misses into hits, nor how far screens and host differ.

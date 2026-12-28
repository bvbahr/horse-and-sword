---
date: 2026-12-28
read_if:
  - you add or resize wire datagram payloads whose worst-case MTU size core/net/content must validate
refs:
  - core/net/fight_code.pmr#DOWN_FRAMED_WORST_BYTES
  - core/net/content.pmr#fit
  - core/net/fight.pmr#encode_down
---

# L-NUZEWPWU4VYC2KFS Wire worst-case sizing constants belong in a handshake-only leaf module to break content and fight import cycles

## Observation
Validating worst-case framed fight datagram sizes inside `core/net/content.pmr` cannot import `core/net/fight.pmr` directly because `fight.pmr` already depends on content rules. Placing the codec's worst-case sizing constants in a handshake-only leaf module (`core/net/fight_code.pmr`, matching `header_code.pmr` and `agent_code.pmr`) breaks the cycle cleanly while keeping one source of truth.

## Why it matters
Future wire codecs whose worst-case framed payload must fit inside `wire.datagram_bytes` should expose their size budgets in a handshake-only `*_code.pmr` leaf module rather than duplicating magic numbers inside `core/net/content.pmr`, which otherwise drifts silently when payload fields grow.

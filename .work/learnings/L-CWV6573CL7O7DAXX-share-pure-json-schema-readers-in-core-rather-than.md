---
date: 2026-12-28
read_if:
  - needing render or client-owned JSON schemas inside core rules or tests
refs:
  - core/shapes/bodies.pmr#Bodies.load
  - core/shapes/units.pmr#Units.load
---

# L-CWV6573CL7O7DAXX Share pure JSON schema readers in core rather than duplicating parsers between client and core

## Observation
Duplicating strict JSON schema readers for bodies, poses, and units inside core caused repeated parity drift against the client loaders on optional fields, validation order, and cross-document checks.

## Why it matters
Extracting pure schema readers under core/shapes/ and keeping only rendering-specific checks in thin client wrappers guarantees core rules and client views parse the exact same schema and never diverge when new content fields or weapon slots are added.

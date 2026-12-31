---
status: accepted
importance: structural
date: 2026-12-27
read_if:
  - you change ballistic flight, missile physics, or missile hit geometry
  - you change battle tick phase ordering, parallel runner dispatch, or edited-content save loading for missiles
refs:
  - content/battle/items.json
  - content/render/bodies.json
  - content/render/poses.json
  - core/battle/runner.pmr
  - core/battle/sim.pmr#resolve
  - core/battle/world.pmr#digest
  - core/save/battle.pmr#get_world
---

# D-RPXTEBYEFLLWUSEA General content-driven ballistic missiles and shared posed contact geometry

## Context
M3 introduces bows first and javelins next while holding M0-M2 simulation, determinism, and moddability invariants (D-BL4EQ7G7ZG3F3M3I, D-IXVTAKKSGLMVXCRF). Owner calls in drive-calls/2026-12-27a-archers/archers.answers.jsonl settled that arrows hit whatever they touch, including shields carried at rest, even independently of melee contact hits, and drive-calls/2026-12-26b-contact/contact.answers.jsonl subsequently adopted shared contact hits for melee as well.

## Decision
Model all projectiles with one content-driven fixed-step ballistic integrator using quadratic drag, velocity inheritance, and speed-scaled damage parameterized in content/battle/missiles.json, initializing both host simulation and client visual prediction from the exact same canonical quantized launch vector so trajectories never drift. Intersect missile segments against the shared posed body and shield solids built from render body and pose definitions (including resting shields, with bare weapon shafts excluded and non-stopping modded shields skipped before body tests), using bake-time conservative bounds proven zero-false-negative against an unculled brute-force oracle and explicit exit handling that prefers solid contact over ground or battlefield exit. Dispatch active missiles in a parallel runner phase over a fixed-capacity pool with reserved player headroom and deterministic non-evicting saturation, giving each worker phase as many pieces as it needs through the crew's one-word claims and committing hits and launches serially in deterministic order. Persist simulation tick rate, gravity, and per-kind drag with saved battles so edited-content loads discard airborne missiles whose physics changed rather than diverging from canonical replay.

## Why
Keeping projectile behaviour purely in content lets bows, javelins, and future modded projectiles share one verified hot path. Sharing posed contact shapes avoids maintaining separate hitboxes that disagree with rendered bodies and resting shields, while canonical quantized launch initialization guarantees bit-identical host and client flight paths and exact thread-count parity (L-E7Y7MYDA5E6ECSCN). Checking saved tick rate, gravity, and drag on edited-content restore prevents trajectory divergence and drag-stability violations when mods change physics mid-battle.

## Consequences
Render body and pose definitions plus missiles.json join the agreed battle content digest so hosts and clients always agree on hit geometry. Non-physics content edits keep valid airborne missiles in flight, while edits to tick rate, gravity, or drag cleanly drop affected airborne projectiles.

---
date: 2026-12-29
read_if:
  - you add or rename a rig-level field in core/shapes/poses.pmr or edit dev/fit_arms/emit.pmr
refs:
  - dev/fit_arms/emit.pmr#materialize_like_rig
  - core/shapes/poses.pmr
---

# L-2UTVHLHDTO5QWP6G Keep fit_arms materialize_like_rig allowlist in sync with poses rig keys

## Observation
dev/fit_arms/emit.pmr#materialize_like_rig copies inherited rig keys through an explicit allowlist rather than copying unknown keys blindly, and child overrides must win even when without drops a parent limb referenced by an inherited field.

## Why it matters
Adding a new rig-level key such as leans in core/shapes/poses.pmr without updating materialize_like_rig and check.pmr silently drops the key or causes false drift mismatches when fitting rigs.

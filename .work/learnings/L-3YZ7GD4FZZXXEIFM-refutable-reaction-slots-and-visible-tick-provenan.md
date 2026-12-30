---
date: 2026-12-30
read_if:
  - Modifying reaction correlation, SnapReact intervals, stale-gap or handover fencing, or same-frame reaction precedence
refs:
  - client/react_corr.pmr#on_snapshot
  - client/react_corr.pmr#clear_visible_react_up_to
  - client/react_corr.pmr#emit_react
  - client/react_corr.pmr#fence_snap_hist
---

# L-3YZ7GD4FZZXXEIFM Refutable reaction slots and visible tick provenance across wraps and fences

## Observation
Correlation of 6-bit snapshot bytes against delayed victim notices hits three silent failure modes when interval history or visible provenance is compressed too aggressively: single-slot same-frame precedence loses surviving post-boundary `Blocked` impacts or decouples aim from tick across boundary clears; silent unchanged-byte or zero-retired floor-fenced snapshots drop reverse refutation evidence unless they retain refutable slots gated on the protocol's three-tick mod-3 wrap period; and explicit stale resets below `told_at` cause duplicate notice echoes if they wipe live post-floor interval history instead of fencing it.

## Why it matters
Any future change to snapshot-interval correlation, handover/stale fencing, or visible reaction precedence must preserve per-rank tick provenance (including same-frame `Blocked` promotion across stacked boundaries), keep silent refutable slots whenever a delayed notice could prove a wrap or post-floor impact without letting quiet 1–2 tick streaming intervals evict live slots, and fence rather than wipe post-floor history on explicit stale resets. The three-tick gate stops holding only if host `sim::land` ever advances `react_gen` more than once within one host tick.

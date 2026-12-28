---
date: 2026-12-25
read_if:
  - you change Save v20 battle or host restore, fight::get, or EditedContent handling
  - you add or reorder ChargePhase variants or player swing-window queue caps
refs:
  - core/save/battle.pmr#get_world_with_cancellations
  - core/net/fight.pmr#get
  - core/battle/world.pmr#ChargePhase
---

# L-H5BXNV5745ZCP2GS Save v20 restores need explicit cock cancellation provenance and scoped rapid-handover pending checks

## Observation
During host save restore, a live avatar cock cancelled by battle::get_world under EditedContent (oversized hold_ticks or weapon-invalidated strike way) looks identical in world state to a naturally expired visual cock unless battle::get_world_with_cancellations threads per-agent cancellation flags into fight::get. Separately, fight::Judge retains prior-body SwingWindows (cap 16) and Pendings (cap 8) across rapid avatar handovers, so after more than eight rapid handovers older prior-body Pendings are legitimately evicted while their SwingWindows survive; reverse future SwingWindow-to-Pending validation therefore applies only to current-epoch active-avatar windows while forward Pending-to-SwingWindow validation holds globally. Finally, ChargePhase numeric codes are persisted directly in Save v20, so new variants must be appended after Melee rather than inserted before it.

## Why it matters
Inferring cock cancellation from hold elapsed time misclassifies inclusive-boundary delayed cocks or hides corrupted saves, and an unscoped reverse Pending check rejects valid rapid-handover saves. Threading explicit cancellation provenance, scoping reverse checks to current-epoch active windows, and appending persisted enum variants keep Save v20 fail-closed without false rejections.

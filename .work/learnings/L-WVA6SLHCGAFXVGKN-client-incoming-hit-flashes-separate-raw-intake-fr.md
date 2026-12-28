---
date: 2026-12-28
read_if:
  - you change client incoming-hit flash timing, avatar embodiment transitions, or multi-datagram first-snapshot gating in client/served.pmr
refs:
  - client/served.pmr#take
  - client/served.pmr#activate_struck
  - client/served.pmr#prune_struck_on_embody
  - client/results.pmr#SHOWING_MOST_S
---

# L-WVA6SLHCGAFXVGKN Client incoming-hit flashes separate raw intake from post-view activation and preserve shown clocks across re-embodiment

## Observation
Inside `Served.take`, packet intake (`receive`) runs before `view.now_s` advances `served.seen`, and on a multi-datagram first snapshot a non-lead datagram can advance `served.newest` before datagram 0 delivers `AvatarState` (`word_tick`). Evaluating recency or binding a flash clock during intake expires stalled-view hits before embodiment; keeping arrival recency (`NEWS_S`) coupled to post-activation display retention truncates moddable `showing_s`; and resetting already-displayed flashes during delayed `owned_since` re-embodiment restarts expired flashes.

## Why it matters
Any client-side display state keyed on authoritative avatar identity (`victim`, `owned_since`) must queue raw events during `receive`, gate activation on both `served.newest > 0` and `served.word_tick > 0` strictly after `view.now_s`, keep arrival recency separate from moddable display retention (`results::SHOWING_MOST_S`), and preserve display clocks (`from <= served.seen`) across delayed re-embodiment transitions while resetting only unshown future-scheduled entries. This stops being relevant only if client snapshot/fight intake no longer outpaces `view.now_s` or avatar ownership no longer switches mid-battle.

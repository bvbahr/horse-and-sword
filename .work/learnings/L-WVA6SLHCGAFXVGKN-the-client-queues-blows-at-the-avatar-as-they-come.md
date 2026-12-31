---
date: 2026-12-28
read_if:
  - you change how the client takes in blows at the avatar, avatar embodiment transitions, or multi-datagram first-snapshot gating in client/served.pmr
refs:
  - client/served.pmr#take
  - client/served.pmr#activate_struck
  - client/served.pmr#prune_struck_on_embody
---

# L-WVA6SLHCGAFXVGKN The client queues blows at the avatar as they come and judges their age only once the view's clock is set

## Observation
Inside `Served.take`, packet intake (`receive`) runs before `view.now_s` advances `served.seen`, and on a multi-datagram first snapshot a non-lead datagram can advance `served.newest` before datagram 0 delivers `AvatarState` (`word_tick`). Judging a blow's age during intake, against the clock of the last frame, lets old wounds through after a stall; acting on it before `word_tick` is known can put it on the wrong body.

## Why it matters
Any client-side state keyed on who the avatar is (`victim`, `owned_since`) must queue raw events during `receive` and act on them strictly after `view.now_s`, once `served.word_tick > 0`, dropping those older than `NEWS_S` and those from before the body was the player's. This stops being relevant only if intake no longer runs ahead of `view.now_s` or a player no longer changes bodies in mid-battle.

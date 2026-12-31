---
status: accepted
importance: structural
date: 2026-12-31
read_if:
  - you show something new on the campaign map, or change what a player may know there
  - you change how the campaign's host tells its clients of the world
refs:
  - core/campaign_net/view.pmr#make_patch
  - core/campaign_net/feed.pmr
---

# D-QSGDXO4AX5X5LWRB A seat of the campaign is told the rows that differ from what it was told, worked out anew each time

## Context
The host sent every seat the whole world about ten times a second, private matters too, which is more than the wire takes on the big map. The first design against that stamped each place that alters the state, and kept tombstones, a ring of events and epochs.

## Decision
What a seat may know is a set of rows. The host works them out anew for each patch, compares them with those it has told, and sends what differs. The client keeps one world, in which only what it was told is known, and motion comes apart from the rows.

## Why
Measured first: of 5,000 parties a company sees 2 on average and 8 at most, so a seat's share is small and to work it out costs little. One forgotten stamp would be a client that is wrong without anybody seeing it, while a comparison cannot forget. Nothing a seat may not know reaches it, so a changed client learns little.

## Consequences
Which rows a seat has is the host's to choose, and only the host does. A new thing the client shows needs a row, or it is not there on the map of a guest, nor on that of the host's own player.

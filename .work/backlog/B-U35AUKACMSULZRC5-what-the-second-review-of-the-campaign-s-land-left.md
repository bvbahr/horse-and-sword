---
created: 2026-12-31
---

# B-U35AUKACMSULZRC5 What the second review of the campaign's land left: narrow rivers, flat crossings, a refused size

## Why
The second review of the campaign's land (`reviews/perf-p3-land-review-r2.md` on the shelf, in `campaign-spike/`) approved it and left these, none of which shows in the packs that there are:

- With a dozen rivers of 0.3 km or less on the big map the 160 squares run out in one view of twenty at 16:9 (`SLOTS`, `wants_finer` in `campaign_client/squares.pmr`). Far crossings of up to 23 px then stay buried. The ground near the eye is not touched. 80 more slots are some 59 MB of the card.
- `BED_WITHIN` is in half widths of the river, so what it lets lie buried is twice as many pixels in a window of 2160 rows, up to some 26 px (worked out, not tried).
- `bank_span` in `campaign_client/land.pmr` has no end but the river's own for a road that runs along a river: 2,440 m each way in a trial, where the longest way on the big map is 41 m.
- A ford 10 m wide has its stones up to 1.15 m under the ground between 467 and 2,695 m from the eye, since cells of 6 m miss the bottom of its channel. The mend of the rivers did not cause it.
- In coarse cells the outer ends of a bridge can be covered, by up to 3 px on the big map and 7 px on narrow rivers.
- `ensure_size` in `campaign_client/world_render.pmr` still remembers a size that the card refused after the window has gone back to its old one, so going to that size again gets the stretched picture without a new try.

## Done-when
- Each is mended, or found not worth it once a pack with narrow rivers exists.

## Notes

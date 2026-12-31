---
created: 2026-12-31
---

# B-YVEPSUZVLO2Y46D2 Shut crossings from high up, and what the review of the plates left

## Why
The fresh review of P4 (`campaign-spike/reviews/perf-p4-review.md` on the shelf) found these below medium, and they were left:
- A FLOODED or CLOSED tag of a crossing that finds no room is left out, and crossings are not met by the mouse, so from high up nothing on the map tells that a ford is shut (all shut, from 1,000 m: 3 of 4 shown in the Vale, 2 of 3 on Salt Reach; all of them up to 600 m). Reference and the town's Crossings tab still tell. Whether they rank above small towns or get a sign of their own is for the owner.
- `map_view::raise_met` does not keep the raised plate in view: for a town at the lower edge it can lie outside or under the bar.
- The goods in the hover card with Alt go around `panels::long_list`, though their number comes from the pack (8 and 6 today).
- A new encounter does not turn the lists of the fight to their first page.
- `campaign_client/screen.pmr` serves tests only, and its name does not say so.

## Done-when
- A shut crossing in view can be told from any height, in the way that the owner picks.
- The plate under the mouse lies inside the map's rectangle, above the bar.
- The rest is done or dropped with a reason.

## Notes
- From the second look at the mends (perf-p4-review-r2.md): no test has the plate that is shown for one party in front of the body of another, so nothing holds which of the two a press meets.

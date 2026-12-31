---
created: 2026-12-31
---

# B-H6TR6TXVP733YSEK The help's tables and the map's bar do not fit a window of 800 pixels

## Why
The client opens windows down to 800x600. There every help page with a table runs past the right edge, because the table has three columns of a fixed 155 px and the text above it takes the table's width: of the page on ranks one can read neither what a rank asks for nor the ends of the sentences. It fits from about 1100 px on. The bar at the foot of the map is cut off at 800 px too, at the button that speeds up time. Both are older than the page on ranks (U-W2ZITUQZTTTQVUO2), whose test leaves the smallest window out for this reason.

## Done-when
- Every help page and the map's bar keep all their text and buttons within a window of 800x600
- `campaign_client/skills_test.pmr#test_the_help_tells_what_each_rank_asks_for` asks for that in every window, and the exception there is gone

## Notes
A picture of the bar: campaign-spike/evidence/2026-12-31-skills-screens/vale_alt-aftermath-lessons-800x600.jpg on the shelf.

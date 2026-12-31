---
status: accepted
date: 2026-12-31
read_if:
  - you draw, press or point at something that lies over the campaign map
  - you add a list to a panel of the campaign, or change how long ones are shown
refs:
  - campaign_client/map_view.pmr#list_map_marks
  - campaign_client/panels.pmr#long_list
---

# D-I4IFUNWAMROAIRUS What lies over the campaign map is one list a frame, plates never overlap, and long lists come in pages

## Context
On a land of 1,000 settlements and 5,000 parties the plates lay over one another, so that none could be read, and a list of all its people took a fifth of a second a frame.

## Decision
What lies over the map is listed once a frame, and drawing, mouse and compass all go by that list. A plate that would cover another is left out, in an order that never asks for distance or time. Long lists show a page at a time.

## Why
With one list, what is seen and what a press is meant for cannot differ. An order by distance would make plates come and go while the camera moves. Fewer plates from high up would have been calmer, but the owner chose as many as fit (2026-12-31, sheet drive-calls/campaign-map-look on the shelf). Pages cost the same for any number of rows; a list that scrolls and builds only what is in view would have needed the height of every row beforehand, and the shared layout code, which belongs to other work.

## Consequences
A list that can grow goes through the one function that makes pages. A thing without a plate must still be met by the mouse. A foe beside the company can lose its plate to the company's badge until B-XXQDF5I6T7EHMIP3 is built.

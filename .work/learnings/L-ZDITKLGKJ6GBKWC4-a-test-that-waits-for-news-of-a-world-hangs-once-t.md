---
date: 2026-12-31
read_if:
  - you write a test that steps a campaign's host in a loop until a client has heard something
  - a transport test hangs after a change that has nothing to do with the link
refs:
  - core/campaign_net/transport_test.pmr#test_transport_goes_on_after_the_road_was_cut
---

# L-ZDITKLGKJ6GBKWC4 A test that waits for news of a world hangs once that world stands at an encounter

## Observation
At an encounter and at its aftermath the game stands still until a player orders something. A loop that steps the host until a client hears news of the world never ends there. `test_transport_goes_on_after_the_road_was_cut` was free of this only as long as its random course did not come to a meeting, and Scouting moved that course.

## Why it matters
It looks like a fault of the link, far from its cause. Such a loop needs a player who answers what the world asks, or news of its own making, and a most number of steps after which it says what the world stands at.

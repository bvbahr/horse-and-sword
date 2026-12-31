---
created: 2026-12-31
---

# B-L2FWVPDRRQZCEXV3 Loose ends in how the campaign's carters and parties find and pay their way

## Why
Found while the campaign's simulation was made fast (U-KP5QYBLBPWI2HXXB). None is new.

- A loaded carter can be pinned at a settlement for days by a raider nearby, and the buyer's silver stays reserved for as long.
- An office holder pays nothing at a toll of their own (`pay_toll`, `carter_can_cross_edge`), but the search for a way (`cost_for_party` in `core/graph.pmr`) counts the toll and shuts out a holder who could not pay it.
- The content may set `max_trade_hops` up to 8, but `find_cheapest_supplier` looks two roads out at most.
- A coin of toll weighs 0.25 in the search over land (`core/campaign_world/nav_cost.pmr`) and 0.15 in the one over roads (`cost_for_party`).
- The night hours, the 0.45 of carriage in `find_cheapest_supplier` and the price curve in `reprice_node` are numbers in code that belong in content.

## Done-when
- A carter who cannot leave gives up after a time: the load goes back and the silver is free again
- A holder's own toll costs nothing in the search either, and a coin weighs the same over land and on roads
- `max_trade_hops` means what it says, or takes no more than 2
- The numbers named here come from the content

## Notes
How the carter was seen: campaign-spike/evidence/p1-fault-check.md on the shelf, fault 3.

---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - The player's own mark does not cover the standard of their company when they stand behind its bearer
  - With the standard out of view the screen still says which company is selected, and that an order was refused
  - A refusal shows on the company that refused, not on the next one selected within its 0.6 s
  - The owner has seen the sign on the screen and is content with it, or has chosen to go without
---

# task/selected-company-seen

## Purpose
A player who cannot see their company's standard knows neither which company they command nor that it refused an order.

## Scope
In: a refusal that belongs to its company; the own mark clear of the standard; the same sign small on the screen while the standard is out of view
Out: lists of companies, orders menus, the look of the sign on the standard

## Context & constraints
The owner chose the sign on the standard (D-LD2B5XNWBKVKG5DG) and wants the fewest markers (D-L4D3JETRYKL32WPX), so what goes on the screen is theirs to judge: at a fixed place, or at the edge of the picture nearest the standard. Brief: gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-selected-company.md.

### Origin
Promoted from backlog: B-ZGOAWEEVVTHV2SYI The player can always see which company is selected, and that it refused

### Why
The standard now carries the only sign of the selected company, and there are moments when the player cannot see it.

### Done-when
- The player's own mark does not cover the standard of their company when they stand behind its bearer
- With the standard out of view the screen still says which company is selected, and that an order was refused
- A refusal shows on the company that refused, not on the next one selected within its 0.6 s

### Notes
Found by the designer and the reviewer of the selected standard (2026-12-25). In first person inside the ranks the own standard is overhead and mostly out of sight. Whatever goes on the screen for it is the owner's to judge, since markers are kept to the fewest (D-L4D3JETRYKL32WPX).


## Next
A worker builds it on branch selected-company-seen. Then a review, and a sheet for the owner with both places.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

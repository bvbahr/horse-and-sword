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
awaiting: owner
awaiting_since: 2026-12-26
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
Hold: The owner chooses the sign's place and judges the lower mark on drive-calls/2026-12-26f-on-the-screen

Built on branch selected-company-seen (63ca116, pushed) and reviewed. On corner: merge main in (one conflict in client/main.pmr: keep main's line and add marks::SCREEN_BLOCKS to the marks of stage::show), check, merge, record. On edge: gpc21:/scratch/agent1/horse-and-sword/scratch/selected-company/at-the-edge.patch shows the way. On none: only ead9675 and 863e0d3 go in.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Reviewed on 63ca116 (Claude Fable, 2026-12-26): nothing above low. Merged with 473e29d in a copy, check, net:hash 0x62f4b749f8746e51 and smoke pass. The least alike pair of arms differs over 10.7 % of the cloth (bound 5 %); one change of the sign per crossing in 659 frames; the cost is within what main's own runs differ by at 5,040 men; the silent host's line and the sign never touch. The review's empty frame for a player who bears cannot happen: no player's fighter carries a standard (core/battle/world.pmr#raise_standards).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: the sign of the selected company also stands on the screen while its standard is out of the picture; supersedes D-LD2B5XNWBKVKG5DG, if the owner takes it
- [ ] backlog: the sign on the screen: none while the standard is seen edge on or from straight above; and take the bearer from the host's word (client/served.pmr bearers) rather than the first in the walk who fell within 0.25 s, which can move the sign once more

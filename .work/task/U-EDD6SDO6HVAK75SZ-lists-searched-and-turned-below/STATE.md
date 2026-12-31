---
phase: execute
parent: U-GROKONLCXAIQMLC6
owner:
  - BR
  - claude (agent1)
created: 2026-12-31
success_criteria:
  - A list with more than one page has the same four buttons under its last row as over its first, and a press on either turns the page alike; a list of one page looks as before
  - In every list that can grow past one page the player can type part of a name and sees only the rows that match, over all pages, with how many match of how many; clearing the text gives the whole list back
  - While the player types, no key moves the company, the camera or the clock, or closes or opens a panel, except the keys that end the typing
  - Searching shows nothing that the list without it would not show, so it tells a player nothing that their company does not know
  - With the big map (1,000 settlements, 5,000 parties) every panel, searched and not, keeps the frame of 8.0 ms at the 99th percentile and 12.0 ms at most on deb19.lan
  - mise run check and run:campaign-smoke pass on the merged code, and an independent review leaves nothing at medium or above
  - The owner has seen the lists with buttons below and the search, and says whether they will do
awaiting: owner
awaiting_since: 2026-12-31
---

# task/lists-searched-and-turned-below

## Purpose
A player finds a row in a long list of the campaign by typing part of its name, and turns the page from below the last row as well as from above the first.

## Scope
In: the lists of the campaign's panels (`campaign_client/panels.pmr#long_list`): the buttons under the page as well as over it, a field to type in, and rows left out that do not match.
Out: a search over the map itself, a new order of rows, searching the battle's or the game's other screens, and what a row shows.

## Context & constraints
- The owner's words, 2026-12-31, to the question whether pages of 25 rows are right: "Yes, with the buttons under the page as well", and "also needs a search function" (gpc21:/opt/coding/share/horse-and-sword/drive-calls/campaign-map-look/campaign-map-look.answers.jsonl, `long-lists`).
- Work is on the branch `campaign-lists`, cut from `campaign-spike`, and goes back into `campaign-spike`, never to `main` (U-GROKONLCXAIQMLC6).
- Nothing in the campaign takes text yet, and the client's keys are read as keys that are down, not as letters. The player's keyboard may be of any layout. A pack's names are printable ASCII only: the loader refuses others, and the font has no letters for them.
- `client/ui/{layout,draw}.pmr` belong to other work and are not changed here.
- The branch `campaign-skills-screens` of agent2's lead (U-W2ZITUQZTTTQVUO2) is at work in `campaign_client/panels.pmr` too and adds parts to the ledger with `long_list`: keep its call the same or as near as can be, and the change to that file small.
- Plan and design by an opus subagent, code by a sonnet subagent, both at effort xhigh; reviews by GPT 6.3 astra through pi (the owner, 2026-12-31).
- Decisions: D-I4IFUNWAMROAIRUS, D-QSGDXO4AX5X5LWRB.

## Next
Hold: The owner's answers on drive-calls/2026-12-31-long-lists (lists-look, search-in, search-kept, panel-frame)

Built, reviewed and merged into `campaign-spike`, where what the answers ask for is built too. The sheet is gpc21:/opt/coding/share/horse-and-sword/drive-calls/2026-12-31-long-lists/long-lists.ask.json: whether the lists will do, what a search looks at, whether it stays when a panel closes, and whether 9 ms at p99 will do while a panel is open. Then the harvest, and the coder's folder gpc21:/scratch/agent1/horse-and-sword/scratch/U-EDD6SDO6HVAK75SZ-coder goes.

## Evidence
- At `5ae2a950`, whose code is that of the merge: `mise run check` and `mise run run:campaign-smoke` pass (gl_errors 0).
- The review by GPT 6.3 astra asked for six mends and, after them, for nothing more: gpc21:/opt/coding/share/horse-and-sword/campaign-spike/reviews/lists-code-review-r1.md and -r2.md. Its seventh point, more than eight presses in one round of the loop, was turned down.
- The frame on deb19 with the big map, 28 runs of 300 frames: at most 11.78 ms, so the 12.0 hold; more than 8.0 ms at p99 in 13 runs, up to 8.86, nine of them with the ledger. The code before the change does the same (ledger 8.12 to 9.24 before, 8.13 to 8.98 after), so the criterion was not met before either and is the owner's call. Log: `campaign-spike/evidence/perf-p5-lists-search-deb19.log` on the shelf.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: text comes from SDL's text input and is taken from the queue before the game reads its keys, so no key needs to ask whether the player types; every list is matched anew in each frame, except the people's, which keeps its matches, since 5,000 names cost 0.6 ms a frame on deb19
- [ ] learning: in pomar, the body of `for x in f(…, block)` is read as the block of `f`, and the length of an array must be a named constant
- [ ] backlog: `client/scroll.pmr` can lose steps of the wheel that arrive between its take and the poll; SDL's mark for the end of a poll would hold them
- [ ] backlog: a content pack cannot use names beyond ASCII, for the loader and the font
- [ ] backlog (owner): Escape during an open encounter, with no panel open, quits the campaign

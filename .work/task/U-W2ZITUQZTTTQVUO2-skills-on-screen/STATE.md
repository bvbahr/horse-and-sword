---
phase: execute
parent: U-QR225ZH2H6TNE3D3
owner:
  - BR
  - claude (agent2)
created: 2026-12-31
success_criteria:
  - The ledger shows, for each player's character who travels with the company and the seat's own first, every skill with its score and what raised it last, and every kind of weapon with its rank and what the next one asks for; nothing of anybody else
  - The aftermath of a battle says who learned what from it and from which blows, and where a rank with a weapon was reached, on the host and in every client's picture alike, and shows no such part when nobody learned anything
  - Help says how skills and ranks grow, with the ranks and what they ask for filled from the pack
  - Both packs name ranks and kinds of weapon in their own words, no pack's word is in the code, and a pack that leaves one out, names one twice or names an unknown one is refused by name
  - The picture test wants every new kind of line on both packs, one skill without a last cause among them; casualties and spoils stay in reach in the smallest window the client allows
  - The ledger with the new part and the aftermath keep the frame of 8.0 ms at the 99th percentile on the measuring host
  - mise run check and run:campaign-smoke passed on the merged code, and an independent review with nothing at medium or above
---

# task/skills-on-screen

## Purpose
A player sees what their character has learned, what from, and how far the next rank with a weapon is.

## Scope
In: step 7 of the slice's `PLAN.md`, as "What the player sees" in its `DESIGN.md` describes it.
- **Names.** Ranks and kinds of weapon have ids only, in `content/battle/skills.json`, which this slice may not change. Each pack names them in its own words in `vocab.json`: `weapon_ranks` gets a `name` for each rank and begins with the battle's default rank at a practice of 0, and a list `weapon_kinds` names every kind. A pack that leaves one out, names one twice or names an unknown one is refused by name.
- **Ledger.** A part "Skills" for the characters who travel with the company, the seat's own first: every skill of the pack with its score and what raised it last, if anything did; and every kind of weapon with its rank, the practice, and what the next rank asks for, if there is one.
- **Aftermath.** A part that says what the battle taught, from `aftermath.learned` and `aftermath.practised`: score before and after with the blows it came from, and the rank before and after where it changed, or how far the next one is where it did not. The seat's own first, others with their name. Nothing is drawn if nobody learned anything.
- **Help.** A page that says how skills and ranks grow, with a table of the ranks filled from the pack.
- The picture test wants each new kind of line on its surface, one skill without a last cause among them, and the bench of panels can open the ledger at the new part.
Out: values and pace (step 8), the Sight tab (B-L7F6VEV3W2DQJ4VJ), gear, any change of what rows, saves or digests hold.

## Context & constraints
- `campaign_client/panels.pmr`: `build_ledger_body`, `render_ledger_part`, `build_aftermath_modal`, `render_casualty_line`, `help_table_rows`, `help_table_head`, `help_table_row`, `long_list` with `pal::Section`. Build with these; no new look. The lead of U-KP5QYBLBPWI2HXXB has agreed to changes there and has no work under way in that file.
- Everything needed is in the mirror already: `people[..].broad_skills`, `last_growth`, `weapon_practice`, and the aftermath's two lists (D-QSGDXO4AX5X5LWRB: a new thing shown needs a row, and these have one). They are told of whoever is with the company, and to its seats alone: of anybody else the client holds the pack's scores, so the ledger shows nobody else.
- `growth.pmr#weapon_rank` gives the rank for a practice. The next rank is the first entry of `weapon_ranks` above the practice.
- Scores and practice are shown with one decimal: a meeting raises a score by less than 1.
- No story text in the live screens, and no pack's name or word in the code. `vale_alt` has its own names for skills, and gets its own for ranks and weapons.
- An aftermath can come up in a small window: its height is bounded, and casualties and spoils must stay in reach.
- A frame of a panel has 8.0 ms at the 99th percentile on the measuring host (`--bench --bench-panel`).
- No file in `content/battle` or `core/battle` changes, nor NET_VERSION or SAVE_VERSION.
- Decisions: D-KFSHJL3IKMMU7E5P, D-O6FWF2GJDJIBYTJA, D-7L52R77YM5E56AE5, D-276EKLXEQU6ORKZO. Learnings: L-GO3UXRSTZW5XNQAK for the picture test.

## Next
A coder builds it on branch `campaign-skills-screens`.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

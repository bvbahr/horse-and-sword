---
phase: finalize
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
Close, and merge into `campaign-skills`.

## Evidence
On the code of 452e128c, which holds `campaign-skills` with Scouting as it was closed:
- **`mise run check`** passed: core 853 tests, client 428, campaign client 124 and the smaller suites, none failed. **`run:campaign-smoke`** passed at the first try (41 battle frames, aftermath reached, no fault of the graphics library).
- **Ledger, aftermath, help:** the eight tests of `campaign_client/skills_test.pmr` read all that is written there, for both seats and in three windows; the picture test wants every new kind of line in both packs, compares host and client, and has a skill without a last cause. Pictures of both packs: `campaign-spike/evidence/2026-12-31-skills-screens/` on the shelf; their scores and lessons are staged.
- **Names:** the loader's tests refuse a rank or kind left out, named twice or unknown, an empty name, and a first rank that is not the battle's default at 0.
- **Smallest window:** at 800x600 casualties, lessons, spoils and all buttons are in reach, with the longest lists. The help page is not: every page with a table runs over the edge there, as before (B-H6TR6TXVP733YSEK).
- **Frame on deb19** at 1920x1080, three rounds, both packs and the big map (`bench-panels-deb19.log` beside the pictures; measured before the mends of the review, which add no work to a frame): the processor's frame has at most 2.19 ms at the 99th percentile and 5.8 ms at the longest, against 8.0 and 12.0. The Intel card's whole frame with the ledger open is 17.3 ms in the vale at the 99th percentile, the same as before this task (`bench-before-after-deb19.log`), and up to 18.2 ms in `vale_alt`; the 16.67 ms of U-KP5QYBLBPWI2HXXB are for the map without a panel, where it has 12.3 to 13.4 ms.
- **Picture test over 40 seeds and pack**, old code beside new: 9 and 8 of 80 fail, always for one of the three older lines of B-RFGNTMTUHU6K52BL; host and client never differ.
- **Independent review** (a Claude that wrote none of it) of 36a163e6..7ad6f1e7: nothing at medium or above. Mended of its low findings, in 452e128c: the ledger showed a player whose own character is elsewhere the pack's scores of the others as if they were today's; the help did not say that a party met within the last day teaches nothing; three breaks that no test noticed, each tried again and noticed now. Left as they are: a bar below 0.05, which reads as 0.0, and two ranks of equal worth, of which no pack has any.

## Harvest
- [x] decision: each pack names ranks and kinds of weapon, and begins with the rank everybody has: D-MZX5EBYH72HODUCS
- [x] learning: a line of text more moves the course of the picture test, and what fails is compared before and after: L-GO3UXRSTZW5XNQAK
- [x] backlog: help tables and the map's bar in a window of 800 pixels: B-H6TR6TXVP733YSEK
- [x] a gain too small for one decimal, for step 8: noted in the slice's `PLAN.md`

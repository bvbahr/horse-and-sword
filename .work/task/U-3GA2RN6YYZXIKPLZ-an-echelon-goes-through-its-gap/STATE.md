---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-02
success_criteria:
  - An echelon sent through a gap goes through it, unless the gap is closed by a foe
  - It returns to a mission just left only when something in the battle changed
  - Nothing new is saved unless the design says why, and net:hash and save:resume pass
---

# task/an-echelon-goes-through-its-gap

## Purpose
The company that should follow a breakthrough into the gap is sent, called back before it has moved, and sent again. Whoever watches sees it turn on the spot, and the gap that was fought for is not used.

## Scope
In: how the army commander sends the second echelon through a gap, keeps it on its way and calls it back (`core/battle/ai.pmr`, `ai_plan.pmr`, `ai_assess.pmr`, values in `content/battle/ai.json`), a test.
Out: when the commander chooses a breakthrough, whether it wins by it, the other missions of reserves (U-ETO5IHQAAX74ARWG), balance.

## Context & constraints
- In 8 of 45 battles of `army_center_breakthrough` the echelon goes back to a mission it was just taken from, 14 times in all and 12 of them with nothing changed in the battle.
- The way round the spearhead is asked anew every second from where the echelon stands. It wheels for about 10 s first, and after 1.4 m of that the way counts as blocked; two seconds later there is one again.
- When the foe in the gap falls it is sent at the next, 100 m off, and dropped 5 s later, because `breakthrough_breach_window_ticks` has run out.
- D-BAJ73I22QFXZ6AM7: what ends an order may not be something that carrying it out changes. D-JLP7I6PUXVG6TM73: take up by what is near, let go by what turning cannot change.
- The choice comes from saved state, is the same on one thread and on four, and allocates nothing in a tick. No balance and no outcome is owed.

### Origin
B-UCIJZQHP4LXYTGBJ, found 2027-01-02 by the design of U-ETO5IHQAAX74ARWG. The tool that counts missions is on the shelf, companies-keep-their-foe/missions/.

## Next
A coder builds the mend that was tried (design, trial and counts on the shelf, companies-keep-their-foe/echelon/). The echelon waits behind the spearhead's shoulder and not behind its back, so that its way is straight ahead; the way it was given holds until it is walked; only a healthy foe in the gap calls it back; if its foe falls on the way, which is what opens the gap, it goes on to the next. In the trial 40 of 45 pass the spearhead's front, where none did.

Taken by the lead: the reserve is then away for about a minute, and pressed companies wait longer for help (2,601 s over 45 battles, 204 s before). That is the price of a breakthrough that is carried out, and no balance is owed.

## Evidence
Landed on main as b31e90cb. Counts, design, tool and reviews are on the shelf, companies-keep-their-foe/echelon/ and companies-keep-their-foe/reviews/echelon-1.md, echelon-2.md.

- An echelon goes through its gap: 40 of 45 pass the spearhead's front in `army_center_breakthrough`, and 37 of 45 on unseen seeds; none did before. The longest stood 6 and 7 s. No foe called one back in those battles: only the tests show the recall.
- It returns for nothing 0 times in those 90 battles (11 times in 45 before).
- Nothing new is saved; net:hash and save:resume pass.
- On d8682d2f: check, check:traps (706), net:hash, save:resume and smoke (12 PASS).
- Price: over 405 battles the pressed companies nobody helps go from 149 to 237, counted before the two rounds of fixes.
- Not looked at on screen.

The second review's medium, a second leg that passes half a metre too near a spearhead turned by 30 degrees, is dismissed: two companies of one side brush there and make room.

## Harvest
- [x] decision: an echelon keeps the way it was given until a foe stands on it: D-CFSMAZNXEA3MDEA3
- [x] backlog: a reserve sent off is taken back within seconds: B-T6EM6L3UUXBEFNUN

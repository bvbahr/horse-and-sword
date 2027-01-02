---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-02
success_criteria:
  - No reserve is given a mission and has it taken back within seconds, unless something in the battle changed
  - A reserve still comes as soon as now when its ally is pressed
---

# task/a-reserve-keeps-its-mission

## Purpose
A company in reserve is sent to help an ally, then to screen a flank, then at a foe, and back, every few seconds. Whoever watches sees it turn on one spot to another foe with each, with nobody fighting, as if nobody led it.

## Scope
In: how the army commander gives a reserve its mission, keeps it and takes it back (`core/battle/ai.pmr`, `ai_plan.pmr`, `ai_assess.pmr`, values in `content/battle/ai.json`), the second echelon of a breakthrough, a test.
Out: whom a company faces under one mission (U-IIMJGVOVUJ2Q2XNN has done that), new missions, how well the commander plans, balance.

## Context & constraints
- 10 of the last 14 unexplained returns to a foe in 690 battles are this, all in `coop_adaptive`, company east-rear. The echelon of `army_center_breakthrough` is sent at a foe 80 m away and is back to reinforcing a few seconds later.
- D-ERTKHWE7GACYMUZU and D-W7372W4XQZPDEO6G say how reserves and plans are kept; D-BAJ73I22QFXZ6AM7: what ends an order may not be something that carrying it out changes; D-JLP7I6PUXVG6TM73: take up by what is near, let go by what turning cannot change.
- The choice comes from saved state, is the same on one thread and on four, and allocates nothing in a tick. No balance and no outcome is owed.

### Origin
B-7DDI554KGZHXLC3G, found 2027-01-01 by U-IIMJGVOVUJ2Q2XNN. The tool that counts turns and its figures are on the shelf, companies-keep-their-foe/.

## Next
Done: on main as `f95b39bb`.

## Evidence
On `5a243ef9`, whose code is main's, against main before it, 405 battles (counts and tool on the shelf, companies-keep-their-foe/missions/):
- Reserves turn back to a foe they just left for nothing once, 21 times before. Of 280 short missions of reserves and echelon that ended for nothing 135 are left: most are a helper sent on to an ally who is pressed from one who holds without it, 20 a company that goes at the foe it screened against, and about 27 the echelon's, which is U-3GA2RN6YYZXIKPLZ.
- Of 1,057 companies pressed before and after, 71 get help sooner, 17 later, all in `tactical_flank`: by 1 to 18 s, and one never, where it took 38 s. Companies pressed at all: 1,178 before, 1,080 now; of them never helped 233 and 149.
- Cavalry turns back for nothing 11 times, 8 before: B-22X7GJV3J34IQMEZ.
- check, check:traps (707), net:hash, save:resume pass; smoke 12 PASS. Smoke ran green only after the landing: its first run failed for a linker another project had put on the host's path, and the lead landed without having read that.
- Two reviews by astra (reserve-r1.md, reserve-r2.md on the shelf): three findings mended, the second look says "land it".

## Harvest
- [x] decision: D-D4FNKLDNFMNMBF6E
- [x] backlog: B-22X7GJV3J34IQMEZ
- [x] process: results of a check are read before the landing, in a command of its own; the drive's script now says at its end whether all passed

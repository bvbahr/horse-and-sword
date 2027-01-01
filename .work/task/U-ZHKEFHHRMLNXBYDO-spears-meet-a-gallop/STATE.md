---
phase: finalize
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - A man on foot with a spear or fork who sees a horse come at him begins his thrust so that it lands as the horse comes within reach, whether a soldier or a player rides it
  - 'Staged charges at a full gallop into a line of spears: how many riders are stopped, before and after, is reported'
  - Battles before and after are reported; nothing is tuned for them
  - A blow begun at a horse that is slower than a spear can stop, or by a weapon that stops no horse, begins as it does today
  - Each has a test that fails without the change, net:hash is the same at 1 and 4 threads, and a tick of the crowded battle costs no more than before
  - An independent review leaves nothing at medium or above, and mise run check and check:traps pass on the merged code
---

# task/spears-meet-a-gallop

## Purpose
A player who rides at a line of spears should have to think first, as the owner wants it. Today only slow horses are ever stopped by men on foot, so a gallop into spears is free.

## Scope
In: when a soldier on foot begins his thrust at a horse that comes at him (`core/battle/sim.pmr#steer_agent`).
Out: a braced pike (B-3G3MYWJ3FFC35SHS). What a spear does to the horse it hits (D-2YLXXFG42LOA5CWF). Any value tuned for who wins. How riders answer a line that stops them.

## Context & constraints
- From B-HQWJ7LSHXAKAGCGN. The owner said yes on 2026-12-27 (drive-calls/2026-12-26g-spear-and-blow, `foot-spears`), told that riders' charges get much weaker for it and that how much is reported, not tuned.
- The weapons' lengths it was to wait for are on main since 104412eb.
- He begins the thrust once the horse is within reach, and it lands 0.45 s later, when the horse is 3.4 m further on. In army_personas (seed 1, 150 s, before the lengths) lances stopped all 68 riders who went above 6 m/s, men on foot none; the fastest horse a man on foot stopped went 5.4 m/s. Players at a full gallop were not staged.
- Riders already lead their target (`core/battle/sim.pmr#predict_charge_hit`).
- The branch contact-on, which the owner holds, changes the choice of a blow at the same place, so the change stays small and in one place.
- Code by a sonnet subagent at effort xhigh; review by GPT 6.3 astra through pi (the owner, 2026-12-31).

## Next
Close.

## Evidence
Landed on main as dbc19bb1. Trials, probes and both reviews are on the dert shelf: spears-and-horses/meet-a-gallop/ and spears-and-horses/reviews/meet-a-gallop-r1.md, -r2.md.
- Staged charges head on at 7.5 m/s, 120 of each: spears stopped 26 soldiers before and 120 now, players 0 and 120; forks 21 and 120, players 0 and 120.
- Battles: `coop` over six seeds, riders left of 200: west 69 to 106 before, 46 to 78 now; east 40 to 85 before, 1 to 22 now; the east won six of six, now four. `army_personas` plays out the same. `pace-coop`: the end 129 to 133 s after the first fallen.
- Slower horses, weapons that stop none, a withdrawal, a committed guard, a drawn-back blow and the nearest of two horses each have a test in `core/battle/meet_test.pmr` or `sim_test.pmr`, and the host's judgement one in `core/net/fight_test.pmr`; each was broken on purpose and failed, but for lists that are never cleared, where the longer horse tests do not end.
- net:hash the same at 1 and 4 threads (`0x80900419a4c8accf`), save:resume 300 of 300 ticks, smoke 12 passed, on 386fadc3.
- Cost, median tick of 8 interleaved rounds against the parent: `crush`, the crowded battle, 2.324 against 2.321 ms at 1 thread and 0.912 against 0.911 at 4, within the spread. Elsewhere it costs more: the thick of `coop` 0.030 ms at 1 thread and 0.019 at 4, its approach 0.028 and 0.012, where the sim has 33 ms. Accepted for what it buys.
- `mise run check` and `check:traps` (679 passed) on 568dad49, which is what landed. No Windows run: nothing of the client, the server or the net changed but a test.
- astra's second look leaves two lows, both in B-ITDMPHNKSVYJPXHG.

## Harvest
- [x] decision: D-QSKPGJURG5NUFMGU
- [x] learning: L-3VHE6IK3Y25Y2RIG
- [x] backlog: B-ITDMPHNKSVYJPXHG

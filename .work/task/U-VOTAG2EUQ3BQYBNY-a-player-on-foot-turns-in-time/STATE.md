---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-02
success_criteria:
  - It is known how fast players' men on foot turn today against soldiers, what of it others see, and which blows and guards a limited rate would change
  - A player's man on foot turns at a rate that content sets, the same on the host and in the player's own forecast, and his blows and guards go where he is drawn to face
  - The owner has chosen the rate from clips and figures, or that the player's man goes on turning at once
  - check, check:traps, net:hash, save:resume and smoke pass, and a Windows run
awaiting: owner
awaiting_since: 2027-01-02
---

# task/a-player-on-foot-turns-in-time

## Purpose
A player's man on foot faces the camera in the same instant, even right round, while he draws back a blow or holds his guard. Whoever fights him sees him jump about and cannot get beside or behind him. Soldiers and, soon, all horses take their time.

## Scope
In: the turning of every player's man on foot, on the host, in the forecast and on the screen, in first and third person; the crosshair while the body still comes round.
Out: soldiers on foot, who already turn at a rate (D-PQKRP7TP742ZRI5A); horses and the trunks of riders (U-5WNCSXKY25VACZK4); the camera, which goes on following the hand at once.

## Context & constraints
- The owner chose this on drive-calls/2026-12-21b-strafe-arc (`soldier-turn`: `turn-rate-all`, "starting at 180 degrees a second"), before soldiers had a rate. They were then given 360 to 450 degrees a second (`foot_turn_deg_s` in content/battle/brains.json).
- A blow goes where the player's man faces at the release, and is aimed while it is drawn back (the same sheet, `arc-at`: `release`; D-2TVDGNTQUKDEOZSP). The host believes a blow's facing only near what the steers gave (D-MH5F4IX5YALQHA3Y).
- It builds on the branch of U-5WNCSXKY25VACZK4, which touches the same files, and lands after it.
- Balance is owed to nobody: how long battles last does not hold it back.
- Promoted from B-ZBHFWXFHBX65QY5Z.
- The design, its trial, counts and tools are on the shelf, a-player-turns-in-time/; the trial also lies uncommitted in the worktree. The man turns toward where his player wants him to face, and a blow goes as far as he has turned when it lands, toward where the player looked as they let it go. The host works that out from the inputs and believes no facing.
- Today a click right after a quick turn misses the foe it goes through on the player's own screen, since the host believes a blow's way only within 60 degrees of what it had. The rule mends that at every rate, at once included.
- The shipped battles seat every player on the same side, so no player's guard stands against a player's blow.

## Next
Hold: The owner says how fast a player's man on foot turns and where a blow goes while he turns: gpc21:/opt/coding/share/horse-and-sword/drive-calls/2027-01-02-turn-on-foot/turn-on-foot.ask.json (since 12:38 on 2027-01-02)

The questions are `turn-speed` and `blow-turns`. Whatever the answers, the same designer first settles what astra's review (reviews/sheet-review-r1.md there) found in the rule, before anything is built:
- the host reckons the facing in three places: the steers that still wait are turned without the swing that overrides them, and up to six ticks are added for the screen's delay. It wants one history of the facing that the host bounds, for judging and for drawing, and a count of what a client that lies about its delay or its look gains against an honest one;
- the bench's degrees say how far a drawn way lies from the edge of what is covered, not how far drawn and ruled ways are apart; the bound on guards did not hold (8 of 480, where today 26 are ruled otherwise), nor the one on corrections, which jump for one picture.

Then a sonnet coder builds it after design.md, "For the coder", once the turning horses are on main. With `as-let-go` the blow's way has to be tried first.

## Evidence
- Before any rate: a player's man faces anywhere within one tick, soldiers turn at 360 to 450 degrees a second at ease and at 252 to 351 behind a guard or a blow. Clicks right after a turn of 180 degrees in 0.2 s: 0 of 12 reach the foe today, 12 of 12 in the trial at 180 to 720 and at once (shelf, a-player-turns-in-time/counts/).

## Harvest

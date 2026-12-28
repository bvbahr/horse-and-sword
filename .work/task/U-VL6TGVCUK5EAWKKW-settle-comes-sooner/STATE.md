---
phase: execute
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - A soldier on foot settles about 150 ms sooner after a halt than on main at 404a338, in a battle as in the halt scene, measured from the frame it stops
  - The settle still ripples through a company, no softer or harder than before, and never shows on a soldier still marching
  - The owner has seen it before and after in a clip
awaiting: owner
awaiting_since: 2026-12-26
---

# task/settle-comes-sooner

## Purpose
The owner finds the settle after a halt still too late: "the post-halt settle for on-foot soldiers should be adjusted by moving it ~150 ms earlier" (2026-12-26). It was moved once before, on 2026-12-20 (D-FWWZRFA3A4RE5KW7).

## Scope
In: when the settle of a soldier on foot begins.
Out: horses, how strong the settle is, how long the ripple through a company takes.

## Context & constraints
Drawing only, on the client: no battle, save or handshake changes.

## Next
Hold: the owner judges the clips on drive-calls/2026-12-26a-settle/settle.ask.json

Apply the owner's answer on drive-calls/2026-12-26a-settle/settle.ask.json: "good" closes the unit; "earlier" or "later" moves stands_in_s and delay_max_s by what they write.

## Evidence
The review of af9a561 found that one speed did two jobs there, so men who closed up slowly no longer settled when they stood; the figures below are of the mended version.

Bounds, written before measuring: from a march the settle's most 120 to 180 ms sooner at the median, and its spread no more than a fifth narrower; after closing up slowly no later and no more halts bare of it; no more nods in men who go on; no greater jump in a frame.

The settle's most after the stop (under 0.2 m/s), main against the branch, tenth / median / ninetieth in ms:
- halt scene 210 / 280 / 390 against 60 / 130 / 210;
- four_tiers from a march 110 / 290 / 430 against 10 / 160 / 290, after closing up -100 / 310 / 450 against -100 / 260 / 390;
- army_refused_flank from a march 310 / 380 / 480 against 180 / 250 / 330, after closing up -90 / 10 / 110 against -70 / 0 / 80.

Nods in men who go on: 796 against 465 in four_tiers, 80 against 65 in army_personas, 226 against 155 in army_refused_flank. The greatest jump in a frame fell from 0.69 to 0.37 of the whole, though jumps over 0.2 are oftener.

Missed by one halt: 9 of 1144 slow halts bare in four_tiers against 8. The starts are spread over 0.28 s instead of 0.34 s, since men in battle brake too fast for braking alone to bring the settle so much sooner; the ripple is about a sixth shorter for it.

The reviewer measured the same and found the fixes sound; two low finds went to the backlog. A battle halt cannot be judged by eye yet, as the men turn about and round again there (B-5HYVYFPPBBFSAUWV).

## Harvest
- [x] decision: D-FWWZRFA3A4RE5KW7 says when the settle starts; bring it up to date with how it is told now
- [x] backlog: men turn about at a halt in battle (B-5HYVYFPPBBFSAUWV)
- [x] backlog: a very slow walk after braking spends the settle early (B-S6EEJYKPTY2CF2QD)

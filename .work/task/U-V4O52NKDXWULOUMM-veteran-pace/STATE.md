---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - claude (agent2)
created: 2026-12-31
success_criteria:
  - 'content/battle/skills.json holds the setting the owner chose on 2026-12-31: slow_at_zero 2.2, min_multiplier 0.25, half_gain_above_neutral 20'
  - run:observe shows a veteran striking about every 0.7 s and a beginner about every 2.6 s, and can still show the pace of before beside it
  - mise run check passes on the code merged with main
---

# task/veteran-pace

## Purpose
A veteran should feel unfair to meet: the owner found the difference between a veteran and a beginner too small, and chose a stronger one.

## Scope
In: the three values of the pace in `content/battle/skills.json`; the pace of before as a preset of `run:observe`, in place of "wide", which is now the weaker of the two.
Out: any other effect of skill in battle (harder blows, a quicker guard), which the owner may still want as a step of its own.

## Context & constraints
- The owner's answer of 2026-12-31 to the question `veteran` on gpc21:/opt/coding/share/horse-and-sword/drive-calls/2026-12-30-campaign-skills/campaign-skills.ask.json: "strong".
- Only fighters with a skill of their own are touched. Everybody else is neutral at 50, where the pace is the weapon's own at every setting.

### Origin
Promoted from backlog: B-QEGKELOFXAKGIQC2 Tune Model C novice-vs-veteran attack-cadence spread wider

### Why
In the initial blind playtest (society/skills-cadence-bout.answers.jsonl), BR found the baseline novice-vs-veteran cadence difference (56t vs 34t on swordsman) noticeable but too subtle and noted that a veteran vs novice should feel decisive ("unfair"). The baseline shipped in U-2HTHZVYAUZKES26M is accepted as good enough to merge alongside the M vs N observer fixture; a dedicated tuning pass should use mise run run:observe and --cadence A/B curves to settle shipped content/battle/skills.json values.

### Notes
Before this task content/battle/skills.json shipped neutral_applied=50.0, slow_at_zero=1.40, min_multiplier=0.50, half_gain_above_neutral=60.0. The preset "wide" of dev/observe_bout.py, now gone, tried slow_at_zero=1.85, min_multiplier=0.35, half_gain_above_neutral=35.0.
- 2026-12-30: asked again on gpc21:/opt/coding/share/horse-and-sword/drive-calls/2026-12-30-campaign-skills/campaign-skills.ask.json (question veteran), with bouts at four settings.
- 2026-12-30, 20 fights each at four settings of the pace: 90 beats one ordinary soldier (50) every time and two never, and so does 120, so pace alone will not make a veteran win against two; harder blows or a quicker guard would have to. Logs in bouts/against-soldiers/ beside the sheet.


## Next
The check on the code merged with main, then landing.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 0a82d22c, gpc21, run:observe --west swordsman:90/master --east swordsman:15/master --trials 20: the veteran strikes every 0.78 s and the beginner every 2.65 s, measured between blows (0.70 and 2.57 by the rule); the veteran won 20 of 20 with 73.6 of 120 health left.
- Review by an independent Claude, 2026-12-31: values, preset and help right; one high finding, that tests in six files (and sim_test.pmr, found while mending) still expected the old pace. They now take the pace from the content, and client/skill_readout_test.pmr alone states it in figures: 21 ticks for a veteran, 85 for a beginner, 47 for a veteran with an unfamiliar weapon, 17 at 135, 42 for everybody else. The changed tests pass by themselves.
- Verification of the fixes, 2026-12-31, the same reviewer: the high finding is closed and nothing at medium or above is left. Two low ones mended after it: the figures in mise-tasks/run/skills-bout, and a comparison in room_test.pmr that also held without the skill.
- 7d0ad159, gpc21, 2026-12-31: `mise run check` passed. Main has moved since, so it runs again on the merged code, without which landing is refused.

## Harvest
- [x] decision: the owner's choice of pace and why (D-SO6Z7JJDMIXHH22R)
- [x] learning: a changed value breaks tests that never name it (L-7EN7X5ETLRYHPKZM)
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

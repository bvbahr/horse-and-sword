---
created: 2026-12-26
---

# B-QEGKELOFXAKGIQC2 Tune Model C novice-vs-veteran attack-cadence spread wider

## Why
In the initial blind playtest (society/skills-cadence-bout.answers.jsonl), BR found the baseline novice-vs-veteran cadence difference (56t vs 34t on swordsman) noticeable but too subtle and noted that a veteran vs novice should feel decisive ("unfair"). The baseline shipped in U-2HTHZVYAUZKES26M is accepted as good enough to merge alongside the M vs N observer fixture; a dedicated tuning pass should use mise run run:observe and --cadence A/B curves to settle shipped content/battle/skills.json values.

## Done-when
- Owner reviews candidate cadence curves in mise run run:observe (1v1, 1v2/2v1, 2v2) and playable bouts
- Shipped content/battle/skills.json cadence parameters reflect the owner's chosen spread
- All tests and gates stay green

## Notes
Baseline content/battle/skills.json ships neutral_applied=50.0, slow_at_zero=1.40, min_multiplier=0.50, half_gain_above_neutral=60.0. Ephemeral --cadence wide preset in dev/observe_bout.py tests slow_at_zero=1.85, min_multiplier=0.35, half_gain_above_neutral=35.0.
- 2026-12-30: asked again on gpc21:/opt/coding/share/horse-and-sword/drive-calls/2026-12-30-campaign-skills/campaign-skills.ask.json (question veteran), with bouts at four settings.
- 2026-12-30, 20 fights each at four settings of the pace: 90 beats one ordinary soldier (50) every time and two never, and so does 120, so pace alone will not make a veteran win against two; harder blows or a quicker guard would have to. Logs in bouts/against-soldiers/ beside the sheet.

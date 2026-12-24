---
phase: execute
owner:
  - BR
  - Astra
created: 2026-12-24
success_criteria:
  - Reproduce an equal-potential cohort with alternative access rules, teaching, actual use, mastery and a level above 100.
  - Expose sensitivity, limitations and the threshold interpretation for BR on dert without fixing production rates.
awaiting: owner
awaiting_since: 2026-12-24
---

# task/skill-curves

## Purpose
Compare 0–100 soft-cap skills and proficiency thresholds over synthetic careers.

## Scope
In: reproducible browser study, paired synthetic careers, threshold and transfer cases, questions for BR.
Out: production XP, economy, character balance and milestone scope.

## Context & constraints
BR suggests 0–100 with a soft cap and proficiency unlocks. Equal potential, meaningful use, paid or useful work, teaching time, difficult mastery, partial transfer and acting-person credit apply. Keep all values experimental.


## Next
Hold: BR: compare the factor and specialty controls against the original thresholds.

Review Model C, independent specialties and the soft cap with BR. If rank jumps feel too large, test smooth application within each rank separately from discrete specialty unlocks.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Shelf e1bfeab society/Careers.html and checked skill-curves.ask.json. Node replays 6 × 80 calendars × 480 months with coaching, no coaching, delayed and absent proof. Chromium 360/1280 verified controls, summary and no errors. Default sword-to-axe month 327: one real success, broad 113.96 to 113.99, release 75 to 114 rounded, grow stays 75. At 40 years both sword and switching groups have median 94.5 under grow. Trial rates and ranks are not forecasts; real work is supplied, not caused by ability.
- Shelf f7bf3db extends Careers.html with BR’s provisional factor and separate future Skilled Axe shield effect. Node paired replays and Chromium 360/1280 verified factor-only, specialty-only, both and neither, no sword trigger. One 97.0 → 97.1 broad transition becomes 67.9 → 77.7 applied; discontinuities remain. 10 → 12 shield wear illustrative only (reviewed Gear.Shield has no durability). Updated unanswered dert choices.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

---
phase: execute
owner:
  - BR
  - Astra
created: 2026-12-24
success_criteria:
  - A repeatable playable melee comparison isolates one person-owned Model C effect on identical kit. Include neutral, novice, veteran and unfamiliar-weapon cases. Record BR’s feel verdict separately from measured results.
  - Validated content controls the example skills, proficiency mappings and effect. Show partial transfer, equal potential, no gear or tier multiplier and application above 100. Reject invalid content clearly.
  - Host, predicting clients and autonomous fighters agree on the applicable values. Verify handover, release, save/resume or explicit incompatibility, and deterministic replay across supported worker counts.
  - Neutral settings preserve existing combat. Measure 5,000-agent time, memory, save and wire costs against the same baseline within project gates; no per-tick skill-sheet broadcast.
---

# slice/actor-skills

## Purpose
Let players feel and verify the difference between a novice and a veteran using identical kit, without changing who owns the skill.

## Scope
In (approved 2026-12-25 via `society/skills-slice.answers.jsonl`: `scope=bout`, `effect=cadence`, `start=fixture`): a shared Model C actor skill and proficiency calculation, validated content (`content/battle/skills.json` + optional fixed-person fixtures), and repeatable playable melee comparisons isolating attack cadence (`cooldown_ticks`, time until next attack) on identical `swordsman` kit. Use authored starting practice, not XP. Compare neutral, novice, veteran, unfamiliar-weapon, above-100, opponent-veteran, and takeover/release cases. Inspect inputs, resolved values, and actual observed bout timing in an opt-in post-bout developer readout (`--skill-readout` + `mise run skills-bout` blind runner). See `DESIGN.md` and `PLAN.md`.

Out: attributes, innate potential, perks, specialty effects, XP accumulation, teaching, a complete catalogue, noncombat systems, character creation UI, weapon switching, AI tactics or `brain::SkillMod` changes, rank-based bonuses, post-swing guard locks, wind-up/damage/defence changes, or changing the takeover kit rule. Persistent campaign identity stays deferred until `soldier-record` (`U-B4RIGQINFMGKONCQ`) integrates.

## Context & constraints
Independent of M2. Merged `main` (`de91f50`; Save v22 -> v23, Wire v20) onto `actor-skills`. D-NI7THLLXTDZ7TRCR: apply proficiency once to skill, not equipment; 100 is soft. D-UDVIVHE7ZSLQRODQ and D-KFSHJL3IKMMU7E5P: no innate modifiers or tier bonuses. D-7L52R77YM5E56AE5 and D-SK633LYPSD52GBVT: control changes do not transfer practice. L-THJVU2UYSQ3XTF2T: steered kit and transient combat state may change; match captain and ranker kit (`swordsman`) for isolated comparison, and test actual takeover (matched and differing kit) separately.

Dependency: `soldier-record` (`U-B4RIGQINFMGKONCQ`) is on another branch (`Roll`/`Person`/`Muster` mapping `agent_index -> person_id`). Use a named, stable-key fixture (`content/battle/skill_fixtures/<name>.json` + scenario slot-to-person assignments) for isolated bouts; never key experience by seat, battle index, or troop kind. Do not fork `Roll` or merge old save layouts.

Compare host `core/net/fight.pmr`, autonomous `core/battle/sim.pmr`, and client prediction `core/net/fighter.pmr` / `client/served.pmr`. Preserve legal directional blocks, authoritative resolution, equal single/co-op behaviour, neutral bit-for-bit baseline, zero per-tick skill-sheet broadcast, and typed fail-closed content. Approval of a bout is not a decision to merge to `main` or ship the tuning.

### Origin
Promoted from backlog: B-LAUSP74POXC4JWN3 Attributes and skills for every actor: veterans fight better than levies

### Why
Players need to distinguish acquired ability from equipment and from the player’s own timing. The earlier mention of attributes below is historical; BR chose equal potential for the initial version.

### Done-when
See the slice success criteria above. Related troop behaviour B-BRJRCT7LUADWGP3N and weapon slots B-FHJTPXX24ELDZAWF remain separate.

### Notes
The owner, on the strafe sheet (2026-12-20), keeping one wind-up for all for now: "we have no RPG elements per se, but i'm seeing that we'll likely add character points/attributes/skills that affect this kind of thing. and likely have that for all actors! (if feasible) -> then a veteran is a veteran because of skills and experience as compared to a fresh levy". Wind-up, read and see chances, stance speed and the like would come from an actor's attributes; per-agent storage at 5k agents and the campaign's experience are the design questions. Ties to D-POAL7IKML5WCRJDP (an avatar looks like its gear).
- 2026-12-23, the owner on drive-calls/2026-12-23a-four-ways-playtest: 'we will add skill levels later, for all actors so e.g. a rabble-tier soldier vs a retainer-tier soldier attacks at different cadences and speeds, so this value should not be hard coded', and on the tricks: 'this should also be skill based: i.e. a rabble tier vs retainer tier should be differently good at blocking on the brain level, but before supporting this, we need to add skills themselves'. Today wind_up_ms, release_ms, see_chance and read_chance are values of content/battle/melee.json, one for every actor.


## Next
Implement Step 1 of `PLAN.md`: `core/battle/skills.pmr`, `content/battle/skills.json`, scenario fixture loading in `core/battle/content.pmr`, and fail-closed unit tests.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Owner answers recorded and applied: shelf `84d99cf` (`society/skills-slice.answers.jsonl`: `scope=bout`, `effect=cadence`, `start=fixture`).
- Merged `main` (`de91f50`) onto `actor-skills`; baseline `dp check` and `mise run check:static` green.
- Prior design and studies: shelf `society/skills-slice.md`, `society/actor-skills.md`, `society/skills-review-notes.md`, `society/Careers.html`.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

---
phase: initialize
owner:
  - BR
  - Astra
created: 2026-12-24
success_criteria:
  - A repeatable playable melee comparison isolates one person-owned Model C effect on identical kit. Include neutral, novice, veteran and unfamiliar-weapon cases. Record BR’s feel verdict separately from measured results.
  - Validated content controls the example skills, proficiency mappings and effect. Show partial transfer, equal potential, no gear or tier multiplier and application above 100. Reject invalid content clearly.
  - Host, predicting clients and autonomous fighters agree on the applicable values. Verify handover, release, save/resume or explicit incompatibility, and deterministic replay across supported worker counts.
  - Neutral settings preserve existing combat. Measure 5,000-agent time, memory, save and wire costs against the same baseline within project gates; no per-tick skill-sheet broadcast.
awaiting: owner
awaiting_since: 2026-12-24
---

# slice/actor-skills

## Purpose
Let players feel and verify the difference between a novice and a veteran using identical kit, without changing who owns the skill.

## Scope
In (proposed): a shared actor skill and proficiency calculation, exercised through one playable melee comparison. Use authored starting practice, not XP. Compare the same kit and opponents with only practice changed. First candidate: change time to the next attack only, not time to guard. Use matched loadouts in separate runs for familiarity, not a new inventory system. Inspect inputs and resolved values in a developer readout.

Out: attributes, innate potential, perks, specialty effects, XP accumulation, teaching, a complete catalogue, noncombat systems, character creation UI, weapon switching, AI tactics, rank-based bonuses, or changing the takeover kit rule. Damage, wind-up and AI guard judgement are separate later tests, not simultaneous modifiers.

## Context & constraints
Independent of M2. No production work until BR agrees scope and sequencing. Start from the reviewed actor-skills research plus main cb33377. D-NI7THLLXTDZ7TRCR: apply proficiency once to skill, not equipment; 100 is soft. D-UDVIVHE7ZSLQRODQ and D-KFSHJL3IKMMU7E5P: no innate modifiers or tier bonuses. D-7L52R77YM5E56AE5 and D-SK633LYPSD52GBVT: control changes do not transfer practice. L-THJVU2UYSQ3XTF2T: steered kit and transient combat state may change. Match captain and ranker kit for comparison, then test actual takeover separately.

Dependency: soldier-record U-B4RIGQINFMGKONCQ is on another branch. Establish a compatible person and assignment boundary before persistent integration. Use a named, stable-key fixture for isolated work only; never key experience by seat, battle index or troop kind. Do not fork the roster or merge old save layouts wholesale. Match the current save and protocol versions at execution. If identity integration is unavailable, stop before claiming persistent support.

Compare host core/net/fight.pmr and autonomous core/battle/sim.pmr with client prediction. Preserve legal directional blocks, authoritative resolution, equal single/co-op behaviour and typed, validated content. Approval of a test is not a decision to ship the tuning.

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
Hold: BR: confirm scope, first isolated effect and when execution may begin.

Apply the owner choices to scope and criteria. Verify current soldier-record interface and save boundaries before any integration. Keep outside M2.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Scope proposal only: shelf 4695a55 society/skills-slice.md and checked skills-slice.ask.json. Prior design and studies: society/actor-skills.md, skills-review-notes.md and Careers.html. No gameplay or integration proof yet.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

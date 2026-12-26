# Design: slice/actor-skills (U-2HTHZVYAUZKES26M)

## Owner Direction (2026-12-25)
From `skills-slice.ask.json` / `skills-slice.answers.jsonl`:
- `scope = bout`: shared Model C skill calculation and repeatable playable veteran-vs-novice comparison with authored starting skills.
- `effect = cadence`: modify attack cooldown (`cooldown_ticks`, time until next attack) only. Leave defence (`guard`, `see`, `read`, `guard_hold`, `guard_commit`), `wind_up_ticks`, `release_ticks`, and damage untouched; add no post-swing guard lock.
- `start = fixture`: fixed-person fixture keyed by stable `person.id` for isolated bouts now; wait for `soldier-record` (`U-B4RIGQINFMGKONCQ`) before persistent campaign integration. Do not fork `Roll`/`Muster` or merge old save layouts.

## Content Schema (`content/battle/skills.json` + optional scenario fixture)
1. **`content/battle/skills.json`** (loaded by `core/battle/skills.pmr`, hashed into `Content.digest`, restart-only: `applies_live("skills") == false`):
   - `skills`: 1..64 unique non-empty broad skill IDs (initial: `one_handed`).
   - `proficiencies`: 1..64 unique non-empty weapon-family proficiency IDs (initial: `sword`, `spear`, `lance`, `axe`, `club`).
   - `ranks`: 1..16 unique non-empty proficiency ranks with finite positive `factor` in `[0.05, 2.0]` (initial: `untried=0.50`, `novice=0.65`, `skilled=0.80`, `expert=0.90`, `master=1.00`).
   - `default_rank`: names one of `ranks` (`untried`) applied when a person has no explicit entry for a proficiency.
   - `weapons`: 1..64 entries mapping every weapon in `melee.json` (1:1, fail-closed on missing or duplicate weapon mappings) to `{ weapon, skill, proficiency }`.
   - `cadence`:
     - `neutral_applied` (`[1.0, 1000.0]`, initial `50.0`): applied skill where multiplier is exact `1.0`.
     - `slow_at_zero` (`[1.0, 5.0]`, initial `1.40`): multiplier at `applied == 0.0`, linearly interpolating down to `1.0` at `neutral_applied`.
     - `min_multiplier` (`[0.1, 1.0]`, initial `0.50`): asymptotic lower bound for `applied > neutral_applied`.
     - `half_gain_above_neutral` (`[1.0, 10000.0]`, initial `60.0`): hyperbolic diminishing-returns scale `gain = excess / (excess + half_gain_above_neutral)`, `mult = 1.0 - (1.0 - min_multiplier) * gain`. Strictly decreasing for all `applied > neutral_applied`, never clamping at 100.
2. **Fixed-person fixtures (`content/battle/skill_fixtures/<name>.json`)**, referenced by optional scenario `"skills": { "fixture": "<name>", "assignments": [...] }`:
   - `people`: list of `{ id, skills: [{ skill, score }], proficiencies: [{ proficiency, rank }] }`. `id` is a stable, unique, non-empty person key. `score` is finite in `[0.0, 1000.0]` (explicitly allowing > 100). No innate talent, attribute, or tier bonus fields.
   - `assignments`: list of `{ group, member, person }` binding a specific spawned soldier slot to a unique person in the fixture (no person assigned twice in a battle, no slot assigned twice). Compatible with `soldier-record`'s `Muster` (`agent_index -> person_id`, unique per battle, invariant under takeover/release).
   - Scenarios omitting `"skills"` spawn 0 people and `agent_person = -1` for every agent, preserving neutral combat bit-for-bit.
   - Referenced fixtures are loaded via `Reader.load_hashed` into `Content.digest`, so host and client verify agreement at join with zero extra per-tick wire traffic.

## Model C Calculation & Runtime Integration
- `applied_skill(person, weapon) = broad_score * proficiency_factor` (applied once to skill contribution, never to equipment damage/reach/quality or troop tier; never clamped at 100).
- `effective_cooldown_ticks(base_ticks, wind_up_ticks, release_ticks, applied, cadence)`:
  - Neutral / unassigned (`person < 0`) or `applied == neutral_applied`: returns `base_ticks` unchanged.
  - Otherwise: `max(max(max(wind_up_ticks, release_ticks), 1), int(round(f32(base_ticks) * mult)))`, guaranteeing no actor can strike again before an active blow lands.
- **Per-agent storage on `World`:**
  - `skills: skills::Rules`, `people: Array[skills::Person]`.
  - `person: Array[i32]` (`-1` for neutral/unassigned, else index into `people`, 20 KB at 5k agents). Never changes on `hand_over`, `release`, or `raise_standards`.
  - `effective_cooldown: Array[i32]` (20 KB at 5k agents), resolved at `World.spawn`, refreshed in `world::arm` (on any weapon/unit entry change) and `world::retune`.
- **Single authority across all fighters:**
  - Autonomous AI (`core/battle/sim.pmr` lines 1077, 1243, 1438): uses `world::effective_cooldown_ticks(w, agent)`.
  - Host player judge (`core/net/fight.pmr` line 434): uses `world::effective_cooldown_ticks(w, avatar)`.
  - Predicting client (`core/net/fighter.pmr` + `client/served.pmr`): receives explicit `cooldown_ticks` in `Fighter.make` and `fighter::embody`, resolved from `battle.skills`, `battle.scenario.skills`, `served.agent_person[agent]`, and `served.units[served.cast.entry(agent)]`. Zero per-tick skill-sheet broadcast (`handshake::VERSION` unchanged; `Content.digest` covers `skills.json` and any scenario fixture).
- **Save v23 (`core/save/header.pmr` 22 -> 23, `core/save/battle.pmr`):**
  - Persists compact person identity table (`people_count: i32`, unique `person.id` strings, `assigned_count: i32`, strictly ascending `(agent: i32, person_idx: i32)` pairs). Neutral 5k-agent battles add only 8 bytes.
  - Restore validates exact `agent -> person_id` agreement against the spawned scenario under both `SameContent` and `EditedContent` (allowing cadence/score tuning under `EditedContent` while loudly refusing mismatched person assignments or corrupt tables, and refusing v22 saves via `OtherVersion`).

## Playable Bouts & Developer Readout
- Matched 1v1 unkillable `swordsman` bouts (identical captain and ranker kit: `arming_sword`, `round_shield`, `mail_coat`, `iron_cap`, `short_cape`; same seed, field, opponent, and 12 m start):
  - `spar` (untouched neutral baseline, 42 ticks / 1.40 s)
  - `skills_neutral` (explicit neutral person `osric_neutral`, applied 50.0 -> 42 ticks / 1.40 s)
  - `skills_novice` (`tomas_novice`: broad 15.0 × untried 0.50 = 7.5 -> 56 ticks / 1.87 s)
  - `skills_veteran` (`ulf_sword_veteran`: broad 90.0 × master 1.00 = 90.0 -> 34 ticks / 1.13 s)
  - `skills_unfamiliar` (`edric_spear_veteran`: broad 90.0 × sword untried 0.50 = 45.0 -> 44 ticks / 1.47 s)
  - `skills_master_over100` (`hal_blade_master`: broad 135.0 × master 1.00 = 135.0 -> 30 ticks / 1.00 s)
  - `skills_vs_veteran` (neutral player facing autonomous AI `ulf_sword_veteran` -> 34 ticks / 1.13 s)
  - `skills_takeover` (non-unkillable 3-man `swordsman` block: veteran avatar `ulf_sword_veteran` with novice replacements `garth_levy` & `bren_levy`, proving replacement does not inherit veteran cadence)
- **Developer readout (`--skill-readout` flag on `client` + `mise run skills-bout`):**
  - Off by default so blind play reveals zero names or stats during the fight.
  - When `--skill-readout` is enabled, `client` tracks each embodied fighter's actual blow timestamps/intervals (min/median/max) alongside opponent blow intervals and prints a post-bout readout showing person key, weapon/base cadence, broad skill, proficiency rank & factor, applied skill, cadence multiplier, resolved effective cooldown, wind-up, and measured bout timings.
  - `mise run skills-bout` lets BR play blind A vs B (novice vs veteran, or unfamiliar vs familiar) and prints the revealed developer readout only after both bouts conclude.

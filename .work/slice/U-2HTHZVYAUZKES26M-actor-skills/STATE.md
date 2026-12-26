---
phase: finalize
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
Finalize and close `slice/actor-skills` (`U-2HTHZVYAUZKES26M`) on `main` following green CI and PR #15 merge (`a8f60ea`).

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Owner answers recorded and applied: shelf `84d99cf` (`society/skills-slice.answers.jsonl`: `scope=bout`, `effect=cadence`, `start=fixture`).
- Merged `main` (`de91f50`) onto `actor-skills`; prior design & studies on shelf (`society/skills-slice.md`, `society/actor-skills.md`, `society/skills-review-notes.md`, `society/Careers.html`).
- Implementation commits on branch `actor-skills` (unmerged; outside M2):
  - `46a823f`: Validated Model C content (`content/battle/skills.json`, `core/battle/skills.pmr`, `core/battle/skills_test.pmr`, fixture/assignment loading & fail-closed rejection).
  - `9239077`: World, sim, host judge (`core/net/fight.pmr`), predicting client (`core/net/fighter.pmr`, `client/served.pmr`), and Save v23 person-identity persistence (`core/save/header.pmr`, `core/save/battle.pmr`) + full tests across matched & differing-kit takeover/release/reconnect and 1t/4t determinism.
  - `9a2201b`: Authored `content/battle/skill_fixtures/bout_people.json`, 7 identical-kit `swordsman` bouts (`skills_neutral`, `skills_novice`, `skills_veteran`, `skills_unfamiliar`, `skills_master_over100`, `skills_vs_veteran`, `skills_takeover`), opt-in post-bout readout (`client/skill_readout.pmr`, `--skill-readout`, `--skill-readout-file`), and randomized blind A/B runner (`mise-tasks/run/skills-bout`).
- Test & static gates:
  - `mise run check` (`check:static` + `dp check`): `pomar check . --deny-warnings` 0 warnings; `core` 258/258 release; `client` 169/169; `dev` 3/3; `bench/trials` 2/2; `bench/runner` 3/3; `pomar fmt --check`, `check-line-starts.sh`, `reuse lint`, `shellcheck`, `dp check` all pass.
  - `mise run check:traps`: 258/258 passed (debug memory traps).
  - Headless xvfb client smoke verified `skills_veteran` (34t) and `skills_novice` (56t) end-to-end with `--skill-readout-file`.
- Neutral preservation & determinism (`main` `de91f50` vs `actor-skills`, 1t == 4t):
  - `mise run net:hash` (5,040 agents, `eight`, 3,600t): tick 900 `0x8049ce0340fbae88` / `0xcdabc692bb0c4bdd`, tick 1800 `0xb651ee045f7ca15c` / `0x2908486cd66b2207`, tick 3600 `0x62f4b749f8746e51` / `0x4b5740da32103162` — bit-identical to `main`, 1t == 4t.
  - `crush` (`0xaea37ea91e5edb38`), `bench` (`0x1fb7a7a685e957a4`), `coop` (`0xc0b14186120301b3`), `hosting coop` (`0xf447024c50736c42`): bit-identical to `main`.
  - `mise run save:resume`: 300/300 post-resume ticks bit-identical on `coop` (1t & 4t), `four_tiers --bearer-falls`, `coop_adaptive`, and a 5,040-person all-skilled `coop` stress run (`0x37f4a3a4c4639db4`).
- Measured 5,000-agent costs on `deb15.lan` (i7-4790, Debian 13, release builds, gate p99 <= 8.0 ms; upload <= 3.0 Mbit/s):
  - Sim tick time (`main` -> `actor-skills` neutral / 5k all-skilled): `crush` 1t p50 3.247/p99 4.223 -> 3.325/4.322 ms (all-skilled 3.200/4.284 ms); `crush` 4t p50 1.272/p99 1.522 -> 1.242/1.728 ms (all-skilled 1.258/1.698 ms); `bench` 1t p99 2.571 -> 2.583 ms; `bench` 4t p99 1.102 -> 1.119 ms; `coop` 1t p99 2.182 -> 2.186 ms; `coop` 4t p99 1.121 -> 1.113 ms; `hosting coop` p99 2.858 -> 2.798 ms. All well within 8.0 ms gate.
  - Wire (`bench:net` snapshot 8p 40s / 5p 10s, `bench:melee` 5 seeds): exact 0-byte delta (`0.443` / `0.330 Mbit/s`, `15,740` / `1,830` datagrams identical; zero per-tick skill broadcast; melee host tick p50 4.4 -> 4.5 ms, p99 5.7 -> 5.7 ms, 0 late verdicts).
  - Memory: +8 B/agent hot state (40 KB at 5k); `crush` 1t Max RSS `11,456 KB` -> `11,544 KB` (+88 KB neutral; `21,436 KB` for 5,000 unique JSON fixture people).
  - Save v23 (5,040 `coop` tick 2415): `3,583,672 B` -> `3,583,680 B` (+8 B neutral; save 29.8 -> 32.1 ms, read 7.4 -> 7.3 ms); 5,040 all-skilled unique IDs `3,674,412 B` (+90,740 B / +2.53%; save 32.3 ms, read 50.1 ms).
- Observer-only M vs N fixture (requested by BR for comparing 1v1, 2v1/1v2, 2v2, skills, equipment, brains, and cadence A/B):
  - Optional per-group `"brain"` override in `core/battle` (`core/battle/content.pmr`, `core/battle/world.pmr`, `core/save/battle.pmr`) with fail-closed validation (valid brain ID, mounted iff `shock_cavalry`, charge pass offset) and Save v23 round-trip tests; neutral combat digests bit-identical.
  - 0-player observer mode in `client` (`client/observer.pmr`, `--observe` flag, optional `"seat"`/`"script"` in `client/scenario.pmr`, free-fly camera + `P`/`-`/`=`/`R`/`N`/`T` controls, per-actor Model C & combat readout in `client/skill_readout.pmr`, and `client/observer_test.pmr`).
  - Headless `--trials N` multi-seed summary in `bench/battle/main.pmr` (re-seeding both `scenario.seed` and `melee.seed`), shipped presets `observe_{1v1,2v1,2v2}`, and flexible ephemeral overlay runner (`dev/observe_bout.py`, `mise run run:observe`) supporting arbitrary `--west`/`--east` units, pinned sets, custom `items=...` loadouts, inline/preset skills, `@brain`, `--config`/`--dump-config`, and ephemeral `--cadence current|wide` / `--slow-at-zero` / `--min-mult` / `--half-gain`.
  - Verified across `mise run check` (`core` 259/259, `client` 171/171, `dev` 3/3, `bench/trials` 2/2, `bench/runner` 3/3, `pomar check --deny-warnings`, `pomar fmt --check`, `check-line-starts.sh`, `reuse lint`, `shellcheck`, `dp check`), `mise run check:traps` (259/259), `mise run net:hash` (1t == 4t, bit-identical to `main` `de91f50`), `mise run save:resume` (300/300 post-resume ticks bit-identical), headless 3D `xvfb-run` observer bouts (`1v1`, `2v2`, custom `items=... --cadence wide`), and `--trials 20` comparisons (`1v1` baseline 20-0 vet avg 35.5 HP vs `--cadence wide` 20-0 vet avg 62.1 HP; `1v2` baseline 0-20 avg 2.00 novices vs `--cadence wide` 0-20 avg 1.80 novices; `2v2` baseline 15-5; `brains` 5-5; `equipment` 10-0; `transfer` 0-20; `over100` 16-4).
- PR #15 (`https://github.com/bvbahr/horse-and-sword/pull/15`) merged into `main` at `a8f60ea` after merging `origin/main` (`37a8f8e`, adopting canonical `drill` terminology) and passing GitHub CI (`linux / Checks and smoke run`, 6m58s) plus local `mise run check` (`core` 261/261, `client` 171/171, `dev` 3/3, `bench/trials` 2/2, `bench/runner` 3/3), `mise run check:traps` (261/261), `mise run smoke`, `mise run net:hash` (1t == 4t, bit-identical), and `mise run save:resume` (300/300 ticks bit-identical).
- BR's feel verdict (recorded separately from measured results):
  - Earlier playable-bout sheet (`society/skills-cadence-bout.answers.jsonl`, 2026-12-25): `blind-difference=subtle-tune-wider` (noticeable, but too subtle), commenting that veteran vs novice should "feel unfair". Tracked for a follow-up tuning pass in `B-QEGKELOFXAKGIQC2`.
  - Follow-up after inspecting the `observe` fixture (2026-12-26): BR judged the slice and `observe` fixture good enough for now and directed to open PR, merge on green CI, and finalize.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] backlog: replace O(P^2) linear duplicate person-ID scan in `core/battle/skills.pmr` and `core/save/battle.pmr` with an O(P log P) / hashed check before persistent 5,000-person campaign rolls land -> `B-IFEPCWULJUKSSAG7`.
- [x] backlog: widen Model C novice-vs-veteran attack-cadence spread in a follow-up tuning pass based on BR's playtest feel verdict -> `B-QEGKELOFXAKGIQC2`.
- [x] learning: multi-seed battle runners must re-seed both `scenario.seed` and `battle.melee` (`melee::seeded`) -> `L-XUR2PXUJ3FSNWTRE`.

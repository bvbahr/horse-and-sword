# Plan: slice/actor-skills (U-2HTHZVYAUZKES26M)

1. **Skill content & Model C calculation (`core/battle/skills.pmr`, `core/battle/skills_test.pmr`, `content/battle/skills.json`)**
   - Implement typed fail-closed loader for `skills.json` and `skill_fixtures/<name>.json`, Model C calculation (`applied = broad * factor`, soft cap above 100, neutral identity, wind-up/release floor), and `person_id` fixture resolution.
   - Wire `skills.json` and optional scenario `"skills"` section into `core/battle/content.pmr` and `Content.digest`; update `core/battle/fixture.pmr` and `core/net/testdata/*` symlinks.
   - Unit-test partial transfer, equal potential, no gear/tier multiplier, >100 soft cap, neutral preservation, and fail-closed rejection of invalid `skills.json`, fixtures, and assignments.

2. **World, Sim, Net, Client & Save integration**
   - Add `skills`, `people`, `person`, and `effective_cooldown` to `World`; refresh on `spawn`, `arm`, and `retune`; mark `applies_live("skills") == false`.
   - Route all 3 AI cooldown sites (`core/battle/sim.pmr`) and host player adjudication (`core/net/fight.pmr`) through `world::effective_cooldown_ticks`.
   - Update `core/net/fighter.pmr` (`Fighter.make`, `embody`) and callers (`client/served.pmr`, `bench/battle/seated.pmr`, `bench/net/melee_run.pmr`, `core/net/room_test.pmr`) so predicting clients match host cadence at join, takeover, release, and reconnect with zero per-tick wire cost.
   - Bump `core/save/header.pmr` (`22 -> 23`) and persist/validate person identity in `core/save/battle.pmr` (`SameContent` + `EditedContent` + corrupt/mismatched/v22 rejection).
   - Add comprehensive tests across `sim_test`, `world_test`, `room_test`, `battle_test`, `host_test`, `reload_test`, and `served` client prediction (including matched-kit and differing-kit takeover/release, bearer weapon switch, and 1t/4t determinism).

3. **Playable bouts, developer readout, and blind comparison runner**
   - Author `content/battle/skill_fixtures/bout_people.json` and the matched battle/render scenarios (`skills_neutral`, `skills_novice`, `skills_veteran`, `skills_unfamiliar`, `skills_master_over100`, `skills_vs_veteran`, `skills_takeover`).
   - Add actual inter-blow timing telemetry and `--skill-readout` post-bout developer readout to `client/served.pmr` and `client/main.pmr` (with unit tests for readout calculation and formatting).
   - Add `mise-tasks/run/skills-bout` for repeatable blind A/B playtests and single-case bouts.

4. **Full verification & `deb15.lan` measurements**
   - Run `mise run check`, `mise run check:traps`, `mise run net:hash` (verify neutral baseline matches `main` bit-for-bit and 1t == 4t on neutral + skilled battles), and `mise run save:resume`.
   - Measure 5,000-agent battle sim, netcode (`bench:net`, `bench:melee`), save size, memory, and wire bytes against `main` baseline on `ssh deb15.lan` (build locally, copy artifacts over).

5. **Owner playtest package on dert**
   - Publish playtest guide, measured results (separate from feel verdict), and a checked feel-verdict `.ask.json` sheet on `$(dert shelf)/society/`, push branch and shelf, and park `slice/actor-skills` awaiting BR's feel verdict (do not merge to `main` or finalize until BR replies).

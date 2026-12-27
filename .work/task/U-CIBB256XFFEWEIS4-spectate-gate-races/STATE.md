---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - agy
created: 2026-12-24
success_criteria:
  - Dedicated spectate_gate battle scenario keeps the taken comrade out of combat while spectate.json stays untouched, verified by a deterministic seated Room test in core/net/room_test.pmr
  - Client auto-fly separates forced fall flight from explicit toggles and handles dead-to-dead transitions, initial dead snapshots, releases back to dead home, and immediate stance flush
  - Pure extracted spectate gate tracker (client/spectate_gate.pmr) with unit tests enforces causal observation order, rapid retoggles, monotonic/start-time kept_s, script-derived completion, and explicit failure without silent fell_since passes
  - mise run check, mise run smoke (--bench), and offscreen render_gate_spectate --shots (--shot-every 2.0) all pass cleanly, reviewed independently, and PR opened
---

# task/spectate-gate-races

## Purpose
Eliminate the spectate render gate's give-back races, auto-fly confusion, silent-pass loopholes, and melee-fixture flakiness so render_gate_spectate proves a living soldier hand-back reliably under both --bench and --shots.

## Scope
In:
- Dedicated `content/battle/scenarios/spectate_gate.json` + banner bindings (`content/render/banners.json`), shipped-scenario check (`core/battle/world_test.pmr`), `content/render/scenarios/render_gate_spectate.json`, and seated `Room` integration test (`core/net/room_test.pmr`).
- Client authoritative avatar transitions & immediate stance flush (`client/served.pmr`) plus separated gameplay auto-fly logic (`client/main.pmr`).
- Pure extracted spectate gate tracker (`client/spectate_gate.pmr`) + comprehensive unit tests (`client/spectate_gate_test.pmr`).
- Full check, smoke (`--bench`), and offscreen `--shots --shot-every 2.0` verification, independent code review, and PR.

Out:
- Modifying `content/battle/scenarios/spectate.json` (reused directly by 12 unit tests).
- Changing `core/net/room.pmr` production logic (`host_judges` already defers avatar damage past `stood` sampling).
- Rejoin `home` assumption (`B-FU5PM3XYYD3QW4UZ`).
- The obsolete `"a soldier was taken; Tab watches instead"` UX note (preserved in Harvest for an owner decision).

## Context & constraints
- Decisions: `D-V5EETXPLO65INUOS` (immediate free camera on fall + F3 opt-in), `D-PQ6D7VC7AEH45S56` (giving a soldier back hands it to AI and restarts take-over delay), `D-A77VNO3LBZW6OKDP` (watching is numbered state carried by every command), `D-IXVTAKKSGLMVXCRF` (content holds values, code holds mechanisms).
- Independent analysis review (`astra`, 2026-12-24) verified all client races and scenario geometry and required: no unnecessary `room.pmr` patch, script-derived completion checks so skipped cues cannot silently pass, clean rapid-retoggle/observation-loss separation, and a seated `Room` test in `core/net/room_test.pmr`.

### Origin
Promoted from backlog: B-PCDNZZMLTQOVWUWB Spectate gate's narrow give-back races

### Notes
From the verification of t-fall-prompt's fix round (client/main.pmr, content render_gate_spectate):
- a give-up asked before the hand-over snapshot arrives records the soldier as not alive; if it then dies before release the gate fails falsely with SoldierFellFirst;
- a hand-back and a new give-up in one frame lose the hand-back (the avatar check runs before the give-up clears `released`);
- the scenario's margin shrank: the fall must be seen by about 4.5 s (measured 3.7 s) or the run fails honestly with SoldierNeverTaken under load;
- with one give-up, a soldier dying in the ~0.1 s before release passes on the excuse without proving a living hand-back.
Also wanted: a short note after a take-over ("a soldier was taken; Tab watches instead"), if the owner finds the prompt alone is missed.
- Also: s-art-merge saw render_gate_spectate in --shots mode (a shot every 2 s, offscreen) end with SoldierNotReleased(agent = 26) on a base before t-fall-prompt's fix (447140c); recheck --shots on main.
- Seen on 2026-12-22 in the gates of s-period-kit, all run side by side at load 30 to 38: the avatar became soldier 25 at 10.8 s, the host said it fell at 13.4 s, and the run ended with SoldierFellFirst(agent = 25). Run alone it passed twice.
- On 2026-12-23, with four ways to strike, the soldier taken died before the give-up in 2 of 4 runs at a 3.5 s hold (main: 0 of 4) and in 1 of 6 at 1.5 s, host load 57 to 86. The host hands over the soldier nearest to where the avatar fell, so always one in the front rank: a sure run needs the avatar to fall where its nearest comrade is out of the fight.
- 2026-12-24: SoldierNeverTaken in smoke on 3121780 at a load of 55 to 67, and once on c90e3db, before the cheaper frame.
- 2026-12-24, main and s-bearers-fight by turns, 16 runs each at a load of 33 to 57: each failed 4 times, main three times with SoldierNeverTaken and once with SoldierFellFirst. So about one smoke run in four stops here on main.
- 2026-12-24, after U-7AEHCJFH7PQATUOG: the bench that smoke runs goes by the frame now, so render_gate_spectate is the same in every run and passed 10 of 10 at a load of 34 to 91; main's one failure in four should be over. The races are still in the client, for a player at any frame rate. The script holds with a fall up to about 2.5 s later than today's 12.6 s; beyond that it fails in every run.


## Next
PR opened on branch `spectate-gate-races` (awaiting owner review and merge). After merge, confirm the `## Harvest` item with the owner and finalize/close `U-CIBB256XFFEWEIS4`.

## Evidence
- **Commits on `spectate-gate-races` (base `df434f6`):**
  - `4535a50` — opened `task/spectate-gate-races` from `B-PCDNZZMLTQOVWUWB`
  - `5a66950` — dedicated `content/battle/scenarios/spectate_gate.json`, `content/render/banners.json`, `core/battle/world_test.pmr`, seated `Room` lifecycle & same-tick handover tests in `core/net/room_test.pmr`, calibrated `content/render/scenarios/render_gate_spectate.json`
  - `5590b59` — authoritative `BodyChange` transition buffer + immediate `told_stance` flush (`client/served.pmr`), script cue counters (`client/controls.pmr`), separated gameplay auto-fly (`client/main.pmr`), pure extracted `client/spectate_gate.pmr` + `client/spectate_gate_test.pmr`
  - `6996fb3` — Round-1 review fixes across `client/command.pmr`, `client/main.pmr`, `client/spectate_gate.pmr`, `client/spectate_gate_test.pmr`, and `core/net/room_test.pmr` (per-march ack tracking, frame-0 chase seeding, pre-loop transition drain, multi-cycle & coincident-flight invariants, real-combat `Room` same-tick test)
  - `2ca0a4f` — Round-2 review fixes + live llvmpipe fix (`client/main.pmr`, `client/spectate_gate.pmr`, `client/spectate_gate_test.pmr`): multi-cycle `SoldierFellFirst` / `living_releases` enforcement, dead branch removal, `fell_wait_frames` + `begin_frames()` so immediate next-frame flight passes under > 500 ms software frames while missed reaction frames still fail `CameraSlow`
- **Verification on `2ca0a4f`:**
  - `mise run check` (static checks, fmt, lint, `dp check`, `reuse lint`, all pomar tests including 14 `spectate_gate_test` cases and 42 `room_test` cases): passed with 0 warnings
  - `mise run smoke`: passed (`exit 0`, ~254 s)
  - Independent lead offscreen `render_gate_spectate` runs under `xvfb`/llvmpipe:
    - `--bench --warmup 0` run 1: passed (p99 frame 514.63 ms, agent 14 taken at 14.1 s, released alive to 0 at 16.8 s, 105/106 alive, 1/1 march acked)
    - `--bench --warmup 0` run 2: passed (p99 frame 604.34 ms, agent 14 taken at 14.1 s, released alive to 0 at 17.1 s, 105/106 alive, 1/1 march acked)
    - `--shots --shot-every 2.0`: passed (12 PNGs, agent 14 taken at 14.2 s, released alive to 0 at 18.3 s, 1/1 march acked; dert: http://10.11.1.21:8765/_/s/2mvq2ulhrp)
  - Confirmed `content/battle/scenarios/spectate.json` and `core/net/room.pmr` are untouched
- **Independent Code Reviews:**
  - R1 (`openai-codex/gpt-6.3-astra`, http://10.11.1.21:8765/_/s/qpw6xmyhdl): REQUEST CHANGES (8 findings) -> fixed in `6996fb3`
  - R2 (`claude-fable-5-2`, http://10.11.1.21:8765/_/s/fpmvjchcw3): REQUEST CHANGES (M1, L1, L3) -> fixed in `2ca0a4f`
  - R3 (`openai-codex/gpt-6.3-astra`, http://10.11.1.21:8765/_/s/tedvhit4ez): **APPROVE** (zero blocking issues)
- Merged into main via PR #10 (d04baf5); harvest item promoted to B-EERDNHM76NHY5MC6.

## Harvest
- [x] backlog: confirm with owner whether the take-over confirmation note ("a soldier was taken; Tab watches instead" from B-PCDNZZMLTQOVWUWB) is obsolete after D-V5EETXPLO65INUOS or should become an owner-approved UX item using `{key}` from controls.json — B-EERDNHM76NHY5MC6

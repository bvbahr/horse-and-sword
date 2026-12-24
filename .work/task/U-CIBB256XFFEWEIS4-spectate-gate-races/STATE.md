---
phase: execute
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


## Next
Launch herded coder on branch `spectate-gate-races` to implement `spectate_gate` scenario, seated `Room` test, `served` avatar transition feed + stance flush, gameplay auto-fly fix, and pure `client/spectate_gate.pmr` tracker + unit tests.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
- [ ] backlog: confirm with owner whether the take-over confirmation note ("a soldier was taken; Tab watches instead" from B-PCDNZZMLTQOVWUWB) is obsolete after D-V5EETXPLO65INUOS or should become an owner-approved UX item using `{key}` from controls.json

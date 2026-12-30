---
phase: finalize
parent: U-6SKE3CVEM5GY7IKZ
owner:
  - BR; agy lead
created: 2026-12-30
success_criteria:
  - core/net/fight.pmr Verdict and Struck carry exact host judge_tick (int, u32 on wire) and 2-bit react_gen (u8, 0..3, packed in unused upper bits of Verdict fate byte bits 2..3 and Struck packed byte bits 5..6 with zero reserved bits validated fail-closed), populated at sim::land in judge_blows (including PvP Struck) and judge_strikes (0 on Miss or lethal/non-latching blows, exact (w.react[victim] >> 4) & 3 in 1..3 on living victim), forwarded on fighter::Ruled with strict pre-mutation validation in fighter::hear, and bounded by VERDICTS_MOST = 24, STRIKES_MOST = 52, VERDICT_BYTES = 11, STRUCK_BYTES = 17, DOWN_FRAMED_WORST_BYTES = 1163 <= 1200 in core/net/fight_code.pmr
  - core/net/handshake.pmr bumps VERSION 26 -> 27, core/save/header.pmr bumps VERSION 29 -> 30, and fight::put/get persists and validates judge_tick and react_gen on Verdict and told Struck under SameContent and EditedContent (refusing stale v29 saves with OtherVersion and corrupt judge_tick/react_gen/told.tick fields with Corrupt)
  - fight_test, fighter_test, content_test, battle_test, host_test, room_test, and served_test prove wire round-trip, reserved-bit and invariant fail-closed decode, lethal/living/PvP/delayed judge_tick and react_gen population, fighter::hear bounds/eviction safety, Save v30 round-trip and corrupt/v29 rejection; mise run check, cross-OS pomar check --deny-warnings, fmt, check-line-starts, reuse lint --lines, dp check, bit-identical net:hash (0x34a5b8fbf1cdd8de), save:resume 4/4, and bench:net (upload <= 3.0 Mbit/s, late == 0) all pass
---

# task/fight-down-judge-tick

## Purpose
Carry exact host judgement tick (`judge_tick`) and reaction generation (`react_gen`) on `fight::Verdict` and `fight::Struck` across the wire (Protocol v27), `fighter::Ruled`, and host saves (Save v30) so client-side early victim reaction correlation (`U-2KQYPHRPMFYVIP6X`) is point-exact without ambiguous `[judge_lo, judge_hi]` interval estimation.

## Scope
In: `core/net/fight_code.pmr`, `core/net/fight.pmr`, `core/net/fighter.pmr`, `core/net/handshake.pmr`, `core/save/header.pmr`, and mechanical call-site / test updates across `core/net/fight_test.pmr`, `core/net/fighter_test.pmr`, `core/net/content_test.pmr`, `core/net/room_test.pmr`, `core/save/battle_test.pmr`, `core/save/host_test.pmr`, and `client/served_test.pmr`.
Out: `client/served.pmr` early victim reaction correlation logic (lives in `U-2KQYPHRPMFYVIP6X` after this task lands), `content/`, `sim::land` mechanics, and `client/pose.pmr` / `client/rig.pmr`.

## Context & constraints
- Independent `astra` review of `U-2KQYPHRPMFYVIP6X` (`3115e58c`) demonstrated an information-theoretic indistinguishability when client-side correlation guesses `[judge_lo, judge_hi]` intervals from client `land` + `Down.tick` (rejected redraws invalidate `judge_lo`; 3 retransmitted straddling tokens on an unchanged snapshot cannot be told apart from surviving vs retired impacts; constrained/flexible reverse matching becomes arrival-order dependent).
- Adding exact `pub judge_tick: int` (`u32`, +4 B) and `pub react_gen: u8` (`0..3`, packed in unused upper bits of `Verdict.fate` byte `bits 2..3` and `Struck.packed` byte `bits 5..6` — 0 extra bytes) to `fight::Verdict` and `fight::Struck` eliminates all three failure modes at the root cause:
  - Wire layout: `VERDICT_BYTES = 11` (`id: u16`, `packed: u8` `(react_gen << 2) | fate` with `(packed >> 4) == 0`, `victim: u32`, `judge_tick: u32`); `STRUCK_BYTES = 17` (`attacker: u32`, `victim: u32`, `land: u32`, `judge_tick: u32`, `packed: u8` `(react_gen << 5) | (aim << 2) | fate` with `(packed >> 7) == 0`).
  - MTU budget (`<= 1200 B`): tighten `VERDICTS_MOST = 24` and `STRIKES_MOST = 52` in `core/net/fight_code.pmr` → `DOWN_WORST_BYTES = 9 + 24*11 + 52*17 = 1157`, `DOWN_FRAMED_WORST_BYTES = 6 + 1157 = 1163 <= 1200` (37 B headroom). Keep `fighter::HEARD_KEPT = 64`.
  - Host population in `core/net/fight.pmr` (`judge_blows` + `judge_strikes`): on `Fate.Miss`, `victim = -1, judge_tick = 0, react_gen = 0`; on `Hit`/`Blocked` (both `Verdict` and PvP/AI `Struck`), `judge_tick = w.tick` and `react_gen = if stood and w.health[victim] > 0.0 and w.react_tick[victim] == w.tick then u8((int(w.react[victim]) >> 4) & 3) else u8(0)` (`0` on lethal or already-dead blows where `sim::land` does not leave a living reaction; `1..3` matching `w.react[victim]` on living victims).
  - Fail-closed validation in `Down.decode`, `fighter::hear` (before mutating `awaiting`/`heard`, per `L-4PU2EAKHZNNTO6MJ`), and `fight::get` (Save v30): `Miss` requires `victim == -1, judge_tick == 0, react_gen == 0`; non-`Miss` `Verdict` requires `victim >= 0, judge_tick in 1..down.tick` (save: `1..w.tick`), `react_gen in 0..3`; `Struck` requires `Hit|Blocked`, `land >= 0`, `judge_tick in max(1, land)..down.tick` (save: `max(1, land)..w.tick`), `react_gen in 0..3`, and save `told.tick in judge_tick..(w.tick + 1)`. Note: `fighter::hear` must NOT require `verdict.judge_tick >= awaited.land` because host clamping/rejected redraws can cause host `judge_tick` to differ from client-predicted `awaited.land`.
  - `net:hash` must remain bit-identical (`0x34a5b8fbf1cdd8de`) and `bench:net` must hold `upload <= 3.0 Mbit/s` and `late == 0`.


## Next

## Evidence
- Merged to `origin/main` as `840b4171` (`9eeae3c8` Round 1 + `478c717f` Fix Round 1 + `82e60496` merge with `origin/main`), passing independent `astra` Verification Pass 1 (`APPROVE`, `0H/0M/0L`).
- Targeted `--deny-warnings` proofs (`proofs-fix1.log`): `177 passed, 0 failed` across `fight_test` (9/9), `fighter_test` (8/8), `content_test` (7/7), `room_test` (72/72), `battle_test` (22/22), `host_test` (30/30), and `served_test` (29/29).
- Full pre-land gates (`gates-fix1.log` + merged `82e60496`): `mise run check` (`875/875` + `37/37`), cross-OS `pomar check --deny-warnings` (`linux`/`macos`/`windows`), `fmt`, `check-line-starts`, `reuse lint --lines`, `dp check`, bit-identical `net:hash` (`0x34a5b8fbf1cdd8de` on 1t and 4t), `save:resume` (`4/4` matching all 300 ticks & save bytes), and `bench:net` (`0.470 Mbit/s <= 3.0 Mbit/s`, `0` late).

## Harvest
- [x] learning: `L-BK7SLUTTTXLURGPG` — keep authoritative combat queues (`PENDING_STRIKES_MOST = 64`) separate from wire datagram caps (`TOLD_MOST = 52`) and enforce wire caps fail-closed in `encode_down`/`Down.decode`.

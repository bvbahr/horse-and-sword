---
phase: finalize
parent: U-I77TLATDSNI2YGEQ
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - client/served.pmr separates raw incoming Struck intake during receive() from post-view.now_s() recency validation and flash-clock activation inside take() so pending flashes never expire before embodiment during a stalled view
  - Owned-since transitions on both agent changes and same-agent re-embodiment (including dropped intermediate spectate snapshots) fence prior/pre-spectate hits while preserving departing-body hits whose land > snapshot tick as pending across 3-packet reordered transitions
  - End-to-end Served.take() regression tests prove both Order (a)/(b) across showing_s < delay <= NEWS_S, dropped-spectate same-soldier re-embody, 3-packet B-hit -> A-spectate -> B-re-embody ordering, and intact telemetry/stops/blow-log/skill-bout accounting, with all gates passing
---

# task/struck-flash-lifecycle

## Purpose
Replace `client/served.pmr`'s single incoming-hit flash slot with a two-phase post-`view.now_s()` flash lifecycle keyed on authoritative `victim` and `owned_since`, so prior-body and pre-spectate hits never flash on a newly embodied body while genuine new-body hits survive stalled views, delayed takeover snapshots, and reordered spectate snapshots.

## Scope
In:
- Redesign `client/served.pmr` incoming-hit flash handling around two explicit phases:
  1. **Packet intake (`receive()` / `heed()` / `embody_avatar()`):** store raw authoritative `Struck` entries (`victim`, `land`, `fate`, unactivated) without binding a display clock yet; trigger `embody_avatar` on either `word.agent != served.avatar.agent` or (after `first_word`) `word.owned_since != served.owned_since`; prune ONLY entries proven obsolete (`flash.victim == word.agent and flash.land < word.owned_since`, or `flash.victim == prev_agent and flash.land <= tick`, returning any surviving `prev_agent` entry with `flash.land > tick` to unactivated pending state so a 3-packet B-hit → A-spectate → B-re-embody sequence never drops the genuine re-embodiment hit!).
  2. **Post-clock activation (inside `take()`, strictly AFTER `served.seen = view.now_s(...) * tick_hz`):** recheck recency against `NEWS_S * tick_hz` for any unactivated entry matching `served.avatar.agent`, drop stale entries (`seen - land > NEWS_S * tick_hz`), and activate surviving entries with `from = max(land, seen)` so stalled view jumps past `showing_s` (while `<= NEWS_S`) never expire a flash on its first frame.
- Update `core/net/content.pmr` comment/prose only where accurate.
- Add end-to-end `Served.take()` regression tests in `client/served_test.pmr` covering Order (a)/(b) across `showing_s < delay <= NEWS_S` through `take()`, dropped-spectate same-soldier re-embody with exact `land == owned_since` boundary, 3-packet B-hit → A-spectate → B-re-embody ordering, equal-tick `Hit` vs `Blocked`, eviction bounds, and intact telemetry/stops/blow-log/skill-bout accounting.
- Fold in `astra`'s non-blocking Low test hardening from Child 1 (`core/net/fighter_test.pmr:260-262`): keep `fate` identical when varying `victim` and add a same-key/different-fate retransmission assertion so `(attacker, victim, land)` dedup cannot pass on `(attacker, fate, land)`.
Out: Wire protocol or save format changes (already landed on `main` in `U-SJVAEIJ2WPWBIOXW`, `4decacb`).

## Context & constraints
- Second child of `slice/s-struck-victim-identity` (`U-I77TLATDSNI2YGEQ`); Child 1 (`U-SJVAEIJ2WPWBIOXW`) is merged on `main` (`4decacb`, Wire v24, Save v26).
- Directly addresses the two `client/served.pmr` architectural invariants surfaced in `U-I77TLATDSNI2YGEQ`'s Verification Pass 1 (`receive()` running before `take()` advances `served.seen`, and departing-body future-tick flashes during reordered spectate snapshots).
- Avoid touching `client/served.pmr` lines near `1426` (`steps-back-at-a-halt`).


## Next

## Evidence
- **Commits (merged `--no-ff` onto `main` at `3b9eb9f`)**: `4510ef6` (two-phase `PendingStruck` lifecycle in `client/served.pmr`, `results::SHOWING_MOST_S`, `core/net/content.pmr` doc comment, `core/net/fighter_test.pmr` dedup hardening, E2E `Served.take()` tests) and Fix Round 1 `da7448b` (preserve already-shown `from <= served.seen` display clocks across delayed `owned_since` re-embodiment + loopback UDP coverage for delayed re-embody, bounded-eviction floods, and non-lead multi-datagram `first_word`).
- **Independent review (`astra`, `openai-codex/gpt-6.3-astra`)**: Verification Pass 1 (`pane %40`) returned **`APPROVE` (0 High, 0 Medium, 0 Low)** after confirming all 3 Round 1 findings resolved cleanly with no regressions.
- **Post-merge 5-gate verification on `main` (`3b9eb9f`)**:
  - `mise run check` (`68.70s`): `check:records ok (1 root)`, `pomar check`, `pomar fmt --check`, `check-line-starts.sh`, `reuse lint`, **582 passed, 0 failed** (`337` core, `233` client, `3 + 2 + 3 + 4`).
  - `mise run check:traps`: **337 passed, 0 failed**.
  - `mise run net:hash` (`20.61s`): `battle hash: 1 thread(s) and 4 agree` (`tick 3600`: hash `0x9794cfeb499a165c`, ai `0x9b34fba64ea0ecc`).
  - `mise run save:resume` (`26.81s`): all 4 runs matched uninterrupted digests for `300 of 300 ticks` (`5075536`, `5075536`, `1127946`, `3288500` bytes).
  - `mise run smoke` (`221.30s`): `smoke-resume: the saved battle went on, and its player got their seat back by their key`.

## Harvest
- [x] learning: `L-WVA6SLHCGAFXVGKN` — two-phase post-`view.now_s()` incoming-hit flash activation, `word_tick > 0` multi-datagram gating, separate recency vs moddable display retention, and preserving already-shown display clocks across delayed `owned_since` re-embodiment.

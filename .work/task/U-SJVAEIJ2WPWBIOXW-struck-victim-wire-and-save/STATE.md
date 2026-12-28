---
phase: finalize
parent: U-I77TLATDSNI2YGEQ
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - 'fight::Struck carries authoritative victim: int across Down wire codec (handshake::VERSION 23->24), host saves (fight::put/get, header::VERSION 25->26, validated in [0, w.count - 1]), and judge_strikes'
  - 'header_code::AvatarState carries authoritative owned_since: int (u32, validated <= tick) from judge.owned_since(seat) across snapshot/room codecs'
  - fighter::hear rejects out-of-bounds attacker/victim IDs before mutating fighter.heard and deduplicates on (attacker, victim, land)
  - Shared leaf core/net/fight_code.pmr worst-case framed Down size (943 B) is enforced against wire.datagram_bytes in Wire.read and content::fit, and mise run check, check:traps, net:hash, and save:resume pass
---

# task/struck-victim-wire-and-save

## Purpose
Establish the authoritative wire, save, deduplication, and MTU-budget foundation for incoming-hit victim identity and seat ownership (`fight::Struck.victim`, `header_code::AvatarState.owned_since`, Handshake v24, Save v26) cleanly apart from client flash presentation state.

## Scope
In:
- Add `victim: int` to `fight::Struck` across `core/net/fight.pmr` (`judge_strikes`, `encode_down`, `Down.decode`, `fight::put`, `fight::get` validated in `[0, w.count - 1]`).
- Add `owned_since: int` (`u32`, validated `<= tick`) to `core/net/header_code.pmr#AvatarState` (`AVATAR_BYTES` +4, `WORST_BYTES` +4), populated from `judge.owned_since(seat)` in `core/net/room.pmr` / `core/net/snapshot.pmr` and updated across callers/tests (`bench/`, `client/avatar_test.pmr`, `core/net/`).
- Bump `core/net/handshake.pmr#VERSION` `23 -> 24` and `core/save/header.pmr#VERSION` `25 -> 26`.
- Add shared leaf `core/net/fight_code.pmr` (`DOWN_WORST_BYTES = 937`, `DOWN_FRAMED_WORST_BYTES = 943`) enforced against `wire.datagram_bytes` in `core/net/content.pmr` (`Wire.read` and `content::fit`).
- Update `core/net/fighter.pmr#hear` to accept `agents: int`, reject out-of-bounds `attacker`/`victim` before mutating `fighter.heard`, and deduplicate on `(attacker, victim, land)`; pass `served.roster.len()` from `client/served.pmr` (minimal compatibility update only, preserving existing flash behavior on `main`).
- Add complete unit and integration tests across `fight_test.pmr`, `header_code_test.pmr`, `fighter_test.pmr`, `content_test.pmr`, `room_test.pmr`, `battle_test.pmr`, and `host_test.pmr`.
Out: Changing `client/served.pmr`'s incoming-hit flash cache/lifecycle (owned by `U-YFMMWZAGVEEPDFCB`) or visual rendering.

## Context & constraints
- First child of `slice/s-struck-victim-identity` (`U-I77TLATDSNI2YGEQ`).
- Preserved reference commit `576fe2f` on local branch `struck-victim-identity` contains the `astra`-verified protocol/save/dedup/MTU pieces (all 4 protocol areas confirmed clean in Verification Pass 1).
- Must keep `client/served.pmr` compiling cleanly with zero behavior regression while leaving flash-queue redesign to `U-YFMMWZAGVEEPDFCB`.


## Next
Finalize and close `U-SJVAEIJ2WPWBIOXW` after clean merge (`4decacb`) and all 5 post-merge gates passing.

## Evidence
- Commit `8a1d35d` merged `--no-ff` into `main` (`4decacb`, 23 files, +756/-71): added authoritative `fight::Struck.victim` across wire v24 (`handshake::VERSION = 24`) and host save v26 (`header::VERSION = 26`, validated in `[0, w.count - 1]` under both `SameContent` and `EditedContent`), authoritative `header_code::AvatarState.owned_since` (`u32`, `<= tick`) across `room.pmr`/`snapshot.pmr`, bounds-checked `(attacker, victim, land)` dedup in `fighter::hear`, shared leaf `core/net/fight_code.pmr` (`943` B framed worst-case) enforced in `Wire.read` and `content::fit`, and minimal `client/served.pmr` compatibility (+2/-2).
- Independent `astra` (`openai-codex/gpt-6.3-astra`) Round 1 review: `APPROVE` (0 High, 0 Medium, 1 non-blocking Low test-hardening nit in `core/net/fighter_test.pmr:260-262` folded into sibling `U-YFMMWZAGVEEPDFCB`).
- Post-merge verification on `main` (`4decacb`), all 5 gates green:
  - `mise run check`: `ok (1 root)`, `core` `329 passed`, `client` `227 passed`, `dev` `3 passed`, `bench/trials` `2 passed`, `bench/runner` `3 passed`, `bench/save-resume` `4 passed`, 0 failed (88.94s).
  - `mise run check:traps`: `329 passed, 0 failed`.
  - `mise run net:hash`: `1 thread(s) and 4 agree` over 3600 ticks, 5040 agents (16.08s).
  - `mise run save:resume`: all 4 runs matched `300 of 300 ticks` and byte-identical final saves (`5075536`, `5075536`, `1127946`, `3288500` bytes; 26.26s).
  - `mise run smoke`: `smoke-resume: the saved battle went on, and its player got their seat back by their key`, 14 blows at avatar, 61 fight datagrams (225.74s).

## Harvest
- [x] learning: `L-NUZEWPWU4VYC2KFS` — Wire worst-case sizing constants belong in a handshake-only leaf module (`fight_code.pmr`) to break `content` ↔ `fight` import cycles.
- [x] learning: `L-I6L7KUHTO5SBYI4E` — Bounds-check untrusted `fight::Down` agent IDs before mutating `fighter.heard` dedup ring.
- [x] backlog: Low `astra` test nit (`core/net/fighter_test.pmr:260-262`: keep fate identical when varying victim + assert same-key/different-fate retransmission) folded into sibling child `U-YFMMWZAGVEEPDFCB`.

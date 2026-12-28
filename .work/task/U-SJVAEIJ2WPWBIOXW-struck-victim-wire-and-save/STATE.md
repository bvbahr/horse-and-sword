---
phase: execute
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
Launch coder worker in worktree `struck-victim-wire-and-save` (Slot 1) to land the clean wire/save/dedup/MTU foundation, run all 4 gates, and send to independent `astra` review.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

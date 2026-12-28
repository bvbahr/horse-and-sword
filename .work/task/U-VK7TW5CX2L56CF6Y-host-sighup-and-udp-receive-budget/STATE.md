---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - A host whose Linux terminal is closed saves as it does on Ctrl+C
  - Unix hosts catch SIGHUP via sigaction (preserving SIG_IGN when already ignored such as under nohup) so closing a Linux terminal triggers clean shutdown and saves the battle just like Ctrl+C, verified by an automated SIGHUP save test
  - core/net/udp.pmr#receive counts skipped failures and oversized datagrams against the caller's bounded turn budget rather than falsely reporting empty after 64 skips, never accumulates failing_s on oversized datagrams, and still fails with SocketFailed after 5 s of continuous unknown receive failures
  - Automated checks (unit tests and bench/net/udp_check.pmr + bench/net/c/udp_faults.c) verify persistent receive-failure shutdown, >64 oversized-datagram survival, strict Linux/Windows C builds, cross-OS pomar check, and all 4 mise gates passing
---

# task/host-sighup-and-udp-receive-budget

## Purpose
Ensure a Linux host saves its battle when its terminal closes (`SIGHUP`) just as it does on Ctrl+C, replace `core/net/udp.pmr#receive`'s fixed 64-skip cutoff with caller turn-budget accounting (never charging oversized datagrams as socket failure), and add automated regression coverage for both `SIGHUP` saving and persistent 5 s UDP receive failures.

## Scope
In:
- `server/c/signals.c` and `server/signals.pmr` (plus tests): catch `SIGHUP` alongside `SIGINT` and `SIGTERM` on Unix using `sigaction`, preserving `SIG_IGN` when `SIGHUP` is already ignored (e.g., `nohup`), and checking `sigaction` return codes. Verify with an automated test that sending `SIGHUP` triggers clean save-and-exit while `SIG_IGN` stays preserved.
- `core/net/udp.pmr` (and callers `core/net/serve.pmr`, `client/served.pmr`, `bench/net/udp_check.pmr`, and tests): separate "no datagram waiting" (`Empty`) from "skipped oversized datagram or transient unknown receive failure" so callers count skipped reads against their own bounded turn budget (`hear_most` / `RECEIVE_MOST`) instead of stopping early at 64 skips; accumulate `failing_s` ONLY on consecutive unknown receive failures (`-3`), never on oversized datagrams (`-4`), resetting `failing_s = 0.0` on any valid datagram or `EAGAIN` (`-2`), while preserving `SocketFailed` after `FAILING_MOST_S` (5.0 s, capped at `FAILING_STEP_S` per step).
- `bench/net/udp_check.pmr`, `bench/net/c/udp_faults.c`, and unit tests: verify persistent `-3` receive failure triggers `SocketFailed` after `FAILING_MOST_S` (`mise run net:udp`) and >64 oversized datagrams never trigger `SocketFailed` or mask a valid datagram behind them.
Out: Windows console text-selection freeze or Wi-Fi drop runtime measurements (require native Windows host; keep as harvest note for `B-2SIP66DRWMHPXGSL`), `core/save/lock*`/`server/main.pmr` save locking (owned concurrently by `U-BOLUNB4JVXKLC65S`), Save `VERSION` (`26`), Handshake `VERSION` (`24`), or `client/served.pmr` lines near `1426` (`steps-back-at-a-halt`).

## Context & constraints
- Independent M2 task promoted from `B-GOWURWF23GGCFUWG` under `milestone/m2-readable-melee` (`U-YYHEYD4N4Z4PVPFX`).
- Must honor `D-ZL3OJD4D4VSXN474`, `D-SZVAEUIP3EZTSXEY`, `L-JOLDRMHL2B3IRPG2`, `L-PQ22PYD7BFSTAY45`, and `L-2ZUCZXRGMRBQ23TK`.
- Avoid touching `server/main.pmr` (currently edited by concurrent Slot 2 `U-BOLUNB4JVXKLC65S`) or `client/served.pmr` lines near `1426` (`steps-back-at-a-halt`).

### Origin
Promoted from backlog: B-GOWURWF23GGCFUWG A host whose Linux terminal is closed saves its battle

### Why
A host saves however Windows ends it, but not when its terminal on Linux is closed: the hang-up ends the process at once, and the battle since the last regular save, up to a minute, is lost for all its players.

### Done-when
- A host whose Linux terminal is closed saves as it does on Ctrl+C

### Notes
- `server/c/signals.c` catches the interrupt and terminate signals only.
- Not measured on Windows: whether text selected in the console holds up a host that writes to it, and what a socket reports once the address it is bound to is gone, as when the wifi drops.
- That a socket which fails for ever ends the host after 5 s was shown by faults put in from outside; no check in the repo would notice it break. `bench/net/c/udp_faults.c` puts in stray failures and could put in these.
- `core/net/udp.pmr#receive` says that nothing is waiting after 64 failures too, though more may be: the host's own budget a turn could count them instead.


## Next
Finalize and close `U-VK7TW5CX2L56CF6Y`, push `main`, and remove the `host-sighup-and-udp-receive-budget` worktree and branch.

## Evidence
- Commits `d33883a..aef3d99` merged `--no-ff` onto `main` at `9bfd1a1` (13 files, +1045/-76: Unix `sigaction` `SIGHUP` catching with `SIG_IGN` preservation and guaranteed lock-free C11 atomic signal flag in `server/c/signals.c`; forked + real-binary `SIGHUP` save/resume and `SIG_IGN` tests in `server/c/signals_test.c` & `server/signals_test.pmr` wired into `mise-tasks/check/static` and constrained to `$HAS_BUILD`; `udp::Step` + pure `FailureWindow` turn-budget accounting across `core/net/udp.pmr`, `core/net/serve.pmr`, `client/served.pmr`, and `bench/net/udp_check.pmr` + `bench/net/c/udp_faults.c`).
- Independent `astra` Verification Pass 1 (`horse-and-sword.host-sighup-and-udp-receive-budget-review.01MAXV87T2YVJ0EGC4ZJB3V6S0.11.md`): `APPROVE` (0 High, 0 Medium, 0 Low; all 2 Medium + 2 Low Round 1 findings verified resolved).
- Strict Linux C (`cc -std=c11` and `-std=gnu11`, `-Wall -Wextra -Werror`) and Windows cross-compile (`zig cc -target x86_64-windows-gnu -std=c11 -Wall -Wextra -Werror`) on all 4 C files: 0 warnings/errors; cross-OS `pomar check . --deny-warnings` passed on `linux`, `macos`, and `windows`.
- All 6 post-merge gates on `main` (`9bfd1a1`): `mise run check` (`check:records ok`, `core 342`, `client 234`, `server 2`, `dev 3`, `bench/trials 2`, `bench/runner 3`, `bench/save-resume 4` — 590 passed, 0 failed), `mise run check:traps` (`342 passed, 0 failed`), `mise run net:udp` (80 oversized datagrams skipped in one turn + 100 continuous unknown receive failures over `5.07 s` ended socket with `Connection refused`), `mise run net:hash` (1t = 4t agree), `mise run save:resume` (4/4 scenarios `300 of 300 ticks` identical), `mise run smoke` (`smoke-resume` passed).

## Harvest
- [x] learning: reset `SIGHUP` via C `sigaction` between `fork` and `execv` in Unix signal tests and use a guaranteed lock-free C11 atomic flag across threads → `L-4SBE5QWMXID6F2XF`
- [x] backlog: append remaining native Windows host runtime measurements (console text-selection shutdown stall and Wi-Fi-drop Winsock error on a bound UDP socket) to `B-2SIP66DRWMHPXGSL`

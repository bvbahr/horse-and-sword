---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - the sim gate's definition on a clocking-down host is decided and recorded
  - the gate entries follow it
  - The gate's sim entry times paced ticks, and a bench run records the host's CPU frequency governor, refusing a gate run whose governor would let the clock drop between ticks
  - The owner sets deb19 to the performance governor, persistent across reboots (a root step the agent cannot take)
  - A paced gate run on deb19 at full speed is within 8 ms at p99, recorded in bench/results/gate.jsonl
---

# task/t-gate-paced

## Purpose
The sim gate measures ticks paced at 30 Hz as a host plays them, on deb19 held at full clock speed, as the owner asked

## Scope
In: the bench's paced mode as the gate's sim entry; a governor read and refusal in bench-battle or the gate task; the gate run on deb19 after the owner's root step; the decision recording what the gate measures
Out: changing deb19 ourselves (no sudo there); other hosts' power settings

## Context & constraints
Owner on drive-calls/2026-12-20f-gate-clock: 'can we set the power governor to not go low on the Hz?'. deb19 (intel_pstate, governor powersave, EPP balance_performance, 800 MHz to 3.8 GHz) gives agent1 no sudo, so the owner sets performance as root. Back to back the coop tick is p99 1.80 ms; paced at powersave 8.3 ms, with a core kept busy 1.85 ms (s-m1-gates U-6GEQ4JTVNLF2YXAQ).

### Origin
Promoted from backlog: B-K3CCTGBU6B5WV3FL Decide how the sim gate treats a host that clocks down between ticks

### Why
On deb19's default power setting a paced 30 Hz tick runs at 800 MHz, so the co-op tick is 8.3 ms paced against 1.8 ms back to back; which one the 8 ms bar judges is the owner's call.

### Done-when
- the sim gate's definition on a clocking-down host is decided and recorded
- the gate entries follow it

### Notes
From s-m1-gates (U-6GEQ4JTVNLF2YXAQ). Sheet: drive-calls/2026-12-20f-gate-clock/2026-12-20f-gate-clock.ask.json on the shelf. Until answered the gate times ticks back to back, as M0 did; `--paced` exists on bench-battle.


## Next

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Gate entry: `battle-coop-1t` is now `battle-coop-paced-1t` (content/bench/benches.json, `--paced` added; a new id because its trend would otherwise mix back-to-back and paced numbers).
- Governor read and refusal: the runner (bench/runner) reads governor, EPP and min/max kHz from /sys/devices/system/cpu/cpu*/cpufreq/ into every record's `clock`; hosts.json's `clock` on `sim` names the governors that pass (`performance`), whether a host without cpufreq passes (no), and what to tell the owner. `mise run bench:gate -- sim` on deb19 (powersave, EPP balance_performance, 800 MHz to 3.8 GHz) refuses before building or waiting: "agent1@deb19.lan: the CPU governor is powersave, which lets the clock fall between ticks; a gate run needs performance on every core. Set it as root on agent1@deb19.lan, which this runner cannot do: echo performance | tee ... (kept across reboots by a line `w ...scaling_governor - - - - performance` in /etc/tmpfiles.d/cpu-governor.conf)".
- Recording shown on this host (gpc21, a dry run of `render`, no clock policy): `"clock":{"governor":"powersave","epp":"balance_performance","min_khz":"800000","max_khz":"5000000"}`.
- `mise run check` passes. Not yet: the owner's root step and the paced run at full speed.
- Merged as 2dacd7c after an Opus review with no finding at medium or above (low ones in B-OZJ2IZ7WIQUR3PE3); check and smoke pass on the merged main (smoke failed once at load 20 on the spectate give-back check, which the change does not touch, and passed on the re-run; sent to t-fall-prompt).
- The owner set deb19's governor to performance as root (2026-12-20) and kept it across reboots with /etc/tmpfiles.d/cpu-governor.conf (checked: every core performance, systemd-tmpfiles --cat-config lists the line).
- mise run bench:gate -- sim on deb19 at 8608a22 (governor performance, EPP performance, 800-3800 MHz, load 0.27-0.93): battle-coop-paced-1t within, paced 30 Hz ticks p50 1.470, p99 1.955 (worst repeat 1.967), worst 2.046 ms against 8 ms; was p99 8.3 ms paced at powersave. battle-crush-1t, -4t and the campaign entries are within too. Records in bench/results/gate.jsonl; log /scratch/agent2/horse-and-sword/U-WEMBNLJ4NYKPZABK-gate.log on gpc21.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: the sim gate's co-op entry (battle-coop-paced-1t) times paced ticks on a host held at full clock speed; the crush entries stay back to back, since `--paced` needs a hosting record. Why: it measures what a host plays; back to back hid the clock drop, and paced at powersave measured the governor (coop p99 8.3 ms against 1.8 ms), not the sim. The runner refuses a gate host whose governor is not in its hosts.json `clock.holding` (policy in content).
- [x] decision: a gate host without cpufreq (a virtual machine) is refused, `accept_no_cpufreq: false` on `sim`. Why: its clock is the hypervisor's, nothing shows it is held up, and a gate number is only judged on the named quiet bare-metal host (D-KPT4F4OSPTZG3BFM); a host that wants it sets the flag in content.
- [x] learning: friction (our design): a pomar `+` on Str does not exist; build strings with fmt or a list.

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 paced entry, clock record and refusal done; held on the owner setting deb19 to performance
- 2026-12-20 phase execute → finalize

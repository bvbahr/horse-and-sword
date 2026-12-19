---
status: accepted
importance: structural
date: 2026-12-19
read_if:
  - you are judging an M0 spike against its target, or changing a netcode, campaign, rules, Windows or turd1 target
refs:
---

# D-SI2UIL3H3IARI4KM M0 targets set by the owner

## Context
Owner's m0-targets answers, 2026-12-19: `net-bandwidth` (3mbit), `campaign-target` (1k-500-50ms), `rules-throughput` (1m), `windows-host` (ci-runner) and `turd1-check` (1k-native). The fixed test conditions for the netcode come from the sheet. The owner chose the easiest bandwidth bar, which the sheet notes snapshots with deltas may meet.

## Decision
- Netcode: the host's upload is at most 3 Mbit/s per player, under 8 players (the host and 7 headless bot clients), 100 ms round trip, 20 ms jitter and 1 % loss.
- Campaign, on deb19, single-threaded: 1,000 settlements, 500 AI parties with route planning and about 20,000 rule evaluations per day, within 50 ms per day at p99. Parties near players re-decide between daily ticks, which the owner asked for (the owner's comment: AI parties need to react at a higher rate than once per day when in the player's bubble). Party movement and those bubble reactions together stay within 2 ms per frame for all parties, and the spike reports the bubble-reaction cost separately so the owner can judge whether 2 ms holds.
- Rules: the evaluator runs at least 1 million typical conditions per second on one thread on deb19.
- Windows: a hosted CI runner (GitHub Actions) runs the Windows checks, periodically and not on every merge. The owner's friend can also run them on real Windows on demand, and the owner's headless Windows machine, which has no ssh yet, is a possible later host.
- turd1: the owner's hand check is 1,000 agents at 1920x1080, single player (host and client on turd1), aiming at 60 fps with p99 above 30. It is not gated.

## Why
The bars turn the M0 spikes into pass/fail gates. The owner took the easiest netcode bar and a periodic CI runner so M0 stays within its time box, and dropped the two-player turd1 check because it cannot be tested on one machine. A hosted CI runner has a different CPU from deb19, so the cross-platform state-hash comparison spans compilers and CPUs, and the runner has no GPU, so the client draws only through Mesa's llvmpipe opengl32.dll as a does-it-draw check.

## Consequences
s-net, s-campaign-tick, s-windows and s-render-gate carry these as criteria. A cross-platform hash mismatch cannot be attributed to the compiler alone.

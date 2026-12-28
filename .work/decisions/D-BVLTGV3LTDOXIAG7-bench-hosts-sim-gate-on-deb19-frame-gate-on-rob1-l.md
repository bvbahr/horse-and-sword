---
status: accepted
importance: structural
date: 2026-12-24
read_if:
  - you are running, scripting or judging a benchmark, or choosing a bench host
refs:
  - content/bench/hosts.json
  - client/stepped.pmr
supersedes:
  - D-KPT4F4OSPTZG3BFM
---

# D-BVLTGV3LTDOXIAG7 Bench hosts: sim gate on deb19, frame gate on rob1.lan's processor and gpc21's card

## Context
The render gate ran on gpc21, whose processor is never quiet, so it gave no verdict for days while slices waited for it. deb15.lan's graphics chip and rob1.lan's card are far too slow to draw the battle; rob1.lan's processor is quiet, and older than the reference's. The owner agreed on 2026-12-24 to split the gate: the processor on rob1.lan, the card on gpc21. The limits are D-BL4EQ7G7ZG3F3M3I's.

## Decision
The sim gate stays on deb19, a quiet low-end host. The frame gate takes the processor's time on rob1.lan, under that host's measuring lock and once it is quiet, from clients built on gpc21 and copied over; and the card's time on gpc21 as loaded as that host is, once its card is free. A frame costs the larger of the two, never the sum (L-BAT62O6AF3FYRNMB).

A bench that hosts its own battle goes by the frame and not by the clock, so that frame k is the same scene on any machine. Runs are paired row for row and the worst pairing is judged; a scene whose runs differ in rows, blocks or end is not judged.

Benches run periodically, not on each merge. The owner's laptop turd1 is checked by hand at lower settings, with no gate.

## Why
Each share is measured where it can be: a processor's time needs a quiet host, a card's time hardly notices the host's load. The two shares can be put together only if both hosts drew the same frames. While the battle went by the clock, a slow card made the client take in more of the battle between two frames, which read as about 1 ms of processor time a player never pays, and most runs had to be thrown away because the battle ended otherwise. Judging the worst pairing keeps noise from turning a miss into a pass, so no run is thrown away for being noisy.

## Consequences
rob1.lan's processor is the stricter bar, by how much is not measured. A miss there is a failure, though a newer processor might manage: every run then gives a clear answer, and the game stays playable on older machines. The owner decided so on 2026-12-25 (drive-calls/2026-12-24a-rabble-guards-frame) and revises it if a clear reason to widen the gate comes up.

rob1.lan is also another project's measuring machine: one run at a time under its lock, nothing built there and nothing left behind.

What a bench leaves out, about 0.2 to 0.6 ms on frames that follow a long one, counts only when a scene comes within a millisecond of a limit.

---
created: 2026-12-24
---

# B-W5P2FV6P64IVYUKL A scripted battle ends the same whatever the frame rate

## Why
A scripted battle ends in one of two ways by the client's frame rate, since the player's figure sends its input once a frame. In render_gate_crush side 1 wins at tick 1847 or side 0 at tick 1841, with about 1,930 or 1,885 alive. Runs of two machines or two builds are then not of the same battle, and the render gate has to throw away those that ended otherwise.

## Done-when
- A scripted scene ends at the same tick with the same number alive at 15 and at 60 frames a second

## Notes
From the review of the split render gate (U-7AEHCJFH7PQATUOG, 2026-12-24). What it costs today is small: the most blocks drawn are 145,402 against 145,406.
- 2026-12-24: met for a bench that hosts its own battle, which goes by the frame since U-7AEHCJFH7PQATUOG. Left: runs that go by the clock, such as those for screenshots.
- 2026-12-24: pictures of a hosted scene (--shots) do not repeat on one build, so two builds cannot be compared by them; a trial build whose host went by the frame there too, as under --bench, repeated to within 17 pixels (one condition, stepped_run in client/main.pmr).

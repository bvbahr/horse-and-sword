---
date: 2026-12-24
read_if:
  - you change how bodies are posed or drawn and claim the picture is the same
  - comparing pictures of two builds
refs:
  - client/pose.pmr
---

# L-JI7UFG3OVUNCVU6V Whether two builds draw the same is told from one recorded state, not from two runs

## Observation
Two live runs of one build differ in 15 of 15 pictures of render_gate_follow, since what a client draws hangs on when its frames fall. Two ways told whether a change draws the same: a recorded state replayed in both builds, and one build that poses every body both ways in the same frame and compares the blocks (about 535,000 comparisons over ten cameras in one review). Where the blocks are equal and a picture still differs by a pixel, the shaders are the place to look (B-YRLAFGWJLIHIY6SF).

## Why it matters
Comparing screenshots of two runs either cries wolf or hides a fault among the differences that are always there.

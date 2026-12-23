---
date: 2026-12-23
read_if:
  - running a benchmark on deb15.lan
  - choosing a machine for the render gate
refs:
  - content/bench/hosts.json
---

# L-WIQTFDSEZWY7XQXT deb15.lan measures the processor's work but its graphics chip is about 14 times too slow for the render gate

## Observation
On 2026-12-23 the client of b800275 drew the render bench (5,000 soldiers, tiered detail) on deb15.lan's Intel HD 4600 in 238 ms a frame at the median and 257 ms at p99 at 1920x1080, and in 61 and 62 ms at 640x360; the limits are 16.67 and 33.3 ms. Nearly all of it was the GPU's time: posing took 1.3 ms, feeding 0.33 ms and uploading 0.13 ms on the processor. Scenes with near bodies did not finish within the time given. The first run after a new build also compiles its shaders for about 11 s, long enough for a served client to give up on its host.

## Why it matters
deb15.lan can judge the simulation, the net and the client's work on the processor, never the time of a frame. Another project measures there too: hold `flock /run/lock` for the whole length of every run. A client in --bench does not stop promptly on SIGTERM and keeps the lock, so bound it with `timeout -k 2`.

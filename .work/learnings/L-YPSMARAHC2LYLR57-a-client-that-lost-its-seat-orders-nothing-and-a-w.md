---
date: 2026-12-31
read_if:
  - a scripted run of the client times out, or waits long for a battle
refs:
  - core/campaign_net/client.pmr#send_command
---

# L-YPSMARAHC2LYLR57 A client that lost its seat orders nothing, and a wait for what it ordered looks like slowness

## Observation
A campaign client whose frame takes longer than 15 s gives up its seat, and what is ordered in the next frame goes nowhere: the call that sends a command returns -1. The smoke run did not look at it, and waited 180 s for a battle that nobody had ordered. It looked like slow shaders.

## Why it matters
A wait that ends in a time-out may be waiting for something that was never asked for. Look at what the asking returned before looking for what is slow.

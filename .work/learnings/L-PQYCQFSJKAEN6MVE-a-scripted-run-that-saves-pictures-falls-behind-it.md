---
date: 2026-12-26
read_if:
  - you take pictures of a battle at given times
  - a scripted run ends with OrdersLost
refs:
---

# L-PQYCQFSJKAEN6MVE A scripted run that saves pictures falls behind its script

## Observation
A scripted run asks for at most one thing a frame. While it saves pictures it draws fewer frames than its script counts on, so the script's later steps, orders and selections among them, come later than their time or fall away, and the run ends with OrdersLost.

## Why it matters
A picture taken at a given second may show an earlier step than the script says. Read what was selected or ordered from the picture and the log, not from the script's times, and take fewer pictures where the order counts.

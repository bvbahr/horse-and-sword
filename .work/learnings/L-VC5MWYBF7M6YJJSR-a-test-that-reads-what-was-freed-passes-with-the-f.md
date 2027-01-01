---
date: 2027-01-01
read_if:
  - you test that something outlives a round, an arena or a borrowed text
refs:
  - client/main_linux_test.pmr
  - client/seek_test.pmr
---

# L-VC5MWYBF7M6YJJSR A test that reads what was freed passes with the fault, until something else is written over that memory

## Observation
Two tests of rounds, and a probe of the key's file inside the host's callback, passed with their fault and without it. Memory that was given back still read right, since nothing had been written there yet. Each could fail only once it overwrote the place itself, and only planting the fault showed that it could not before.

## Why it matters
This kind of fault looks healthy in a small test and breaks in the second battle of an evening. Such a test is worth keeping only after it was seen failing.

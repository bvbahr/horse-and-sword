---
status: accepted
date: 2027-01-01
read_if:
  - you write a line from the server, the host or the client, or add another way out of one of them
  - a battle stands still or a host does not end while its console is held
refs:
  - core/lines.pmr
  - core/c/lines.c
  - toolchain/check-prints.sh
---

# D-MBVPHXXIKLJOEF36 Every line a program says goes into one queue, and no thread of a battle waits for the console

## Context
Text selected in the console that Windows 10 gives a player holds whoever writes to it, as Ctrl+S on a terminal and a full pipe do. pomar's print holds one lock for the whole process while it writes, and its exit takes that lock too. So one line stopped the battle for everybody for as long as the text stayed selected, and a host asked to end meanwhile was killed by Windows without a save.

## Decision
What the server, the host and the client say goes into one queue that never makes its caller wait, and one thread of our own writes it past pomar's print. When the queue is full the newest lines are left out and counted where they are missing. A program that ends gives its lines one second. A quick check refuses any other way to write to the two streams.

## Why
- The battle and the save matter more than a line: what cannot be written is lost, and never waited for.
- One forgotten print brings the whole fault back, as it takes pomar's lock for every other thread. Hence one place, held by a check.
- Selecting stays as the player has it, since the line for a friend is copied from that console.

Not taken: both streams sent into a pipe of our own, since a panic's words would die in it, and those are what a player sends to whoever helps; asking before each line whether text is selected, which misses Ctrl+S and full pipes and races the player's hand; switching the selecting off.

## Consequences
- Lines still queued are lost when a program panics, or when the console is held for longer than the second its end gives them.
- A panic, and what SDL or a driver writes, still go straight to the console and can wait for it.
- The queue holds a whole readout of the largest battle; a report longer than that loses its end, and the count of what was left out then counts parts and not lines.
- Only Windows shows that it works with a real selection: the weekly run has the server and a client that hosts for itself held that way.

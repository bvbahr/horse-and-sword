---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2026-12-25
success_criteria:
  - With no soldier of the seat standing, the prompt does not say one is coming or can be taken
  - After a rejoin the seconds the prompt counts are those the host still waits
  - Once the battle is decided the prompt promises no soldier
---

# task/true-fall-prompt

## Purpose
The line a player reads after their soldier falls says what will come true, so that nobody in the playtest waits for a soldier who never comes.

## Scope
In: the host's word on when a soldier can be taken and whether one is left, in the snapshot; the prompt's lines for each state.
Out: which soldier is taken, the delay, the key, what happens once the battle is decided (B-JZTYCLLROZAABBKC).

## Context & constraints
Promoted from B-KBSYFEC2L6W2KL2I and B-VW67NDPE27JI535J, from the reviews of the fall prompt and of the free camera. The host takes a soldier only while one of the seat's foot soldiers stands (`relieve` in core/battle/sim.pmr) and looks again each tick; the client counts the delay by its own clock and does not know whether any stands. After a rejoin it counts from 0.

The simulation's hash stays; the handshake rises, and so it does on bearer-rules: whichever merges second takes the next number.

## Next
A worker builds it on `fall-prompt` (gpc21:/scratch/agent1/horse-and-sword/fall-prompt, brief gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-fall-prompt.md). Then an independent review, and the owner sees the words.

## Evidence

## Harvest

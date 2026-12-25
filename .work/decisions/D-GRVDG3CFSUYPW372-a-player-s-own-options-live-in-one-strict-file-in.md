---
status: accepted
date: 2026-12-22
read_if:
  - you add an option a player sets for themselves
  - you change where the client keeps files between runs, or what a command-line flag does to a kept choice
refs:
  - client/choices.pmr#Kept
  - client/state_folder.pmr#locate
---

# D-GRVDG3CFSUYPW372 A player's own options live in one strict file in their state folder, and a client that cannot read it does not start

## Context
The violence switch (D-PVTOV3P2MKUUD6FJ) had to last between runs, and is the first thing a player sets for themselves. Hosts come and go, and content belongs to the game or its mods.

## Decision
One file for all hosts, in the player's state folder, read as strictly as content. A client someone plays refuses to start when it cannot be read, naming the file. A flag on the command line holds for that run and is never written. Runs for shots and benches read nothing of the player's.

## Why
Falling back to the defaults would show full violence to the one person who had turned it off, which is the one mistake this switch must not make. A choice kept per host would be asked again at every new one. A flag that wrote the file would let a test or a guest change what the player chose.

## Consequences
A played client needs a state folder even when it joins no one. A new option needs a default for files written before it. A client from before an option refuses a file that holds it, so a branch with older options is brought up to main before anyone plays it beside a newer client.

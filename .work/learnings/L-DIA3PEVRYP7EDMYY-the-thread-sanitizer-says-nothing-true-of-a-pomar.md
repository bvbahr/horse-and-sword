---
date: 2026-12-31
read_if:
  - you look for races in a pomar program
  - the thread sanitizer reports a race that an atomic should rule out
refs:
  - core/crew.pmr#Crew
---

# L-DIA3PEVRYP7EDMYY The thread sanitizer says nothing true of a pomar program until its runtime is built with it too

## Observation
clang's thread sanitizer finds races in pomar 0.2.0's programs, and two ways of asking for it mislead:
- With -fsanitize=thread in CC and a plain `pomar test`, a debug build never shows the program to clang, since pomar makes its code itself. A test that races on purpose passes.
- With --cc as well, clang compiles the program but links pomar's prebuilt bin/rt.o, whose atomics the sanitizer cannot see. It then reports races between the very threads that an atomic keeps in order, in the crew, the posing and the battle's runner alike.

A release build is right as it is, for it compiles rt/rt.c with the flags of CC. In a debug build rt.c has to be compiled with the flag too, and put in the place of rt.o as the program is linked.

## Why it matters
Neither silence nor a report means anything before two controls have been run: a job that races has to be reported, and one that an atomic hands over has to be clean. The first alone is passed by the wrong runtime too. It sees only races that a test runs into: with the claim put before the job, one of the crew's two tests reported it and the other did not.

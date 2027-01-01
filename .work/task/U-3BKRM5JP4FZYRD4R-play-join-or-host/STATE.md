---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2026-12-31
success_criteria:
  - 'The game opens on three choices: play alone, join by pasting the line a host sent, or host'
  - Someone who hosts from the screen plays in their own battle without a terminal, and is shown the line to send to friends
  - A join that fails brings the player back to the screen with the reason in plain words
  - The owner has seen the screen and said that it will do
  - A start with flags goes past the screen, so benches, tests and the smoke run are as they were
  - mise run check and the smoke run pass on the merged code, GitHub's Windows run is green, and an independent review leaves nothing at medium or above
---

# task/play-join-or-host

## Purpose
Somebody who starts the game chooses there whether to play alone, to join a friend or to host, and needs no terminal for any of it.

A friend who starts the game today gets a battle of their own, and joins another's only by a command in a terminal; to host takes two terminals. The owner does not want that for the first evenings over the internet, which wait for this screen (B-665L75EVPCBA3PMO).

## Scope
In: the screen with its three choices, pasting the line, hosting from inside the game and showing the line to send, the way back to the screen when a join fails, and what each start with flags does.
Out: what the code is and how a host is opened to the internet (U-OEMJQUXPKDAA5JMN); finding hosts, a list of friends, chat; opening a port in a router; a campaign to choose, a choice of battles and a list of saves, unless the design finds that the screen is no use without; art for a title screen.

## Context & constraints
- The owner's word on the screen, 2026-12-28 (gpc21:/opt/coding/share/horse-and-sword/drive-calls/2026-12-26h-with-friends/with-friends.answers.jsonl, `how-to-join`): "keep it super simple". What was chosen read: "The game then opens on three choices: play alone, join by pasting the line, or host. The nicest for everyone, and the most work: you would judge how it looks, and the first evening waits for it."
- How the screen looks and what it says are the owner's to judge, on a sheet with pictures.
- The line that is pasted, the code in it, and what a host opened to the internet does are designed in U-OEMJQUXPKDAA5JMN (branch `only-who-was-asked`), which is being built and changes `client/main.pmr`, `client/served.pmr` and `client/stage.pmr`. The code of this unit starts once that has landed, all but the window drawn by itself: it is new files alone, and the owner can judge its pictures meanwhile.
- What a failed join says was made in U-5PVN43U2HC7HESMF, whose texts still wait for the owner's word. The window is U-IAHDIR6G2A4NV6GU's.
- A friend may have Windows or Linux, any keyboard layout, and a small laptop.
- Not released: no older flag, file or habit is owed anything.
- Design by an opus subagent, code by a sonnet subagent, both at effort xhigh; reviews by GPT 6.3 astra through pi (the owner, 2026-12-31).

## Next
The design and the plan are settled, after GPT 6.3 astra's review and its check of the mends (gpc21:/opt/coding/share/horse-and-sword/play-join-or-host/reviews/). All of PLAN's steps are built on this branch. What astra's last review found is being mended; then the landing. The owner is asked about its look and words, what a friend reads who joins before the host has begun, and how the host finds the address outside, on gpc21:/opt/coding/share/horse-and-sword/drive-calls/2026-12-31-start-screen/start-screen.ask.json (`start-screen`, `early-join`, `outside-address`). The landing does not wait for the answers, the unit's close does.

## Evidence
- Step 1: `mise run check` passed on `2ff73eb8` (2026-12-31), with main `c75e3fad` merged in. GPT 6.3 astra found three medium and three low faults, all mended; its reviews lie beside the sheet, in `reviews/`.
- Steps 2 and 3: `mise run check`, the smoke runs (11 of 11) and `net:hash` passed on `15a06e30`, with main `c5c0b511` merged in, the hash as before. GPT 6.3 astra then found a name in the C code that Windows does not build, three medium and three low faults, all mended on `b81e63bf` but for one line of a test.
- Step 4: `mise run check`, the smoke runs (11 of 11) and `net:hash` passed on `d271d242`, the hash as before, and so did GitHub's Windows run 53060976680. GPT 6.3 astra then found one high, two medium and five low faults; all but one low one, left by choice, are mended on `ea1c0151`, and its check of the mends is OK.
- Step 5: `mise run check`, the smoke runs (11 of 11) and `net:hash` passed on `c0805c2f`, the hash as before, and `bench:render` counts the same work. Each new test was seen failing with its fault. GPT 6.3 astra then found three medium and five low faults, mended in commits of their own up to `25531a7a`.
- Step 6: `mise run check`, the smoke runs and `net:hash` passed on `9745822b`, the hash as before; with main `a87b277a` merged in, `mise run check` and GitHub's Windows run 53080850688 passed on `934883fc`. Nine faults planted for the window tests were each caught. GPT 6.3 astra then found that a run with exactly one flag opens the screen, which those tests could not see, three medium and four low faults. They are mended up to `25ab70a8`; its check found two mends that reached too far, which are narrowed up to `0656fee7`, each with a test seen failing with its fault. Not tried: a host's socket left open on purpose, a key that cannot be saved as the screen tells it, and a window that can no longer draw.
- Step 7, Linux: two games on one machine, driven from outside by keys alone and by the mouse, with bounds written down first: one hosts and copies, the other has pasted and waits, both fight, the friend leaves and has the same seat on coming back, the host ends, and the friend is in the next battle without a press (11 of 11 each way). The window's X ended the game with code 0 at each of the places tried (12 of 12). On `25ab70a8`: refused pastes, and a start with a single `--join=<line>` (12 of 12). The code and the words beside it stood in no output. `mise run check`, the smoke runs and `net:hash` passed on `30e5cefd`, the hash as before.
- Step 7, Windows: GitHub's run 53086820677 built `30e5cefd` with the trial's scripts on a runner with Windows Server 2025 and no graphics card, and did the same with two games: 25 of 25 held. The address in the line is that of the adapter with the default gateway, the X ends the game with code 0 within 135 ms at each of the places tried, a port held by another program or a second window comes back to the first page with "Another program on this computer uses UDP port 7777", and no code stood in the outputs. The runner's firewall asks nothing, so its question was not seen. Scripts, bounds and result: gpc21:/opt/coding/share/horse-and-sword/play-join-or-host/windows-trial/.
- GPT 6.3 astra's last review of the whole at `30e5cefd` found no wrong path, no code told where it should not be and no changed start with flags; it asks for one guard on input (medium) and five places in the player's text (one medium), which are being mended.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: the screen shows only when nothing stands after the program's name, and played runs of that kind come back to it
- [ ] decision: a line is pasted and never typed, and what else is in the clipboard is refused rather than guessed at
- [ ] decision: a game that hosts has one code for as long as it runs, keeps the first seat for its own player, and is not saved
- [ ] learning: pomar gives an arena back only when the process ends, and a process may have 1024
- [ ] learning: on X11 a copied text is gone once the program it was copied in closes
- [ ] learning: the options screen's foot has room for one more button, not two
- [ ] learning: the client expands `stage::show_with` seven times, and an eighth fails `--deny-warnings`
- [ ] learning: `far` and `near` are empty macros in the headers of Windows, so C that uses them as names builds on Linux alone
- [ ] learning: a `return` from inside an inline block skips what the calls around it still have to do, such as stopping threads; where the program goes on, the error is kept and given after the call
- [ ] learning: a probe of the key's file inside the host's callback passed with the fault and without it; only the planted fault showed that
- [ ] learning: two tests of rounds could not fail until their faults were planted: memory that was freed still read right, as nothing had been written over it
- [ ] learning: two games on gpc21 need a network namespace of their own, as another project holds UDP 7777 there
- [ ] backlog: ask a public service for the address outside, if the owner wants it
- [ ] backlog: save a battle hosted from the screen
- [ ] backlog: tell friends that the host has ended the battle

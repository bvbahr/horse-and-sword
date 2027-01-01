---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - A frame the graphics card never finishes ends the game within some seconds, with the words for a card that cannot draw it, and the log names the card and what was waited for
  - A card that is only slow, a first run that compiles its shaders and a window that is hidden or minimised are never taken for a dead one
  - A frame costs no more than before on a card that works
  - It is seen in the whole game with a stand-in for a driver that never answers (on deb15.lan's Intel HD 4600 with B-QKDGGTMTYRE3N5QP, which waits for the owner's word on that chip)
  - An independent review leaves nothing at medium or above, and mise run check passes on the merged code
---

# task/a-dead-card-says-so

## Purpose
A player whose graphics chip drops a frame sees the game freeze without a word, has to kill it, and cannot say why. An old Intel chip does this as soon as a soldier stands near.

## Scope
In: the client's waits for the card, and what is said when one never ends.
Out: drawing on such a chip at all, and which chips the game is meant for, which is the owner's call and stays in B-QKDGGTMTYRE3N5QP. New words for the player: those for a card that cannot draw the game are there already (client/failure.pmr).

## Context & constraints
- From B-QKDGGTMTYRE3N5QP, its second line. The wait seen is the one for a timer query (`client/render.pmr#gpu_nanos`).
- What was seen there, 330,000 waits in 4 s that each return at once, looks like a batch that counts as done while its query was never written. So a fence alone may not tell a dead card.
- The wait is also what keeps the processor from running ahead of the card, so it may not become a busy one or wake late.
- agent1 is in neither group that may use the chip on deb15.lan (`render`, `video`), and docker is no way round that. To be asked on the next sheet, with the oldest chip that counts.
- Code by a sonnet subagent at effort xhigh; review by GPT 6.3 astra through pi (the owner, 2026-12-31).

## Next
Landed on main as 25b77654. Close.

## Evidence
With the stand-in driver (shelf, window/dead-card-trial/, whose results.txt has the runs):
- Before: no box, and the process alive 45 s after the lost frame. After: the box 20.7 s after it in a battle and 20.3 s in the warm-up; `--bench` and `--shots` end after 21.4 s and 21.3 s without a box and with exit status 1. A fence that never signals: 20.7 s. One that cannot be made, or whose wait fails: 0.5 s. The log names the card, its driver, what was waited for and for how long (box.png).
- Not taken for dead: a card that came back after 2 s and one after 11 s (both runs went on to their end with status 0), a process held still for 40 s in the middle of a wait, a hidden window.
- With a host of the program's own, a friend in the battle reads about 3 s after the box that the host does not answer (friend-8s.png).
- Cost on the RTX 3080 Ti, seven interleaved pairs of `render_bench`, measured on the first version: frame p50 2.34 ms before and 2.34 ms after, p99 4.37 ms and 4.25 ms, main thread 2.30 ms and 2.24 ms of processor time a frame. Every shipped scene gave the same pictures, byte for byte. Neither was measured again after the review's mends, which touch only what happens once the wait has failed, and how a fence is made.
- Review by GPT 6.3 astra: no high, three mediums, all mended; its look at the mends found nothing (shelf, window/reviews/dead-card-r1.md and -r2.md).
- On a380fe53: `mise run check`, smoke, net:hash and save:resume passed, and so did the Windows run 53124236287.

Not tried: a real chip that drops a frame, a minimised window, a machine that slept, the cost on a Mesa driver's hardware, and a card lost while a battle is being made ready.

## Harvest
- [x] decision: D-N4OWCUK2CNFCYQSI
- [x] learning: L-SZIDXOJJGAO5XTAO
- [x] backlog: B-U7J7A5P3STKR547H (the swap); the test on the real chip is in B-QKDGGTMTYRE3N5QP

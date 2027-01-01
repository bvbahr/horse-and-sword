---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - A frame the graphics card never finishes ends the game within some seconds, with the words for a card that cannot draw it, and the log names the card and what was waited for
  - A card that is only slow, a first run that compiles its shaders and a window that is hidden or minimised are never taken for a dead one
  - A frame costs no more than before on a card that works
  - It is seen in the whole game with a stand-in for a driver that never answers, and on deb15.lan's Intel HD 4600 if the owner lets agent1 use that chip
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
The coder shows the hang with a stand-in driver on today's main, then bounds the wait.

## Evidence

## Harvest

---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - What is held as the options close over the lookup of an address or over the own host's start stays the screen's until it is let go, in the first round of a run with flags too
  - The word that a player's place is a new one is there for its whole time after the options close, however long they were open or the closing took
  - Each has a test that drives the options open and closed and fails without the mend, and the test of the waits in a round opens them after the host has taken the player back
  - The player's text says what the server prints, also where the public address is the computer's own
  - An independent review leaves nothing at medium or above, and mise run check passes on the merged code
---

# task/what-the-options-hide

## Purpose
The options can be opened over every wait and over the battle. Two things still pass behind them: a button held as they close strikes a blow in the battle that follows, and a word meant to be read for some seconds runs out unseen.

## Scope
In: the two waits that are not told what a screen has taken, the time of the word about a new place, their tests, and one line of the player's text.
Out: what the words say, which waits for the owner (U-5PVN43U2HC7HESMF). The mouse while another window is in front, which is U-4BBAWOY2FBRA3BJZ and goes the same way through the stage's moment.

## Context & constraints
- From B-KYWUL2IGMSTOE4B4 and B-LAQMUM6LCKQFCZBS. astra found the first and rated it medium: gpc21:/opt/coding/share/horse-and-sword/play-join-or-host/reviews/last-r2.md .
- The waits within a round keep what a screen took (client/controls.pmr#keep_up, client/field.pmr#End.wait); client/seek.pmr#address and the wait for the own host's port in client/main.pmr give it nothing. From the start screen the first cannot happen, since all that is held as a round begins is taken.
- L-P4JD5OHBVR25WTBW: what is held as a screen closes stays the screen's until it is let go.
- Code by a sonnet subagent at effort xhigh; review by GPT 6.3 astra through pi (the owner, 2026-12-31).

## Next
Land it and close.

## Evidence
- **What is held stays the screen's:** the stage owns what a screen has taken and brings it up to each frame, over a wait as over a battle (406865fa). The tests open and close the options over the lookup of an address and over the own host's start; without the mend each fails.
- **The word of a new place:** a frame counts at most 0.1 s of its time (85c8fbe4). With the old count its test fails at "the word of a new place is gone once the options have closed". Below 10 frames a second the word stays longer than it is set to.
- **The waits in a round:** the test opens the options after the host that started again has taken the player back, told by that host's port. That an accept of the old host cannot pass for it was read from the code, not seen.
- **The player's text** says that one line is printed where both addresses are the same.
- **Review** by GPT 6.3 astra (the shelf's `window/reviews/options-hide-r1.md`): nothing above low, 3 low, all mended.
- **Checks on 3cb56101:** `mise run check`, `mise run smoke` and `mise run net:hash` passed, the last with the digest as before.
- **On 2d7b2577, with main's double click merged in:** `mise run check` and Windows run 53109509988 passed.

Not tried: a real display, a slow lookup, Windows by hand. In a first round begun from flags a screen takes the mouse buttons and its own keys alone, so a W held as it closes goes on walking, as it did.

## Harvest
- [x] learning: the two waits that missed the rule, and why the stage keeps it now (into L-P4JD5OHBVR25WTBW)

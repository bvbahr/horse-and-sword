---
created: 2027-01-01
---

# B-KYWUL2IGMSTOE4B4 A button held while the options close over the first wait reaches the battle, in a game started with a flag

## Why
Who starts the game with `--join` or a battle's name, opens the options while it looks up the address or its own host comes up, and holds the strike button as they close them, strikes as the battle begins. It was so before the start screen too. The waits within a round keep what a screen took (`client/controls.pmr#keep_up`); these two are not given it. From the start screen it cannot happen, since all that is held as a round begins is taken.

## Done-when
- What is held as the options close over the lookup or over the own host's start stays the screen's until it is let go, in the first round of a run with flags too
- The test of the waits in a round opens the options after the host has taken the player back, and not only at a wait that may be either

## Notes
- astra found both, rated medium and low: gpc21:/opt/coding/share/horse-and-sword/play-join-or-host/reviews/last-r2.md . `client/seek.pmr#address` and `client/main.pmr#await_port` call `field::End.wait` without `taken`; the test is `in_wait` in `client/main_linux_test.pmr`.

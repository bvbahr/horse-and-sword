---
status: accepted
date: 2026-12-30
read_if:
  - you change when a hit or a stopped blow shows on a body, or start a sound or a camera effect from it
  - you change what a client does with news after a stall, a join or a minimised window
refs:
  - client/react_corr.pmr#FRESH_S
  - client/pose.pmr#miss_reactions
  - client/stage.pmr#take_in
---

# D-MHBKBKCYZ3WV3V3R A body reacts only to a blow that is fresh and that it was drawn to show

## Context
A body reacts to a blow as it lands. A client also hears of blows it could not show then: after a stall, while the join waits for the first states, behind a minimised window. Played late, hundreds of bodies flinched at once at nothing.

## Decision
A reaction is played only within 0.3 s of its blow, counted as the oldest the blow can be, and only if the body was drawn when the news came. What is older or came undrawn is counted and matched as before, and never played.

## Why
A flinch without a blow to see is worse than a missed one, since the bodies are to tell the result of a blow by themselves. The oldest possible age is taken because a state says that a blow fell since the last one, not when. 0.3 s is about as long as a reaction lasts, and a link that loses two states in a row stays inside it, so honest play loses none.

## Consequences
After a hitch of some 0.4 s a few true and fresh flinches are not played, once. Below about 5 frames a second reactions go missing. A first-person kick or a sound that starts from the same reaction follows the same rule without one of its own.

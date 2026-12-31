---
status: accepted
date: 2026-12-31
read_if:
  - you change where a stopped blow is drawn stopping, or when the client learns of it
  - you change the rule by which the host judges a player's blow
refs:
  - client/stops.pmr#meet
  - client/own_strike.pmr#follow
  - client/stops.pmr#rule
---

# D-WOILU5K45JMOD7QC Where a weapon met what stopped it is told by the ticks around it, and the player's own is worked out on their screen

## Context
With `contact_hits` on, a blow ends on whatever its weapon touches first: a shield at rest, another weapon, a comrade, the foe. The client only knew blows stopped by a raised guard, and drew any other swinging on through what stopped it. Nothing foresees such a stop (D-JKE3RIV6OCL5YGON), and a snapshot says that a blow is stopped, not when it was.

## Decision
Nothing is added to the wire. Of a soldier's blow the client takes the moment from the last state in which it was not stopped and the first in which it was: halfway between, at the very start if it was stopped in the first tick of its strike, and at the end of that tick where it may lie in either of two. The player's own blow is judged on their screen by the host's rule against the people as drawn there, and the host's ruling goes before it once it comes.

## Why
The view runs behind the news, so there is time to draw a soldier's blade stopping where it did. Most blows stopped in the first tick began inside what stops them, so the middle of that tick would show a jump forward. The player's blade has no such delay: waiting for the host would draw it going through a shield and back.

## Consequences
A drawn stop is off by a tick at most for whoever gets every state, and by more where some are lost. The rule by which a blow is judged now stands on the host and on the screen alike, so whoever changes it for one has to look at the other; `client/own_strike.pmr` and the tests that play one scene to both are where that shows. The avatar faces the way it struck until the blow has landed, whatever the camera does.

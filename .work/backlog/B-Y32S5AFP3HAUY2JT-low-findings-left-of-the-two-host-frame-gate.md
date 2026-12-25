---
created: 2026-12-24
---

# B-Y32S5AFP3HAUY2JT Low findings left of the two-host frame gate

## Why
Low findings of the reviews of the two-host frame gate (U-7AEHCJFH7PQATUOG, 2026-12-24), none of which changes a verdict today:

- The gate's exit code is 0 whatever the verdict, for the sim gate too, so a script or a person who does not read the lines takes a miss for a pass.
- `--compare` with two runs a build takes the gap between two numbers for the spread, and calls a build slower than itself by 0.07 % (card p99 149.31 against 149.41 ms on rob1.lan). Three runs a build, or a floor under the spread.
- Copying the clients, the probes and fetching the rows on rob1.lan happen outside its measuring lock, which is noise for the other project's runs there.
- One run whose rows differ leaves the scene unjudged without another try. It has fired once, rightly.
- The smoke runs its scripted battles by the frame, so a fault that needs both a script and a host going by the clock would pass it. Only two runs of 60 frames and the two that join a host go by the clock.
- The card's time covers the scene's passes and not the HUD's.

## Done-when
- A miss or a scene not judged ends the gate with a failure
- Each of the others is mended or struck off with its reason

## Notes
TODO

---
created: 2026-12-22
---

# B-GV6SVOMVC7ND6DUP A tool that plays a client by scripted keys and mouse and captures it

## Why
`--shots` and `--bench` never reach what a player's input does, so each task that changes the controls writes its own driver under Xvfb; t-options was the third.

## Done-when
- one script in dev/ starts a client on a display and a state folder of its own, sends it keys, buttons and mouse moves from a short file, and saves captures at the moments named there

## Notes
A start is t-options' play.sh and hand.py (XTest), kept in /scratch/agent2/horse-and-sword/U-YPOKLJPLNE7OXPSG/ on gpc21 until this is taken up.
- 2026-12-31: a second set, made for the body reactions, lies beside it in body-reactions-probe/: play.sh plays a battle the client hosts itself on a display of its own, hand.py takes the steps, and film-client.patch makes the client write each frame it draws.

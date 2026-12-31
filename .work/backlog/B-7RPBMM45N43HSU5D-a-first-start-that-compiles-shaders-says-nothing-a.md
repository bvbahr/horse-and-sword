---
created: 2026-12-31
---

# B-7RPBMM45N43HSU5D A first start that compiles shaders says nothing and can cost the seat

## Why
On a card that has not seen the campaign's shaders, the first start compiles them for seconds: 11.2 s on the big map and 11.6 s in the Vale on a quiet Intel HD 630 at the end of U-KP5QYBLBPWI2HXXB, and more than 15 s once on a loaded host. Nothing on the screen says so. After 15 s the client has lost its seat, and the player is greeted with the raw text HOST_RECONNECTED (`campaign_client/battle_mode.pmr`).

The first battle compiles too, in the thread that draws. By the code (`step_battle_phase` in `core/campaign_net/host.pmr`) a guest who needs more than 15 s for it is left out of the battle, and with nobody ready the battle is called off.

## Done-when
- A start and a first battle that take 30 s to compile lose nobody's seat, and the screen says what is going on
- No notice shows a word meant for the program

## Notes
The second start still takes 4.3 to 4.7 s and adds some 400 to 550 KiB to the driver's cache, however long the first one ran; only the third is fast (`campaign-spike/evidence/perf-p5-cold2-deb19.log` on the shelf). Why is not known.

Either compile before joining, or keep the link going meanwhile. Seen in the code and in the campaign's runs, not yet with two players.

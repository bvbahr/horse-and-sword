---
created: 2026-12-24
---

# B-XGCKGZHXE5ROB3OF A motion made larger can outgrow the reach that keeps bodies in view, and no check says so

## Why
How far a body may reach against the culling is bounded by numbers that stand twice: in the idle motions (client/idle.pmr) or the waves of the vertex shaders (client/shaders.pmr), and again in the reach (client/idle.pmr#shift_most, client/pose.pmr#stirred_most). The flutter bounds have under 1 % to spare. A motion made larger in one place only makes bodies vanish at the edge of the view, and no check says so: the test poses one soldier, shifts his guards only, and cannot see the shaders.

## Done-when
- The limits of the idle motions have one name each, used by the motion and by the reach
- The shaders' waves name the bound that must follow them
- The test of the reach poses several soldiers and shifts blows as well as guards, within a few seconds

## Notes
TODO

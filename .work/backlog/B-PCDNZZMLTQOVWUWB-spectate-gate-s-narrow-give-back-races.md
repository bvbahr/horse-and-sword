---
created: 2026-12-20
---

# B-PCDNZZMLTQOVWUWB Spectate gate's narrow give-back races

## Why
TODO: the need or problem, and who has it.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
From the verification of t-fall-prompt's fix round (client/main.pmr, content render_gate_spectate):
- a give-up asked before the hand-over snapshot arrives records the soldier as not alive; if it then dies before release the gate fails falsely with SoldierFellFirst;
- a hand-back and a new give-up in one frame lose the hand-back (the avatar check runs before the give-up clears `released`);
- the scenario's margin shrank: the fall must be seen by about 4.5 s (measured 3.7 s) or the run fails honestly with SoldierNeverTaken under load;
- with one give-up, a soldier dying in the ~0.1 s before release passes on the excuse without proving a living hand-back.
Also wanted: a short note after a take-over ("a soldier was taken; Tab watches instead"), if the owner finds the prompt alone is missed.
- Also: s-art-merge saw render_gate_spectate in --shots mode (a shot every 2 s, offscreen) end with SoldierNotReleased(agent = 26) on a base before t-fall-prompt's fix (447140c); recheck --shots on main.
- Seen on 2026-12-22 in the gates of s-period-kit, all run side by side at load 30 to 38: the avatar became soldier 25 at 10.8 s, the host said it fell at 13.4 s, and the run ended with SoldierFellFirst(agent = 25). Run alone it passed twice.
- On 2026-12-23, with four ways to strike, the soldier taken died before the give-up in 2 of 4 runs at a 3.5 s hold (main: 0 of 4) and in 1 of 6 at 1.5 s, host load 57 to 86. The host hands over the soldier nearest to where the avatar fell, so always one in the front rank: a sure run needs the avatar to fall where its nearest comrade is out of the fight.
- 2026-12-24: SoldierNeverTaken in smoke on 3121780 at a load of 55 to 67, and once on c90e3db, before the cheaper frame.
- 2026-12-24, main and s-bearers-fight by turns, 16 runs each at a load of 33 to 57: each failed 4 times, main three times with SoldierNeverTaken and once with SoldierFellFirst. So about one smoke run in four stops here on main.
- 2026-12-24, after U-7AEHCJFH7PQATUOG: the bench that smoke runs goes by the frame now, so render_gate_spectate is the same in every run and passed 10 of 10 at a load of 34 to 91; main's one failure in four should be over. The races are still in the client, for a player at any frame rate. The script holds with a fall up to about 2.5 s later than today's 12.6 s; beyond that it fails in every run.

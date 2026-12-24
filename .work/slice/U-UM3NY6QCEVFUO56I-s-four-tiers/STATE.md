---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-23
success_criteria:
  - Content holds rabble without shields or armour, with a worn spear or a fork wielded as one, and household guards with prized grades and a longer coat, 4.5 of armour with the helmet, beside today's levies and retainers; a mod can add a tier without code
  - Headless trials say how many of the tier below 100 of each tier are worth, and each step lies between 1.5 and 2 or the owner has taken the number it has
  - Rabble guard without a shield by the rule of s-four-aims' step 5
  - Each tier shows the gear that counts, at three distances, and the owner accepts the looks
  - A battle of the shipped content shows all four, and check, smoke, net:hash and save:resume pass on the merged result
---

# slice/s-four-tiers

## Purpose
A company holds four kinds of foot soldier a player can tell apart and value: rabble, levies, retainers and household guards, each step up won by better gear.

## Scope
In: studies of the looks of rabble and household guard, for the owner to choose from; the two troops, their sets and items; their bodies at three distances with rig, idle movement, falls and cuts; the trials of each step; a battle that shows all four.
Out: rising, wishes, stores and purses (with campaign parties); a number for shields; bodies built from items; a horse tier.

Order: a guard without a shield (done, U-KD2GBWCGPD2HRS3W); the owner's choice of looks on drive-calls/2026-12-23b-gear-and-tiers (questions rabble and guard; mail sets where the guards' armour starts); the two troops with their bodies; the trials; a battle that shows all four.

## Context & constraints
- The owner's answers on drive-calls/2026-12-22g-items (2026-12-22): four tiers, "like the 'Three' option + rabble"; before the next playtest. What a tier, a set and armour are: D-KFSHJL3IKMMU7E5P, D-O5POPJ36FLPMY5D7, D-SPIGKMVSQSTISJ23.
- The kit is of around 830 (D-3VOD47REEAKK7P5Z). A soldier's looks are gear that counts (D-6JB2OE7R4UTDWKBB).
- Rabble carry no shield and no cape in their side's colour, so what tells friend from foe on them has to be drawn some other way.
- A spear meets armour's floor at 4.7, so a guard's 4.5 leaves numbers a way to win. The owner chose it on drive-calls/2026-12-23c-guard-grip-cuts (2026-12-23) over 5.0 and over the 3.5 planned before, which made 100 guards worth 125 retainers.
- Trials on today's combat (s-gear-counts, 2026-12-23): 100 retainers equal 179 levies at 2.9 of armour, where mail stands, and 241 at 4.
- A guard without a shield covers 60 degrees and costs a side about a tenth more fallen, where the owner chose it on a fifth to a third (L-5CV3Z6RFD5GP4DI7). Ask them with the rabble's trials whether it should be narrower.
- The trials are entries of content/bench/trials.json, run by `mise run bench:trials`: add one of worth per step, with shares close around the crossing (L-BVZMMVXKEBYLNDCQ).
- What the studies found for the bodies: the rabble need a rig without a shield and the strip under the fork swings stiffly with it; the far forms must keep the head strip, the gold head or the dark shoulders; on B the sword arm sinks 6 to 7 cm into the fur, on C the legs come 14 cm through the coat unless it is slit, which costs two blocks; A's comb and the slit coat belong to no fallen part yet.

## Next
The one review of c68de5c is under way (brief: gpc21:/scratch/agent1/horse-and-sword/scratch/drive/brief-rabble-finish-review.md). Then the merge into main, which meets s-four-aims in client/pose.pmr and its test, and a sheet with the rabble's looks, the two-handed guards, the stop from the right at a shaft, and whether a guard without a shield should be narrower than 60 degrees.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Studies of the looks (2026-12-23, content only, on the bodies of s-gear-counts): rabble of three sorts (two-tined fork, poor spear, three-tined fork with straw hat; 16 to 24 blocks near) with the side shown by tied strips or by a dyed tunic, and three household guards in a longer coat (A gilt helm with a comb, B fur mantle, C striped cloak; 34 blocks near, the retainer has 32). Looked at by the lead. Drawings, sources and how to remake them: gpc21:/scratch/agent2/horse-and-sword/U-UM3NY6QCEVFUO56I/studies/work, pictures in for-owner beside it. Not made: falls, cuts, middle and far forms, the rabble's own rig and guard.
- The trials' program is on main (U-ELKETRPTTUA4WBBZ, 2026-12-23). The rabble's rig for a shaft in both hands is a task of its own, U-5V6M2L57BOD5YAUN, since no answer about their looks touches it.
- The rabble's two-handed hold is built and reviewed on the branch both-hands (U-5V6M2L57BOD5YAUN, dbc1219) and waits for the owner's word on the same sheet, question two-hands.
- The owner's choice of looks (drive-calls/2026-12-23b-gear-and-tiers, 2026-12-23): the rabble show their side by strips of dyed cloth round the head or hat and under the fork or spear head, 'we will make it so that the rabble's formation is less uniform at some point too'; the household guard is A, the gilt helmet with a low comb in the side's colour.
- The household guard (55ee3fc, 6a35f65, 2026-12-23, by its author's measure, not yet reviewed): 5.0 of armour in all (helm 1.0, coat 4.0), prized sword, 120 health. 32 battles a figure: 100 guards equal 125 retainers at 3.5, 143 at 4.1, 156 at 4.5, 167 at 4.8, 171 to 173 at 5.0, 181 at 5.2. After the tactical brain 100 retainers equal 177 levies (173 to 181). Blocks near, middle, far: 34, 6, 3 beside the retainer's 32, 5, 2. check, net:hash and save:resume pass; the smoke's ten parts pass one at a time. Pictures in gpc21:/scratch/agent2/horse-and-sword/U-UM3NY6QCEVFUO56I/guard-body/for-owner.
- An independent review of 6a35f65 (2026-12-23): no high finding, the trial's figure holds (173, 171 with eight seeds), the other troops fight as before. Three medium findings go to the one fix round: 5.0 of armour lies on the floor of a sound spear's damage (from 4.69 on), so 4.5 is taken, 156 retainers by the author's table, and the owner sees both on the next sheet; the corpse build is a copy of the soldier's with 22 numbers changed; no test holds what that build is for.
- The guard's fix round (0dbc721, 348fd5a, 53dc76e, pushed, 2026-12-23), on top of the two-handed hold joined in d63299d: armour 4.5 (helm 1.0, coat 3.5), 100 guards equal 155 retainers on the shipped trial and 305 levies; a corpse build may say it is like another and list only what differs (the guard's 43 lines, 185 before); one test over every shipped build of men holds a lying head under 11 cm and a stump at least 2 cm in sight. check, net:hash, save:resume and the whole smoke pass. The one look: merge, nothing at medium or above. By the reviewer's own dump every corpse is unchanged (11 falling kinds, 400 men, 7 blows, 9 ages, 3 distances), the test fails with the guards or the rabble under soldier, and 19 wrong builds are refused written either way.
- The owner on drive-calls/2026-12-23c-guard-grip-cuts (2026-12-23): the household guard's looks are right, and his armour stays at 4.5, where 100 guards equal about 155 retainers.
- The rabble (15da1bd, content only), by an independent review of 2026-12-23: merge, nothing at medium or above. 100 levies equal 155 rabble (154 to 156, 8 of 8 crossing; 154 on eight other seeds, and 155 again with main merged in). Red and blue are told apart in all 16 views from 30 to 250 m; at 150 m that is a line of heads one or two pixels high. All eight ways the four bodies lie hold a head under 7.2 cm. check, net:hash, save:resume and smoke pass on 15da1bd, and check on the branch with main merged in (881b4ca). For the owner's eye: on the two spears the strip sits 30 cm below the head, the strip is stiff with the weapon, and the captain wears a sash that is no item. Beyond 75 m fork and spear differ only by the colour of the shaft. Pictures: gpc21:/scratch/agent1/horse-and-sword/scratch/tiers-review/for-owner.
- The rabble finished and all four tiers in one battle (s-four-tiers at c68de5c, 2026-12-24), by the author's measure and not yet reviewed. Main merged in first (f63361c); net:hash there and on the last commit 0x44a3878dd16cfe7e, 0x161b0147de7c5e3d, 0xd62e4f3ef71ae95a at ticks 900, 1800 and 3600, main's own once the two new troops' indices are mapped back. The strip sits right under both spears' heads and falls and is cut so, the captain's sash is gone, the poor spear's far forms end where the near one does, and the rabble have a company of their own, the same as the professional line. A slash that a two-handed guard stops is drawn stopping 3.0 to 5.8 cm from the shaft from the left and 6.0 to 7.7 from the right, none in head or trunk; stops at a shield are unchanged. mise run run:four-tiers has 200 rabble, 160 levies, 120 retainers and 80 household guards a side. 100 levies still equal 155 rabble. check and save:resume pass; smoke did not pass whole at load 30 to 66 (HostSilent, OrdersLost), each part alone did. Pictures: gpc21:/scratch/agent1/horse-and-sword/scratch/rabble-finish/for-owner.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] decision: a corpse build may be like another and lists only the parts, cuts and turns that differ, each entry whole (record once it is on main)
- [ ] backlog: small things in the corpses' like: no test holds the guards' 16 leg rolls; turns name fall and sprawl by number, so a sprawl put in before others gives a like build the wrong turns without a word; parts must be given even when empty
- [ ] backlog: small things on the rabble's bodies: a severed captain's head lies propped 12 cm up on a crest feather; the middle form of the poor spear tops out 10 cm above the near one; the troop's company is called professional_line, which will mislead once the rabble get a looser formation
- [ ] backlog: 100 levies equal 155 rabble, 5 above the floor of the band, so a change to combat can push the step out of it without a word: run bench:trials after such a change
- [ ] backlog: the army commander may still set rabble in its centre: neutral keeps them out of the anvil, shock and mobile shares only, while line and wing go by manoeuvre and mount
- [ ] decision: what hangs from a weapon is a limb of its own and guards nothing, and a blow may name a second least for a guard that is a weapon (record once it is on main)

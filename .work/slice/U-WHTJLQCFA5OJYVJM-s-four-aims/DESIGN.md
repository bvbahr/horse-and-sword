# Design: four ways to strike and to guard

*Trial* marks headless battles on a patched copy: three seeds, no players. The sim runs 30 ticks a second; snapshots go at 20 Hz.

## Problem
A sword gets a chop, a stab and a slash from either side, each with its guard. A player must pick among four while moving, read four on a foe, and guard without a shield. Four ways failed once: 0 of 19 blows stopped, at 200 ms, shown as bars, guarded with the arrow keys.

Everyone is right-handed. A side is named by whoever uses it:

| Blow | Stopped by the foe's | What the foe sees |
|---|---|---|
| Slash from your right | left guard | arm rises on the left of their screen |
| Slash from your left | right guard | arm crosses to the right |
| Chop | high guard | fist above the helmet |
| Stab | low guard | almost nothing |

## Approach

### 1. Picking a way
The owner (drive-calls/2026-12-22f-four-aims, 2026-12-22) wants it as Bannerlord has it: the mouse picks, by how it moves and not by where it points, so "just a small movement of the mouse in a direction changes the direction". Strike and guard alike.

**The pick.** The client adds up the mouse's movement, and what is older than `pick_window_ms` drops out. Once the sum is longer than `pick_px`, the axis it leans to most sets the way: up chops, down stabs, left and right slash from that side. Near a diagonal (`pick_corner_deg`) the way held stays. It stays too when the mouse rests. All numbers are content (`controls.json`).
- The sum runs on with no button down, so a flick just before the press counts as well as one after it. A frame's movement is added before the aim is read. Of a frame longer than the window only the window's share counts, so a hitch does not turn a slow drift into a flick.
- **Coming back does not pick.** The same movement turns the view, so after a flick the player brings the crosshair back to the foe. What the hand moved in a flick, along it and across it, is owed back on each axis, and movement back pays that off before it can pick. The memory is short, because a player who means the other way must not have to pay for an old flick:
  - it ends once the hand has rested for `pick_rest_ms`, and in any case `pick_back_ms` after the flick began, however the hand moves meanwhile;
  - only a flick the melee has a way for leaves one, so with two ways turning the view owes nothing.
- *What this gives up:* a return slower than `pick_back_ms` may pick the opposite way, and a flick the other way within that time must also cover what is owed. Both are tuned in play.
- *It is done when* modelled hands at 30, 60, 144 and 240 frames a second give these counts (two reviews found that a rule sounding right on paper failed by them):

| Hands | Two ways | Four ways |
|---|---|---|
| Straight return: 40 to 300 px, pause 0 to 200 ms, back in 150 to 400 ms (140) | 0 opposite | 0 opposite |
| Leaning 5 to 30°, straight back (84) | 0 opposite | 0 opposite |
| Flick up of 60 to 250 px, following a foe with 15 or 30 px of drift back, or a tremble of 1 px, then from 1 s on a flick down of 50 to 120 px | 0 lost | 0 lost |
| Turn of 800 px in 0.35 to 0.8 s with 10 to 80 px of drift, then a flick of 40 to 100 px up after 50 or 150 ms (288) | 0 lost | counted: 56 |
| The same after a turn in 0.2 s (96) | 0 lost from 60 frames a second, 6 at 30 | counted: 28 |
| Turn of 800 px in 0.7 s or longer, then a slash back after 150 ms (32) | – | 0 lost |

  Met as built (d79e75c), with `pick_back_ms` 700 and `pick_rest_ms` 300. The row of the 0.2 s turn was split off after measuring: its six are the smallest flick 50 ms after the turn, whose end is still in the pick's window at 30 frames a second, with or without a memory.
- *Known costs, to judge in play:* of flicks up and down in turn 100 or 250 ms apart every other one is not picked, and at 350 ms all are; with four ways a slash back within about 0.7 s of the start of a turn is lost.
- **When it does not listen:** the sum is cleared while the mouse does not look (cursor freed, a screen open, the free camera), on a frame that switches, and on a new body. The way held stays. A new body starts with high.
- `look_deg_per_px` does not enter: the hand's movement picks, not the turn of the view.
- `aims[].above_deg`, `aim_deadzone_deg` and `melee.pmr#aim_at` go. A script (`client/controls.pmr#Script`) names a way, as today.
- *Cost:* turning after a foe who runs past also picks a slash. The owner knows; `pick_px` and the window are tuned in play.

**Strike.** *Every blow can change until it is let go* (the owner: "it's good to allow for being tricky, but we might change it if it doesn't work out"). The way is taken at the release, as today, and the arm glides from one raised pose to the other.
- *What the glide promises.* It lasts `glide_ms` (200), and no longer than to the landing of a blow that strikes: a blow lands 167 to 200 ms after it is let go, as the let go falls between two ticks. The bodies' second look (9aef010) found it running on past the landing when the way changes in the frame of the let go or the one before, with the weapon up to 60 cm off its pose as it hits. *It is done when*, for every change of way of every weapon, let go 0 to 8 frames after the change and landing 167 to 200 ms later, the weapon's farthest point is within 1 cm of its pose at the landing; no frame moves it more than 5 cm farther than 9aef010 does in the same case; and a change that is held, a guard turned and a blow dropped move as they do there. The measure decides, with no further look at the bodies.
- A weapon that lacks a way strikes the last picked one it offers: a spear ignores a sideways flick. The guard keeps its own last way, since it has all four.
- Raising the guard drops a drawn blow, as today.

**One throw of the die a blow.** A soldier reads a player's blow at the draw and again at the release (`core/net/fight.pmr#hear`), so an unchanged blow is answered 58 times in 100, a soldier's 35. The die hangs on tick and pair only (`core/battle/melee.pmr#reads`).
- *At the draw* it is thrown with the tick of the press (`Seat.press`); today it is the tick the host heard it.
- *At the release* it is not thrown again: a foe who read the blow keeps the guard raised for it, one who did not stays unaware.
- *It is thrown anew*, with the tick of the release, when the blow was held longer than `guard_hold_ms`; when the foe read it at the draw and that guard is no longer up; when the foe is another than at the draw; or when the way was changed later than `change_grace_ms` after the press. "No guard up" by itself gives no new throw.
- *A way changed within the grace* is still the same blow, since a flick may come as the attack starts: the answer of the draw stands, and a foe who read it turns to the new way.
- *A way changed later* is a trick. A foe who read the draw is on their toes, and reads the change with `read_change_chance`, 0.6 in content; any other with the ordinary 0.35. So a blind change is stopped 44 times in 100, and one made only when the player sees a guard go up 21 times, against 35 for a plain blow: watching pays, and is no sure thing. The owner tunes it in play.
- *A blow dropped and drawn again* while the foe still holds the guard it raised is the same blow with its way changed: no die at the draw, and the change's at the release. Otherwise a player drops and draws until the foe stands wrong.
  - What the foe read lasts until the blow is let go, that guard is down or turned, `guard_hold_ms` has passed since the draw it was asked at, or another foe is asked. A blow drawn at nobody asks nobody, so it ends nothing: looking away for a moment does not make a foe forget.
  - The new draw keeps the foe's eye on the player, so a blow let go the way it read meets a guard held to the landing, as after one draw.
  - *It is done when*, over 3000 blows each, drawing at nobody in between until the foe stands wrong is stopped as often as one redraw made on seeing the guard, within 3 in 100; and a foe free to strike 1, 3 or 5 ticks after the release still stops the blow let go the way it read. *Measured:* 622 and 631 of 3000 (0 before, for the first), and 6 blows of 6 stopped (0 before).
  - *What this leaves:* a draw at a second foe in between makes the first forget, and so does waiting the guard out, at about 1.9 s a try. The owner judges the second as they play.

The host knows all of it: it keeps the press (`Seat.press`), the way drawn (`World.swing`) and the foe faced at the draw.

**Guard.** The same pick, followed while held. The step keys only step, so a player dodges with any guard up; the snag the sheet named, that stepping guards only that side, is gone with the keys.

**Seeing the pick.** The own arm goes there at once. From behind, the own stab and low guard are nearly hidden, so the crosshair also shows the way: the arm of the cross on that side is drawn longer (`crosshair.json`), only while a blow is drawn or a guard is up. It is part of a sign the game has, not a new marker over anyone (D-L4D3JETRYKL32WPX). The owner judges it as they play.

**Rejected**
- *The step keys*, which the sheet recommended: the owner chose the mouse. Neither the grace for a late key nor the test build with both is built.
- *Q and E*: the fingers that press them are the ones that step.
- *Arrow keys*: part of the first failure.

### 2. Without a shield
They guard with the weapon in the same four ways: high, level above the brow, other hand on the blade; left and right, upright at that side; low, hanging across the belly. A spear takes both hands.

**Rule.** The guard stops a whole blow, but covers 60° in front instead of 120°, so in a line foes to either side get through. *Trial*, one side without shields: its fallen are ×1.20 of the other's after 20 s, ×1.34 after 60 s. With 90° ×1.08, with a quarter of each blow leaking ×1.13, with no guard ×1.48. "Stopped" keeps meaning stopped. Against it: nobody can *see* the width. The owner chose it. *In the combat of 2026-12-23* the same trial gives only ×1.08 and ×1.09, and about ×1.1 over more seeds and both sides (U-KD2GBWCGPD2HRS3W).

**First, the avatar must face the foe.** It helps a shield too, so it is built in step 2. The camera stands 0.63 m to its right (0.70 closest) and the avatar faces along it. A swordsman strikes from 1.1 m at most, so one under the crosshair stands at least 35° aside (39° closest; a spearman at 1.7 m, 22°). A shield reaches 60° to each side; the narrow guard only 30°. So, before the guard narrows:
- **While a guard is up the avatar turns to the foe at the crosshair:** the nearest foe the crosshair rests on; with none, the standing foe ahead of the avatar and within 3 m that is nearest the crosshair's line. Kept until another is clearly nearer, or it is that much beyond the 3 m. With no foe at all, the camera's way as today.
- **The client decides it** (`client/avatar.pmr#face_to`): only it knows the camera, and the host already takes a footman's facing as told. A rider's stays within the torso's turn. No new bytes.
- **The host judges guard, facing and place by the same screen.** Today `core/net/fight.pmr#judge_strikes` takes the guard as of the player's screen, but the avatar's facing and place as of the landing tick: about 0.1 s earlier when playing alone, up to 0.2 s over a link. So a guard raised at the last moment counts while still facing the old way, and a sidestep in that time (up to 0.58 m, 28° at 1.1 m) nearly uses up the narrow guard. It will take the newest facing received and the place the avatar has when it judges. Every client plays through the network code, the host's own too, so this changes solo play as well. Read from the code, not measured.
- **A shield's guard** turns too: it covers 60° to either side of that foe, not 95° on one and 25° on the other.
- **First person:** the camera stands in the avatar, so the foe is already ahead, and the view never moves.
- **Tests:** a foe 1.1 m away under the crosshair is stopped by a 60° guard at the closest and the starting zoom and in first person, and is not when the avatar faces the camera's way. Over a slow link, a guard raised just before the landing by an avatar that faced away stops the blow, and an avatar that sidesteps with its guard toward the foe is covered.

**What the rules know:** one fact, has a shield or not, on the troop's entry, read through one function beside `core/battle/world.pmr#weapon_of`. It is true for all that ship until the rabble come.

**Rejected:** a weapon that cannot stop some ways (the owner wants a guard for each); a slower blow after a guard (more to predict); a leak (blood on a stopped blow); 90° (hardly a difference).

**The seam with item design.** Their entries say who has a shield, one answer per entry, and a troop may mix them; we say what a guard does. The number they expect of a shield, how wide it covers, is this rule. Both change `land`; this slice goes first.

### 3. Reading a blow
**450 ms for everyone.** A raised arm is mostly up after 135 ms, leaving some 315, against 210 today. *Trial* (step 1's rules, halved cadence), fallen of 5,040 in 160 s of the co-op battle: two ways at 300 ms 1,958; four at 300 ms 1,975; **at 450 ms 1,800 (−8 %)**; at 600 ms 1,737 (−11 %). So 600 is affordable if 450 fails in play.

**Shapes.** From the starting camera the own figure and sword cover much of the foe, so what stands above or beside the helmet tells: for a chop the fist above it, for a slash from the right the fist out at the shoulder and the blade leaning out. The stab stays hard to see (B-5QZSLGYWTIX552OL); unsolved here.

**In the ranks.** The slash from the right goes up and over the comrade: 0 % of the blade passes through one standing 1.0 m beside, against 72 % for the wide one; 22 % at 0.9 m (geometry). Its edge leads badly (34° off); fix it in the build. The owner chose it.

**Stopped.** A stopped blow springs back. The host says which. Where the client knows enough it shows it at once and the host corrects: the player's own blow, from the guard it draws, and **a blow at the player**, from their own guard. Else the sword passes through their shield until the word comes.

*Narrowed on 2026-12-23* to the two slashes, after two looks. Swordsmen fight chest to chest, 80 cm apart in the press, and a stab or a chop has no room there: stopped, it stands in the shield longer than when it runs on. So chop, thrust and the spear's and lance's stabs are drawn as before, and content says of each blow whether it is drawn stopping. *The measure*, over the swordsmen's stopped blows of crush_1k and coop, each slash by itself: the blade is in the man in fewer of them than today (all of them) and for no longer (98 and 121 ms from the left, 149 and 172 from the right); none that meets the shield lands in full; none strikes for less than 56 ms. A slash that misses it is drawn as before too.

### 4. Soldiers
- `core/battle/melee.pmr#pick` draws alike among the open ways: 25 % each. Today's rule would give high 36 %, left 28 %, right 18 %, low 18 % (*trial*).
- They read as often as now (0.35), all troops alike, and stop 27.5 % of blows instead of 32 % (*trial*).
- Spear and lance stab high and low, yet guard all four. The axe keeps its chop until somebody carries one.

### 5. Wire, save, tick
- **Aims:** 4 bits for swing and guard (`core/net/agent_code.pmr#AIM_BITS`), 6 in the player's message. Four fit, and the swing's fourth bit can say "stopped".
- **Versions:** both are 12 on main. Step 1 raises both to 13, since a seat keeps the foe it faced at the draw; steps 3 and 4 raise both.
- **Tick:** 3.05 ms before, 3.03 after (*trial*, busy host): no cost seen. The rewind keeps 5 ticks more, under 0.5 MB.

**company-brains**, the owner's own branch, is on main since 2026-12-22, after the trials here were run. It changed what this design touches:
- the rules, how soldiers read blows and hold guards (`melee.pmr`, `sim.pmr`), and the judge (`fight.pmr`);
- a guard lock: a player cannot raise the guard until a released blow lands, which 450 ms makes longer;
- its `defend_threat`, which lets a threat expire by the tick our die would take: there the die's tick must be passed on its own;
- its `guard_commit_ms` (300), which may not be below the wind-up: at 450 ms the game will not start until it is raised;
- protocol and save 12. soldier-record wants a save number too; whoever merges later takes the next.

### 6. Content and code
*Content:* the ways, each with a direction of the mouse; what stops what; what a weapon offers; lengths, chances, widths, poses, the pick's numbers. *Code:* the one input (the mouse's movement) and the judging. A mod can give the spear a side blow; it cannot add an input or a fifth direction.

### 7. Order
After s-elbows. Each merges alone and passes `mise run check`.

1. **Rules.** Take main as it is then and rerun the trial fights. Then side ways in the format, the even draw, one throw. The game keeps two ways. Tests: the way let go is the way that lands; the same foe answers alike at draw and release, and anew after a long hold or a change. Hash renewed.
2. **Controls and facing.** The pick, up and down at once and the sides without effect yet, the crosshair's longer arm, and the F1 card's words for the flick. Test: which way a flick before and after the press, a flick several times `pick_px` long and its return, a rest, a diagonal, a slow drift and a hitch give, and that pointing leaves the guard. Then the turn to the foe, and guard, facing and place judged by one screen, with their tests: both help today's two ways, and without them a guard could fail for another reason than the one the owner is to judge.
3. **Four ways on.** 450 ms; poses and four guards for every rig; places for all four in `results.json`, or loading fails; the F1 card's slashes "with a sword"; a sword for the first seat of the co-op battle, today a spear. Checks: hash, save:resume, smoke, pictures.

   **The owner plays here**, before 4 and 5 are built: `mise run run:spar` on main sets them against one swordsman, and neither can fall. The HUD's `practice` level, which F2 reaches in any battle, says of each blow whether it was blocked or went through, and why one reached them. If four ways cannot be read, the rest changes.
4. **Stopped blows.** The bit and the spring-back. Test: the bit survives wire and save.
5. **No shield.** The bodies and a spar without a shield. The fact and the width do not hang on what the owner says of the four ways, so U-KD2GBWCGPD2HRS3W builds them first, for the rabble.
6. **Close.** Benches, losers deleted, D-4M2QJZLUTD2U3WPN checked against what the owner kept, and the feint of D-2TVD amended.

## Alternatives considered
Beside those above:
- **Every blow stays as drawn:** one simple rule, but the trick is lost. The fair second if tricks spoil the fight; it then needs a short grace after the press, since a flick may come as the attack starts.
- **The client works out stopped blows for everyone:** no bit, but wrong whenever guards change in flight.

## Risks & open questions
- Four ways may still be too many to read in 450 ms; only play can tell.
- The turn is worked out from code and geometry. Between two foes it may flip; the margin needs play.
- A stopped chop or stab is drawn through the shield as long as men fight chest to chest.
- Armour lengthens fights too: tune both together, by playing.

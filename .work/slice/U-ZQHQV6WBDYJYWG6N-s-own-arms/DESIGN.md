# The player's own arms in first person

It is built on the branch `own-arms`. The pictures named here are contact sheets of the design work, kept in the drive's scratch
until the owner has judged the look; those that bear on their choice are on the shelf, under drive-calls/2026-12-24d-own-arms.

## The design

The eye goes where the body has its head. **The player sees their forearms, hands, weapon and shield**, in the poses everyone is
drawn by, but **carried 0.6 m ahead of the eye along the look and 0.08 m up**. The legs and the horse are seen where they are.
Head, trunk, cape and upper arms are not seen, but still cast their shadow.

*For the owner to confirm:* that arms may be carried ahead at all, and forearms alone over whole arms.

**Why the arms are not simply where the body has them.** In most poses the hands are level with the eye or behind it (from
0.2 m behind to 0.25 m ahead). Seen truly, the drawn-back thrust, the low guard of a bare sword or a shaft and the right guard
of a bare sword show nothing at all, and an overarm sleeve covers most of the view. No field of view shows what is behind the
eye. Of all that could give, the arms' place gives least: the eye stays true, no second set of poses is needed, and a new
weapon or body has nothing to supply.

**Why the forearms alone.** An upper arm carried ahead ends in the view with no shoulder to it. At rest that is a cut box in
each lower corner, and in the overarm draw-back of a shaft a slab across the view. What a player reads is the hand and what it
holds.

**Why 0.6 m and 0.08 m up.** The low poses are the hardest to tell apart. At this distance the hand is on the sword at rest and
the low guard of a bare sword shows its blade; at 0.5 m neither is in the view.

## The alternative: whole arms at 0.5 m

The same design with the upper arms seen as well, 0.5 m ahead and not raised (`C_carried_level.png`). It is the commit before
the last on the branch, 8febef3; choosing it means reverting the last commit, 6afcbad.

| | Forearms at 0.6 m | Whole arms at 0.5 m |
|---|---|---|
| Least that differs between two poses of a rig (a true eye: 0 to 2.3 %) | 2.6 % of the view | 7.4 % |
| Covered at rest: bare sword / shaft / sword and shield | 4 / 9 / 16 % | 12 / 19 / 18 % |
| Covered in the overarm draw-back of a shaft | 16 %, the crosshair free | 44 %, the crosshair hidden |
| What looks strange | An arm raised with no shield behind it is a short block with both ends in the view. | Cut boxes in the lower corners at rest, on the walk and in the saddle; one sleeve runs through the other. |

Forearms float most in the high guard of a bare sword: two blocks on a blade. Whole arms tell the low poses apart better, but
mostly by those boxes.

## What the design costs, either way

- The arms are not where the body has them. Seen from outside nothing changes, and the shadow is the true one.
- A blow seems to start further on than it does. Where it lands is still told by the foe, who is drawn where he is, and so is
  his reach.
- As a blow lands, the weapon is inside the foe and only hand and sleeve are left to see. That is so from outside too, but from
  the eye the foe fills the view. For a rider the foe is under the horse's head by then.
- The low poses stay the weakest, since they are low and the view is level. A thrust drawn back low shows a stretch of blade
  and no hand; the low guard of a shaft shows two hands and no shaft.
- The right guard lays the forearm on the crosshair, and a raised shield hides much of a foe who stands close.

## What else it rests on

**The arms count as half as far off as they are where something else is before or behind them.** A foe closes to 0.8 m, and
arms carried ahead would sink into him. Nothing else about their look changes. Making them smaller instead does the same for
depth, but the cloth and mail patterns go by a block's true size and came out twice as coarse. Drawing them before everything
would show a blade in front of the man it has gone into.

**The body faces the look.** On foot it otherwise turns the way it goes, and a player who walks back would have their arms
behind them. A rider's body goes with the horse and the arms go with the look, as far as the torso turns: the host holds the
way a rider's blow points to the same bound. Who looks further round than that sees their arms stay behind, and rightly so.

**The view does not bob.** The eye is the middle of the face as the body stands at rest. A view that rose with the walk or
the horse would take the crosshair off the foe. The arms do move with the walk, and that is enough to feel it.

**The near plane is 0.07 m, in first person only.** At 0.3 m a raised shield or a foe's fist is seen cut open. The price is
depth far off: two surfaces closer together than 0.85 m can no longer be told apart at 1,000 m, against 0.2 m before. A
soldier is some two pixels high there, and at five times enlargement no difference is to be seen at any distance
(`near_plane_far_soldiers.png`). Third person keeps its own near plane.

**Which blocks are seen is a rule, not a list.** A limb that carries two others is a trunk; every other limb is of an arm. An
arm's first limb is its upper arm, unless it already holds the weapon or the shield. Head, trunk and cape are known by the
tags the idle motion already goes by.

**It costs nothing that can be measured here.** Over eight pairs of the crush walked through in first person with whole arms,
the median frame is 7.8 ms against 8.3 ms on the base, whose own rounds ran from 5.8 to 11.5 ms. The host was busy, so this
rules out a large cost, not a small one. Forearms alone place the same blocks.

## Ways left out

| Way | Why not |
|---|---|
| A true eye, everything true (`A_true_*`) | Four of the poses show nothing. |
| The eye 0.4 m back and 0.12 m up (`B_eye_back_*`) | The low poses still show nothing, the own collar fills up to a third of the view at 20° down, foes read 0.4 m further off, and the blades of neighbours pass through the eye. |
| An 80° view (`D_wide_*`) | The low guards still show nothing, and every foe is smaller. A field of view is out of scope too. |
| Poses for first person alone | Every weapon would need two sets, and the unit rules it out. |
| Forearms alone at 0.5 m (`E_forearms_level.png`) | Three pairs of low poses differ by 1.7 to 2.1 % of the view, no more than two that look the same to a true eye. |
| Whole arms at 0.6 m (`C_carried_060_level.png`) | The low poses are plainer, but the ends of the upper arms come further into the view. |
| The own trunk seen too | At 20° down its collar covers the arms. |

A, B and D were shot with the own trunk still drawn. That makes them look fuller, not emptier, so it does not count against
them. A spear, a lance and a shaft held in both hands have two blows only, so on every sheet their cells for left and right
repeat the high one. The sheets that look down and the strips (`C_carried_down.png`, `C_carried_under.png`, `strip_*`) show
whole arms at 0.5 m.

## What goes in content

`arms` in `render/cameras/follow_avatar.json`: how far ahead and how much higher the arms are carried, how near they count as,
and the near plane. `eye_above_m` is gone, since the body says it. A unit drawn as a body without a face is refused at load,
because a player may be any soldier.

## Tests worth having

Few, as D-D4FZG3W2Q7WUFBOS asks; none is written yet.
1. For each shipped rig, each draw-back and guard puts part of the hand, weapon or shield into a level view, and no two look
   alike. Whoever edits a pose looks at it from outside, so a break here would go unseen.
2. Every block of the own body casts its shadow exactly once, and nothing of the trunk or an upper arm is seen.
3. A unit whose body has no face is refused.

## Not done, and found on the way

- **A player in first person is not told what a blow did.** The marks that tell it hang over the avatar's head. On foot they
  were never in view; for a rider they lay right across it, so they are now left out from inside. This needs an answer of its own.
- **A standing horse turns about in one step when a foe pushes it back**, since above 0.3 m/s a horse faces the way it moves.
  It is so on the base too and is easy to miss from behind. From the saddle, the player's arms and horse vanish.
- **A player can walk into a foe until the eye is inside his head.** It was so before.

## For the owner to judge

1. Forearms alone at 0.6 m, or whole arms at 0.5 m? Either says yes to arms carried ahead of the eye.
2. The high guard of a bare sword, two blocks on a blade: bearable, or should the pose change, for everyone?
3. The low guard of a shaft, two hands and no shaft, and the low draw-back, which shows little of any weapon. If that is too
   little, the poses themselves should change, for everyone.
4. No trunk when looking down: legs and horse are there, the chest is not.

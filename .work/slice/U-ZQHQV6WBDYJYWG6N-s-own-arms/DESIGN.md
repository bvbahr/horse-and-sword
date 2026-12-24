# The player's own arms in first person

The prototype is on the branch own-arms. The pictures named here are contact sheets of the design work, kept in the drive's scratch until the owner has judged the look; those that bear on their choice are on the shelf, under drive-calls/2026-12-24d-own-arms.

## The choice

The eye goes where the body has its head. The arms, with what they hold, are drawn by the poses everyone is drawn by, but
**carried half a metre ahead of the eye, along the look**. The rest of the own body stays where it is. What would lie across
the eyes (head, trunk, cape) is not seen, but still casts its shadow.

**Why not simply draw what is there.** A true eye does not meet the unit's second criterion. In most poses the hands are level
with the eye or behind it (from 0.2 m behind to 0.25 m ahead), so the drawn-back thrust, the low guard of a bare sword or a
shaft and the right guard of a bare sword show nothing at all, and an overarm sleeve covers most of the view. No field of view
shows what is behind the eye. Something has to give, and the arms' place gives least: the eye stays true, no second set of
poses is needed, and a new weapon or body has nothing to supply.

**What it costs.**
- The arms are not where the body has them. Seen from outside nothing changes, and the shadow is the true one.
- The upper arms end in the lower corners of the view as cut boxes, with no shoulder. That is the strangest thing in it.
- A blow seems to start half a metre further on than it does. Where it lands is still told by the foe, who is drawn where he
  is, and so is his reach.
- As a blow lands, the blade is inside the foe and only hand and sleeve are left to see. That is so from outside too, but from
  the eye the foe fills the view (`strip_blow_*`). For a rider the foe is under the horse's head by then (`strip_mounted`).
- The low poses stay the weakest: they are low, and the view is level. Between the two poses of a rig that look most alike,
  7 to 10 % of the view differs. With a true eye it is 0 to 2.3 %, and the bare sword's low and right guards look the same.

**The arms count as half as far off as they are where something else is before or behind them.** A foe closes to 0.8 m, and
arms carried half a metre ahead would sink into him. Nothing else about their look changes. Making them smaller instead does
the same for depth, but the cloth and mail patterns go by a block's true size and came out twice as coarse. Drawing them
before everything would show a blade in front of the man it has gone into.

**The body faces the look.** On foot it otherwise turns the way it goes, and a player who walks back would have their arms
behind them. A rider's body goes with the horse and the arms go with the look, as far as the torso turns: the host holds the
way a rider's blow points to the same bound. Who looks further round than that sees their arms stay behind, and rightly so.

**The view does not bob.** The eye is the middle of the face as the body stands at rest. A view that rose with the walk or
the horse would take the crosshair off the foe. The arms do move with the walk, and that is enough to feel it.

**The near plane is 0.07 m, in first person only.** At 0.3 m a raised shield or a foe's fist is seen cut open. The price is
depth far off: two surfaces closer together than 0.85 m can no longer be told apart at 1,000 m, against 0.2 m before. A
soldier is some two pixels high there, and at five times enlargement no difference is to be seen at any distance
(`near_plane_far_soldiers.png`). Third person keeps its own near plane.

**Which blocks are arms is a rule, not a list.** A limb that carries two others is a trunk; every other limb is of an arm, and
so is what it holds. Head, trunk and cape are known by the tags the idle motion already goes by.

**It costs nothing that can be measured here.** Over eight pairs of the crush walked through in first person, the median frame
is 7.8 ms against 8.3 ms on the base, whose own rounds ran from 5.8 to 11.5 ms. The host was busy, so this rules out a large
cost, not a small one.

## Ways left out

| Way | Why not |
|---|---|
| A. True eye, everything true (`A_true_*`) | Four of the poses show nothing. |
| B. Eye 0.4 m back and 0.12 m up (`B_eye_back_*`) | The low poses still show nothing, the own collar fills up to a third of the view at 20° down, foes read 0.4 m further off, and the blades of neighbours pass through the eye. |
| D. An 80° view (`D_wide_*`) | The low guards still show nothing, and every foe is smaller. A field of view is out of scope too. |
| Poses for first person alone | Every weapon would need two sets, and the unit rules it out. |
| Carried further (0.6 and 0.7 m) | The low poses are plainer, but the arms hover as loose boxes. |
| The own trunk drawn too | At 20° down its collar covers the arms. |

A, B and D were shot with the own trunk still drawn. That makes them look fuller, not emptier, so it does not favour C.
A spear, a lance and a shaft held in both hands have two blows only, so on every sheet their cells for left and right repeat
the high one.

## What goes in content

`arms` in `render/cameras/follow_avatar.json`: how far ahead and how much higher the arms are carried, how near they count as,
and the near plane. `eye_above_m` is gone, since the body says it. A unit drawn as a body without a face is refused at load,
because a player may be any soldier.

## Tests worth having

Few, as D-D4FZG3W2Q7WUFBOS asks; none is written yet.
1. For each shipped rig, each draw-back and guard puts part of the hand, weapon or shield into a level view, and no two look
   alike. Whoever edits a pose looks at it from outside, so a break here would go unseen.
2. Every block of the own body casts its shadow exactly once, and none of the trunk is seen.
3. A unit whose body has no face is refused.

## Not done, and found on the way

- **A player in first person is not told what a blow did.** The marks that tell it hang over the avatar's head. On foot they
  were never in view; for a rider they lay right across it, so they are now left out from inside. This needs an answer of its own.
- **A standing horse turns about in one step when a foe pushes it back**, since above 0.3 m/s a horse faces the way it moves.
  It is so on the base too and is easy to miss from behind. From the saddle, the player's arms and horse vanish.
- **A player can walk into a foe until the eye is inside his head.** It was so before.

## For the owner to judge

1. Are arms carried ahead of the eye right for this game, cut upper arms included?
2. Carried 0.5 m ahead as shown (`C_carried_level.png`), or 0.6 m and 0.08 m up for plainer low poses and looser arms
   (`C_carried_060_level.png`)?
3. The low guards. With a shield it only sinks and moves in; with a bare sword only the hand and forearm show. If that is too
   little, the pose itself should change, for everyone.
4. The overarm draw-back of a shaft lays a sleeve over about a third of the view. Bearable, or a reason to change the pose?
5. No trunk when looking down: legs and horse are there, the chest is not.

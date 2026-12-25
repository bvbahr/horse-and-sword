# The player's own body in first person

Unit U-ZQHQV6WBDYJYWG6N, on branch `own-arms`. Its pictures and clips are on the owner's sheet, drive-calls/2026-12-25d-own-eyes.

## The design

**The player sees from the eyes of their own body, and sees that body where it is.** Arms, weapon, shield, trunk, cape and
horse are drawn in the place and the pose everyone else sees them in. Only the head and what sits on it is not drawn, and it
still casts its shadow.

**Why.** Arms carried ahead of the eye were built and refused: a weapon drawn nearer the foe than it is tells the player they
reach him when they do not. A blow or a guard that shows little from inside is the price, and it is paid knowingly. If a pose
shows too little, the pose changes for everyone; first person never gets one of its own.

## What it rests on

**The eye is the middle of the face as the body stands at rest.** It turns with the look, and it does not trail the body: an
eye that lagged would see the weapon reach further than it does. On a slope both are lifted by the ground the body stands on.
The eye is ahead of the feet, so lifted by the ground under itself it would rise out of the face uphill and sink into the neck
downhill.

**The view does not bob.** No blow and no guard moves the head. The walk does, by 3 cm, idling by up to 6 cm, and a halt nods
it: by 5 to 13 cm on foot, and by up to 19 cm in the saddle, where the horse settles as well. An eye that went with it would
gain nothing but a crosshair that wanders off a foe close by. The arms move with the walk, and that is enough to feel it.

A steady eye is paid for at a halt, when the player looks steeply down: the own chest nods up under the view. At 80 degrees
down, the steepest look, it reaches the crosshair and hides the lower half of the view for about half a second; at 60 degrees
it is a strip along the lower edge, at 40 it does not show. Only a halt does this, also one in the middle of a fight. A hit
does not, since no body answers one.

**The body faces the look, on foot.** Others see a body at ease turned the way it goes. Seen so from inside, a player who
walks back or aside would look out through their own back or shoulder. So at ease the player and everyone else see that body
turned differently, and the player's own shadow falls as the player sees the body. That is right because nothing is told by it:
at ease there is no blow or guard to judge a distance by. Once a blow is drawn everyone sees the body face the look, and once a
guard is up, the foe it turns to, if there is one. From then on there is one body for all. A rider's body always goes with the
horse.

**What the near plane could cut open is not drawn.** From inside, the near plane is 0.025 m off (`eyes_near_m`), so that a hand
or a shield held to the face stays whole. Any own block nearer than that is left out like the head: one rule for every weapon
and body, and nothing to list. How near a block is gets measured from the head as the walk lifts it; measured from the steady
eye, a sleeve would come and go with each step.

The rule's price is a block that goes and comes back within a blow. That happens in two of them, once in each: a forearm is gone
for 0.07 s as a sword goes into its cut from the left, or for as long as the player holds the blow there, and one for 0.02 s as
a man with a hay fork draws for his overarm thrust. A guard to the right with a shaft in both hands hides a forearm as long as
it is held; with the poses of `guard-elbows` it no longer does, and the other two stay.

The price of the near plane is depth far off. Of two surfaces, the wrong one may be drawn when they are closer together than
0.1 m at 200 m, and 2.4 m at 1,000 m; in third person it is a twelfth of that. Beside a still of the same army in third
person's depth, no difference strikes the eye. There are some all the same: at 150 to 300 m, 130 to 580 of 921,600 pixels,
strewn over the army mostly in ones and twos, the largest patch 29 pixels. Third person keeps its own plane.

**A unit drawn as a body without a face is refused at load,** because a player may be any soldier and would have no eyes.

**The marks that tell what a blow did are left out from inside.** They hang over the avatar's head, at the height of a rider's
eyes. A player in first person is therefore not told, which needs an answer of its own.

## What a player cannot tell from inside

At a level look, with a foe in reach:

| | Shows nothing | Shows little | Hides the crosshair |
|---|---|---|---|
| Sword and shield | drawn low, drawn right, guard low | drawn high | guard high, guard right |
| Sword alone | drawn low, drawn right, guard low, guard right | drawn high, guard high | |
| Both hands on a shaft (poses of `guard-elbows`) | drawn low, guard high, guard low | | drawn high |
| Spear and shield | guard low | | guard high, guard right |
| Mounted, with a lance | guard low | | guard high, guard right |

Looking 20 degrees down brings in the rider's low guard and an elbow of the shaft's low draw, and no more. It loses the sleeve
of a sword drawn or held high, and it lays the hand on the crosshair in the sword's draw to the left and the shaft's left
guard.

**The weapon is where it is, but it is longer than its reach.** A blow counts by the distance between the two bodies' middles.
The tip is drawn further on than that as the blow lands, and some blows carry it further still as they follow through:

| | Counts to | Tip as it lands | At its furthest |
|---|---|---|---|
| Sword | 1.1 m | 1.41 to 1.50 m | 1.50 m |
| Spear and shield | 1.7 m | 2.38 to 2.41 m | 2.49 m |
| Hay fork, and the spear of a rabble's captain | 1.7 m | 2.33 to 2.36 m | 2.37 m |
| Ash spear of the rabble | 1.7 m | 2.23 to 2.26 m | 2.26 m |
| Spear of the rabble's standard bearer | 1.7 m | 1.84 to 1.87 m | 1.94 m |
| Lance | 1.6 m | 2.61 to 2.79 m | 2.85 m |

The other standard bearers reach as far as the men they stand with. The poses of `guard-elbows` take 2 to 5 cm off what is held
in both hands.

So a weapon still goes into a foe it does not hurt. That is so for everyone and was so before, but from the eyes it is plainer.
The numbers for reach are balance, and the poses are look: both are the owner's.

## Ways left out

| Way | Why not |
|---|---|
| Arms carried ahead of the eye | Refused by the owner: it lies about reach. |
| An eye that goes with the head | It adds a bob, and a nod at every halt, and shows no blow or guard any better. |
| An eye drawn back behind the face | The own collar fills up to a third of the view, and foes read further off than they are. |
| A wider view | It shows none of the poses that show nothing, and makes every foe smaller. |
| Poses for first person alone | Two sets for every weapon, and the player would no longer see what others see. |

## Tests

Whoever edits a pose, the camera or the drawing looks at it from outside, so a break in here would go unnoticed. Each of these
fails when what it holds is taken out:

1. The own body is posed block for block as from outside, and all of it casts its shadow.
2. The head is unseen, and so is any block nearer than the near plane may cut; nothing further off is.
3. The eye sits in the face, on foot and in the saddle, turns with the look when the body goes another way, does not trail
   behind the body, and is as high above the feet on a slope as on the flat.
4. The body faces the look at rest, going back and in a blow, but not with a guard turned to a foe, in the saddle or fallen.
5. The marks over the field stay seen while blocks of the own body are not.
6. A unit whose body has no face is refused.

That the card is told to draw the seen blocks for the eye and all of them for the shadow, no test without a card can tell. It
is two calls in `render.pmr` that each take one number of the scene.

## Not done, and found on the way

- **A player can walk into a foe until the eye is inside his head,** and then looks out through him. It was so before. It now
  lasts longer, 13 frames instead of 8 in the same fight, since the eye is where the face is and no longer over the body's
  middle.
- **A standing horse turns about in one step when a foe pushes it back,** since a horse faces the way it moves. It was so
  before; from the saddle, the player's arms and horse vanish.
- **A foe within a lance's reach is behind the horse's head** at a level look, unless he stands aside of it.

## For the owner to judge

1. Is the view right now that nothing is drawn ahead?
2. The poses that show nothing: leave them, or change the poses for everyone, and which?
3. The guards that hide the crosshair and the foe: a raised shield covers the view, as it would. Is that wanted?
4. Weapons drawn longer than they reach: more reach, shorter weapons, blows that end sooner, or leave it?

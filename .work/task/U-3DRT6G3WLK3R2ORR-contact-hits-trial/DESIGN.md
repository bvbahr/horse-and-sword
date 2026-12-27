# Design: a blow hits what the drawn weapon touches

Unit U-3DRT6G3WLK3R2ORR, branch `contact-hits-trial` at `add97d2`; that code is thrown away. "Crush" is 5,000 men pressed together, "four tiers" the battle of four kinds. File names are in this folder.

## Problem

Today a blow lands in one tick on one man already chosen, and a table says whether his guard stops it. No shape is in the rules, so a blade goes through a shield at rest, or wounds a man it never came near. By the rule recommended here 48 % (four tiers) to 51 % (crush) of all blows come to another verdict (`tables-consistent.txt`).

## Approach

**The rules know the shapes.** Weapon, shield, body and horse are worked out from `poses.json` and `bodies.json` at load, in every pose. They lie within 0.004 mm of where the client draws them. Of 50,400 posed pairs 1.93 % are told otherwise than drawn, inside my bound of 2 %; of the pairs that touch at all it is 2.97 %, over it (`pairs-all.txt`).

**The strike is followed tick by tick, and the first thing touched decides:**

- **What the weapon is in or past as the strike begins counts for nothing, be it shield, weapon or body, until it has left it.** A body is left as a whole: a blade sliding from trunk to arm has not left the man.
- **A shield, raised or at rest, stops a blade that comes to it**, also one raised into the blade between two ticks.
- **A weapon stops a blade only while a guard is held with it.** That is asked of the guard, not of the man: on the newer slashes branch a rider bears a shield but holds his right guard with the lance.
- A body is hit. Comrades are passed through.

## What each half of the rule does

Four seeds each; share of landed blows stopped (`pace3.txt`, `pace4.txt`, `pace5.txt`).

| a shield it is in | a body it is in | stops with | four tiers | co-op |
|---|---|---|---|---|
| today's rules | | | 68 s (65-72), 16 % | 102 s (99-105), 16 % |
| **nothing** | **nothing** | **guarding weapon** | **77 s (74-81), 28 %** | **110 s (107-113), 31 %** |
| nothing | nothing | any weapon (`pace6.txt`) | 107 s (99-112), 51 % | 137 s (133-140), 50 % |
| nothing | is hit ("bodies count") | guarding weapon | 58 s (57-59), 12 % | 78 s (77-79), 11 % |
| stops | nothing | guarding weapon | 98 s (94-101), 47 % | 156 s (151-160), 60 % |
| stops | nothing | any weapon ("first rule") | 132 s (128-136), 64 % | 189 s (184-192), 70 % |

- **Bodies that count** wound men before any stroke. From the front at a raised shield 53 to 65 % of touches fall in the strike's first tick; by the recommended rule 16 to 38 % (`bound.txt`). That made shields weak and battles short.
- **Shields that count** stop blades that are already behind them.
- By the recommended rule nearly all that is stopped is stopped by shields: 25.6 of 27.4 % in four tiers, all of it in co-op (`deciding.txt`). A man falls after 23 to 24 hits, today after 22.

**It misses one line I had written down.** A blow should not touch nothing more often than today's lands on no one. In four tiers it does, 25.8 against 24.0 %; in the crush it does not, 23.6 against 39.3 %. The cause has a name: 12 % of all blows in four tiers, and 5 % in the crush, stand in a man throughout and pass through him. I recommend the rule all the same: the other choice is to wound him before the stroke, and weapon lengths keeps men from standing that close.

## From every side

The sword's forehand at a shield at rest, four tiers, % of blows within reach (`tables-consistent.txt`):

| from | body | shield | nothing | best blow there, body |
|---|---|---|---|---|
| in front | 28 | 42 | 31 | from the left 64 |
| his shield side | 54 | 5 | 41 | forehand 54 |
| his weapon side | 39 | 24 | 37 | from the left 63 |
| behind | 57 | 6 | 37 | from the left 62 |

The forehand comes round behind the shield from his **shield** side, not from his weapon side as the brief expected.

**My written bound: from behind or from his weapon side, at least half of the blows that touch him reach the body.** The recommended rule meets it in both battles, shield raised or at rest: the forehand with 84 to 91 % from behind and 53 to 62 % from the weapon side, all blows with 77 to 84 and 58 to 85 %. The first rule misses it from the weapon side with 27 to 42 %. (All from `bound.txt`.)

## Cost

One tick of the crush on deb19, p99 in ms, median of five. The limit is 8 ms, and **the game's host runs on one thread today**.

| rule | | 1 thread | 2 threads | 4 threads |
|---|---|---|---|---|
| none of this code | - | 5.04 | - | 1.74 |
| **recommended** | decides | **8.93, over** | **4.87** | **3.05** |
| recommended | watches today's battle | 9.10, over | - | - |
| bodies count | decides | 7.97 (worst 8.20) | - | - |
| first rule | decides | 8.84, over | - | - |
| whole strike looked at once | watches | 17.94, over | - | 6.00 |
| only the landing tick | watches | 7.56 | - | 2.73 |

The last two are of an earlier build (`gate-trial.txt`), the others are in `gate-consistent.txt` and `gate-base.txt`.

- **The host needs two threads.** Weapon lengths adds to it: its 7.2 ms is an old estimate made from 6.4; from today's 5.04 it would be about 5.7.
- Only the landing tick gives another verdict in 37 % and still does not leave room on one thread.

## What else it needs

- **Save**: `landed`, `spent`, and the form and pose of the tick before; 13 bytes a man as written, and a new version of the save.
- **Joining player**: `landed` and `spent` for blows under way, or their client foresees a spent blow touching again.
- **Fairness**: poses 2 to 6 ticks old give another verdict in 11 to 27 %, so the host judges a player's blow against what his screen showed. It must use the rounded places it sent: its own finer ones differ in 5.5 to 7.9 %, over my bound of 5 %.
- **Content**: poses become rules and belong in the content digest. Whoever redraws one changes the battle.

## Room for the two other wishes

- **The blow goes where the crosshair is**: one byte more for the height of the look, by which the strike's tables are turned about the shoulder.
- **A spear stops a horse dead**: the contact knows the part, how far along the shaft, how squarely and both speeds. In a co-op battle a spear met a horse first in 1,954 blows, 39 % within 45 degrees of its front (`deciding.txt`).

## Risks and open questions

- **What a client foresees between two snapshots is not measured.**
- **Men turn in jumps.** A soldier faces the way he goes, anew each tick, so his turning can put a blade into a neighbour between ticks. That counts as already past. How often it happens is not measured.
- **A blow comes sooner**: a touch in the first tick is 167 ms before today's landing, 15 % of touches in four tiers and 31 % in the crush. A longer wind-up is not recommended now; judge it after weapon lengths.
- **Comrades**: 34 to 50 % of blows would meet one before a foe. Passing through is a visible lie, but anything else ends close order.
- **Mail by part**: the loader adds all armour into one number, and nothing says whether arms or legs are covered.

## Steps

Each can go to main alone.

1. **The shapes in the rules**: `core/battle/forms.pmr`, `contact.pmr`, the digest, and the test that both draw alike. Before the reach check of weapon lengths, which asks the same question.
2. **The host on two threads**: `core/net/room.pmr`. `main` has to make the workers for the single-player host (L-YIIHWFQG5A7WSGL2).
3. *Weapon lengths, and the redrawn blows of the turning chest.*
4. **Contact decides, for soldiers**: `strikes.pmr`, `runner.pmr`, `sim.pmr`, the save's new version, and what a joining player is sent. Verdict only, behind a value in content. Out go `covering`, the guards in `melee::stops` and the choosing of a victim.
5. **Contact decides, for players**: `fight.pmr`, `rewind.pmr`, and in the client `stops.pmr` and `parry.pmr`, with a measure of what is foreseen wrongly. Switched on together with 4.
6. **Soldiers choose by what is open**, from a table a weapon worked out at load: a sword then reaches a body in 59 % of blows, not 38, a spear in 45, not 32 (four tiers, `pick.txt`).
7. **Damage by part and squareness**, once gear says what it covers.
8. **Tune** pace, wind-up, guards, worth and mail once, after all of it.

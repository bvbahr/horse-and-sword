# Design: soldiers who use their weapon's length

Unit U-YSXROH2DZUKYP4PQ. Measured on main b288643 (2026-12-25, pomar 0.1.2) in a checkout that is thrown away; the trial's code is gpc21:/scratch/agent1/horse-and-sword/scratch/weapon-lengths/trial.patch, a sketch and not a draft of the product. The code to be written is for pomar 0.1.3. "Today" is main b288643, "after" the final trial (`content/J`).

## What the last review changed

These go before anything said below.

- **The sword's reach is about 1.50 m, not 1.55.** With the side cuts the owner has approved, the cut from the right meets a man only to 1.53 or 1.54 m, and the check would refuse 1.55. Take it by the rule once those cuts are on main, then fight the three steps again: only four_tiers was fought at 1.50, and nothing but the distance moved there (1.27 m for 1.31).
- **The aim gives back a degree**, or the pose test's bound on jumps is broken (0.0646 against 0.0645).
- **The attackers' larger lead in the co-op battle comes from the riders who leave**, not from lines that hold: without that rule the lead is as today.
- **A blade is still seen in a shield or an arm** up to 29 cm past the reach, 43 with the lance; the 6 and 18 cm are for trunk and head.
- **Main has a new army commander since** (beca2c5). The trial fits it, and the battles run alike: coop 102 s today and 120 after, the attackers' lead 104 and 175 men, riders left 296 to 328 and 285 to 316.

## The choice

1. **A weapon counts as far as its shortest blow, as drawn, still touches a man who stands before the striker.** Nobody then falls to a blade that stops short, and as little as can be is seen in a man who is not hurt. The figure stays a value in items.json, because host and server fight without drawings; the client refuses at load a figure the drawing does not bear out.
2. **A soldier keeps clear of every foe, not only of the one he fights.** Round a player nine of ten who stood chest to chest with him were fighting somebody else, so a distance kept only from one's own target leaves the owner's complaint where it was.
3. **A man whose foe is out of reach strikes another who is in it, and picks one whom fewer are after.** The first ends the idling that distance brings, the second keeps a dozen spears off one man.
4. **A rider too near to charge strikes for a second and leaves.** Today he stands there without end; with weapons as long as drawn that kills him.
5. None of this differs from troop to troop, so its four values stand once, in tuning.json, and no brain gets a new one. Then damage and mail are tuned.

## What was measured

Eight seeds of four_tiers and coop, four of crush_1k, two of crush, 32 battles a step of worth, 64 runs a rank and manner of standing for the player. Every bound was written down before the run that tests it (`BOUNDS.txt`).

| | today | after |
|---|---|---|
| **Steps**: 100 retainers equal levies | 176 | 160 (158-161) |
| 100 levies equal rabble | 147 | 161 (159-163) |
| 100 guards equal retainers | 140 | 169 (167-171) |
| Losses without shields, 20 and 60 s after the first fallen | 1.04, 0.96 times | 1.11, 1.02 times |
| **four_tiers**: sword's blow from, median (bodies touching) | 0.81 m (47 %) | 1.31 m (0 %) |
| spear's blow from, median (bodies touching) | 1.35 m (18 %) | 2.11 m (0 %) |
| fighting men whose bodies touch a foe's | 50 % | 0 % |
| men with a foe in reach who stand idle | 2.6 % | 0.9 % |
| men with a foe in reach | 459 | 386 |
| sword's, spear's blows that hit nobody | 29, 16 % | 26, 10 % |
| sword's, spear's blows stopped | 17, 16 % | 22, 23 % |
| men squeezed between bodies | 3.2 % | 2.6 % |
| length; fallen after 60 s | 70 s; 579 | 76 s; 531 |
| **coop**: sword's, spear's blow from | 0.79, 1.30 m | 1.30, 2.04 m |
| bodies touching; idle | 64 %; 6.0 % | 7 %; 1.9 % |
| length; fallen after 60 s | 101 s; 1662 | 118 s; 1418 |
| who wins | the attacking east, 8 of 8, by 118 men | the attacking east, 8 of 8, by 226 men |
| riders left of 400 | 280-334 | 289-320 |
| **crush_1k**: sword's, spear's blow from; length | 0.80, 1.12 m; 55 s | 1.28, 1.94 m; 41 s |
| **crush**: sword's, spear's blow from; length | 0.78, 1.08 m; 62 s | 1.14, 1.90 m; 44 s |
| **800 swords against 1160 spears**: sword's blow from (touching) | 0.79 m (60 %) | 1.31 m (0 %) |
| spear's blow from; length | 1.20 m; 71 s | 1.92 m; 67 s |

**Sides.** Exchanging the two armies in place gives the same battle. Of 48 battles with the same kits on both sides (24 seeds, the field as it is and mirrored, the lines meeting at another tick each time) the west wins 27 and the low agent numbers 23; with the kits as dealt 25 and 27. A fair coin gives 17 to 31. The digest of a whole co-op battle is the same at 1 and 4 threads.

**A player**, over the 20 s after a foe first comes within 1.5 m. "In place" is one who keeps his place in the front rank, "level" one who steps up as his neighbours do, "stands" one who does not move at all.

| | nearest foe under 0.9 m, share of the time | nearest foe, median | blows at him | two or more winding up at once | blows nobody could stop |
|---|---|---|---|---|---|
| **levies' rank**, stands | 57 to 0 % | 0.88 to 1.43 m | 8.3 to 11.9 | 5 to 6 % | 1.5 to 1.1 |
| in place | 87 to 0 % | 0.78 to 1.38 m | 11.8 to 11.1 | 8 to 7 % | 2.5 to 1.4 |
| level | 86 to 0 % | 0.78 to 1.43 m | 12.9 to 11.3 | 9 to 7 % | 2.5 to 1.3 |
| **retainers' rank**, stands | 84 to 0 % | 0.78 to 1.88 m | 15.0 to 1.3 | 12 to 0 % | 4.4 to 0.2 |
| in place | 90 to 0 % | 0.72 to 1.23 m | 7.4 to 21.4 | 5 to 19 % | 1.0 to 3.9 |
| level | 83 to 0.3 % | 0.72 to 1.27 m | 3.5 to 11.1 | 1 to 5 % | 0.1 to 1.0 |

**Why the retainers' rank may stay as it comes out.** One who keeps his place there is struck 2.9 times as often as today, and if he does nothing at all he falls within the 20 s in 70 runs of 100, after 16 s, where today it is 2 of 100. (Keeping level it is 28 of 100, today none; in the levies' rank 0 to 6, today 2 to 5.) Today is the odd figure: a comrade beside him takes 26 blows in the same time and he takes 7, or 3 if he keeps level, because foes run past him into the heap. After, he takes 21 where a comrade takes 18, or 11 where a comrade takes 20: a soldier's share. Bringing it to twice today's would mean a rule by which soldiers spare a player. Weighing the choice of a foe more heavily (`beset_m` 1.0, 1.5) changes nothing there: in a rank of swords he has two or three foes in reach, and they have few others.

**What it looks like** (`clips/`). From a player's own eyes, today a face, a cheek and a helmet fill the picture; after, he sees the men before him whole, shields, arms, ground between, and the blades that come at him. From the side the ranks stand and two of them fight, where today there is one heap. The fighters themselves still look close: a sword is no longer than that, and it should not be sold to the owner as more.

**Cost.** Steering, both sims in one program, tick by tick on the same battle, one thread, load 10 to 28. The code with neutral values 1.03; coop 1.08 at p50, p99 2.5 to 2.6 against 2.3 to 2.5 ms; crush over the whole battle 1.05 at p50 and 1.13 at p99. In the ticks just after crush's lines meet it is 1.13 to 1.24 at p50, over the 1.15 I had set. The men who no longer idle are the cost: without the look the same windows take 0.95, with one man in ten idle. Looking less often (133 ms to 1 s), guarding half as often and choosing a target half as often all leave it at 1.2 to 1.28. From the latest record, 6.4 ms of 8 at 5,000 agents, I expect about 7.2 ms; only deb19 can say.

## The rules

### Reach as drawn

- **`content/battle/items.json`, `reach`**: arming_sword 1.55 (1.1), ash_spear 2.5 (1.7), hay_fork 2.4 (1.7), lance 2.85 (1.6), cudgel 1.3 (1.1).
- **The blows are aimed at the man in front.** Today chop, thrust, both spear blows and the lance pass 34 to 39 cm to the striker's right of a man who stands squarely before him, so at no distance do they touch his trunk, and no reach could be borne out. The arm's `yaw_deg` in the `strike` pose of `content/render/poses.json` turns inward: sword chop 0.7 to 13.0 degrees, thrust 1.9 to 15.5; spear overarm -1.0 to 7.3, underarm 6.7 to 14.9; lance overarm -2.5 to 5.2, underarm 6.9 to 14.2. That costs spear and lance 4 cm of length. `pose_test`'s bound on jumps is then passed by a hair (0.0646 where 0.0645 is allowed); a degree less mends it.
- **The rule for a reach**, whatever the strokes look like by then: the farthest distance, in steps of 5 cm, at which every blow the weapon offers still meets the trunk or head of a man on foot. As drawn and aimed: sword 1.55 (chop), spear 2.50, fork 2.43, lance 2.85, club 1.32.
- **The check.** `client/units.pmr`, `Units.load`, in the loop over `drawn_as` where `unshielded` and `unstruck` are already asked: for each set, the bearer and the captain, and each blow the weapon offers, the weapon's blocks at some moment within a tick either side of the landing must overlap the trunk or head of a man standing squarely at `reach`, and must not at `reach` + 0.2 m. This asks what the eye asks, height included. A new `poses::meets(rig, body, blow, distance, other)` answers it. The body measured against is named in `poses.json`, once. The refusal names unit, body, blow, the distance it meets to and the reach. A weapon's blows may therefore differ by 0.2 m and no more. What is left of the owner's complaint: a point seen up to 6 cm in an unharmed man for sword and spear, 18 cm for the lance.
- It is the client's check because only the client loads drawings; a test over the shipped content guards the server's copy. A foot weapon against a horse is not checked: a reach counts from the horse's middle, 0.7 m behind its chest.
- **One item, one length.** The rabble's ash spear meets a man only to 2.33 m in both hands and would be refused. The shaft slides 0.17 m forward in his hands (`content/render/bodies.json`, his spear bodies and their corpses), and it meets at 2.50 and 2.53 (`pic/rabble-spear.png`). A reach per body would hide from the player why the same spear is shorter in another man's hands.
- **Proof in pictures**: `pic/pairs-1.png` to `pairs-3.png`, each weapon and blow, a foe at the reach and 0.2 m beyond, from the side and from the striker's eyes; `pic/pairs-today.png` the same with today's poses. The slashes in them are today's, of which the one from the right misses beside the head.

Who else reads `reach`: the host's judge (`core/net/fight.pmr`, `rewind.pmr`), `falls_on` and `client/stops.pmr` take the same field and need nothing; the client's prediction moves the avatar only and reads no reach.

### Room for the weapon

Four values in `content/battle/tuning.json`, read in `Tuning.read`. The first column gives today's battle to the bit.

| key | neutral | value | range | |
|---|---|---|---|---|
| `room_m` | 0 | 1.4 | 0 to `cell_size` | how clear of any foe a man on foot keeps, as far as his own weapon allows |
| `beset_m` | 0 | 0.6 | 0-10 | how much farther off a foe seems for each man who is after him already |
| `look_every_ms` | 0 | 100 | 0-1000 | how often a man looks for a foe in reach when his own is not |
| `slow_within_ms` | 66 | 200 | 34-2000 | he slows when he would be at the place he fights from within this time |

Refused at load: `room_m` over `cell_size`, since the walk that finds the foe sees no farther than the cells round a man. The 66 is the two ticks fixed in the code today.

In `core/battle/sim.pmr`:

- **`Push.from_overlaps`** already walks every body near a man each tick. It also gives the nearest foe within `room_m`, whoever that foe aims at.
- **`steer_agent`**: a man on foot goes no nearer to that foe than `room_m` or his own fighting distance (`reach` times the company's `standoff_ratio`, never less than two bodies), whichever is less, and gives ground between his blows. While he winds up he only does not advance, so keeping his distance never costs him a blow. It is the last word on where he wants to go, so the press at his back cannot carry him in. There is no "outreaches me" and so no cliff: a swordsman comes to 1.32 m whatever he faces, which is how he gets past a spear's point.
- **`seek`**: the leashed way to the fighting place slows by `slow_within_ms`. After the target is picked, a man on foot whose target is out of reach and whose blow is ready takes the best foe within reach, if there is one, staggered by agent number. He must already hold a target, so rear ranks and men who withdraw start no fights by it.
- **`best_enemy_in`** adds `beset_m` for each man who had that foe as his target at the start of the tick. `World.beset_by` holds the count, taken in `build_grid`; it is not saved and not sent.
- **A player on foot is not shoved toward the foe by his own men.** Today he is carried 1 to 1.8 m into the enemy in 20 s without touching a key. Sideways and backward they still move him, and so do foes. The rule holds only where `room_m` is over 0, so that the neutral value gives today's battle with players in it too; the trial had it always on. Prediction leaves pushes out today already, so it does not change.

Each of the four is needed. Turned back alone, with the reaches and everything else as above:

| back to neutral | what it does |
|---|---|
| `room_m` | a player in place in the retainers' rank has a foe under 0.9 m 94 % of the time, in the levies' 28 % |
| `beset_m` | the player in the levies' rank takes 24 blows instead of 12, 5.1 of them unstoppable instead of 1.1; the spear's blow from 1.95 m instead of 2.11 |
| `look_every_ms` | 9.9 % of the men with a foe in reach stand idle instead of 0.9 |
| `slow_within_ms` | 4.5 % squeezed instead of 2.8, in coop 17 instead of 11 |

`standoff_ratio` stays where it is, in the companies, unchanged at 0.85.

### Riders who leave

**This design would kill the riders, not the commander's timing.** In the charge machine of `seek` a rider who may charge but has his foe nearer than `trigger_min_m` (3.5 m) falls through to the footman's way of fighting and stands there, with no clock running. Of all damage to riders 64 % is taken in that state, and 279 of 281 of them fall in it. Today they survive that because a horse is 0.7 m from its middle and a sword of 1.1 m hardly reaches past it; with weapons as drawn a standing rider is nearly always within four spears. Left alone, 106 to 162 of 400 live.

**The cure is a missing passage in a machine that is there.** A rider in the phase `ride` whose foe is nearer than `trigger_min_m` enters the phase `melee`, whose clock already ends in breaking off, the wheel and a new run: six lines, no new value. That leaves 225 to 271. `melee_fallback_s` from 2.0 to 1.0, one value of the cavalry's brain, leaves 289 to 320, and today's are 280 to 334. A wider wheel adds nothing; more health does not mend it.

It is small enough to belong to this unit, as a step of its own. It has no neutral value: a switch that serves only a check would be content without a meaning. The step is checked to the bit where nobody rides (four_tiers, crush, crush_1k) and by the riders left in coop.

**In the open they become worth more.** 300 riders equal about 790 levies (today 590) and 560 retainers (480), since a rider who leaves is not caught (read off fights at every 80 men, four each). `lance.damage` 18 to 13 brings that to about 660 and 470, within 15 % of today's. Coop then lasts 123 s, with 301 to 317 riders left and the same winner (four battles). The figures above are with the lance at 18.

## The metres set against the old reaches

| value | becomes |
|---|---|
| companies: `leash_engage_m` 2.4 (line), 9 (mob), 6 (wing) | stays: it is how far from his slot a man may fight, and the lines hold |
| `contact_clear_m` 2.6, 4.5 and up; `disengage_clear_m` | stay: two fronts count as met at 2.6 m, still over a spear's 2.5; a longer foot weapon would have to move it |
| `rear_defense_margin_m` | follows: it is added to a man's own reach |
| brains: `trigger_min_m` 3.5 | stays, still 0.65 m over the lance; it now also says when a rider is in the melee |
| `lead_reach_margin` 0.92 | follows: a share of the reach |
| `pass_offset_m` 0.85, `overshoot_m` 1.4, `reform_dist_m` 5.5 | stay: they are set by the horse's body and pace; the load rule on `pass_offset_m` holds with more room |
| `proactive_guard_range_m` 2.4 to 3.4 | stays: the band beyond a man's own reach narrows, and is gone for a duelist with a spear, yet more blows are stopped than today |
| target bonuses 0 to 2.2 | stay: they weigh foes against each other; `beset_m` is on the same scale |
| ai.json: `ref_reach_m` 1.4, `reach_weight` 0.05 | stay: a spearman counts 1.055 instead of 1.015, a rider 1.07 instead of 1.01, alike for both sides |
| controls: `face_reach_m` 3.0 | stays, over every reach |

Tests that read a reach: sim_test (28 lines), room_test (21), seating_test (14), reach_test (9), snapshot_test (8), company_test, ai_test, avatar_test and content_test. Those that mean "in reach" should say so through the unit's reach and not repeat a number; `test_a_soldier_raises_its_guard_as_the_foe_winds_up` and content_test's 1.7, 1.6 and 0.9 mean the old numbers and change.

## Saves and the wire

Nothing new per agent, nothing saved, nothing sent; no version moves. The content digest changes, which already keeps a client and a host of different content apart.

## Balance

Tuned in this order, so that each value moves a step the ones after it leave alone. With the rules alone the steps are about 150 and 149 and four_tiers lasts 79 s.

1. `arming_sword.damage` 9 to 10.5: retainers over levies to 160. At 10 it is 153, at the edge.
2. `long_mail.armour` 3.5 to 4.3: guards over retainers to 169. Only the guards wear it.
3. `lance.damage` 18 to 13, as above. None of the foot carries one.

The spear, health, cooldowns, skills, the shield and the companies stay, and so do the shares in `content/bench/trials.json`: all three crossings lie within them. If the new slashes move a step, these are turned again, in this order.

**Closer four_tiers** (columns ten wide, half the counts, lanes of 20 m) works with the new rules: 72 s, today 62; sword 1.32 m, spear 2.08; idle 0.9 %, today 3.0. No earlier figure of four_tiers can be compared after it, so it is a commit of its own after the balance.

## The mounted standard bearer

He keeps the lance until sword and lean come together, on a branch of their own, last. Without a lean his thrust ends 1.89 m over the ground and his slashes 2.02 to 2.07, over the head of a man on foot at 1.86, and the check above refuses them.

Lowered to a man on foot his blows end so far from his middle; they touch about 0.14 m farther:

| trunk forward, point at 1.45 m | chop | thrust | from right | from left |
|---|---|---|---|---|
| 0 | 1.40 | 1.43 | 1.28 | 1.25 |
| 15 degrees | 1.56 | 1.59 | 1.44 | 1.41 |
| 20 degrees | 1.60 | 1.65 | 1.50 | 1.46 |

So the sword's 1.55 m takes a lean of 15 to 20 degrees in the slashes and 5 to 10 in chop and thrust. **The lean is a pose only**: if the rules counted one, a reach would depend on the blow, the turn of the trunk and the kind of foe, in every rewind, for one man in a hundred.

**It must grow with the turn of the trunk from the horse's heading.** Within 30 degrees of dead ahead a lowered slash goes 7 to 12 cm into the horse's neck at every lean; from 60 degrees it is clear. Chop and thrust are clear dead ahead and on the sword side. So a slash dead ahead stays high and passes over a man on foot, which the check cannot excuse: dead ahead he should be offered chop and thrust only. Of riders' blows 41 to 44 % fall there. The pole and the cloth are clear at every lean but for 2 to 3 cm in the slash from the left that are there without one, provided the pole stays upright in the saddle and only the arm follows.

**In the rig:** one of his own (from `bearer_sword`) with a `trunk` limb at the hip, as the rabble's `both_hands` has one; sword arm, off arm and head hang on it, the pole does not. How far he leans stands in each blow's poses. New is one optional record of a rig, `leans`: the limb and the two angles between which its turn grows from nothing to whole. `poses::turn_of` blends by the angle between trunk and horse, which the view must hand it. The check measures both ends. Refused: a limb the rig lacks, a first angle not under the second, a rig whose bodies have no horse. The kit, body, corpses and test are in `/scratch/agent1/horse-and-sword/scratch/bearer-rules/rider-sword.patch`, to be laid on main's present poses.

## Steps

Each ends in `mise run check`, `net:hash`, `save:resume` and `smoke`. "To the bit" is the digest of every shipped scenario against the step before, with the step's neutral values; the trial's neutral values gave main's digest in all 14.

1. **The look**, `look_every_ms` 0. To the bit; can go to main at once and keeps the branch short.
2. **Reaches**: waits for the redrawn slashes, or the check is tuned twice. First take the distances again by the rule above, with the slashes, bearers and clubs then on main; aim the blows; move the rabble's spear; the check; the five values. To the bit with the old five values (the server and `net:hash` load no drawings). Check: a content that is 0.25 m off either way is refused by name, one whose blow passes over a head as well; the pairs drawn again and looked at.
3. **4a, slowing**, `slow_within_ms` 66. To the bit.
4. **4b, room**, `room_m` 0 and `beset_m` 0. To the bit, with players. Then all four values as above. Check: the bounds below, both ranks; then **the tick on deb19**, here, while the rules can still change.
5. **Riders who leave**, `melee_fallback_s` 1.0. To the bit where nobody rides. Check: riders left in coop, riders against foot.
6. **Balance**: the three values, nothing else. Check: `bench:trials` whole; length, winner and riders left in coop; the tick on deb19 again.
7. **The owner looks**, plays and decides. Merge after his yes. Closer four_tiers after that, if he wants it.
8. **The bearer's sword and the lean**, on a branch of their own. Check: a pose test that sword, arm and hand clear neck, head, pole and cloth over -60 to +60 degrees of turn, every blow; pictures from the side and from his eyes.

**What the owner sees at step 7**: the clips again from the build itself, the crush, since men turn about twice as often there as today, the table with length, winner and riders left, and `mise run run:four-tiers` on the branch: stand in the sword rank and only guard for half a minute, then in the spear rank; look at the nearest foe and say whether a blade is in him; step back two paces; lead a wing of riders into the levies and get them out.

## What would show it wrong

| bound, set before the run | measured |
|---|---|
| a standing player's nearest foe under 0.9 m at most 10 % of the time, both ranks | 0 % and 0 %; at most 0.3 % keeping place or level: met |
| a kind's median blow from 0.80 of its reach or more, against a weapon no longer than its own | sword 0.85, spear 0.84 (four_tiers), 0.82 (coop): met |
| at most 10 % of a foot weapon's blows with bodies touching | 0 to 2 %, crush 8 %: met |
| swords against spears: the spear's from 0.80, the sword's touching at most 10 % | 0.77, 0 %: **the first missed** (today 0.71). The swordsmen must come to 1.32 m to strike at all; `room_m` 1.3 to 1.7 all give 0.77 to 0.78 |
| no more idle men than today | 0.9 for 2.6 %, coop 1.9 for 6.0: met |
| of 48 even battles 17 to 31 for the west and for the low numbers; exchanged battles the same; digests alike at 1 and 4 threads | 27 and 23, with kits as dealt 25 and 27; the same; alike: met |
| each step 150 to 200 over its whole range | 158 to 171: met |
| neutral values give main's digest in every scenario | met, 14 of 14; with players still to be shown (step 4) |
| at the reach every blow meets a man, 0.2 m beyond none | met as aimed; today's slash from the right fails and is being redrawn |
| blows at a standing player at most twice today's, and two wind-ups at once at most twice as long | levies' rank 1.4 times and 1.1: met. Retainers' rank less than today standing: met; **2.9 and 3.6 times for one who keeps his place**, above |
| a player has a foe in reach most of the time | levies' always. **Missed by a retainer who never moves**: his rank goes on without him and he has none 63 % of the time; keeping level, 12 % |
| men turn about at most half again as often as today, and under once a second | four_tiers and coop met; **crush_1k 0.06 a second for 0.03**, a man every 17 s |
| riders' worth in the open within 15 % of today's | **missed with the lance at 18** (1.34 and 1.17 times); with 13 1.12 and 0.98: met |
| crush at most 1.15 times today's steering at p50 | whole battle 1.05: met. **In the windows just after the lines meet 1.13 to 1.24: missed.** The gate is 8 ms p99 at 5,000 agents on deb19 |

If deb19 says no: the only lever found is the look, and it buys time with idle men, so the time has to come out of `steer_agent` itself: the walk for the push and the search of the look go over much the same cells and could be one. I have not tried it.

## Questions for the owner

1. **The co-op battle lasts about 120 s instead of 101, four_tiers 76 instead of 70. The attackers still win the co-op battle, and by about twice the men.** Recommended: yes. It is the price of lines that hold; giving the defenders a fairer start is a matter of that battle and not of the weapons.
2. **In the front rank of swords you can no longer stand about. Today the enemy runs past you; after, whoever keeps his place and does nothing falls in about 16 s. Among spears it is as today.** Recommended: yes, after playing it. You are struck as often as the man beside you and no more, and you see what comes.
3. **Every blow is turned a little inward, so that it goes into the man in front of you and not past his shoulder, and it counts as far as you see it touch.** Recommended: yes. Today a sword goes up to half a metre past the point where it counts, a spear 80 cm; after, 6 cm, with the lance 18.
4. **Riders caught among spears strike for a second and ride out, instead of standing there.** About 300 of 400 live through the co-op battle, as today; without this one in three. Their lance is made weaker (18 to 13), or they would beat a third more levies than today. Recommended: yes to both.
5. **The sword cuts deeper (9 to 10.5) and the guards' long mail stops more (3.5 to 4.3).** Recommended: yes; it keeps each kind worth about 160 to 170 of the next.
6. **The rabble's spear sits 17 cm farther forward in his hands** (picture), so that it is as long as the levy's. Recommended: yes.
7. **four_tiers in closer columns, half the men.** Recommended: yes, afterwards. All four fights are then in sight of each other.
8. **The mounted standard bearer keeps the lance until his sword and his lean are drawn together.** Recommended: yes; without the lean his sword passes over men's heads.

## Tried and dropped

| way | what dropped it |
|---|---|
| Reaches as drawn alone | sword 0.98 m, 35 % touching |
| Keeping one's distance only from one's own target, with rules for stepping in, giving ground and holding against comrades (seven values a brain) | a foe under 0.9 m from the player 84 % of the time |
| A share of reach for a foe who outreaches one | a cliff between weapons 0.1 m apart; with the distance kept from every foe it changes nothing |
| Stepping in between blows | no effect left |
| Soldiers who do not press into comrades, or hold against their push | four_tiers 85 to 95 s instead of 66 to 77; no closer foe without it |
| One distance for all, by the company (branch s-arms-length) | 133 s, a standing player 0.65 foes, 8 % idle |
| `room_m` 1.2; 1.3; 1.5; 1.7 | sword from 0.77 of its reach; spear in coop 0.796; 13 % squeezed with swords against spears; 34 % and 84 s |
| `slow_within_ms` 133; 267 | 2.5 % squeezed instead of 1.8 (at `room_m` 1.3); 1.2 %, but four_tiers 3 to 4 s longer |
| `beset_m` 1.0, 1.5 | as 0.6, in both ranks |
| A cap on how many are after one man, in the look | nothing in the levies' rank, idle 1.5 to 4.1 % |
| Slowing in a brawl too | no neutral value, no effect needed |
| Sword 10 and spear 6.7 | the same steps with one value more |
| Riders: health 200, 240; a wider wheel; the lance at 15 | 126 to 172 left without the rule; nothing; still 1.2 times the levies |
| Reach read from the drawing at load | the server has no drawings, and the balance would move with every pose |
| Reach at the tip of the shortest blow (1.4 m for the sword) | a thrust seen 0.31 m in a man who is not hurt |
| Reach per blow | the soldiers' choice, the judge and the marks would all have to ask which blow is coming |

## For the backlog: kits by place

> **Men in the same place in both armies wear the same kit.** `Troop.entry_of` deals kits by agent number, so in a given scenario one side has the better-dressed men in the front rank every time it is fought. Not shown to matter: with the kits as dealt the west wins 25 of 48 battles of four_tiers, with the same kits on both sides 27. First prove it on the battles players are given, coop above all: 48 battles each with the kits as dealt, exchanged between the sides, and alike. It is worth doing only if the winner follows the kits. An earlier trial was unfair with equal kits too until its lines met at varying ticks, which points at the layout. The change is to take the number within the formation, in `world.pmr`, `core/net/roster.pmr` and `bench/save-resume/main.pmr`. It costs one step of the handshake's version and one of the save's: old saves stop loading.

Logs, tools and contents: `/scratch/agent1/horse-and-sword/scratch/weapon-lengths/` (`logs/`, `tools/`, `content/`, `variant.py` for the values, `env.sh` and `final.sh` for how each figure was run).

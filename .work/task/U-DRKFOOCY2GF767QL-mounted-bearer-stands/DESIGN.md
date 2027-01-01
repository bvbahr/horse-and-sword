# A mounted bearer and a man on foot fight where they meet

## Problem

Measured anew at eca1aa51: one rider against one man, 24 bouts of 40 s a kind, from 3 to 13 m apart, all round the compass; then 32 shipped battles of 7,000 ticks. "Loose" is a pair tied to no company, the rider making no runs; "company" is the two as a battle has them.

**1. The pair does not hold its ground, but the 18 m of drift are not there any more.** Loose, the pair ends about 1 m from where it met (2.1 m at most). All the while the man walks backwards before the horse in a ring: 12 m in 38 s with a sword, 21 m with a spear or a fork, 1.22 to 1.25 m apart.

Cause: the two want different distances, and neither can have his.

- The rider makes for 1.19 m: `standoff_from`, 0.85 of the sword's `mounted_reach` 1.40.
- The man backs away from anybody nearer than his own fighting distance: `keep_clear`, 1.32 m with a sword, `room_m` 1.4 with a spear. At 1.25 m a spearman backs at 0.76 m/s.
- A man with a cudgel, who fights from 1.10 m, does not back at all.

**2. After a man who backs away he rides without striking**, as before. Loose and at 1.8 m/s: no blow in 40 s in any of 24 bouts. In a company: 142 begun, 61 landed, and up to 28.9 s beside him without one; 40 s when a player backs away.

Cause: `ride_beside`, in three parts, and each alone is enough.

- It makes for where the man is now and brakes to stop there (`safe_stop_speed`), so he is always gone.
- `way` is stepped from the heading of the tick before, so the horse turns at 42 degrees a second and not at the 85 that content gives it.
- It rides on as soon as the way ahead passes within the standoff. What a horse speeds up by it does not turn by, so he rides a ring round the man: 2.3 m off, the man 32 degrees off the nose, for 36 s.

Nothing ends it: the time he has to strike in (Melee) runs only within reach, rightly (D-KMYB2S65CFDX3CLW).

**The lance shows neither**: never more than 1.0 s near a foe without a blow, in any battle or any duel in a company.

**In battles** the 72 riders with swords had 62 spells of over 3 s after one foe without a blow, the longest 9.5 s. In spells of over 2 s his foe was out of reach for 93 % of the time, and for 42 % another stood within it whom he let be: riders do not look about them (the `looks` rule in `seek` leaves out everyone mounted). With the trial those 42 % are 2 %.

## Approach

Three rules, all in `core/battle/sim.pmr`, each for every weapon and mount. No new value to tune, no new state, nothing in the save. Figures, tools and the review (GPT 6.3 astra, 2027-01-01) are on the shelf: `spears-and-horses/bearer-stands/`, `spears-and-horses/reviews/bearer-stands-design-r1.md`.

1. **Nobody backs off from a foe farther than that foe fights from.** `keep_clear` keeps the lesser of the two fighting distances (new `fights_from`, for the one and for the other), at most `room_m` as now.
2. **A rider goes with a foe who goes away.** `ride_beside` takes the speed at which the foe goes from him, rides that fast, and closes with what he rides beyond it, on the line as the foe sees it. He turns at the horse's full rate (`turn_rider` before `way`), and comes nearer only once the horse is on its line. A foe whom the field's edge holds does not go away, though his speed says so: what points off the field does not count, or the horse is ridden into him.
3. **A rider who stands and fights beside his horse looks about him** as a man on foot does: in Melee, while a spear has stopped him (Halted), or where he may not charge. One who strikes over the nose does not (`flank_sin` 0): lancers who look land 9 % fewer blows.

Rules 1 and 2 belong together: with 2 alone the man walks backwards 24 to 27 m, more than today.

### Before and after

The trial's figures. In the finished build 72 swords land 1,074 blows, with 59, 12 and 3 spells over 2, 3 and 5 s, the longest 9.3 s (a chase over 28 m); every rider given a sword, 65,865; lances in battles, 106,710; steering a tick 0.5 % more (bound 3 %). Loose, the man gives 0.1 m at most.

| | today | trial |
|---|---|---|
| loose, he fights: man gives ground, sword / spear | 12.1 / 21.0 m | 0.1 / 0.0 m |
| loose, he fights: ends from where they met, middle (most) | 1.0 (1.8) / 0.8 (2.1) m | 0.2 (0.2) / 0.0 (0.1) m |
| loose, backs at 1.8 m/s: begun, landed | 0, 0 | 330, 321 |
| loose, a player backs: begun, landed | 0, 0 | 336, 326 |
| company, he fights: ends from where they met, sword | 3.4 (8.5) m | 3.2 (6.9) m |
| company, backs at 1.8: begun, landed; longest beside him without one | 142, 61; 28.9 s | 215, 139; 3.9 s |
| company, a player backs | 166, 59; 40.0 s | 237, 131; 4.6 s |
| battles, 72 swords: landed; spells over 2, 3, 5 s; longest | 922; 179, 62, 12; 9.5 s | 960; 76, 10, 1; 5.8 s |
| the same battles with every rider given a sword: landed; spells over 3, 5, 10 s; longest | 58,252; 4,547, 641, 5; 14.6 s | 62,727; 1,283, 161, 2; 10.9 s |
| lances, duels | | the same to the blow |
| lances, battles: landed | 106,210 | 105,573 |
| left alive, west : east (information) | 20,301 : 18,307 | 20,230 : 18,500 |
| steering a tick, coop, 5,040 men, in turn, load 1.5 | 0.96 ms | 1.5 to 1.7 % more |

The two spells over 10 s that are left are presses: his own comrades stand between him and the man for more than half of the time.

Lances near a foe land one blow in 1.001 s instead of 0.996; battle by battle +2.5 % with a standard error of 3.9 %, so no change that can be seen.

### What happens when

| | today | trial |
|---|---|---|
| the field's edge behind a man put back: longest without a blow, sword / spear | 31.2 / 25.2 s | 3.9 / 4.1 s |
| the edge behind a player who backs | 40.0 / 6.1 s | 3.7 / **16.5 s**, see Risks |
| two riders after one man who is put back | 12.0 / 19.8 s | 6.4 / 8.2 s |
| a man put back, a comrade of his stays | 40.0 / 30.7 s | 2.6 / 2.8 s |
| twelve who hold their ground: ticks his foe is out of reach and another in it | 2,795 / 2,261 | 804 / 575 |

- **Walls**: the game has none, only the field's edge.
- **He gives a man up** for one within his reach, when his own is out of it and he is ready to strike; else he comes up with him. He went back within a second to a man still out of reach once in 24 bouts at most. No timer is needed.
- **A player who backs away** from a rider tied to no company is struck about each 1.4 s, as one who stands is. In a company the rider's own runs part the two: 131 blows land in 960 s, and up to 35 s pass between two. A player can guard, strike, or turn aside.
- **A player who rides** steers himself: `ride_beside` is not his. Rule 1 has the man on foot hold his ground before him too.
- **Saved and resumed** at tick 4200: 900 of 900 ticks alike, the saves alike. One thread and four alike in coop, spar_bearers and tactical_flank.
- **Men on foot among themselves**: equal weapons unchanged. A spear strikes a sword from 0.73 of its reach instead of 0.71 (army_center_breakthrough), and from 0.76 instead of 0.77 (army_asymmetric). The weapon-lengths slice asks for 0.80, missed before as after. Bodies touch at under 1 % of blows. The most that anybody lets a foe come nearer is from 1.40 to 1.10 m, against a cudgel. A player who keeps his place in a front rank has a foe nearer than 0.9 m for 1.06 % (levies) and 1.91 % (retainers) of the time, on main for 1.10 and 1.91 %: over the 1 % asked for, but not by this.

### Tests

Each was seen to fail with its rule taken back. They go by blows that land on the one meant, and count what the man gives only once the two have met. One more holds the field's edge: a player who keeps walking against it beside a rider is not ridden into.

| test | taken back | then |
|---|---|---|
| riding_in: a man on foot fights a rider with a sword where they met (gives 2 m at most in 20 s) | `clear_m = fights_from(w, agent, foe)` | gives 6.4 m |
| riding_in: a rider with a sword strikes a man who walks away from him (never three cooldowns without a blow) | `away_mps` 0; or `way` from `was` before `turn_rider`; or `abs(across) < standoff` for `way == line` | 600 of 600 ticks without a blow, each of the three |
| sim_test, a case more in "strikes the one beside him": one who rides and strikes beside his horse | `stands = not unit.mounted`; and `stands = true` | fails; and the lancer's case fails |

The second needs its bouts that begin with the man behind the rider's elbow: without them it does not notice the third part.

### Commits

1. `keep_clear` and `fights_from`, with the first test.
2. `ride_beside`, with the second and the field's edge.
3. The look, with its case.

`drill.pmr`, `ai.pmr` and content are not touched.

## Alternatives considered

- **A limit on how long he follows**, or Melee's time running out of reach too: changed next to nothing, since he takes the same man again, and the cause can be taken away.
- **Another `room_m` or `mounted_reach`**: a number that fits one pair of weapons; the next pair drifts again.
- **The steering without the distance rule**: the man walks backwards farther than today.
- **Every rider looks**: lancers land 9 % fewer blows.
- **Two riders make for a place within the touch of their horses**, at 0.85 of the reach: bodies pushed apart faster than 0.3 m/s turn the horse with them; a quarter fewer blows and stalls of up to 36 s. At 0.98 of it: struck as often, but the two never come to rest, each horse turning 2,254 degrees in 20 s. Within the reach by what a horse stops short, 5 mm: still 1,368 degrees.
- **Coming on while the horse turns** (simpler by one condition): as good when loose, but up to 36.7 s of riding round him in a company.

## Risks & open questions

**Two riders with swords can stall for some seconds.** Side by side their horses fill a sword's whole reach of 1.40 m, and a horse may stop a few millimetres short. In 24 battles of spar_bearers (233 s each) four spells of 5.7 to 9.7 s went by mostly within 2 cm out of reach; none on main. A rare stall is taken before horses that shake in every such fight.

**Not explained: a lone rider in a company of his own strikes men who stand and fight less often.** 72 bouts each, begun / landed:

| man | today | trial | bouts with over 10 s between blows |
|---|---|---|---|
| sword and shield | 887 / 691 | 846 / 657 | 11, then 11 |
| sword | 872 / 696 | 803 / 633 | 13, then 18 |
| spear | 928 / 699 | 760 / 585 | 25, then 44 |
| fork | 1,011 / 771 | 841 / 629 | 8, then 36 |

The distance rule does it, not the steering. About half is that his runs begin nearer the man, and a short run strikes less often; the other half I did not find. With two riders on one man, or one among twelve, nothing is lost, and in the 32 battles swords land 4 % more. It is taken, since no balance is owed; the finished build gives the same table.

**Two faults beside this one, in `drill.pmr`, for the backlog:**
- A company that advances does not turn while its foe is within `turn_min_dist_m` 5.7 m, so a lone rider's company goes round the man at about 7 m, and the leash stops his runs: up to 33.8 s without a blow.
- The same holds him 3 m from a player who walks along the field's very edge: the 16.5 s above, one bout of 48.

**For the owner:**
1. Riding after a man who walks backwards, he has him 7 degrees off the nose, not at his side; standing he has him at 50, as today. *I recommend to take it*: at the side he would have to ride past a man who walks on.
2. A player who walks backwards before a mounted sword is no longer safe. *I recommend it*: he has his guard, his own blow and the way aside.
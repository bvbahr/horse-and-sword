# Design: four ways to strike and to guard

*Trial* marks headless battles on a patched copy: three seeds, no players. The sim runs 30 ticks a second; snapshots go at 20 Hz.

## Problem
A sword gets a chop, a stab and a slash from either side, each with its guard. A player must pick among four while moving, read four on a foe, and guard without a shield. Four ways failed once: 0 of 19 blows stopped, at 200 ms, shown as bars, guarded with the arrow keys.

"Slash from the right" means the striker's right. It arrives at the foe's left.

## Approach

### 1. Picking a way
**Strike.** The step key held *as the button goes down* picks the side. With none held, looking up chops and looking down stabs, as now.

- The way is **fixed at the press**. After that the step keys only step, so one can still dodge with a drawn blow.
- To change one's mind: raise the guard, which drops the blow as today, and draw again. The foe sees every blow for its full length.
- The host judges the way it heard at the press.
- This ends the feint at release (D-2TVDGNTQUKDEOZSP), which the owner approved: **their call**. With it a foe can get 200 ms to read a blow, the length that failed.
- Cost: whoever keeps stepping sideways can only slash. To chop, let go for a moment.
- A weapon without side blows ignores the side key and follows the look.

**Guard.** It stays live while held, as the owner settled for high and low. A side key guards that side, else the look decides. The key matches the picture: an arm rising on the left of the screen is met with the left key. The key also steps: holding it ¼ s moves a swordsman about 0.7 m, stopping included; a tap 0.1 m (arithmetic). That drift is the price of the strafing guard they asked for. **Their call**; the alternative is that side keys only turn the guard.

**On horseback** the same keys also turn the horse. Accepted at first: a lance has no side blows, so only guards are touched.

**Seeing the pick.** The own arm goes to that side at once, on the client's own prediction. No new marker (D-L4D3JETRYKL32WPX). If play shows it is missed, the crosshair's four arms can show it: the picked one grows.

**Rejected**
- *Sideways mouse movement.* Following a foe who crosses at 1.5 m takes about 900 px/s, as fast as a deliberate flick (arithmetic), so the game would guess. It also turns the fighter away from the foe. But it leaves the feet free, so the test build carries both, as a value in `controls.json`; the loser is deleted after the play.
- *Arrow keys*: part of the first failure. *The wheel*: it zooms.

### 2. Without a shield
They guard with the weapon, in the same four ways:

| Guard | Sword | Spear |
|---|---|---|
| High | level above the brow, other hand on the blade | level, both hands |
| Left, right | upright at that side | upright at that side |
| Low | hanging across the belly, point down | slanting across the belly |

The axe follows the sword, hands apart on the haft.

**Rule.** A guard still stops a whole blow, but covers a narrower front: 60° instead of 120°. In a duel nothing changes; in a line, foes to either side get through. *Trial*, one side without shields, first 20 s:

| Rule | Their fallen, against the other side |
|---|---|
| 90° | ×1.08 |
| **60°** | **×1.20** |
| a quarter of each blow gets through | ×1.13 |
| no guard at all | ×1.48 |

"Stopped" keeps meaning stopped, `core/battle/sim.pmr#covering` is reused, and armour's arithmetic is untouched. After 60 s it is ×1.34. Against it: nobody can *see* the width. **Their call.**

**What the rules know:** one fact, has a shield or not, on the troop's entry, read through one function beside `core/battle/world.pmr#weapon_of`. Today it is true for all.

**Rejected:** a weapon that cannot stop some ways (the owner wants a guard for each); a slower blow after a guard (more to predict); a leak (blood on a stopped blow).

**The seam with item design.** Their entries say who has a shield, one answer per troop; we say what a guard does. They expect a shield's number to be how wide it covers, which is this rule. Their armour counts for blows not stopped. Both change `land`; this slice goes first.

### 3. Reading a blow
**Length: 450 ms for everyone.** A raised arm is mostly up after about 135 ms, leaving some 315 ms, against 210 today. *Trial*, fallen of 5,000 in the first 20 s:

| | Fallen |
|---|---|
| today, two ways, 300 ms | 1,839 |
| four ways, 300 ms | 1,927 |
| **four ways, 450 ms** | **1,761** (−4 %) |
| four ways, 600 ms | 1,667 (−9 %) |

Over 120 s of the co-op battle: −7 %. So 600 ms is affordable if 450 fails in play.

**Shapes.** From the starting camera the own figure covers the foe's body, so only what stands above or beside the helmet tells:
- *Chop:* fist above the helmet, blade up. The study's fist over the shoulder looks like a slash.
- *From the right:* fist out at the shoulder, blade leaning out.
- *From the left:* arm across the chest, blade out on the other side.
- *Stab:* almost hidden (B-5QZSLGYWTIX552OL). Unsolved here.

**In the ranks.** The slash from the right goes up and over the comrade's head: 0 % of the blade passes through a comrade 1.0 m beside, against 72 % for the wide one (geometry, standing still). At 0.9 m it is 22 %, and in the 0.6 m press everything overlaps. Its edge leads badly at the strike (34° off); fix it in the build. **Their call.**

**Stopped.** Slashes land at the foe's flank, where the guard is. A stopped blow springs back instead of following through. The host says which; for the player's own blow the client guesses from the guard it draws, and the host corrects it.

### 4. Soldiers
- `core/battle/melee.pmr#pick` draws alike among the open ways. Today's first-open rule would give high 36 %, left 28 %, right 18 %, low 18 %; drawn, 25 % each (*trial*).
- They read blows as often as now (0.35), levies, riders and spearmen alike. Troop brains (B-BRJRCT7LUADWGP3N) change that number later.
- Stopped blows fall from 32 % to 27.5 % (*trial*).
- Spear and lance stab high and low, yet guard all four. The axe chops and slashes, no stab; nobody carries it yet.

### 5. Wire, save, tick
- **Aims:** 4 bits for swing and guard (`core/net/agent_code.pmr#AIM_BITS`), 6 in the player's message. Four fit.
- **Stopped:** a living agent's swing needs 3 bits for the eight aims allowed, so the fourth says "stopped". No more bytes.
- **Versions:** both are 11 today. Step 1 below raises the protocol (the press decides), step 3 both (aims change meaning), step 4 both (the stopped flag). The soldier-record branch wants a save number too; whoever merges second takes the next.
- **Digest:** `net:hash` is renewed when rules or content change.
- **Prediction:** as now; the client knows its weapon, so it picks as the host does.
- **Judgement:** as now, but `core/net/rewind.pmr#History` holds 5 ticks more, under 0.5 MB.
- **Tick:** 3.05 ms before, 3.03 after (*trial*, one thread, busy host). No cost seen.

### 6. Content and code
*Content:* the ways, each with a look threshold or a side; which guard stops what; what a weapon offers; lengths, chances, both guard widths; poses; keys.
*Code:* the two inputs (look, side) and the judging.
A mod can give the spear a side blow or make a guard stop two ways. It cannot add an input or a ninth way.

### 7. Order
After s-elbows. Each merges alone; each runs `mise run check`.

1. **Rules.** Side ways in the format, an even draw, way fixed at the press. The game keeps two ways. Tests: even draw; a changed release does not change the blow.
2. **Controls.** Side key, both trial switches. No effect with two ways. Test: which way a key and a look give.
3. **Four ways on.** Content, 450 ms, poses for every rig. Checks: hash renewed, save:resume, smoke, pictures.
4. **Stopped blows.** The bit and the spring-back. Test: the bit survives wire and save.
5. **No shield.** The fact, the width, the bodies, one scenario to play. Test: a blow from 45° aside is stopped with a shield and not without.
6. **Close.** Benches, the owner's play, losers deleted, a decision superseding D-PJ3KAXDGXPFP5N3U and amending D-2TVD.

## Alternatives considered
Beside those above:
- **Free until release**, as now: keeps the feint, but a blow may show its true side for only 200 ms.
- **Change freely, each change winding up anew**: honest to the foe, but the blow turns while the player only wants to dodge.
- **600 ms at once**: easier to read, slower in the hand. The second try.
- **The client works out stopped blows for everyone**: no bit, but it guesses wrong whenever guards change in flight.

## Risks & open questions
- Four ways may still be too many to read in 450 ms. The trials have no players; only the owner's play can tell.
- The low stab stays hard to see from behind.
- Stepping while guarding may pull players out of line.
- Item design's armour lengthens fights too: tune both together, by playing.
- On the sheet: picking the side, changing one's mind, stepping while guarding, no shield, the slash in the ranks.

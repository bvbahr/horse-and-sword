# Design: items, gear and troop tiers

The owner answered on drive-calls/2026-12-22g-items (2026-12-22), and this follows it. Names and numbers are examples. *Trial* marks headless battles on a scratch copy; estimates say so.

## Problem
Nothing a soldier wears counts in a fight. `core/battle/content.pmr#read_units` fixes weapon and health per troop, with no armour and no shield. The owner wants up to four real variations per troop, quality that counts, and tiers (D-6JB2OE7R4UTDWKBB).

## Approach
A troop names up to four **sets** of items, and one for a captain. At load each becomes one entry of the table the sim reads by `World.kind`; a fight never sees items.

### 1. Items and quality
Six slots: weapon, shield, head, body, cloak, horse.

| Item | States |
|---|---|
| Weapon | blow kinds (a weapon of melee.json), damage, reach, cooldown |
| Head, body, cloak | armour |
| Shield | nothing yet: a soldier has one or not |
| Horse | speed, turning, the room it takes; a soldier with one is mounted |

**Quality** is one of three grades, given where a set names the item: worn ×0.9, sound ×1, prized ×1.1. It multiplies damage or armour, nothing else. The owner: "we'll start here - maybe expand later", so a grade is a table of factors by name, and another factor is one more column.

Rejected: wear during a fight (more state per soldier); several modifiers per grade (unreadable in a crowd).

### 2. The blow
> damage × quality − all armour worn, but at least a third of the blow passes

A guard still stops a whole blow. One rule for everyone (D-FS6BUG4M7H6CJYBH), in `core/battle/sim.pmr#land`.

Example: a retainer in a mail coat (2) and an iron cap (0.5) wears 2.5 and has 120 health.
- A levy's spear, 7: 4.5 gets through. The 27th blow fells them, today the 18th.
- A lance, 18: 15.5. The 8th blow, today the 7th.

So heavy blows beat mail, with no damage types.

Rejected:
- **Armour as a percentage**: the same as more health.
- **Armour by body part now**: a blow does not know what it touched (B-OWVAOEYG3K3XGGDS). Each piece states its own, so one piece can replace the sum.
- **Weight now**: sets would no longer move alike, which touches `sim.pmr#march` and the client's prediction. The troop's speed covers its load until players choose gear (slice 5).

**Balance.** *Trial*: swordsmen in mail against 2,320 spearmen in section 3's levy sets, no players, ended by `core/battle/outcome.pmr#judge`; four seeds, sides swapped, 2 to 5 strengths each.

| Mail | Spear blows to fell a retainer | 100 retainers equal (range) |
|---|---|---|
| none, today | 18 | 94 levies (93–98) |
| 1.5 | 22 | 122 (117–128) |
| **2.5** | 27 | 178 (172–184) |
| 3 | 30 | 212 (208–217) |
| 4 | 40 | 282 (269–288) |

The owner chose 2.5: mail is worth having, numbers still win, and the household guard has room before the floor, which a spear meets at 4.7.

The whole co-op battle, retainers and riders in mail on both sides, six seeds, from the first fallen to the end: 56 s today, 59 s with 2.5, 60 s with 4.

**Grades**, one step up for a whole troop, from 178:

| Prized | 100 retainers equal |
|---|---|
| mail | 196 (188–207) |
| swords | 205 (197–210) |
| the levies' spears | 143 (just under 125 to 148) |

So a grade of armour matters little: 29 spear blows instead of 27, and none more on a levy's cap. Quality lives in weapons.

**Playing the same first.** Today's three troops get one set each, sound weapons, armour 0. *Trial*: with the armour rule in and each unit split into four equal sets, the crush ended on today's digest. `mise run net:hash` must prove it for the real change.

### 3. Troops, sets and tiers
A soldier's set is drawn from their agent number, all sets alike, as `client/faces.pmr#mix_agent_hash` draws a face but under its own tag. The function lives in core, so host and client agree.

| Levy set | Wears | Armour | Spear |
|---|---|---|---|
| hood | hood | 0 | prized |
| cap | felt cap, short cape | 0.5 | sound |
| cloak | long cloak | 1 | worn |

*Trial*: together they fight like sound spears throughout (178 against 176).

**Anything may differ within a troop**: weapon kind, shield, horse. The owner: "normally the troop has mostly homogenous equipment, but we shouldn't strictly assume it". Our own troops keep to one weapon kind, so a formation reads at a glance; that is a habit of the content, and the loader takes any mix but one, riders with footmen (below). So no code may ask a formation what its men carry:
- Reach, cooldown, blow kinds, speed and mounted come from the soldier's own entry, as `World.kind` gives them now.
- `core/battle/company.pmr#snapshot_and_aggregate` visits every man each tick: there each counts as in contact by his own reach, and the formation takes the slowest pace, players left out.
- `Formation.kind` then says only which troop it is: its name, its banner, its company profile. These read it, or one unit a troop, for all its men today and must ask the soldier: `company.pmr#step_brawl` and the formation step's radius; `world.pmr`'s spawn and `#retune` (`#applies_live` learns items); `content.pmr#Scenario.read`; `core/save/battle.pmr#get_world`; `roster.pmr#Roster.of`; in `client/served.pmr` the join's `own_unit`, `Member.unit` and `#check`; `client/units.pmr#Units.load`.
- `world.pmr#digest` gains each soldier's `kind`, once the digest has proved the game the same.
- **Riders and footmen do not mix in one troop yet**: the loader refuses it. A sword on a horse is too short for the rule that reach spans both radii, riders overlap in files of 1.0 m, and the standard has one bearer body a troop. The horse is still an item, so lifting this later changes no format.
- Health stays the troop's, so a snapshot's health step keeps its meaning.
- A mixed troop needs its shares: a set may say how many in a hundred wear it. Sets that say nothing share the rest alike.

**Without a shield** ("sometimes the combatants might not have shields"):
- *The rule and the bodies* are s-four-aims' step 5: guard with the weapon, on a front of 60° instead of 120° (the owner chose it).
- *Who*: any soldier whose set names no shield. Slice 1 reads "has a shield" from the set; the rabble of slice 2 are the first without.
- *The standard bearer* is drawn without one but guards as if with one, as today: only the client knows who bears it (`client/served.pmr#raise_standards`).
- *Losing it in a fight* is not built: one more bit per soldier.

**A tier is a troop's step, 1 to 4**, and `rises_to` names troops one step up. The owner's ladder:

| Tier | Troop | Given |
|---|---|---|
| 1 | rabble | what they own: a worn spear or a fork wielded as one, no shield, no armour |
| 2 | levy | the three sets above, with shields |
| 3 | retainer | sword, shield, mail coat and iron cap (2.5) |
| 4 | household guard | the same in prized grades and a longer coat, about 3.5 |

The riders of today are retainers on horses. The number of tiers is content: a mod may add a fifth. Fights must confirm the two new steps, by section 2's trials: a tier should be worth about 1.5 to 2 of the one below, as retainers are of levies. Rising means joining another troop between battles: new sets, same person, name, face and record. The number changes no blow.
- Tier: what a soldier is *given*.
- Experience: what they have *lived through*, kept by the person.
- Skill: what they can *do*, later a factor beside quality (B-LAUSP74POXC4JWN3).

A soldier rises when they have the experience *and* someone provides the gear (the owner: both).

**Without managing each soldier.** The owner: "we will need to provide a mechanism so that the player doesn't have to individually micromanage each and every upgrade in some smart way". So the player sets a rule for the company, once, and never picks a name:
- *A wish*: how many of each troop the company should have, such as 60 levies, 30 retainers, 10 guards. A new company starts with one that fits it.
- After a battle the game fills the wish from the top: for each free place, the most experienced soldier one step below, among those with the experience that troop asks for (content), rises, while the store holds the gear and the purse can pay.
- *A reserve* it never spends below, in gear and in silver.
- The player sees one line a troop ("9 levies became retainers; 4 more are ready, 4 mail coats short") and can take it back until the company marches. Naming one soldier by hand is possible and never needed.
- What a riser leaves behind goes back to the store and outfits the next below, so one new mail coat may move three people up.

The rule runs on the host between battles, in co-op each player's on their own company.

Rejected: tier as a bonus to health or damage (counts skill twice).

### 4. Players' fighters and captains
Same items, same rule, no bonus. **A player's fighter wears the captain's set of their troop** until slice 5, mail and an iron cap (2.5) in all, since the new captains are drawn in mail. A soldier they take over becomes the captain and wears it too: `core/battle/world.pmr#add_player`, `#hand_over` and `#release` switch the entry, and restoring a save gives the soldier each player steers the captain's entry again. `save:resume` covers a player who has taken over a soldier. From slice 5 a player fills the slots from what their company holds, and the avatar shows exactly that: the owner wants no look of its own for a captain, so the crest and the cloak in the player's colour go, and only the floating mark tells players apart.

Rejected: keeping the soldier's own set under a captain's look, which shows mail that does not count.

### 5. How gear shows
**First:** one hand-drawn body per set. `client/served.pmr#Member` already holds a body per soldier, and `content/render/units.json` would name one per set.

The kit (branch actor-looks) has **one** levy and **one** retainer; riders, bearers and captains wear mail. The other looks were studies, last at f2a1510. Slice 1 therefore owes:
- the cloak and the hood, at three distances, with the hood at the common height;
- for both: rig, idle movement, elbows, and the cuts and falls of `corpses.json`, which the studies never had;
- a levies' bearer in cloth, since theirs shows mail that does not count.

**Budget.** Near, middle and far a levy is 24/5/2 blocks and a retainer 30/5/2. The whole co-op battle near is 142,880 blocks, 152,960 with s-elbows' forearms, against 105,760 before the kit (arithmetic); sets add none. The desktop drew 111,536 in 3.75 ms p99 (L-2ZNWEEULIXXER4L7), so about 5.1 ms (estimate) of 33.3 allowed. The laptop has less room: 10.8 ms p50 of 16.7 at 1,000 soldiers.

**Later:** items carry their own blocks and the loader builds each set's body once (`client/bodies.pmr` allows 128). Rejected: assembling per soldier while drawing.

**The force bar** (`client/served.pmr#forces`) counts armour from slice 1, or it shows even sides while the one in mail wins. Health becomes health × *b* ÷ what passes of *b*, the foes' mean blow, by the rule of section 2 with its floor. 100 retainers in mail then show as 171 levies (arithmetic), against 141 without it.

### 6. Host, wire, save
At 5,040 soldiers:

| | Now | Once a soldier owns gear |
|---|---|---|
| Sim | 0 B: `kind` is a byte; 48 troops × 5 entries fit | the same, 16 entries free for players |
| Join | 0 B: the client draws the set | 2 bits each, 1,260 B once: two datagrams |
| Snapshot | 0 B | 0 B |
| Battle save | 0 B: drawn again | about 2 B each, 10 kB |

The client works out set, body, cooldown and blow kinds alone, also on taking a soldier over (`core/net/fighter.pmr#embody`).

**Older battle saves end with slice 1.** The content digest differs, so a host refuses them (`core/save/header.pmr#get`). Only a server told to accept edited content goes on; it compares unit ids (`core/save/battle.pmr`), so a save writes the troop's id, never an entry's, and today's ids stay.

**Protocol** rises by one: both ends must draw alike.

**Tick.** *Trial*, crush, one thread, 12 runs each, same battle: median 3.22 ms before, 3.29 with the rule and 12 entries, on a busy host: no clear cost. `bench:battle` must confirm it.

**soldier-record.** Gear attaches to `core/battle/muster.pmr#Person` as a troop id, and the set is drawn from the person's `appearance` seed. That branch should leave open: room in `Person` for a troop and gear, by text id; a tag per use of `appearance`; a version for the roll's own format; something per person at join. Its save version 11 is also main's; whoever merges second takes the next.

### 7. Content and mods
All in `content/battle`, so the digest covers it. Bodies stay in `content/render`.

```json
items.json    { "id": "ash_spear", "slot": "weapon", "wields": "spear", "damage": 7, "reach": 1.7, "cooldown": 0.9 }
              { "id": "mail_coat", "slot": "body", "armour": 2 }
quality.json  { "id": "worn", "factor": 0.9 }
units.json    { "id": "spearman", "tier": 2, "rises_to": ["swordsman"], "health": 100, …, "captain": [ … ],
                "sets": [ { "id": "cloak", "share": 33, "items": [ { "item": "ash_spear", "quality": "worn" }, … ] } ] }
melee.json    "armour_passes": 0.33
```

A mod adds an item as one entry, and a set that names it. Changing one by its id needs B-P4TQBTI7RUQVEN3Z; until then, an edited copy. No code names an item.

### 8. Order

| # | Slice | When |
|---|---|---|
| 1 | **Gear counts** (s-gear-counts), in two merges. *a:* items, sets, the draw, and a formation that assumes nothing of its men; the game plays as before, by its digest, and one test fights a mixed troop. *b:* quality, armour, levy sets, mail for retainers, riders and captains; the bodies of section 5; the force bar | M2, after s-four-aims |
| 2 | **Four tiers** (s-four-tiers). Rabble without shields (needs step 5 of s-four-aims), household guard; trials and a battle that shows all four | M2, after 1 |
| 3 | **Shields count**, more sets | M3 |
| 4 | **Bodies built from items** | M3 |
| 5 | **Your own gear**, with weight | M3 |
| 6 | **Rising**, on the lasting roll, by the company's wish | with campaign parties |

The owner wants 1 and 2 before the playtest that ends M2. What that costs: the playtest then judges reading and stopping blows and gear at once. So its battle has a part where players wear no armour and meet levies alone: there a missed guard costs what it does today. The gates (s-m2-gates) run after both. Slice 6 waits because a campaign party is only a strength number.

The looks of rabble and household guard are the owner's call, on a sheet, when their bodies are drawn.

**The seam with s-four-aims.** We say who has a shield; they say what a guard does. A shield's number is likely how wide it covers, their rule. Armour counts only for blows not stopped. Both change `land`; they go first.

## Alternatives considered
Beside those above, **free gear in every slot for every soldier**: 5 to 10 B each on the wire and in the save, a body per combination, and unreadable formations.

## Risks & open questions
- On 2026-12-22 the owner halved the cadence. Armour is taken off each blow, so the count of blows holds and only the time doubles; run the trials again all the same.
- The trials have no players and two ways to strike. s-four-aims also lengthens fights: tune both together, by playing.
- The force bar already flatters retainers: 141 levies per 100 today, against 94 in the trial.
- A set's quality is not visible; only its items are.
- Left open: skills, loot, trade, a second weapon (B-FHJTPXX24ELDZAWF), touch-only blows.

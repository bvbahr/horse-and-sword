# Design: items, gear and troop tiers

Names and numbers are examples. Trials ran on scratch copies of the battle content; estimates are marked.

## Problem
Soldiers of a troop differ only by looks, and nothing they wear counts in a fight. `core/battle/content.pmr#read_units` fixes weapon and health per troop, with no armour and no shield. The owner wants up to four real variations per troop, quality that counts, and tiers (D-6JB2OE7R4UTDWKBB).

## Approach
A troop names up to four **sets** of items. At load, each troop-and-set pair becomes one entry of the table the sim already reads by `World.kind`. A fight sees finished numbers, never items.

### 1. Items and quality
Five slots: weapon, shield, head, body, cloak. The horse stays the troop's.

| Item | States |
|---|---|
| Weapon | blow kinds (a weapon of melee.json), damage, reach, cooldown |
| Head, body, cloak | armour |
| Shield | nothing yet: a soldier has one or not |

**Quality** is one of three grades, given where a set names the item: worn ×0.9, sound ×1, prized ×1.1. It multiplies damage or armour, nothing else.

Rejected: wear during a fight (more state per soldier); several modifiers per grade (nobody can read them in a crowd).

### 2. The blow
> damage × quality − all armour worn, but at least a third of the blow passes

A guard that stops a blow still stops all of it. One rule serves everyone (D-FS6BUG4M7H6CJYBH), in `core/battle/sim.pmr#land`.

Example: a retainer in a mail coat (2) and an iron cap (1) wears 3.
- A levy's spear, 7: 7 − 3 = 4. The retainer has 120 health and falls at the 30th blow, today the 18th.
- A lance, 18: 15. The 8th blow, today the 7th.
- The retainer's prized sword, 9 × 1.1 = 9.9, on a levy wearing 1: 8.9. The levy (100) falls at the 12th, as today.

So mail beats light blows and heavy blows beat mail, with no damage types.

Rejected:
- **Armour as a percentage**: identical to more health, so spear and lance would meet it alike.
- **Armour by body part now**: a blow does not know what it touched (B-OWVAOEYG3K3XGGDS). Each piece states its own armour, so that change replaces the sum with one piece.
- **Weight now**: all sets of a troop would no longer move alike, which touches `sim.pmr#march` and the client's prediction. The troop's speed covers its load until players choose gear (slice 5), when armour needs a price.

**Balance.** Trial: the co-op battle, AI on both sides, today's troops, one seed, sampled every 5 s. Time runs from the first fallen until a side has lost 60 %.

| Both sides wear | Time |
|---|---|
| 0 (today) | 50 s |
| 1 | 55 s |
| 3 | 65 s |
| 5 | 80 s |

| One side wears, the other 1 | Left of 2,520 when the other breaks |
|---|---|
| 2 | 1,321 |
| 3 | 1,566 |
| 5 | 2,027 |

In armour 3, a side with 80 % of the other's number wins and one with 70 % loses, so 100 in mail are worth roughly 140 levies; in armour 5, about 200. I propose 3. One grade of weapon (10 %) does less: 1,144 left against 927.

**Playing the same first.** Today's three troops get one set each, sound weapons and armour 0: ×1 and −0 are exact. In the trial, splitting the three units into six equal ones left the end digests of the crush (1,500 ticks) and the co-op battle (3,600) unchanged. `mise run net:hash` must prove it for the real change.

### 3. Troops, sets and tiers
A soldier's set is drawn from their agent number, all sets alike, as `client/faces.pmr#mix_agent_hash` draws a face but under its own tag, so neither draw moves the other. The function lives in core, so host and client agree. The pattern repeats each battle until a lasting person brings their own seed.

| Levy set | Wears | Armour | Spear |
|---|---|---|---|
| cap | felt cap, short cape | 1 | sound, 7 |
| cloak | long cloak | 2 | worn, 6.3 |
| hood | hood | 0 | prized, 7.7 |

The sets average out, so chance favours no side much.

**Never varies in a troop:** side colour, weapon kind, shield or none, mounted or not. The loader refuses sets that break this. The tier's outline (cloth or mail) is art's rule. Health and speed are the troop's, so a snapshot's health step keeps its meaning.

**A tier is a troop's step, 1 to 3**, and `rises_to` names troops exactly one step up. Rising means joining another troop between battles: new sets, same person, name, face and record. The tier number changes no blow; the gear does.
- Tier: what a soldier is *given*.
- Experience: what they have *lived through*, kept by the person.
- Skill: what they can *do*, later a factor beside quality (B-LAUSP74POXC4JWN3).

A soldier rises when they have the experience *and* someone provides the gear.

Rejected: tier as a bonus to health or damage (counts skill twice); sets weighted by chance (no need yet).

### 4. Players' fighters and captains
Same items, same rule, no bonus. At first players fight in the set of the soldier they stand in, and a taken-over soldier keeps their own gear. Only the drawn body changes, as today, so a captain's look says rank and not armour until slice 5. Then a player fills their slots before a battle from what their company holds. After a fall they fight in the gear of the soldier they take over.

### 5. How gear shows
**First:** one hand-drawn body per set. `client/served.pmr#Member` already holds a body per soldier, and `content/render/units.json` would name one per set. The kit already has three levy and three retainer looks.

| | Near | Middle | Far |
|---|---|---|---|
| Levy looks | 23–24 blocks | 4–5 | 2 |
| Retainer looks | 25–31 | 4–6 | 2 |
| Shows | every item | head, coat, shield, weapon | side and weapon |

The fallen use the same bodies, listed in `corpses.json` under the build they have now.

**Budget.** If the whole co-op battle stood near, its blocks would rise from about 106,000 to 139,000 (arithmetic). That is the new kit's cost; the sets add none. Measured on the desktop: 111,536 near blocks, 3.75 ms p99 (L-2ZNWEEULIXXER4L7), so about 4.7 ms (estimate) of 33.3 allowed. The laptop has less room: 10.8 ms p50 of 16.7 at 1,000 soldiers. s-period-kit must measure both.

**Later:** an item carries its own blocks for each distance, and the loader builds each set's body once. The game still draws few prepared bodies (`client/bodies.pmr` allows 128). Today's looks cannot simply be cut up: cap and cloak share 14 blocks of 24, cap and hood 6.

Rejected: assembling items per soldier while drawing (new work per frame, same picture).

### 6. Host, wire, save
At 5,040 soldiers:

| | Now | Once a soldier owns gear |
|---|---|---|
| Sim | 0 B: `kind` is a byte; 64 troops × 4 sets fit | the same |
| Join | 0 B: the client draws the set | 2 bits each, 1,260 B once |
| Snapshot | 0 B | 0 B |
| Battle save | 0 B: drawn again | about 2 B each, 10 kB |
| Players' own gear | – | about 80 B for eight |

The client works out set, body, cooldown and blow kinds alone, also when it takes a soldier over (`core/net/fighter.pmr#embody`). The 1,260 B pass one datagram, so the join must then be split. Players' own gear needs free entries: cap troops at 60.

**Versions.** The content digest changes. The protocol rises by one, since both ends must draw alike. The battle save's layout stays.

**Tick (estimate).** One lookup, subtraction and comparison per blow. If all 5,040 struck every 0.7 s that is 240 blows a tick: a few microseconds of the 8 ms allowed. The table grows from 3 to about 12 entries. `bench:battle` must confirm it.

**soldier-record.** Gear attaches to `core/battle/muster.pmr#Person` as a troop id, and the set is drawn from the person's `appearance` seed instead of the agent number. That branch should leave open:
- room in `Person` for a troop and, later, gear, both by text id and never by index;
- `appearance` as a seed that each use draws from under its own tag;
- a version for the lasting roll's own format;
- sending clients something per person at join.

Its save version 11 collides with main's 11; whoever merges second takes the next.

### 7. Content and mods
All in `content/battle`, so the digest covers it. Bodies stay in `content/render`.

```json
items.json    { "id": "ash_spear", "slot": "weapon", "wields": "spear", "damage": 7, "reach": 1.7, "cooldown": 0.9 }
              { "id": "mail_coat", "slot": "body", "armour": 2 }
quality.json  { "id": "worn", "factor": 0.9 }
units.json    { "id": "levy", "tier": 1, "rises_to": ["retainer"], "health": 100, "max_speed": 3.2, …,
                "sets": [ { "id": "cloak", "items": [
                  { "item": "ash_spear", "quality": "worn" },
                  { "item": "long_cloak", "quality": "sound" }, … ] } ] }
melee.json    "armour_passes": 0.33
```

A mod adds an item as one entry, and a set that names it. To change one it states the id and the new values, which needs B-P4TQBTI7RUQVEN3Z; until then a mod is an edited copy. No code names an item, so later effects, magic included, can hang on one.

### 8. Order

| # | Slice | Milestone |
|---|---|---|
| 1 | **Gear counts.** Items, quality, armour; three levy sets and mail retainers. First commit plays the same, then the values change | M2, after s-four-aims and s-period-kit |
| 2 | **Shields count.** Troops without one; the shield's number | M3 |
| 3 | **Third tier**, and sets for riders | M3 |
| 4 | **Bodies built from items** | M3 |
| 5 | **Your own gear**, with weight | M3 |
| 6 | **Rising**, on the lasting roll | with campaign parties |

Slice 6 waits because a campaign party is only a strength number today.

**The seam with s-four-aims.** Its design is not written yet (TODO on 2026-12-22). We meet at two points. Each entry says whether it has a shield, and they decide what a guard does without one. Items name a weapon of melee.json, and they decide which blows it offers. A shield's likely number is how wide an arc it covers, 120° today for everyone. Both change `land`, so they go first.

## Alternatives considered
Most stand where they arise. Also **free gear in every slot for every soldier.** It needs 5 to 10 B each on the wire and in the save and a body per combination, and nobody could read a formation.

## Risks & open questions
- Longer fights: 65 s against 50 s if both sides wear mail. s-four-aims changes the length too, so tune them together, by playing.
- The trial has no players, one seed, and one armour value per side; it did not run mixed sets.
- Small numbers are sharp: one point of armour is a seventh of a spear's blow.
- A set's quality is not visible; only its items are.
- Left open, not built: skills, loot, trade, a second weapon (B-FHJTPXX24ELDZAWF), touch-only blows.

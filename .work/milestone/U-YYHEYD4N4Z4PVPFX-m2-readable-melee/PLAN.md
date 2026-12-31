# Plan

## Steps
The owner set M2's scope on drive-calls/2026-12-20h-after-m1: the art, the camera and the melee rework; charge, the orders menu, ranged weapons and guard countermeasures are M3 candidates. On 2026-12-22 they added gear and troop tiers. Slices are created as they start.

| # | Slice | Purpose | Needs | Group |
|---|---|---|---|---|
| 1 | s-art-merge | origin/art-style-sketches merged into main: gritty_lowfi as the renderer, flat ground (relief_scale 0) while the sim is flat, M1's marks, telegraph and card drawn in it, render gate on gpc21 and turd1 (B-N5THL6FE6AJ4QXBA) | M1 closed | A |
| 2 | s-free-look | free mouse look, first and third person, ground orders in both (B-KVL6L6OOC7KQ6LUW) | — | A |
| 2b | s-spectate | after the avatar falls, the player chooses to take over a soldier or to watch the battle from a free camera (WASD, Space up, C down); asked on drive-calls/2026-12-20j-free-look | 2 | A |
| 3 | s-banners-avatars | a banner per formation from the heraldry studies, avatars that look different | 1 | B |
| 4 | s-blow-poses | wind-ups, chops, thrusts and raised shields drawn on the bodies, from the melee state the sim already keeps | 1 | B |
| 5 | s-chop-thrust | melee content and rules to chop and thrust, 300 ms wind-up, aiming by the view's pitch, guards that drop, soldiers reading guards; bars and plates removed (B-JCYXGGWCA23QXQ27) | 2, 4 | C |
| 5b | s-gore | a first stab at full graphic violence: blood particles, decals and stains, dismemberment by the killing blow, and a per-player switch that turns all of it off (B-7HV4PI3VTGALB2GG, D-PVTOV3P2MKUUD6FJ); added by the owner 2026-12-20 | 5 | C |
| 5c | s-period-kit | the soldiers wear the kit of around 830 (D-3VOD47REEAKK7P5Z); before the gates, since the kit adds blocks; from the owner's answers of 2026-12-22 | 5b | C |
| 5d | s-elbows | arms that bend at the elbow on every body that fights; from the owner's answers of 2026-12-22 (drive-calls/2026-12-22e-elbows) | 5c | C |
| 5e | s-four-aims | a sword also strikes from the right and the left, each with a guard, with or without a shield; designed first; from the same answers, and before the playtest that judges reading and stopping blows | 5d | C |
| 5f | s-gear-counts | soldiers wear and wield items, whose quality and armour count in a blow; the soldiers of a troop differ by their gear; from the owner's answers of 2026-12-22 (drive-calls/2026-12-22g-items), who wants it before the playtest | 5e | C |
| 5g | s-four-tiers | rabble, levies, retainers and household guards; from the same answers | 5f | C |
| 5h | s-weapon-lengths | a blow counts as far as its weapon is drawn, and soldiers fight at their weapon's length instead of chest to chest (B-JD6DGF6WOHYWYBYL); from the owner's answers of 2026-12-23 and 2026-12-25 (drive-calls/2026-12-25d-own-eyes) | 5g, 5i, 5j | C |
| 5i | s-bearers-fight | a standard bearer is seen striking and guarding, the standard in his shield hand and a weapon in the other (B-NX6T3CDVX47DO4ZX); from the same answers | 5g | C |
| 5j | s-own-arms | first person shows the player's own arms, weapon and shield, posed as for everyone (B-WCFVO3F2RVRYJ6GW); from the owner's answers of 2026-12-21 (drive-calls/2026-12-21a-chop-thrust), and before the playtest, where a player may fight in first person | 5e | C |
| 5k | s-body-turns | the chest turns with every blow and a little behind a guarding shield; from the owner's answers of 2026-12-25 (drive-calls/2026-12-25m-turning-body), who has the playtest wait for it | 5e | C |
| 5l | s-contact-shapes | weapon, shield, body, and horse contact shapes and proven exact contact geometry in core battle rules (`forms.pmr`, `contact.pmr`), hashed into `Content.digest`, without changing verdicts yet (step 1 of D-ENMXGY6ZVKDLQPSP; also serves weapon lengths' reach check) | 5e | C |
| 5m | s-contact-hits | blows decided by what the drawn weapon physically touches (shields, any weapon, comrades, starting-inside blocks; soldiers choose only overhead chop/thrust in cramped conditions; player rewind and save updates; D-ENMXGY6ZVKDLQPSP) | 5h, 5k, 5l | C |
| 5n | s-body-reactions | bodies react to hits and stopped blows (flinching, shield give) before the playtest, sound later (B-VIBGCA6F5CZFJUB4; owner answer react-first: bodies-first on drive-calls/2026-12-26g-spear-and-blow) | 5e, 5k | C |
| 6 | s-m2-gates | M0's and M1's gates on the new renderer, melee, gore, kit, elbows, gear, contact hits, and body reactions; what the troops are worth against each other is reported, not held to a band (the owner, 2026-12-26) | 3, 5, 5b to 5n | C |
| 7 | s-playtest-2 | the owner's LAN playtest: reading and stopping blows, and whether a big battle's length is right (102 s from the first fallen on 2026-12-25 by `mise run bench:trials pace-coop`, about 120 s if the weapons' lengths come in, where the owner was told a minute); each player fits the look and the flick to their mouse on the options screen first, and all play one build (D-GRVDG3CFSUYPW372) | 6 | last |

## Verification
Criterion 1 by slices 1 and 6; 2 by 3; 3 by 2; 4 by 4, 5 and 5e; 5 by 6; 6 by 7.

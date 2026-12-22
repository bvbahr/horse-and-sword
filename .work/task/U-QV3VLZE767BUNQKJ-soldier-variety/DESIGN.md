# Design

## Problem
Every ordinary soldier of a troop type wears the same kit; only faces, shield marks and a shade of up to 14 % (content/render/render.json, `tint_variation`) differ. The owner wants levies to differ a little and retainers to look alike, in looks only.

## Approach
Three things decide what a soldier looks like, and each has its own job:

| Decides | What it sets | Who shares it |
|---|---|---|
| Troop type | weapon, armour, the shape of the head seen from behind (cloth or pointed steel), the round shield and how much of the side's colour shows | everyone of the type |
| Means: what the person could afford to come in | for a levy: undyed tunic, felt cap and short cape, or dyed tunic, bare head, long cloak with a brooch and a striped shield. For a retainer: nothing, their lord armed them all alike | those of the same means |
| Person | face, hair, how light or dark all their colours are | nobody |

What a player must read in a fight, whose side and which weapon, therefore never varies within a troop type.

- **Content.** In units.json a unit's `standing` becomes a list of kinds, each with a share: `[{ "kind": "levy_cap", "share": 2 }, { "kind": "levy_cloak", "share": 1 }]`. A unit with one kind, as the retainers and riders, lists one. Each kind is checked as the one is today: it strikes its weapon's blows and corpses.json lays it down.
- **Drawing the lot.** client/served.pmr gives each member of the roster its `standing` kind once, when the battle is joined. It is drawn there by share from the soldier's number, so every client with the same content draws the same without a word on the wire, and nothing is saved. The number says nothing of the battle, so until people last, an army starts every battle in the same clothes in the same places. The draw is apart from the face's, so a change of shares gives no one a new face.
- **The lasting person.** Once a soldier has an appearance seed that lasts from battle to battle (U-B4RIGQINFMGKONCQ), the draw takes that seed in place of the number, and the same person comes back in the same clothes. The seed has to reach the clients, which that slice still has open.
- **Changes on the way.** A soldier who takes up the standard or is taken over by a player changes into the bearer's or the captain's body as today; a bearer who falls lies in their own clothes.
- **Bodies.** The second levy exists as look_period_levy_cloak at aff60d3. It shares the levy's rig and idle movement, and will share its corpse build once corpses.json names it.

## Alternatives considered
- Parts put together per soldier (a hat, a cape and a shield, each drawn apart): many more looks from few parts, but a new way to build bodies, detail tiers and corpses. Worth it when gear is picked up and worn, not for two sorts of levy.
- The look drawn from the slot in the formation: each soldier keeps to their own slot today, so it would hold through a battle, but clothes would then belong to a place and not to a person, and a front of cloaks shows only caps from behind.
- The host picks and sends the look: words on the wire and in the save for something every client can work out.

## Risks & open questions
- Blocks are counted per member from the body it stands in (client/served.pmr), and the cloaked levy has 23 against 24, so no budget grows.
- Chance makes clumps of the same sort. That looks natural in the study's shots, whose order was made by hand; to be looked at in a real formation.
- The owner's: how many sorts, whether the better-off stand in front, and whether to build it before the lasting person is there.

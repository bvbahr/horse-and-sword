# Design

Read at 453f1ea3. "Verified" means read in the code at that commit. "Estimate" means nobody has built or measured it.

## Problem
A player's character has no gear. In a campaign battle the fighter wears what the captain of the troop they lead wears:
`core/battle/world.pmr#arm` gives every steered body `troop.captain`. Which troop that is follows from the order of the
company's stacks (`core/campaign_world/battle_spec.pmr#build_campaign_battle_spec`), so nobody chooses it. Weapons, mail and
horses do not exist in the campaign: spoils are "Salvaged Arms", which can only be sold. From rags to riches cannot be
played, and which weapon a character practises is an accident.

## Approach

**A piece of gear is a good that can be worn.** `GoodSpec` gets an optional `gear`: an item of `content/battle/items.json` and
a grade of `quality.json`. The pack lists only the pieces that exist: "worn arming sword", "arming sword". Weight, price,
stock, the cart's limit, buying, selling, spoils, save and digest are there for goods already (verified: `holdings.pmr`,
`trade.pmr`, `actions.pmr`, `encounter.pmr#apply_combat_outcome`). The pack's loader refuses an item or a grade the battle
does not have, as it does for battle skills, and a piece no fighter on foot could wear: a grade on a shield or on a garment
without armour, a lance. It asks the same function as a kit does ("What a kit may be"). The grade may be left out. A gear good has no daily need and no yield, so the morning's trade passes over
it after a few tests in each place, with no search for a supplier; nothing is reckoned per person.
- About 18 goods in the Vale beside today's 8 (estimate). The loader takes 32 at most, and `take_all_loot` has room for 32.
- A place names only the goods it has, and so do its yields and a party's first cargo. Today `load.pmr#read_good_ints` wants every good in every place, which would be 18 lines
  of nought more for each.

**The company's store** (question `store`). Gear in the cart belongs to the company (`OwnerKind.Party`), so that both players see
and use the same store. Today everything a player buys or takes is that player's own (verified: `actions.pmr#trade_buy_good`,
`take_loot_good`); for grain and the like that stays. One function says who the owner of a bought, a taken or a first good is; the company's first cargo
belongs to its leader as a person today (`world_create.pmr`). The buyer
pays, and the seller gets the silver. The rules on a party's own goods act only on carters and on beaten parties that come
back, not on the players' company (verified: `arrivals.pmr`, `upkeep.pmr`). Raiders who demand cargo ask only for goods that
a person owns (`encounter.pmr`, `YieldCargo`), so they do not get at the store. That is accepted for now.

**What a person wears** is a list of gear goods on `PersonState`, one a slot, empty for everybody the pack does not dress. A worn
piece is out of the store and out of the cart. Two commands: `Wear(good)` and `TakeOff(good)`; the item says which slot. The
piece worn there before goes back into the store. The weapon can be changed but not laid down, so nobody goes to battle with
bare hands. `world_total_good` counts worn pieces too, so the test that no good is made or lost still holds.
- Each player dresses only their own character. The host applies commands one after another, so when two want the same sword
  the first gets it and the other is told that it is gone.
- Refused in a battle, an encounter or an open aftermath, as every other command of this kind is (`host.pmr#apply_command`).
  After the aftermath closes, on the road as well as in a place, it is free.
- Taking off a piece the cart has no room for is refused, with the same check as buying, and so is wearing a light piece in
  place of a heavy one: what counts is the difference.
- `Wear` puts the whole kit before the rules, body included, and refuses with the reason. A kit that only the battle refused would
  leave both players unable to fight at all (`host.pmr#start_live_battle_prepare`).
- The loader refuses a player's character without a weapon. A seat with nobody has no own kit and wears its troop's.

**First cut, second cut.**
- First day: the players' characters wear rags, stated in `society.json` of each pack: a hay fork or a worn spear, a headcloth.
- Won: `loot_drops` of a troop name the pieces its men carry, mostly in the grade "worn". Salvage stays as scrap to sell.
- Bought: poor pieces in a few places of the Vale, good ones in Marchgate. Only places outside the land restock
  (`trade.pmr`, one `trade_unit` a day up to eight), so what a village sells is gone when it is bought.
- Lost: nothing (question `loss`).
- Later: gear for the store as the condition for men to rise (D-KFSHJL3IKMMU7E5P), repair, smiths, prized pieces with a name.
Ordinary soldiers go on wearing the sets of their troop. The campaign's own reckoning of a fight does not look at gear.

**One fighter, one entry of their own.** The battle reads one byte per soldier, `World.kind`, as a place in the table of units
(D-O5POPJ36FLPMY5D7). An own kit becomes one more entry at the end of that table, at most 8 for the 8 seats; 22 of 256 are
used. It names a body by group and member, as the skill assignments do, and belongs to the *body*, not to who steers it.
- `World.spawn` takes health, kind and ammunition from the troop today, and `arm` leaves health alone. Spawn asks for the own entry
  too, or a fighter in a poor group starts out hurt.
- `World.arm` asks first whether the agent has an entry of its own. It is "the one place that asks which of them it is"
  and runs when a player joins, falls, takes over, leaves or comes back, when a standard changes hands, and when a save is
  read (`core/save/battle.pmr`). So the character keeps their gear when the player drops out; a soldier taken over wears
  the captain's kit as today; the save holds nothing new.
- `core/net/roster.pmr#Cast.entry` is the client's half of the same rule, and everything drawn asks it. The client builds the
  battle from the same content, so no message changes. A test compares both halves for every agent through all those events.
- The body numbers (health, radius, pace) of such an entry stand once in `units.json` as `fighter`, since today they change
  with the troop that happens to be led (rabble 100 and 1.6 m/s, swordsmen 120 and 1.8). First values: the swordsman's.
- A body with a kit of its own never becomes the bearer; `world.pmr#nearest_the_middle` passes it over.
- `troop.captain` is read by about a dozen functions in `core` and `client` (listed in PLAN.md, step 2). `forms.pmr#Forms.load` and
  `core/shapes/units.pmr#Units.read` say that every entry belongs to a troop; they learn the own ones. In
  `BattleResult.capture` such a fighter is not a captain any more; that is used only to count the foe's fallen.

**On main it is a scenario's `own_kits`**, a list of group, member and picks beside the skill assignments. So main has a use and
tests of its own for it: any bout can put a fighter in any kit. **On the campaign line** `BattleSeatSpec` carries the worn goods,
and `BuiltBattle.build` turns them into the same list. The host and every client build from one spec and compare the digest, so
a difference is found before the battle.

**What a kit may be.** The pure part of `Kit.read_kit` is split off, so that picks from a file and from a person pass the same
rules: one garment a slot, no shield with a two-handed weapon. Beyond that, for an own kit:
- one melee weapon exactly. No bow, quiver, axe or two-handed item is in the content, so nothing is taken from anybody. Several
  weapons are B-FHJTPXX24ELDZAWF: a second choice in the battle, and ammunition for each soldier.
- on foot (question `horse`). The simulation is ready for a man on foot among riders: every question about a horse asks the
  soldier's own entry (verified: `sim.pmr`). A rider in a foot formation led by the AI has never been tried. Today groups go
  to players in the order of the company's stacks, and one is split only while there are fewer groups than players
  (`battle_spec.pmr#build_campaign_battle_spec`). So with one kind of foot soldier and riders the second player would lead the
  riders on foot, and the riders would keep to that player's pace. Foot groups are therefore split until every player has one,
  before a group of riders is given to anybody. With fewer men on foot than players the rest lead riders, on foot themselves.
- `kit_matches_layout`, the bearer's one-handed weapon and the charge's reach stay rules for a troop's sets and captain. They
  exist because a formation's drill counts on them; one fighter breaks none of them. The check that a weapon's reach fits the
  drawn body (`reach.pmr#check_weapon_reaches`) applies to own kits too.
- Putting on a two-handed weapon will take the shield off, when there is one.

**How it shows.** A body has to exist for a kit, and not only for the eye: the fight takes its contact geometry from the drawn
body (`forms.pmr`, D-ENMXGY6ZVKDLQPSP). Ten foot mixes have one (verified, in `content/render/units.json`): fork with a cloth or straw
hat, spear with a cloth, spear and shield in four dresses, sword and mail with and without shield, sword and long mail.
- *Least way*: offer only those ten. Only four pairs of them differ in one piece, so a player would change outfits, not gear,
  and `Wear` and `TakeOff` would not do: it needs a command and a page for whole outfits.
- *Full way*: a body put together from parts. All foot bodies share one skeleton, and most of the work is there already: of
  355 blocks in the near tier of the 13 foot bodies that are no bearers, 156 are distinct, 34 of 70 and 17 of 39 in the
  others (measured). Heads, cloaks, shield and weapons are whole and sit in the same place in every body. Only the arms depend
  on two things, garment and hold: of 3 garments × 4 holds six exist, six are new. `dev/fit_arms` fits arms to a hold; the
  poses for those holds exist. Then every mix of 4 weapons, shield or none, 6 heads or none, 2 mails or none and 2 cloaks or
  none can be worn: 504 (estimate that nothing else is missing).
- The parts are put together when a battle is loaded, one body for each own kit, into a copy of the body list that the
  battle's stages use. Rigs, corpses, faces and contact forms are built on the processor for each battle already (verified:
  `campaign_client/battle_mode.pmr#step_prep_cpu_stage`, `forms.pmr#Forms.load`), and the renderer keeps nothing per body. Rig,
  corpse and face are listed by body name today; a body from parts takes them from its weapon, shield and garment.
- The authored bodies of the troops are written from the same parts, so there is one source and not two.
- The crest and the coloured cloak of a captain go from these avatars; only the mark tells whose it is (D-POAL7IKML5WCRJDP).
I recommend the full way (question `mixes`), built after the mechanism, which can be tested with the ten.

**Weight stays out.** Weight in battle touches `sim.pmr#march` and the client's prediction (`core/net/predict.pmr`), and with one
kind of body it only makes mail worse, which has a price already. In the campaign the cart counts what is in the store.

**The screen.** A page of its own, `UiModal.Gear`, beside Ledger and Help (`campaign_client/palette.pmr`). Left: the six slots
with what is worn. Right: the store's pieces for the chosen slot, with the difference in damage, reach, pace of blows and armour,
and for a weapon the character's rank with its kind. Below: what the other player wears, to read only. Market and spoils
list gear under a heading of its own.
- Told to a company's own seats: the store, and what each of its characters wears, in the rows that carry their skills
  (`rows.pmr`). Nobody else is told. In a battle every client knows it from the spec.

**Versions.** The campaign's `SAVE_VERSION` and `NET_VERSION` go up; older ones are refused. The state digest gets the worn goods.
The battle's save and handshake keep their form; their content digest changes.

## Alternatives considered
- A table of gear apart from goods. Rejected: prices, stock, spoils, save, rows and trade a second time.
- Worn pieces as a reserved part of a lot. Rejected: cargo demands, sale and spoils all have to know about it, and a person who
  leaves the company would leave their coat in its cart.
- A gear state per soldier in the battle. Rejected for now: it is what B-FHJTPXX24ELDZAWF needs, and one entry per fighter
  needs no change to the fight at all.
- One troop per player with the kit as its captain. Rejected: the kit would follow the steering and not the body, and
  every rule for troops would apply to one man.
- A body for each mix drawn by hand. Rejected: 504, and each new item would double some of them.
- Everything on the campaign line. Rejected: that line never goes back to main, so the battle would exist twice.

## Risks & open questions
- The owner's questions are on the sheet named in STATE.md: `store`, `mixes`, `horse`, `loss`, `source`.
- Parts may leave blocks hidden or let them stick through (L-5AGFVCRS7SXJSWWK). Every one of the 504 mixes is checked by the ray
  test in a tool, not by eye; the pictures of about 20 go to the owner.
- `Forms.load` reads the files and bakes the bodies again for every battle. A new body bakes anew; two players make two. To be
  measured on deb38.lan before the step lands; the room in memory is there (5.7 of 16 MiB).
- More goods make each place's morning longer: 1,000 places × 18 goods. A few tests and a price each, no search (estimate:
  small). `stress-big 1000 5000 10` decides, because the bench's land takes the pack's goods.
- How fast rags turn into mail is values: prices, spoils, restocking. The step for them plays ten seeded campaigns by script and
  writes down the day of the first sword and the first mail.
- The skills slice adds weapon ranks, tallies and starting scores to the same files (`BattleSpec`, save, rows,
  `panels.pmr`). The campaign steps here start when it is merged into `campaign-spike`.
- Main and the campaign line differ in `core/battle/content.pmr`: `BaseContent` and `build_battle` exist only on the latter.
  Main's change is kept in functions of its own, and the merge is a step with its own tests.

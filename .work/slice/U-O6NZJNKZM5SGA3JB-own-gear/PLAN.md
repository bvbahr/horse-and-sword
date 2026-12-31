# Plan

Two lines of work. **Main** gets what a battle needs to know about one fighter's own kit; **campaign** gets goods, wearing and the
screen. `campaign-spike` takes main in by merges and never goes back, so no step has files of both.

- Main steps: a branch `own-gear-battle` cut from `main`, landed with `mise run land` after each step.
- Campaign steps: this branch, `own-gear`, after U-QR225ZH2H6TNE3D3 is merged into `campaign-spike`. They share `BattleSpec`,
  the save, the digest, `rows.pmr` and `panels.pmr` with it. The lead of U-KP5QYBLBPWI2HXXB is asked before step 4, before `panels.pmr`,
  `core/campaign_net/{rows,view}.pmr` and the merge back.

No step waits for all the owner's answers. Steps 1, 2 and 4 hold with any of them. `mixes` decides whether step 3 is built
and is needed before step 5 as well, since only whole outfits can be changed among the ten. `store` is needed before step 5, `source` and `loss` before step 8 (an answer other than "nothing" to `loss` adds a rule to
step 6), and "in this slice" to `horse` adds a step after 7.

## Steps
- [ ] 0. The owner's answers; design and plan reviewed by an independent Claude.
- [ ] 1. **Main.** Picks to a kit, as a function without a file: split it off `core/battle/content.pmr#Kit.read_kit`; items and
      grades stay with the content. Nothing changes in play.
      Test: the digest of every shipped scenario is the same as before; every refusal of `Kit.read_kit` has its test on picks.
      Needs: nothing.
- [ ] 2. **Main.** Own entries: `own_kits` in a scenario, `fighter` in `units.json`, entries after the bearers, `World.spawn`
      (health, kind, ammunition), `World.arm`, `Cast.entry`, `nearest_the_middle`. The other readers of `troop.captain`: `forms.pmr#Forms.load`, `shapes/units.pmr#Units.read`,
      `client/units.pmr#load`, `reach.pmr#check_weapon_reaches`, `save/battle.pmr` (the bound on pace, the layout of weapons),
      `serve.pmr#BattleResult.capture`, `ai.pmr#Commander.make`, `content.pmr` (the checks of a scenario, and the one of a
      weapon's reach against the widest body, which goes over troops only), `client/served.pmr` (the mask of bows, `Member`),
      `client/observer.pmr` (the outfit it draws, and its corpses), `world.pmr#retune` (another number of own kits, a changed
      `fighter`). The body is the standing one of a set or a captain with the same items; a kit without one is refused, by name.
      Test: host and client agree on the entry of every agent through joining, falling, taking over, leaving, rejoining and
      a save read back; an AI-led fighter keeps their kit and never bears the standard; a
      fighter in a rabble starts with the fighter's whole health; two seats in one group; a new scenario
      in which a levy's captain fights with sword and shield, seen in a picture.
      Needs: 1.
- [ ] 3. **Main.** Bodies from parts (if `mixes` is "any"). Each lands by itself.
      - [ ] 3a. Parts for each item, and the foot troops' bodies written from them. Rig, corpse and face follow from weapon, shield
            and garment. Test: each assembled body has the same blocks as the authored one it replaces, which then goes.
      - [ ] 3b. The six arm sets that are missing (`dev/fit_arms`) and a cudgel without a standard. Test: a tool puts together all 504
            mixes and checks hidden blocks by rays, the reach of the weapon, the limit of blocks and that a corpse and a face exist.
      - [ ] 3c. An own kit takes its body from parts, on the host and in the client; the refusal of step 2 goes. Crest and
            coloured cloak go from these avatars. Test: a bout with 8 seats in 8 mixes; time and memory of loading a
            battle on deb38.lan, against step 2; about 20 pictures for the owner.
      Needs: 2. May run beside 4 to 6.
- [ ] 4. **Campaign.** Merge main into `campaign-spike`, and that into this branch. `BaseContent` keeps items, grades and the
      table of units with the outfits and the `fighter`, since `Wear` has to ask what the battle will ask: one public function gives an
      entry with its body for a kit, or the reason there is none (rules, body, reach, drawn reach). `build_battle` takes `own_kits` and
      hashes them with the scenario; `validate_dynamic_scenario` checks group, member and the limit of 8, which today only the reader
      of a file does.
      Test: a battle built from a file and the same one built by `build_battle` have equal entries; each kit the battle
      refuses is refused by that function, for the same reason; `mise run check`.
      Needs: 2, and the skills slice merged.
- [ ] 5. **Campaign.** Gear as goods: `gear` on a good, a place lists only what it has, the company's store, `worn` on a person,
      `Wear` and `TakeOff`, `society.json`, save, state digest, the rows to the company's seats. Few goods, in both packs.
      Test: a pack is refused that names an unknown item or grade, a piece no fighter on foot can wear, or a player's character
      without a weapon; `Wear` refuses every kit the battle would, and says why; a change that overloads the cart is refused; no good is made or lost over random buying, wearing, selling and
      spoils; two seats want one sword; refused in battle, encounter and aftermath; the store reaches no seat outside the
      company; save, resume and rejoin give the same digest and the same view.
      Needs: 4.
- [ ] 6. **Campaign.** Into the battle: worn goods in `BattleSeatSpec` and over its wire, `own_kits` in `BuiltBattle.build`,
      foot groups split until every player has one before riders are given out. The rank by the weapon in the hand is there from the
      skills slice.
      Test: a spec through its wire form builds the same digest; the seat's body has the worn weapon's damage and the armour of
      all pieces; only seat 1 connected; two players, one kind of foot soldier and riders: both
      lead men on foot; one man on foot, riders and two players: the battle is still fought; a character who leaves and comes back in the same battle; a change of weapon between
      two battles moves the practice to the other kind.
      Needs: 5.
- [ ] 7. **Campaign.** The Gear page, gear under its own heading in market and spoils, the lines in the chronicle, Help.
      Test: `ui_test.pmr` for both seats, a full store, an empty one, a button that is refused and says why; pictures for the
      owner in both packs.
      Needs: 6; 3c too, if `mixes` is "any": until then the page would offer pieces that the battle refuses.
- [ ] 8. **Campaign.** Values: goods, prices, spoils, restocking, first rags. Ten seeded campaigns by script, with the day of the first
      sword and of the first mail kept in the evidence.
      Test: a company in rags gets through its first days (the same script as step 8 of the skills slice). The share
      of the foes' health that a seat takes is measured again, in rags and in mail, and `foe_work` set anew: the skills slice sets it
      with characters in their captain's kit.
      Needs: 6.
- [ ] 9. Budgets on deb38.lan (`stress-big 1000 5000 10`, `bench-net --verify`), independent review of the whole, merge into
      `campaign-spike` with its lead's yes, the owner's playtest sheet: is choosing gear worth the trouble, are health and pace
      of the fighter right, how fast do rags end.
      Needs: all.

## Children
Each step from 1 on becomes a task under this slice when it starts, with a coder and a reviewer who is not that coder.
One coder at a time on each of the two lines.

## Verification
- Main steps: `mise run check` on the merged code before landing. The battle's times on deb38.lan before and after steps 2 and 3c.
- Campaign steps: `mise run check` on this branch with `campaign-spike` merged in. Also on `vale_alt`, which has one player.
- What a player reads (page, refusals, Help) is shown to the owner as pictures on a dert sheet.

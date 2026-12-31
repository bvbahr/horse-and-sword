# Design

## Problem
A character in the campaign has six skills that were written down once and never change. The one called melee makes the
company count as stronger when a fight is worked out without a battle, and does nothing when the player goes into the
battle themself: the scenario a campaign battle is built from names no people (`core/campaign_world/battle_spec.pmr`
builds it with an empty skill fixture). The battle has a skill model of its own that only the development bouts use. So
neither what a character knows nor what a player does has any lasting effect on the other.

## Approach

**One list of skills, owned by the pack.** The campaign pack's list stays the only list of what a person can do. An entry
may name the battle skill it stands for (`"battle_skill": "one_handed"` on Melee in the Vale, on Blades in Salt Reach). The
loader reads the battle's skill rules together with the pack and refuses a name they do not have, and a pack in which a
battle skill is named by no skill or by two: without that a pack that forgot the name would send everybody into battle with
nought. Those rules become part of the content digest that saves and clients are checked against, since a score now means
nothing without them.

**A score is a score.** The cap of 100 goes (`holdings.pmr#applied_skill`, `SkillSpec.cap`, the help pages of both packs,
the bench's made land), and so does `skill_factors`, a fixed multiplier for each person and skill, which is a talent by
another name (D-UDVIVHE7ZSLQRODQ); its values are multiplied into the authored scores. Two places use the cap as the largest
there can be. The search for witnesses (`chronicle.pmr`) gets the highest Scouting anyone has, kept as a value of the world
set when a world is made or loaded and renewed when a score rises, never by a scan of all people. The loader
(`load.pmr`) works out from the cap of Command the most a company could ever carry and refuses a pack that goes past the
limit; that becomes a check at recruiting, in `recruit_troop` and `recruit_company_bundle`, which refuse a company larger
than its leader's Command allows already.

**Weapon familiarity** (the second half of D-NI7THLLXTDZ7TRCR), from the start, as the owner answered. For each kind of
weapon the battle knows, a person has the practice they have had with it, in the same units of work that raise a score. The
rank is worked out from it and never kept: the highest one whose bar the practice has passed. The pack sets the bars
(`weapon_ranks` in `vocab.json`, one for each rank it wants people to reach, rising in practice and in factor); below the
first a person has the battle's `default_rank`. The ranks and their factors stay in `content/battle/skills.json`. The factor
steps at a rank, since the battle's rule does; whether it should slide is asked on the playtest sheet.
- Both packs leave Master without a bar, so nobody reaches it yet: it asks for success at a truly difficult task besides
  practice (D-4PMENRWYLJW5WRWO), and what counts as difficult is not decided. Backlog.
- The practice is empty for a person who never fought, and costs nothing for the thousands who do not.
- Nobody starts with any, and the pack has no field for it. The campaign's own reckoning of a party's power goes on using
  the plain score, as nobody holds a weapon there.

**One function raises a score**, and nothing else does. It takes a person, a skill, an amount of work and its cause:

    step = work * rate * (half / (half + score))^2

`rate`, `half` and what each kind of work is worth are values of the pack. The steps shrink for ever and never reach nought,
so 100 is only a place where they have become small. A score may start at 1,000 at most, and a save, a row and a battle
refuse one above `SCORE_MOST`, 5,000. Play cannot get there, because the loader bounds `rate` and `half` and the code bounds
the work that one battle may count (`growth.pmr`). Everybody learns at the same rate, and no random number is drawn. The
function also keeps the last cause, and renews what is kept from a skill: the caches of the party the person leads or rides
with (`encounter.pmr#refresh_party_caches`) and the highest Scouting. Loading a save renews those anyway, so growth that did
not would make a resumed campaign differ from one that never stopped.

**The client hears of it in the same step.** Today a client reads skills from the pack, and its picture is tested against
the host's on the ground that skills never change. A row for the scores of a company's own people comes with the function
that changes them. It goes only to the seats of that company. Reference goes on showing the pack's starting values for
people outside it.

**Into the battle.** The host puts battle seat b to the b-th connected player, so the builder is given those players' people
and not a count; a seat may have nobody, and is then neutral. `BattleSpec` carries for each battle seat the person's index, their battle scores and their ranks, and
`BuiltBattle.build` makes the fixture, with the person's rank for each kind of weapon, and one assignment for each seat out of it: the first man of the seat's group, the body
the player starts in. Everybody else stays neutral, the leader of the other side too, until soldiers get names: that leader
learns nothing yet and has no body of their own in the battle. Host and clients build the battle from the same spec, so the
digest they compare covers it. A player who takes over a soldier fights with that soldier's skill, because the assignment is
of the body.

**Out of the battle.** What counts is every blow of the player's that meets a foe or a foe's guard, and a better blow counts
for more (the owner). The host judges those blows in `core/net/fight.pmr#judge_blows` and tallies them there for each battle
seat, by weapon: blows that landed, blows that a guard stopped, foes felled, and two sums that say how good they were.
- A blow that lands is worth the share it took of the health that foe has when whole, and never more than what was left. So
  felling one foe alone comes to 1, whether in three great blows or thirty small ones, and striking faster at the same foe
  earns nothing more. This is why the option's danger, that it pays for swinging as fast as one can, does not arise.
- A blow that a guard stops is worth a part of the share it would have taken (the pack's `stopped_part`).
- A blow at the air, or at one who had already fallen, is worth nothing. A blow of the foe's that the player stops counts
  nothing either: the owner chose blows. The playtest sheet asks whether guarding should teach.

Today two blows of one weapon on the same foe differ only in whether a guard stops them. When the battle learns to tell a
clean blow from a poor one, by where it lands or how it is timed, that shows in the health it takes, and so in what it
teaches, with no change here.

The battle only reports these facts. What they are worth is the pack's: `foe_work`, the work in one foe's whole health, and
`stopped_part`. The work of one battle is capped at `GROWTH_WORK_MOST` where it is reckoned. A tally by weapon becomes work
for the skill that `skills.json` maps the weapon to and practice for its kind; one battle raises each skill once, with the
sum.

What counts is the body that struck, not whom the player steers at that moment: a blow is judged up to 200 ms after it was
struck, and only the body the seat started in is the character. The tally is not part of the record that a rejoining client
clears (`fight.pmr#restart`); it goes into the judge's save, so that a battle resumed goes on with it.
`serve::BattleResult.capture` is handed it, and the campaign credits it by the person's index. Nothing in the battle's own
step changes, so the files the battle work holds are left alone. A battle that is called off teaches nothing, since its
result is dropped. Fights the campaign works out by itself teach no melee: nobody in them did the work.

**Scouting** is the first campaign skill (the owner). It is practised when the company meets raiders or wardens
(`encounter.pmr`, where the `EncounterRecord` is made): every character who travels with the company learns, more if the
company saw the others first (`player_detected_first`). The pack says how much for each. It counts whether their player is
connected or not, since it is the character who keeps watch (D-7L52R77YM5E56AE5).
- The company sees as far as the best of the characters who travel with it. Today only the leader's score counts, in
  `refresh_party_caches`, `tracks.pmr#track_eye` and the client's Sight tab; all three ask one function.
- Both start low, so the one who scouts better can be either. They learn at the same meetings by the same rule, so the
  difference between them only shrinks.

**What the player sees.** Growth is told where the work was done: a line for each skill in the aftermath ("Melee 23 to
26: 14 blows landed, 5 stopped, 2 foes felled", "Spear: untried to novice"), and on the skills page the scores, the rank with
each kind of weapon and how far the next one is, and the last thing that raised each. No story text in the live screens;
Help says how skills grow.

**Saves.** Scores are saved already. The last cause takes the place of the factors, and the scores enter the state digest,
which leaves them out today. The save version goes up, and older saves are refused: nobody is owed them.

## Alternatives considered
- Keep two lists and copy melee into the battle at its door. Rejected: two names for one thing, and a pack could let them
  drift apart.
- Each foe one crossed weapons with, once, which was recommended. The owner chose every blow, weighted by how good it was.
- The same worth for every blow that lands. Rejected: it pays for speed, and a veteran would learn faster than a beginner
  from the same foe.
- Keep the rank itself, and raise it. Rejected: two facts that can disagree. The practice says it all, and the player can be
  shown how far the next rank is.
- Work practice out from the battle's result alone (won, lost, how many fell). Rejected: it would pay a player who stood at
  the back, and D-7L52R77YM5E56AE5 credits whoever did the work.
- Count blows in the battle's step, which would cover every soldier at once. Put off, not rejected: those files are being
  changed by the melee work, and soldiers have no lasting names to credit yet.
- Skill points to spend. Rejected by D-UDVIVHE7ZSLQRODQ and the owner's choice of learning by use.

## Risks & open questions
- Familiarity makes the way up longer than the sheet's figures, which counted the score alone. Reckoned with bars at 2, 12
  and 40, a start at 12 and 4 units of work a battle: fights as 6 on the first day (a sword blow every 2.9 s, an ordinary
  soldier's every 1.4), as 32 after 10 battles, 45 after 20, and passes 50 at 25 instead of 20. With 2 units a battle it
  takes 51 battles. How many foes' health a player really takes in a campaign battle has to be measured in step 8, and
  `foe_work` set by it, so that the pace the owner chose is the one they get.
- With everything at 10 to 15 the company sees about half as far as before, evades and parleys less often, and counts for
  less when the campaign works a fight out. Step 8 has to show that the first days can be survived.
- Which weapon a character practises follows from the group they lead, until the slice U-O6NZJNKZM5SGA3JB lets them choose.
- The pace of attack is the only thing the battle's skill changes. No setting of it lets a veteran beat two ordinary
  soldiers, and a character who starts at 15 loses every single fight against one (evidence).
- A company's largest size follows Command. The starting company is 12, and 15 in Command allows 20.
- The step size is given in content, so its proof is a table of scores after so many fights, kept in the evidence.

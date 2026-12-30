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

**Weapon familiarity** (the second half of D-NI7THLLXTDZ7TRCR) is the owner's choice (sheet, question `familiarity`). The
design is written for "later": every fighter counts as familiar with what they hold, so 50 means as fast as an ordinary
soldier. The reason to wait is that a player does not choose their weapon: seat b leads the b-th group of the company, and
the order of the troops decides which that is. "Now" would add ranks to people, saves and content, authored ranks for all who
lead, a rank for the weapon held, and the display of all of it; the campaign's own reckoning of a party's power would go on
using the plain score.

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
and not a count; a seat may have nobody, and is then neutral. `BattleSpec` carries for each battle seat the person's index and their battle scores, and
`BuiltBattle.build` makes the fixture and one assignment for each seat out of it: the first man of the seat's group, the body
the player starts in. Everybody else stays neutral, the leader of the other side too, until soldiers get names: that leader
learns nothing yet and has no body of their own in the battle. Host and clients build the battle from the same spec, so the
digest they compare covers it. A player who takes over a soldier fights with that soldier's skill, because the assignment is
of the body.

**Out of the battle.** The host judges every blow of a player and every blow at their avatar in `core/net/fight.pmr`
(`judge_blows`, `judge_strikes`), and keeps there, for each battle seat, which foes the seat's first body has crossed weapons
with (a blow of theirs that landed or was stopped, or one of the foe's that they stopped) and which of those fell to them.
What counts is the body that struck or was struck, not whom the player steers at that moment: a blow at a soldier the player
has just let go is judged up to 200 ms later. The tally is not part of the record that a rejoining client clears, and it
stops while a seat is empty. `serve::BattleResult.capture` is handed it, and the campaign credits it by the person's index. A
swing at the air counts for nothing, and the same foe counts once however long the two fight. Nothing in the battle's own step
changes, so the files the battle work holds are left alone. A battle that is called off teaches nothing, since its result is
dropped. Fights the campaign works out by itself teach no melee: nobody in them did the work.

**The first campaign skill** is the owner's choice (sheet). Each needs a moment at which its work is done, once, with an
outcome that can fail:
- Scouting: the company runs into raiders or wardens, and one side has seen the other first
  (`EncounterRecord.player_detected_first`). It decides how far the company sees. Today only the leader's score counts (in
  `encounter.pmr#refresh_party_caches`, `tracks.pmr#track_eye` and the client's Sight tab), so the company comes to see with
  the eyes of its best scout. Every character who travels with the company learns, whether their player is connected or not,
  since it is the character who keeps watch (D-7L52R77YM5E56AE5). They learn at the same meetings by the same rule, so a
  lower score never overtakes a higher one: a second player's Scouting only matters if both start low, which the sheet says.
- Persuasion: a parley, by whoever talks. Below 45 it is a chance already; the jump to certainty at 45 has to go first.
- Trade: nothing reads it. It needs an effect on prices first.
- Command: a battle in which the player gave orders. It decides how many men the leader can lead; a second player's has no
  effect.

**What the player sees.** Growth is told where the work was done: a line for each skill in the aftermath ("Melee 23 to 26, 4
foes met, 1 felled") and on the skills page the scores and the last thing that raised each. No story text in the live screens;
Help says how skills grow.

**Saves.** Scores are saved already. The last cause takes the place of the factors, and the scores enter the state digest,
which leaves them out today. The save version goes up, and older saves are refused: nobody is owed them.

## Alternatives considered
- Keep two lists and copy melee into the battle at its door. Rejected: two names for one thing, and a pack could let them
  drift apart.
- Practice for every blow. Put to the owner as an option, not recommended: it would reward swinging.
- Work practice out from the battle's result alone (won, lost, how many fell). Rejected: it would pay a player who stood at
  the back, and D-7L52R77YM5E56AE5 credits whoever did the work.
- Count blows in the battle's step, which would cover every soldier at once. Put off, not rejected: those files are being
  changed by the melee work, and soldiers have no lasting names to credit yet.
- Skill points to spend. Rejected by D-UDVIVHE7ZSLQRODQ and the owner's choice of learning by use.

## Risks & open questions
- Open, on the owner's sheet: familiarity now or later, what a character can do on the first day, the first campaign skill,
  what counts as practice, how fast it goes, and how strong a veteran should feel. An answer of "now" on familiarity adds ranks
  to people, to the content, to saves and to steps 2 to 6, as a step of its own after step 1. Step 1 is the same either way.
- The pace of attack is today the only thing the battle's skill changes, and the owner found the difference too small
  (B-QEGKELOFXAKGIQC2). No setting of it lets a veteran beat two ordinary soldiers, and a character who starts at 15 loses
  every single fight against one (evidence, fights of the computer against itself). A wider setting is a change of `content/battle/skills.json`, made on main and not on this branch.
- A company's largest size follows Command. The starting company is 12, and 15 in Command allows 20.
- The step size is given in content, so its proof is a table of scores after so many fights, kept in the evidence.

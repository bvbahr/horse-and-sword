# Design

## Problem
A character in the campaign has six skills that were written down once and never change. The one called melee makes the
company count as stronger when a fight is worked out without a battle, and does nothing when the player goes into the
battle themself: the scenario a campaign battle is built from names no people (`core/campaign_world/battle_spec.pmr`
builds it with an empty skill fixture). The battle has a skill model of its own, with weapon familiarity, that only the
development bouts use. So neither what a character knows nor what a player does has any lasting effect on the other.

## Approach

**One list of skills, owned by the pack.** The campaign pack's list stays the only list of what a person can do. An entry
may name the battle skill it stands for (`"battle_skill": "one_handed"` on Melee in the Vale, on Blades in Salt Reach).
A person carries a score for each skill of the pack, and a rank for each weapon family that `content/battle/skills.json`
names. The loader refuses a name that the battle content does not have.

**Applied skill is broad skill times weapon familiarity, unclamped** (D-NI7THLLXTDZ7TRCR). For a skill with no weapon in it
the applied skill is the score itself. Two things of today go: the cap of 100 (`holdings.pmr#applied_skill`, `SkillSpec.cap`
and the help page), and `skill_factors`, a fixed multiplier for each person and skill, which is a talent by another name
(D-UDVIVHE7ZSLQRODQ). Its values are multiplied into the authored scores. Where a cap was used as the largest value there can
be, the largest value there is must take its place: `chronicle.pmr` bounds its search for witnesses by it, and a scout past
100 would otherwise miss what they can see. `load.pmr` checks the company's size by the cap of Command.

**Into the battle.** `BattleSpec` names for each battle seat the person, their battle skills and their ranks, and
`BuiltBattle.build` makes the fixture and one assignment for each seat out of it: the first man of the seat's formation, the
body the player starts in. The leader of the other side gets the same for the first man of their first formation, since all
actors play by one rule. Everybody else stays neutral, as now. Host and clients build the battle from the same spec, so the
digest they compare covers it. A player who takes over a soldier fights with that soldier's skill, which the battle already
does, since the assignment is of the body.

**Out of the battle.** The host already judges every blow of a player and every blow at their avatar
(`core/net/fight.pmr#Verdict`, `#Struck`). The room keeps, for each seat and only while the player is in the body they began
with, which foes they have crossed weapons with (a blow of theirs that landed or was stopped, or one of the foe's that they
stopped) and by weapon family, and which of those fell to them. `serve::BattleResult` carries it out. A swing at the air
counts for nothing, and the same foe counts once however long the two fight. Nothing in the battle's own step changes, so the
files the battle work holds are left alone. What soldiers and the enemy's leader learn needs a count inside the step, and
belongs to the slice in which soldiers get names.

**Practice makes skill.** One function takes a person, a skill, an amount of work and its cause, and is the only thing that
raises a score:

    step = work * rate * (half / (half + score))^2

`rate`, `half` and what each kind of work is worth are values of the pack. The steps shrink for ever and never reach nought,
so 100 is only a place where they have become small. Everybody learns at the same rate. Weapon familiarity goes up in the
battle content's ranks once a person has crossed weapons with enough foes with that family; the last rank also asks for a
fight won against a stronger company (D-4PMENRWYLJW5WRWO). Practice counts as work done, not as time or as wins.

**The first campaign skill** is the owner's choice (sheet). Each needs a moment at which its work is done, once, with an
outcome that can fail:
- Scouting: two companies come within sight of each other, and one sees the other first. The game already works that out for
  both when an encounter opens (`EncounterRecord.player_detected_first`). It decides how far the player sees on the map.
- Persuasion: a parley. Today it always succeeds from 45 up, which has to become a chance first.
- Trade: nothing reads it. It needs an effect on prices first.
- Command: a battle in which the player gave orders. It decides how many men they can lead.

**What the player sees.** Growth is told where the work was done: a line for each skill in the aftermath ("Melee 23 to 26, 4
foes met, 1 felled") and on the skills page the scores, the ranks and the last thing that raised each. No story text in the
live screens; Help says how skills grow. A seat is told its own company's skills. Reference already shows everybody's rounded
applied skill, and goes on doing so from the content's starting values for people outside the company.

**Saves.** Scores are saved already. Ranks, practice by weapon family and the last cause take the place of the factors. The
save version goes up, and older saves are refused: nobody is owed them.

## Alternatives considered
- Keep two lists and copy melee into the battle at its door. Rejected: two names for one thing, and a pack could let them
  drift apart.
- Practice for every blow. Rejected: the owner's direction is that a long fight does not teach many times what a short one
  does, and it would reward swinging.
- Work practice out from the battle's result alone (won, lost, how many fell). Rejected: it would pay a player who stood at
  the back, and D-7L52R77YM5E56AE5 credits whoever did the work.
- Count blows in the battle's step, which would cover every soldier at once. Put off, not rejected: those files are being
  changed by the melee work, and soldiers have no lasting names to credit yet.
- Skill points to spend. Rejected by D-UDVIVHE7ZSLQRODQ and the owner's choice of learning by use.

## Risks & open questions
- Open, on the owner's sheet: the first campaign skill, what a character can do on the first day, what counts as practice,
  how fast it goes, and how strong a veteran should feel.
- The pace of attack is today the only thing the battle's skill changes, and the owner found the difference too small
  (B-QEGKELOFXAKGIQC2). A wider setting is a change of `content/battle/skills.json`, made on main and not on this branch.
- Two players each see their own figures: the row for a person's skills must reach only the seats of their company.
- A company's largest size follows Command. If characters start lower, the starting company must still fit.
- The step size is given in content, so its proof is a table of scores after so many fights, kept in the evidence.

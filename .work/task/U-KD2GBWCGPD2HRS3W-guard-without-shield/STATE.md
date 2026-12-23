---
phase: finalize
parent: U-UM3NY6QCEVFUO56I
owner:
  - claude
created: 2026-12-23
success_criteria:
  - A set names a shield as an item; a soldier or a player whose set names none guards on a front of 60 degrees, one with a shield on 120 as today, and both widths are content
  - The shipped battle ends on the same digest as before, since every shipped set names a shield
  - A test shows a blow from 45 degrees aside stopped with a shield and landing without one, for a soldier and for a player's fighter
  - A trial says how one side without shields fares in today's combat, beside the design's 1.20 after 20 s and 1.34 after 60 s
  - check, net:hash and save:resume pass on the merged result
---

# task/guard-without-shield

## Purpose
A fighter whose gear names no shield guards on a narrower front, so the rabble can be built on a rule that stands.

## Scope
In: the shield as an item, the one fact "has a shield" on a set's entry, the two widths in content, the judging of soldiers' and players' guards by them, tests, a trial.
Out: how a guard without a shield looks (with the rabble's bodies), a sparring fight without a shield, a number of its own for a shield, losing one in a fight, marks on shields.

## Context & constraints
- The rule is the owner's (drive-calls/2026-12-22f-four-aims): no shield is a narrower guard, 60 degrees in front instead of 120; a stopped blow is stopped whole. It is section 2 of s-four-aims' DESIGN.md and holds with two ways to strike as with four, so it does not wait for the playtest that holds step 4 and the rest of step 5.
- The set says who has a shield (s-gear-counts' DESIGN.md, sections 1 and 3); a mod may mix men with and without in one troop.
- The standard bearer is drawn without a shield and guards as if with one, as today.

## Next
Merge into main, then harvest and close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Built on the branch guard-without-shield (1cac17b, 81c7bdb; 2026-12-23): round_shield is an item every shipped set names, shield_guard_deg 120 and bare_guard_deg 60 stand in melee.json. mise run check (114, 89 and 1 tests) and save:resume pass; net:hash gives the digests it gave before, but in its 1,200 ticks nobody fell to a blow, so that said nothing of guards.
- Trials in today's combat, no players, one side without shields, each side in turn: its fallen are 1.09 of the other's after 20 s and after 60 s in the co-op battle (6 seeds), 1.11 and 1.12 in the crush (3 seeds). The design's own case, only the west bare, gives 1.08 and 1.09 where the design had 1.20 and 1.34, so neither the battle nor the counting explains the gap; without armour it stays 1.08 and 1.12, with blows twice as often it is 1.04 and 1.06. What is left is the rules and code changed since, company-brains the likeliest; not isolated. Script and tables: gpc21:/scratch/agent2/horse-and-sword/U-KD2GBWCGPD2HRS3W-coder.
- Independent review of 1cac17b and 81c7bdb (Opus, 2026-12-23): merge, nothing high. One medium: no test covers whose guard counts for a player's late blow at a soldier, nor that the loader gives a set without a shield none; one low in the code: the armour of a late-judged blow is taken from the entry at judging, not at landing. Both are fixed: ac93960 (each new assertion fails when its line is broken), and fb0bf86, which no test covers. The decision D-2TVDGNTQUKDEOZSP now says a guard has a front of its own.
- The shipped battle plays as before: 3,600 ticks of net:hash, in which 1,114 fall in the fight, end on 0x6890f39752eb87c5 on the merged branch as on main's code (1633334), at 1 thread and at 4. net:hash now runs that far (14 s), since the first soldier falls to a blow at about tick 1600.
- Gates on d3bd44f, main merged in (2026-12-23, load 27 to 87): build, net:hash, save:resume, smoke look, join, resume and stub-a pass side by side; spectate, strike and stub-b fell to the load there (no frames, a silent host) and pass alone; check had one test at its 10 s limit (test_a_player_who_flies_after_a_fall_takes_a_soldier_only_by_asking) and passes whole on the merge with s-four-tiers, in the hook of the commit that says this.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning (L-5CV3Z6RFD5GP4DI7): going without a shield costs a side about a tenth more fallen in today's combat, not the fifth to a third the design's trial gave; the owner chose 60 degrees on the old figures, so they see the new one with the tiers' numbers
- [x] backlog (to s-four-aims' harvest): the practice list says 'your guard faced away' of a blow from 35 degrees off the front once a player has no shield (content/render/hud.json); the wording is the owner's, ask with the sparring fight without a shield

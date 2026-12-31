---
status: accepted
date: 2026-12-31
read_if:
  - you add a rank or a kind of weapon to the battle's skills.json, or write a new campaign pack
  - you show a player a rank, a kind of weapon or a skill in the campaign
refs:
  - core/campaign_world/load.pmr#load_weapon_ranks
  - core/campaign_world/load.pmr#load_weapon_kinds
  - campaign_client/panels.pmr#build_skills
---

# D-MZX5EBYH72HODUCS Each pack names every rank and every kind of weapon of the battle that its people can come to

## Context
The battle's rules know ranks and kinds of weapon by ids alone, since nobody read them on a screen. The campaign now shows both to its players, in the ledger, after a battle and in the help.

## Decision
The names stand in each pack's `vocab.json`, beside its names for skills. The pack's list of ranks begins with the rank that the battle gives to everybody, at no practice. Every kind of weapon needs a name; of the ranks only those need one that the pack lets practice lead to. A pack that leaves one out, names one twice or names one that the battle does not have is refused, and the message says which.

## Why
What people call a practised hand or a weapon belongs to a land, like what they call its skills, and the code may hold no word of a pack. Names in the battle's own file would be the same for every land, and would be there for soldiers who never have them read. The rank that everybody begins with was left out of the list before; a player's first line would have had no word for where they stand.

## Consequences
A new kind of weapon in the battle's rules has every pack refused until it names it, which is wanted: otherwise a player would read an id. A rank that no practice leads to stays without a name, as the highest does today. The names are part of what host and client compare, so two that call things differently do not play together.

---
status: accepted
date: 2026-12-30
read_if:
  - you add, rename or remove a skill in content/battle/skills.json
  - you change the skills of a campaign pack or how a pack is loaded
refs:
  - core/campaign_world/load.pmr#load_skills
  - core/battle/content.pmr#load_skill_rules
---

# D-2TXK4K2EY54BKE2O A pack's skill names the battle skill it stands for, and the battle's skill rules belong to the campaign's content digest

## Context
A campaign pack has its own skills under its own names (Melee in one, Blades in the other), and the battle has its own list in `content/battle/skills.json`. A character's score has to reach the battle, and nothing tied the two lists together.

## Decision
The pack's list is the only one of what a person can do. A skill of it may name the battle skill it stands for, and each battle skill must be named by exactly one. The battle's skill rules are read with the pack and are part of its content digest.

## Why
Matching by equal ids would force the battle's words on every pack. A table of pairs beside both lists would be a third place to keep right. Guessing the battle folder from the pack's would be a silent assumption, so whoever loads a pack says where the battle's content is. The rules are in the digest because a score means nothing without them: a save or a client with other rules would play another game with the same numbers.

## Consequences
A skill added to the battle's `skills.json` stops every campaign pack from loading until one of its skills names it, and a change to that file refuses older saves. Other battle content can be tuned without touching saves.

---
phase: finalize
parent: U-7JYCORBLMYU3K643
owner:
  - BR; agent2's lead
created: 2026-12-30
success_criteria:
  - Content.load reads missiles.json into Content.missiles, hashed, and refuses every bad value, an unknown missile on a ranged item or quiver, an unknown kill kind, and a launch the drag would turn round, naming the key
  - ballistics steps a missile from a quantised launch with + - * / and sqrt alone, and says where in the tick it leaves the air by the ground or the field's edge
  - net:hash stays 0x34a5b8fbf1cdd8de and mise run check passes
---

# task/missile-kinds-and-flight

## Purpose
Give missiles their numbers as content and their flight as one pure function, which the host and a client can both run and agree on.

## Scope
In: `content/battle/missiles.json`, its loader, the checks of `Content.load` across documents, `core/battle/ballistics.pmr`, and the fixtures that name missiles.
Out: anything that launches a missile, the contact test (`U-DNY5B57CVQO7XUZZ`), bows in the shipped items.

## Context & constraints
- `core/save/` belongs to `U-LNAQXX26NWDSTRH3` (contact-save-v31), whose tests also name missiles in their fixtures: make those load without an edit there.
- The held branch `mounted-bearer-sword` changes `core/battle/{contact,content,forms,reach}_test.pmr`, so new tests go in files of their own.


## Next
Nothing: landed on main as `f959e151`.

## Evidence
- Commits `540f00c2` and `ab218873`, on main by the merge `f959e151`.
- Content: `core/battle/missiles_test.pmr` holds twelve bad documents, each refused by its key, and the drag check at more than one tick rate. `test_a_bow_that_cannot_launch_its_missile_is_refused` in `content_test.pmr` holds the unknown missile on a bow and on a quiver, a launch too fast to tell and one that drag would turn round, and that the digest changes with `missiles.json`. Looking at the first kind or the first slot instead of the bow's own, or at all of the shooter's speed, fails it.
- Flight: `core/battle/ballistics_test.pmr` holds a 90-tick path to the bit (digest `540668539721194739`, the same from an f32 emulation in Python, in debug and in release), where a leg ends, and that a launch from past any of the four edges starts within the field and flies. Review found that one from over a far edge ended on its first tick; `ab218873` mends it.
- `mise run net:hash` on `aa49e388`: `0x34a5b8fbf1cdd8de` at tick 3600, 1 thread and 4 agree. `mise run check` on `aa49e388` passed.
- The numbers in `missiles.json` are provisional; their balance is the owner's.

## Harvest
- [x] backlog: a build that fuses multiply-adds would fly missiles on another path: noted on `B-TJ72U3ET2U6JFYFC`

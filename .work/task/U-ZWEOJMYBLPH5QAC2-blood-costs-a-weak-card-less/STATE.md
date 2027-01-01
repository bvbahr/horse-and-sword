---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - The time of the blood that lies is measured on rob1's two weak cards in the crush, at the median and in its worst second, before and after
  - In the worst second it takes at most half of what it took on both cards, or the record says what holds it there
  - The picture stays as it is; stills of the same moments differ by no more than can be seen
---

# task/blood-costs-a-weak-card-less

## Purpose
Late in a battle, where most men lie dead and the player stands among them, the blood on the ground alone takes 15 ms of a weak card's frame and up to 35. The game then draws its picture smaller to keep up, so a friend on an ordinary laptop sees the end of every battle blurred.

## Scope
In: the pass that draws splats and pools (`client/blood_pass.pmr`, `BLOOD_VERT` and `BLOOD_FRAG` in `client/shaders.pmr`), where in the frame it stands, what is sent of traces nobody can see.
Out: the blood's look, colours, sizes and how long it lies (the owner's), the drops in the air, the stains on bodies, other passes.

## Context & constraints
- Stands on `no-power-of-a-negative`, which changes the same shader.
- Measured on 2026-12-30 (shelf, graphics-cost/report.md): 5 ms at the median, 15 ms among the dead, 35 at most, on rob1's Radeon and Intel HD 530 alike; 0.2 and 1.0 ms on the RTX 3080 Ti. So it is the pixels it covers, more than the many quads that are sent. The blocks have become cheaper since, the blood has not.
- The owner's laptop has an Iris Xe and cannot be reached from here. rob1's Intel chip stands in for it and is several times slower.
- rob1 is another project's measuring machine: its lock for each run, nothing built there.

### Origin
B-FPU4Q7PRY24WBRDJ, from `t-blood`, which asked for blood too far away to be left out. The measurement above turned it round to the blood near by.

## Next
A coder measures where the time goes, mends it and shows the picture unchanged.

## Evidence

## Harvest

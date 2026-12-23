---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR
  - claude
created: 2026-12-22
success_criteria:
  - A troop names up to four sets of items in content, a mod can add an item without code, and a troop whose men carry different weapons fights by each man's own
  - With today's gear in the new format the battle ends on the same digest; then armour and quality count by the rule of D-SPIGKMVSQSTISJ23, and trials put 100 retainers in mail at about 180 levies
  - Levies, retainers, riders and captains show the gear that counts, at every distance, and the owner accepts the looks
  - check, smoke, net:hash and save:resume pass, a player who took over a soldier included, and bench:battle holds its limits
---

# slice/s-gear-counts

## Purpose
Soldiers wear and wield items whose quality and armour count in a blow, so that the soldiers of a troop differ by real gear; the owner wants it before M2's playtest.

## Scope
In: DESIGN.md sections 1 to 7 as far as its slice 1 goes: items, sets, quality, armour, formations that assume nothing of their men, the bodies of the sets, the force bar.
Out: rabble and household guard (s-four-tiers), a shield's number, bodies built from items, gear a player picks, rising.

## Context & constraints
- The owner's answers: drive-calls/2026-12-22g-items on the shelf. What a set is, what armour does and what a tier means: D-O5POPJ36FLPMY5D7, D-SPIGKMVSQSTISJ23, D-KFSHJL3IKMMU7E5P.
- An avatar shows its own gear (D-POAL7IKML5WCRJDP), and looks are the owner's call.
- The numbers of the trials are from before company-brains and the halved cadence: run them again.


## Next
Merge b on branch s-gear-counts: first the rules (quality, armour, the captain's set, a body per set, the force bar, the trials again), then the bodies of DESIGN.md section 5. The shield slot waits for step 5 of s-four-aims, the first thing to read it. Both merges go to main after s-four-aims. Ask the owner whether a save whose sets have changed since should be refused; today its soldiers draw again from the new sets. The later slices are s-four-tiers and B-SEXVNBOZKB3L3MEG; the old trials in gpc21:/scratch/agent2/horse-and-sword/U-DHYQ4X7PUVVGVY2M/trial2 go when this slice closes.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- - Merge a (c986d0e, 62dc34d, 9b023bf, 9785284, joined with s-four-aims in 2d23026; 2026-12-23): items, sets and entries. The battle ends on the digests of before, net:hash at 1 and 4 threads (0x25cb7bb161a21dee, 0x1247f3872c66507a, 0x5d87eeff54b56581) and the benches (coop 0xeea716605edb6831, crush 0xc5652bed938212af), until each soldier's entry joins the digest; after the join it equals s-four-aims' head with that line taken out. save:resume 300 of 300 ticks, saves byte for byte. A mixed troop fights by each man's own reach, damage, cooldown and blows (core/net/room_test.pmr); three breakages of it are each caught. An independent review found nothing above low; its low findings are fixed. The client was type-checked, not played.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

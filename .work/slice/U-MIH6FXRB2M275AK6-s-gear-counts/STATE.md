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
The coder fixes merge b's low findings and takes in s-four-aims; the lead looks at the fixes. Then the bodies of the sets (DESIGN.md section 5), the gates with a client smoke, and main after s-four-aims.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- - Merge a (c986d0e, 62dc34d, 9b023bf, 9785284, joined with s-four-aims in 2d23026; 2026-12-23): items, sets and entries. The battle ends on the digests of before, net:hash at 1 and 4 threads (0x25cb7bb161a21dee, 0x1247f3872c66507a, 0x5d87eeff54b56581) and the benches (coop 0xeea716605edb6831, crush 0xc5652bed938212af), until each soldier's entry joins the digest; after the join it equals s-four-aims' head with that line taken out. save:resume 300 of 300 ticks, saves byte for byte. A mixed troop fights by each man's own reach, damage, cooldown and blows (core/net/room_test.pmr); three breakages of it are each caught. An independent review found nothing above low; its low findings are fixed. The client was type-checked, not played.
- - Merge b, the rules (ee192ca, 5cf2f06, 7514b1f, 4d0a1f6; 2026-12-23): quality, armour, the captain's set, a body per set, the force bar. With armour 0, no quality and one set a troop the benches end on merge a's digests (crush 0x9f14407623e3027, coop 0x9e995785dd01c192). net:hash on the new content agrees at 1 and 4 threads (0x6a707b7a015707d4, 0xff91e8a92744ae14, 0xa25861bb012d8aad); save:resume passes, saves byte for byte. Trials on today's combat, no players, four seeds, sides swapped: 100 retainers equal 97, 129, 161, 241 levies at mail 0, 1.5, 2.5, 4 (94, 122, 178, 282 when the owner chose 2.5); all in one levy set at 2.5: hood 143, cap 163, cloak 183. The co-op battle from the first fallen to the end, six seeds: 154 s, and 139 s when the mail coats and iron caps give no armour, the felt caps, cloaks and graded weapons kept. Scripts and results: gpc21:/scratch/agent2/horse-and-sword/U-MIH6FXRB2M275AK6/trials.
- - Merge b reviewed at 4d0a1f6 (2026-12-23, an independent look): merge, nothing above low. Checked by the reviewer: the benches end on the old tree's digests with armour 0, no quality and the old sets, and net:hash too once the entry's number is left out of the digest, at 1 and 4 threads; 700 co-op ticks of random falls, leaving, rejoining and watching over every seat, with host and client agreed on each agent's gear after each tick; save:resume 300 of 300; the trials' method and every number of their table. The low findings go to one fix round: a host can write a save it then refuses when a captain's weapon differs from the sets' (proven, not with shipped content), a blow at a body given back is judged by the armour worn at the judging, quality on a garment without armour loads silently, and quality, summed armour and the AI-held seats have no test.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

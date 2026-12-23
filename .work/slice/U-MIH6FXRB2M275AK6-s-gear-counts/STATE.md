---
phase: finalize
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
The harvest is done and bench:battle holds its limits, so a yes closes this slice.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Merge a (c986d0e, 62dc34d, 9b023bf, 9785284, joined with s-four-aims in 2d23026; 2026-12-23): items, sets and entries. The battle ends on the digests of before, net:hash at 1 and 4 threads (0x25cb7bb161a21dee, 0x1247f3872c66507a, 0x5d87eeff54b56581) and the benches (coop 0xeea716605edb6831, crush 0xc5652bed938212af), until each soldier's entry joins the digest; after the join it equals s-four-aims' head with that line taken out. save:resume 300 of 300 ticks, saves byte for byte. A mixed troop fights by each man's own reach, damage, cooldown and blows (core/net/room_test.pmr); three breakages of it are each caught. An independent review found nothing above low; its low findings are fixed. The client was type-checked, not played.
- Merge b, the rules (ee192ca, 5cf2f06, 7514b1f, 4d0a1f6; 2026-12-23): quality, armour, the captain's set, a body per set, the force bar. With armour 0, no quality and one set a troop the benches end on merge a's digests (crush 0x9f14407623e3027, coop 0x9e995785dd01c192). net:hash on the new content agrees at 1 and 4 threads (0x6a707b7a015707d4, 0xff91e8a92744ae14, 0xa25861bb012d8aad); save:resume passes, saves byte for byte. Trials on today's combat, no players, four seeds, sides swapped: 100 retainers equal 97, 129, 161, 241 levies at mail 0, 1.5, 2.5, 4 (94, 122, 178, 282 when the owner chose 2.5); all in one levy set at 2.5: hood 143, cap 163, cloak 183. The co-op battle from the first fallen to the end, six seeds: 154 s, and 139 s when the mail coats and iron caps give no armour, the felt caps, cloaks and graded weapons kept. `mise run bench:trials` runs them now.
- Merge b reviewed at 4d0a1f6 (2026-12-23, an independent look): merge, nothing above low. Checked by the reviewer: the benches end on the old tree's digests with armour 0, no quality and the old sets, and net:hash too once the entry's number is left out of the digest, at 1 and 4 threads; 700 co-op ticks of random falls, leaving, rejoining and watching over every seat, with host and client agreed on each agent's gear after each tick; save:resume 300 of 300; the trials' method and every number of their table. The low findings go to one fix round: a host can write a save it then refuses when a captain's weapon differs from the sets' (proven, not with shipped content), a blow at a body given back is judged by the armour worn at the judging, quality on a garment without armour loads silently, and quality, summed armour and the AI-held seats have no test.
- Merge b's low findings fixed (bd2f5f9, a8c5bb4, e289052, 7c7f399; 2026-12-23), looked at by the lead: a blow under way keeps the entry it was let go with and a blow that landed the entries it landed with, so a save with a captain's weapon that differs from the sets' loads again; a grade on a garment of no armour is refused; grades, summed armour and the seats the AI holds have tests. net:hash did not move (0x6a707b7a015707d4, 0xff91e8a92744ae14, 0xa25861bb012d8aad), save:resume 300 of 300.
- The bodies of the sets (9ca5982, 408d973; 2026-12-23): a hood, a cap with a short cape, a long cloak, each with its own fallen body, and a levy bearer in cloth. Blocks near, middle, far: 26, 5, 2 a levy, 28, 5, 3 the bearer. Over every blow, guard and change between them the cloak stays within 3 mm of arms, spear and shield, but for 1.0 cm when one blow is broken off for the other and 0.8 cm between two guards. Seen from the front at 100 m only a few pixels of head colour tell the sets apart, and past 200 m almost nothing does. Pictures: gpc21:/scratch/agent2/horse-and-sword/U-MIH6FXRB2M275AK6/c-bodies/for-owner.
- The foot captains wear the retainers' cape, which their set names, in place of a cloak of 1.1 m (2026-12-23). An arm no longer comes out through its back (2.4 cm before): at most 3.6 cm of the spear arm and 2.7 cm of the sword arm go into it, the retainer's own 2.7 cm.
- Gates at 8f11ba3, which holds main whole (2026-12-23, host load 35 to 45): build, mise run check, smoke look, stub-a, join and resume, net:hash (1 and 4 threads agree: 0x6a707b7a015707d4, 0xff91e8a92744ae14, 0xa25861bb012d8aad) and save:resume (300 of 300 ticks, equal saves) pass; smoke strike, stub-b and spectate failed side by side with HostSilent and pass when each runs alone (B-QSCQIX5LHZMABM4G). Not run: the render gate, which needs a quiet host (s-m2-gates).
- bench:battle (2026-12-23, load 20 to 30): p99 at most 6.4 ms of the 8 allowed (crush, 4 threads), co-op 1.0 to 1.6 ms, co-op as a host serves it 2.2 ms. Its last part crashed on main too, since the four ways: the script asked for the guard against a way a spear does not have, which no player can. It also struck once a player and then only guarded; it now strikes 384 blows, 383 ruled.
- Trials for the owner's sheet (2026-12-23, the same script; 32 fights a case): mail 2.75 makes 100 retainers equal 172 levies (171 to 174), mail 3 184 (183 to 186), so about 2.9 brings back the 178 the owner chose. With grades of 5 % and not 10, all levies in one set: hood 149, cloak 163, the cap as before 163.
- The bodies reviewed at 94665b8 (2026-12-23, an independent look): merge, nothing above low. Checked by the reviewer: every blow's fall and forced cuts of head, arms and legs on hood, cloak and spear captain; walk, run, idle and guards at 1/60 s; both sides; each set against units.json; clearances with a reader of their own (least 1.0 cm to the cloak's back); block counts, none hidden. Fixed: the hood's width sat on the limit where the shader starts drawing pleats (0.36 m), so specks came and went as the view turned; it is 0.35 now. Of fronts in shade, a cap levy and a dark-haired cloak levy hardly differ from 30 m on.
- Trials at the mail the sheet recommends (2026-12-23): mail 2.9 makes 100 retainers equal 179 levies (177 to 180), 177 (174 to 180) with grades of 5 %; the co-op battle from the first fallen to the end 157 s, six seeds.
- Every gate on 8888536, main's bench fix merged in (2026-12-23, gpc21 at load 30 to 45): build, net:hash, save:resume and the eight smoke parts exit 0, side by side. check failed there on one test that hit its 10 s limit (test_a_watching_player_takes_no_soldier_and_can_give_one_up, B-QSCQIX5LHZMABM4G); the test alone passed in 4 s and check by itself then passed, 201 tests. bench:battle within its limits before the merge (load 20 to 30). The render gate waits for a quiet host, with s-m2-gates.
- Mail stops 2.9 of a blow (coat 2.4, cap 0.5) since 2026-12-23: 100 retainers then equal 179 levies (177 to 180), the about 180 the owner chose; a retainer falls to the 30th sound spear blow. Riders, captains and players' fighters wear the same coat. The grades stay a tenth apart, as the owner chose.
- Gates with mail at 2.9 on 1633334 (2026-12-23, load 40 to 58): build, check, net:hash, save:resume, smoke look, spectate, join, resume and stub-a pass side by side; strike and stub-b struck no blow there, as the client drew too few frames, and pass alone (B-QSCQIX5LHZMABM4G).
- bench:battle holds its limits with gear on b800275 (2026-12-23, bench:gate on a quiet deb19, five repeats, worst p99 of the 8 ms allowed): crush 4.90 ms on one thread and 1.99 on four, the co-op battle as a host serves it, paced, 2.29. The campaign's three entries hold too. On deb15, by hand, not through the gate: crush 3.67 and 1.27 ms, co-op as served 2.12, back to back.
- The owner keeps the three levies as they are (drive-calls/2026-12-23b-gear-and-tiers, question levies: yes, 2026-12-23). That was the last criterion.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision (in D-RJJ52LDH4DR5Q72R): the players word of a snapshot names every seat's agent, the seats the AI holds too, since a captain's gear hangs on the seat and not on who plays it
- [x] learning (L-5CV3Z6RFD5GP4DI7): balance numbers from a design's trials go stale when the combat under them changes; run the trials again at the merge and show the owner the new ones
- [x] learning (L-BCRL4VXU6Y3YFH2Q): a record's ref `path#read_units` still resolves when the function has become `Type.read_units`, so a moved function does not show as a dead ref
- [x] backlog (in L-BCRL4VXU6Y3YFH2Q): the pre-commit hook's `dp check --staged --hook` prints broken refs and lets the commit through; the full check then fails
- [x] backlog (done by U-KD2GBWCGPD2HRS3W): shields are no item, so all levies carry the same plain one, as the owner chose on drive-calls/2026-12-22h-period-kit; s-four-aims' step 5 adds the shield as an item a set names, which this slice's design had here
- [x] backlog (B-NX6T3CDVX47DO4ZX): a bearer wears the cap and the short cape whatever his set, and falls in his set's body; a body per set for bearers needs code
- [x] backlog (B-JHH5N2ZGOKL5AJPE): small things left: the reach rule refuses the shipped swordsman beside a mod's horse wider than 0.7 m; the force bar walks the soldiers twice a frame; the header does not mark a seat held but not seated; in a troop of mixed weapons the client's gear follows the newest snapshot
- [x] backlog (B-DZHNE6KKTZKTJ2SC): whether a save whose sets have changed since should be refused; today its soldiers draw again
- [x] learning (L-L6Z5T7FW6QKNPGPJ): a bench run only now and then rots unseen: the served co-op bench had crashed since the four ways, and since the strafing stance each scripted player struck once and then stood guarding; a bench should print what it did beside its times, and be run when the rules it drives change
- [x] backlog (B-JHH5N2ZGOKL5AJPE): a cloth block gets a tunic's pleats when it is wider than 0.36 m, read from an interpolated size, so a block of just that width is drawn in specks (client/shaders.pmr); youth_girl, monk and elder_woman sit on such limits too; let the body say which cloth has pleats
- [x] backlog (B-JHH5N2ZGOKL5AJPE): small things on the sets' bodies: spearman and spearman_hood have the same far form; fallen_hood and fallen_cloak keep near forms never drawn; the names spearman, fallen and standard_bearer do not say which set or troop they serve
- [x] backlog (U-ELKETRPTTUA4WBBZ builds it): the trials that weigh troops against each other are a script in scratch; every change of combat needs them again, so they belong in bench/ behind a mise task

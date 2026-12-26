---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - A client started without flags opens a battle to play, which content names
  - Client and server find content beside their own program, wherever they are started from
  - A Linux zip made by one task runs as unpacked on a machine without our tools or SDL3
  - Every bench, gate and smoke run opens the scene it opened before
---

# task/starts-by-itself

## Purpose
The owner wants friends to play over the internet (B-665L75EVPCBA3PMO). A friend should unpack one zip and run one program; today the client opens a scene made for measuring, and only from the checkout's folder.

## Scope
In: what the client opens without flags, where client and server look for their content, and a Linux zip made by a task.
Out: the Windows zip, the workflow that releases from a tag, signing and a menu (B-JC2NYBOWIDDRQ5PO, whose calls are the owner's).

## Context & constraints
- Content that cannot be found ends the program with the places it looked in; nothing falls back in silence.
- What a zip holds must be free to ship (D-472JAFC3SW525AZP), with its licence texts.


## Next
One fix round by the author, a look at the fixes, then merge, record, close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- b2dcb02, c28001d, 1ff80c2: without flags the client opens the co-op battle (content/render/start.json) with the player seated; content is found beside the program, then in the current folder, then an error that names both, for client and server; mise run pack makes a zip whose programs need only the C library, SDL 3.2.10 being built from its source; it ran in a sandbox with no SDL3, sndio, libdecor, PipeWire or Pulse, on X11, and a packed client joined the packed server; two packs are byte for byte the same. check, check:traps, smoke, save:resume pass, net:hash 0x62f4b749f8746e51. Not tried: Wayland, sound, another distribution.
- The whole Windows workflow passed on 1ff80c2 (GitHub run 51972605230), the pictures of the measuring scene included.
- Independent review on the merge with b893249: no finding above medium. Missing licence notices of parts inside SDL, the bench content with machine names, a fetch that broke off and the player text go into one fix round; what a failed start says is its own backlog item. All checks passed on the merge, and three packs gave the same bytes.
- 06ae06d after the fix round: every licence text the packed SDL asks for is in the zip, the bench content is out, and the reviewer's own pack started, hosted and joined from an unpacked folder. Reviewed again: may be merged as it is.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: the zip brings its own SDL (D-VCEKGV6WLZYSLYV2; L-PYKJ4F7LKGPFOMAQ corrected)
- [x] backlog: a start that fails says why (B-GM4VY3ALD3TVIRNT)

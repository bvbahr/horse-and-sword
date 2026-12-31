---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2026-12-31
success_criteria:
  - A pushed tag v* runs a workflow that packs on Windows and in the pinned Debian 13 container, and attaches both zips to a GitHub release
  - 'Each zip is smoke-run as unpacked: Windows under Mesa''s llvmpipe, Linux in a clean container with no SDL3 installed'
---

# task/zips-from-a-tag

## Purpose
Friends who are asked to a battle can download the game, unpack it and play, and the owner can try exactly those files before anybody else gets them.

## Scope
In: a workflow of its own for tags; what it shares with the other workflows kept in one place; Linux's trial of the zip as unpacked; the draft release with both zips and the words a friend reads there.
Out: the page at horse-and-sword.surge.sh and what lies there, which is outward and the owner's to put up; signing; macOS; the player text, which U-OEMJQUXPKDAA5JMN is rewriting.

## Context & constraints
- The release is made as a draft and nothing in the workflow publishes one: the owner's answer (2026-12-28). A draft is seen only by who can write to the repo, while the tag is public.
- The zips keep the same names in every release, so that a page can link to the newest one's for good.
- Nothing is attached unless both zips have been played from as unpacked. Only the job that makes the release may write to the repo.
- The Linux trial runs on the oldest system the player text names that is at hand, since the C library is what a newer one would hide.
- Actions and images are locked by digest, as in the other workflows. The Windows workflow stays on its weekly and on-demand runs (D-SI2UIL3H3IARI4KM).
- Tried for real with a trial tag on this branch, which is removed again with its draft.

### Origin
Promoted from backlog: B-JC2NYBOWIDDRQ5PO Download-and-run releases: a GitHub workflow makes Windows and Linux zips from a tag

### Why
A player who wants to play solo should download one zip, unpack it and run one program. The client already hosts its own battle on a thread when started without --join (D-Y2CTB5SOQUWWXMAL), so the missing parts are the starting point and the packaging. The owner wants it, not urgently (2026-12-21).

### Done-when
- A pushed tag v* runs a workflow that packs on Windows and in the pinned Debian 13 container, and attaches both zips to a GitHub release
- Each zip is smoke-run as unpacked: Windows under Mesa's llvmpipe, Linux in a clean container with no SDL3 installed

### Notes
Read L-PYKJ4F7LKGPFOMAQ (SDL3 pinned in two places) and L-WGJOKQOQQFJ2IAEV (release C may fuse multiply-adds) first.
- The start without flags, content beside the program and both zips are done (U-RIJTR3U3S4TTBSZX, U-RV5PV75KN2XF4EZN): `mise run pack` makes the one of the system it runs on, and the Windows workflow plays from its own as unpacked. What is left is the tag, the release, and Linux's trial in a clean container.
- Whether a release waits as a draft or goes out by itself is asked on drive-calls/2026-12-26h-with-friends (publishing). The repo is public, so a published release is a public download.
- Built on Debian 13 the Linux programs need glibc 2.38, read from the programs: Ubuntu 24.04, Fedora 40, Debian 13 and newer, not Debian 12 or Ubuntu 22.04. Older ones need an older build base, only if a friend has one.
- An unsigned Windows program shows a warning before its first start, and where Windows 11 has Smart App Control on it does not start at all: a friend has to turn that protection off for everything or play elsewhere. Only a signature mends it. Read on 2026-12-26: Microsoft's own signing service takes private persons in the USA and Canada only (its forum, not its documents); the SignPath Foundation (https://signpath.org/terms) signs open source for free, under its own name and by hand for each release, but only what has already been released and is known. So the first releases go out unsigned whatever the owner thinks of signing. Nothing builds on macOS yet.
- Never seen on a real Windows machine: the firewall's question, SmartScreen, Smart App Control, a double click, sound. The player text's words for them are from Microsoft's pages and memory.
- A release must be packed from a pushed commit, since the player text names the commit as the source the licence promises.
- Left from the Linux zip: a double click was not tried in a real file manager, nor Wayland or sound; Arch's hostname may not know -I, which the player text uses; the client's bytes hold the builder's home folder, so two hosts do not pack the same bytes.
- The owner chose "you" (2026-12-28, publishing): the zips wait as a draft until they have tried them. They wrote with it: "we'll put it up on surge at horse-and-sword.surge.sh", so friends download from there. Still to find out: whether surge takes files of the zips' size, and whether the zips lie there or the page links to GitHub's.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
Landing, once U-OEMJQUXPKDAA5JMN is on main.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- The trial tag `v0-trial` on `78fa5057`: both zips packed, each played from as unpacked, alone and against its own server, and put in a draft release (https://github.com/bvbahr/horse-and-sword/actions/runs/53049773838). The tag moved to `46282c05`: the draft got the new zips and kept the words it had been given (https://github.com/bvbahr/horse-and-sword/actions/runs/53050418745). Tag and draft are removed; removing a tag starts no run.
- The Linux trial fails as it should on a zip without `libSDL3.so.0`, on a client or a server that may not be started, on a player text that names no clean commit, and on a system with an SDL3 of its own.
- The release script with a stand-in for `gh`: it makes a draft, fills the one that is there, and changes nothing where the release is published, the tag has moved or is gone.
- With U-OEMJQUXPKDAA5JMN merged in (`0c5117f7`): `mise run check` passes, and the Linux zip packed from it plays in a clean Ubuntu 24.04. The Windows workflow, whose setup is a shared action now, passed on `78fa5057` (https://github.com/bvbahr/horse-and-sword/actions/runs/53049772865).
- GPT 6.3 astra reviewed it twice (gpc21:/opt/coding/share/horse-and-sword/zips-from-a-tag/reviews/). It would not land it for two things that were judged small: a release published in the second in which a run fills its draft (said in D-2QHPM7QSSPAJSAIP), and tags with `#` or `%` in them, for which the release script stops.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: a release waits as a draft and holds the very zips that were played from: D-2QHPM7QSSPAJSAIP
- [x] learning: `xvfb-run` as a container's first process: L-XW4QOTROH2VN5BZP
- [x] backlog: lint the workflows and actions: B-GALVD2MFVPCBNIXA
- [x] backlog: the page friends download from: B-E4E4JWWF4W4WIPO2

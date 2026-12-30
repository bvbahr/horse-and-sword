---
created: 2026-12-21
---

# B-JC2NYBOWIDDRQ5PO Download-and-run releases: a GitHub workflow makes Windows and Linux zips from a tag

## Why
A player who wants to play solo should download one zip, unpack it and run one program. The client already hosts its own battle on a thread when started without --join (D-Y2CTB5SOQUWWXMAL), so the missing parts are the starting point and the packaging. The owner wants it, not urgently (2026-12-21).

## Done-when
- A pushed tag v* runs a workflow that packs on Windows and in the pinned Debian 13 container, and attaches both zips to a GitHub release
- Each zip is smoke-run as unpacked: Windows under Mesa's llvmpipe, Linux in a clean container with no SDL3 installed

## Notes
Read L-PYKJ4F7LKGPFOMAQ (SDL3 pinned in two places) and L-WGJOKQOQQFJ2IAEV (release C may fuse multiply-adds) first.
- The start without flags, content beside the program and both zips are done (U-RIJTR3U3S4TTBSZX, U-RV5PV75KN2XF4EZN): `mise run pack` makes the one of the system it runs on, and the Windows workflow plays from its own as unpacked. What is left is the tag, the release, and Linux's trial in a clean container.
- Whether a release waits as a draft or goes out by itself is asked on drive-calls/2026-12-26h-with-friends (publishing). The repo is public, so a published release is a public download.
- Built on Debian 13 the Linux programs need glibc 2.38, read from the programs: Ubuntu 24.04, Fedora 40, Debian 13 and newer, not Debian 12 or Ubuntu 22.04. Older ones need an older build base, only if a friend has one.
- An unsigned Windows program shows a warning before its first start, and where Windows 11 has Smart App Control on it does not start at all: a friend has to turn that protection off for everything or play elsewhere. Only a signature mends it. Read on 2026-12-26: Microsoft's own signing service takes private persons in the USA and Canada only (its forum, not its documents); the SignPath Foundation (https://signpath.org/terms) signs open source for free, under its own name and by hand for each release, but only what has already been released and is known. So the first releases go out unsigned whatever the owner thinks of signing. Nothing builds on macOS yet.
- Never seen on a real Windows machine: the firewall's question, SmartScreen, Smart App Control, a double click, sound. The player text's words for them are from Microsoft's pages and memory.
- A release must be packed from a pushed commit, since the player text names the commit as the source the licence promises.
- Left from the Linux zip: a double click was not tried in a real file manager, nor Wayland or sound; Arch's hostname may not know -I, which the player text uses; the client's bytes hold the builder's home folder, so two hosts do not pack the same bytes.
- The owner chose "you" (2026-12-28, publishing): the zips wait as a draft until they have tried them. They wrote with it: "we'll put it up on surge at horse-and-sword.surge.sh", so friends download from there. Still to find out: whether surge takes files of the zips' size, and whether the zips lie there or the page links to GitHub's.

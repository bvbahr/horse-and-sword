---
created: 2026-12-21
---

# B-JC2NYBOWIDDRQ5PO Download-and-run releases: a GitHub workflow makes Windows and Linux zips from a tag

## Why
A player who wants to play solo should download one zip, unpack it and run one program. The client already hosts its own battle on a thread when started without --join (D-Y2CTB5SOQUWWXMAL), so the missing parts are the starting point and the packaging. The owner wants it, not urgently (2026-12-21).

## Done-when
- `mise run pack` makes the Windows zip too: the optimised client and server (MSVC), SDL3.dll beside them as windows.yml fetches it, content/, the licence texts and the player text in Windows' own words
- A pushed tag v* runs a workflow that packs on Windows and in the pinned Debian 13 container, and attaches both zips to a GitHub release
- Each zip is smoke-run as unpacked: Windows under Mesa's llvmpipe, Linux in a clean container with no SDL3 installed

## Notes
Read L-PYKJ4F7LKGPFOMAQ (SDL3 pinned in two places) and L-WGJOKQOQQFJ2IAEV (release C may fuse multiply-adds) first.
- The start without flags, content beside the program and the Linux zip are U-RIJTR3U3S4TTBSZX.
- Whether a release waits as a draft or goes out by itself is asked on drive-calls/2026-12-26h-with-friends (publishing). The repo is public, so a published release is a public download.
- Built on Debian 13 the Linux programs need glibc 2.38, read from the programs: Ubuntu 24.04, Fedora 40, Debian 13 and newer, not Debian 12 or Ubuntu 22.04. Older ones need an older build base, only if a friend has one.
- An unsigned Windows program shows a warning before its first start; signing costs money and is left for later. Nothing builds on macOS yet.
- PowerShell starts a program of the current folder only as `.\name`, so the line a host prints for a friend on Windows must begin so.
- A release must be packed from a pushed commit, since the player text names the commit as the source the licence promises.
- Left from the Linux zip: a double click was not tried in a real file manager, nor Wayland or sound; Arch's hostname may not know -I, which the player text uses; the client's bytes hold the builder's home folder, so two hosts do not pack the same bytes.

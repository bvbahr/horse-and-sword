---
created: 2026-12-21
---

# B-JC2NYBOWIDDRQ5PO Download-and-run releases: a GitHub workflow makes Windows and Linux zips from a tag

## Why
A player who wants to play solo should download one zip, unpack it and run one program. The client already hosts its own battle on a thread when started without --join (D-Y2CTB5SOQUWWXMAL), so the missing parts are the starting point and the packaging. The owner wants it, not urgently (2026-12-21).

## Done-when
- The client started with no flags opens a playable solo battle (today it opens render_bench), and finds content/ beside its own executable, not in the current folder
- A pushed tag v* runs a workflow that builds the optimised client on Windows (MSVC, SDL3.dll beside the exe, as windows.yml fetches it) and Linux (the pinned Debian 13 container, libSDL3.so.0 beside the binary with an $ORIGIN rpath), and attaches one zip per platform with content/ and the licence texts (EUPL, CC-BY-SA, SDL's zlib) to a GitHub release
- Each zip is smoke-run as unpacked: Windows under Mesa's llvmpipe, Linux in a clean container with no SDL3 installed

## Notes
Calls for the owner, to put on a sheet when this is picked (recommendation first):
- Publishing: the workflow makes a draft release and the owner publishes after trying the zips (recommended), or it publishes on the tag. The repo is public, so a published release is a public download.
- Linux floor: built on Debian 13 the binary needs glibc 2.41 (Debian 13, Ubuntu 25.04+, Fedora 42+, Arch), not Ubuntu 24.04. Older systems need an older build base and SDL3 built from source. Start with the newer only (recommended).
- Windows signing: unsigned shows a SmartScreen warning; signing costs money and setup. Later (recommended).
- macOS: not now; nothing builds there yet.
Read L-PYKJ4F7LKGPFOMAQ (SDL3 pinned in two places) and L-WGJOKQOQQFJ2IAEV (release C may fuse multiply-adds) first.
- The start without flags, content beside the program and the Linux zip are U-RIJTR3U3S4TTBSZX; what is left here is the Windows zip, the workflow from a tag and the owner's calls above.
- The owner's calls are on drive-calls/2026-12-26h-with-friends (linux-age, publishing); signing is left for later there.

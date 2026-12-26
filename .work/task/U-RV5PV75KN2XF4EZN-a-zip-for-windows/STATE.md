---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2026-12-26
success_criteria:
  - One task packs a Windows zip whose programs start, unpacked, on a Windows without our tools, SDL3 or a compiler's runtime
  - 'The Windows workflow makes that zip and plays from it as unpacked: alone, and a client that joins its server'
  - The zip holds every licence text it owes and a player text in Windows' own words
---

# task/a-zip-for-windows

## Purpose
The owner's friends play on Windows. One of them should unpack a zip and play, with nothing to install, as on Linux.

## Scope
In: `mise run pack` on Windows; the player text for Windows; a check in the Windows workflow that plays from the unpacked zip.
Out: the workflow that releases from a tag and how a release goes out (B-JC2NYBOWIDDRQ5PO, the owner's call); signing; what a failed start says (U-5PVN43U2HC7HESMF).

## Context & constraints
- GitHub's runner is the only Windows we have, and it has the compiler and its runtime, which a player's machine lacks. What the programs need is therefore read from the programs.
- The zip is not put anywhere the public can fetch it before the owner has said how releases go out.
- What a zip holds must be free to ship (D-472JAFC3SW525AZP), with its licence texts.

## Next
Merge, record, close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 200b109, on GitHub's Windows machine (run 51986251288, green): the packed programs and SDL3.dll import only what Windows brings, and no Visual C++ runtime; the zip, unpacked into a folder with a space and letters outside ASCII, played alone and joined its server by the line the server printed, typed in PowerShell. Command Prompt does not take that line, as the player text says. The Linux zip has main's files, and the same bytes twice.
- Independent review of deaf80b, the merge with main: nothing high, may be merged. Main's Linux zip and this one hold the same 191 files, byte for byte but for README.txt. Two mediums, both sentences of the player text: a host who once refused the firewall's question is never asked again, and Smart App Control offers no way past it; both go into the fix round with four lows.
- 8fc7b62 on GitHub's Windows machine (run 51992293683, all green): the unpacked zip plays alone, joins its server, and the battle goes on from the save the player text's line makes. Two Linux packs had the same bytes, and the check passes. The fix round took in the review's findings but the one on cmake, which is in the backlog.
- The lead's look at the fixes: Microsoft's pages confirm where Smart App Control is turned off, and that it may not be turned on again, which the text now says too (a sentence after the last Windows run). Not seen on a real Windows machine: the firewall's question, SmartScreen, Smart App Control.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: SDL as its project builds it, and the programs held to what Windows brings → D-OZVOCD3MYQ47P4CY
- [x] learning: mise writes its lock file anew on Windows with its own line endings, so a checkout with Windows' endings differs from its commit → L-EXR6TH4WKIOZM7PB
- [x] backlog: the black console window beside the game on a double click on Windows (FreeConsole when the game is its only process), with an icon and a signature; the owner judges → B-2FNZ2PLRVUS2VZDR
- [x] backlog: mise run pack fetches cmake on Windows, which only the Linux pack uses (support) → B-GRVFD7RKEQ57XNWA
- [x] backlog: with Smart App Control on, Windows 11 does not start an unsigned game at all, and only a signature mends it; to weigh with the owner's call on releases (B-JC2NYBOWIDDRQ5PO)

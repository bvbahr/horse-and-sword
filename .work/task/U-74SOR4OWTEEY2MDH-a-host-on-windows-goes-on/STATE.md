---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - It is known, and written down, whether selected text holds up a host in battle and as it ends, and it is mended if it does
  - A host whose network goes and comes back goes on with its players, or says why not
  - mise run check passes on the merged code, GitHub's Windows run is green, and an independent review leaves nothing at medium or above
---

# task/a-host-on-windows-goes-on

## Purpose
A battle hosted on Windows does not stop for its players because the host selected a line in the console, or because their Wi-Fi was gone for a moment.

Both have only been read about. Selecting text in a Windows console stops a program at its next line of output. What Windows tells a bound UDP socket when the address it is bound to goes is not known. Hosting from inside the game (U-3BKRM5JP4FZYRD4R) brings more hosts on Windows, and the first evenings over the internet will have some.

## Scope
In: the server and a client that hosts, on Windows, with text selected in its console, in battle and as it ends; the same client's window while that text is selected; a host whose address goes and comes back, bound to that address and to all; what is mended for either.
Out: macOS; a new address after the network is back (a friend joins again by a new line); the start screen's own pages; a router or provider that drops a connection.

## Context & constraints
- From U-VK7TW5CX2L56CF6Y (merge `9bfd1a1`), where both were named and not tried.
- Windows can be tried on GitHub's runner only, by `workflow_dispatch`; the lead pushes and starts the runs. The runner has a console and can press keys in it (gpc21:/opt/coding/share/horse-and-sword/window/trial-tools/), and can give itself an address and take it away.
- The line to send to friends is printed in the console, and the player copies it from there: selecting must go on working.
- `core/net/c/udp.c` and `core/net/udp.pmr` take a failure they do not know for the address's own, and give a socket up after five seconds of nothing but unknown failures.
- U-3BKRM5JP4FZYRD4R is being built next to this and changes `core/net/serve.pmr`, `client/main.pmr` and `client/stage.pmr`: touch little there.
- Code by a sonnet subagent at effort xhigh; review by GPT 6.3 astra through pi (the owner, 2026-12-31).

## Next
Nothing but the landing.

## Evidence
- As the game was, text selected in conhost broke a bound in every case, in one of them (nothing to say, then Close) by 27 ms alone: the host stood for 9.7 s (267 ticks not played), 9.3 s and 28.9 s, until the selection was let go; asked to end by Close or taskkill while stuck it was killed after 5 s with no save, by Break or log off it went on for 15 s and more. In Windows Terminal nothing stopped (Windows run 53073088391, on the throwaway branch `a-host-on-windows-trial` at `90fc001f`).
- On Linux a terminal stopped with Ctrl+S and a full pipe do the same: the host stood for the 5.3 s that the output was shut, and SIGINT left it running.
- A host whose address, adapter or route was gone for 12 s met every bound, bound to the address and to all: it lived, ticked, said why, and its player had their own seat back (the same run, and two network namespaces on Linux). The bounds were written before either.
- With the lines queued, the same text selected in conhost holds up nothing (Windows run 53078569612, on the throwaway branch at `2a9537cf`): the host went on, and its lines came in order once the text was let go; asked to end by Close, taskkill, Break and log off, by a return from `main` and by `os::exit`, it ended 1.05 to 1.2 s after it was asked, with its own exit code, while the writer was inside its write, with a save made 38 to 186 ms after it was asked that a second server went on from.
- New snapshots come after the network is back, which none of those cases showed: with the host's or the client's address gone for 12 s on Linux, the client showed a tick later than the host's at the return 1.0 s after it, and was 1 and 2 ticks behind the host at 10 s (one run of each, real processes, ticks logged by a throwaway build of `b0055ede`).
- Step 1 and the server's part of step 3: `mise run check`, the smoke runs, `net:hash` (as before) and `check:traps` passed on `c56d97dc`. The three Linux tests of the real server (a full pipe with a player who goes silent and comes back, SIGINT with the pipe full, a reader that has gone) each fail with the lines printed as before.
- GitHub's Windows run 53082158496 on `c56d97dc`: both new cases passed in 63 s together, the server gone 1076 ms (Break) and 1073 ms (Close) after it was asked with the text selected, its save 75 and 56 ms after. The run as a whole failed, in "Refuse a graphics driver that is too old": the client queued why it would not start and ended before it was written, which step 2 mends.
- GitHub's Windows run 53092491478 on `c447271d`, the client's lines and the mends of the server's among them, passed whole. With the text selected the server saved 133 ms (Break) and 81 ms (Close) after it was asked and was gone after 1148 and 1086 ms; a client that hosts for itself drew on, its lines came in order once the text was let go, and it was gone 1056 ms after its window was closed. The refused graphics driver is told of again.
- On the same commit `mise run check`, `check:traps`, the smoke runs and `net:hash` (as before) passed, and two games played by keys held in every point. Each new test was seen failing with its fault.
- GPT 6.3 astra found one medium and four low in the client's part, and held all five mended in its second look (shelf, `host-lines/reviews/client-part-r1.md` and `-r2.md`); the two low ones it then found, both in tests, are mended as well. On `347df274` `check:traps` (661 passed, 0 failed), the smoke runs and `net:hash` passed.
- GitHub's Windows run 53094878259 on `43677502`, with the mends of the review, passed whole: saved 151 and 114 ms after it was asked, gone after 1159 and 1134 ms, the client 1039 ms after its window was closed. What came after it changes tests on Linux alone, and main's lock files, which had their own Windows run. With main merged in (`a7882bc8`) `mise run check` and `check:traps` (662 passed, 0 failed) passed.
- Not tried: a Windows 10 machine, two machines with a real adapter, Pause or Ctrl+S on Windows, and a guest's client with its own text selected.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: one queue for every line, and no thread of a battle waits for the console → D-MBVPHXXIKLJOEF36
- [x] learning: pomar's print holds one lock for the whole process and its exit takes it too → L-6F5GEYGZ6PIPQNH4
- [x] backlog: `--observe --skill-readout` on the default battle (5,040 fighters) panics, older than this task → B-ZTTAFIR6NUWPBXGK

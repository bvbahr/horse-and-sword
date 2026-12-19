---
phase: finalize
parent: U-CU3XTACESHQUN24O
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - The evaluation compares toolchain, friction, FFI, correctness and performance
  - Every finding is attributed to the language, a library or our design. A cost counts against pomar only if Rust would avoid it, and a missing library counts against pomar only if this game needs it within M0 and Rust would provide it
  - It is drawn from the slices' learnings and from darg's existing pomar learnings, not written from memory
  - The owner can read it and make the exit call
  - Findings are recorded as learnings on the evaluation dimensions (toolchain, friction, FFI, correctness, performance), each attributed to the language, a library or our design
---

# slice/s-evaluation

## Purpose
Write the language evaluation that lets the owner make the exit call, in the form darg-pomar used (D-ZGDPJIVDXUXGOJBF).

## Scope
In: The written verdict, from the learnings of every other slice.
Out: New measurements: it only reads what the spikes produced.

## Context & constraints
The gate judges only failures the language causes (D-YYKSCS6TKRTJYGEJ). A missing library counts against pomar only if this game needs it within M0 and Rust would provide it: CEL, UDP and serialization do, while the missing Vulkan binding costs nothing as long as OpenGL suffices (D-QW32LQPJMJ5U6ITM).

## Next
Evaluation merged (e75384a). Three Opus validators check all 55 learnings against code, pomar 0.1.2 and the records (owner's ask); then one verifier over their corrections, the doc updated if any bear on it, then the owner's M0 exit sheet.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Criterion 1 holds: docs/m0-evaluation.md compares pomar with Rust on toolchain, friction, FFI, correctness and performance, one section each, after the gates table
- Criterion 2 holds: every finding names its cause (language, library, ecosystem or our design) and what Rust would have done; only UDP, flush, swap/tuples, JSON strictness, CEL and the operator-line hazard are marked as counting against pomar
- Criterion 3 holds: every claim cites a record (all 50 prior learnings read, the decisions, gate.jsonl, the closed slices through dp dig) or darg-pomar's records as darg-pomar:<path>; after review, every std-gap claim was rechecked against pomarlang v0.1.2's source (std has a BinaryHeap, which the first draft missed; no UDP, no public flush, no signals, no swap, no tuples, unknown JSON keys ignored, BadJson without a document all hold), and the statement split was tried with each leading operator in pomar 0.1.2 (only `-` and `&` pass check --deny-warnings; the program prints 10)
- Criterion 4 is the owner's to confirm: the verdict (keep pomar), its reasons and the risks that would change it come first, phone-sized
- Criterion 5 holds: the findings not yet learnings are recorded on their dimensions with attribution: L-QOMVWHCSGFUU5BKG (correctness, language), L-SZ53P3KWBO5EP66F (toolchain, library), L-IZZOOWSF6KHSDAI6 (correctness, library), L-MHF2K35BZTR73L4Y (friction, library), L-SYBFOU4YDMT7VOOW (toolchain, language)
- Review fix round: thread allocation restated after L-YIIHWFQG5A7WSGL2's correction; the statement split narrowed to - and & (searched: no line starts with -, the & lines are call arguments); std's BinaryHeap acknowledged; a races bullet added; Rust's release overflow wrap and build-time expectation corrected; verdict risks given triggers; switching cost counted (11,510 lines of pomar, 179 of C); L-GDSGKC43TNDNTCXZ and L-2WBD3TEPZOA4AU25 attributions corrected
- All 55 learnings validated at the owner's ask by three Opus validators against the code, pomar 0.1.2's source and spec, gate.jsonl and closed units, with small programs for language claims: 32 hold, 23 corrected in place (batches of 7, 6 and 10) (figures, attributions, mechanisms), none stale. The doc follows: release checks cost 1 to 7 % (not 10 to 13: --unchecked drops only overflow and conversion checks), 4 threads buy the median tick (3.2x) but not the p99 tail (1.2x, noisy), float contraction is live in GCC's default mode (latent until arm64), read_file fails NotFound on procfs, the arena's lazy commit is the library's.
- The owner read the evaluation and made the exit call on drive-calls/2026-12-19e: keep pomar; asks 1, 3, 4 to file.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] backlog: the owner decides which upstream fixes to ask pomar for (docs/m0-evaluation.md, After M0); none is filed
- [x] process: D-LRKL7YDBLC24CA6T is accepted and its Why says the owner chose our CEL subset over a comparison, but its Consequences still says the status is proposed with an open question about measuring a Rust CEL crate; the owner settles which holds (settled on main: d32d745, cd6e1b1)
- [x] process: the milestone's open Harvest item on whether pomar's threading needs a job system is answered by L-5WB3JRGUEWTIHQZC (no); ticked on main in 7db1ab1
- [x] backlog: make `mise run check` refuse a pomar line that starts with `-` or `&` as a continuation of the line before (L-QOMVWHCSGFUU5BKG), while accepting a `&` argument of a call split over lines, as in core/campaign/rules.pmr:120-121 (the line before ends in `(` or `,`); it closes the silent statement split here until upstream warns
- [x] backlog: find what holds the 4-thread sim's p99 tail (3.49 ms at 0c54d3c against about 1.45 ms at s-battle-sim; five repeats spread 1.99 to 4.29 ms); within the 8 ms bar
- [x] backlog: pin float contraction off (-ffp-contract=off or equivalent through pomar's build) before any arm64 build, since GCC's default GNU mode fuses multiply-adds where FMA exists and the sim must match across hosts (L-WGJOKQOQQFJ2IAEV)
- [x] backlog: the battle save holds no formation orders or avatars, which now carry state across ticks (L-WOHG5J7H6X2YY4HE); save and resume must hold them before a hosted session resumes a battle
- [x] process: darg-pomar L-3N4AVYYDKHPOP5PS says pomar's C build is ISO mode, false for program code and, in a release build, for the runtime too (only the library, cross-target and prebuilt debug runtimes get -std=c99); it is the owner's other repo, so it is reported, not edited

## Log
- 2026-12-19 initialized
- 2026-12-19 rescoped slice/s-evaluation → slice/s-evaluation (parent U-X2R623NFC4KSJKA2 → U-CU3XTACESHQUN24O)
- 2026-12-19 owner: asked about C3 as a fallback and kept Rust as the only comparison
- 2026-12-19 phase initialize → execute
- 2026-12-19 drafted docs/m0-evaluation.md and recorded five learnings; independent review and the owner's exit sheet next
- 2026-12-19 fixed the independent review's findings in docs/m0-evaluation.md and its learnings, after merging main
- 2026-12-19 fixed the verifier's low findings: gate sources per row, triggers that can fire, attributions restored, macOS watched
- 2026-12-19 Learnings validated (three batches merged on branch learnings-validation), doc and a code comment corrected to match
- 2026-12-19 Wording fixes from the verifiers: float contraction named in the summary, the runtime's compile mode, the mark errors, the counts and six nits
- 2026-12-19 Owner's exit call: keep pomar (D-IOSZ6IHYW35NDQXJ supersedes D-YYKSCS6TKRTJYGEJ); upstream asks 1, 3 and 4 chosen, drafts on dert
- 2026-12-19 phase execute → finalize

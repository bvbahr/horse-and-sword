---
phase: execute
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
An independent review of docs/m0-evaluation.md, then the owner's M0 exit sheet.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Criterion 1 holds: docs/m0-evaluation.md compares pomar with Rust on toolchain, friction, FFI, correctness and performance, one section each, after the gates table
- Criterion 2 holds: every finding names its cause (language, library, ecosystem or our design) and what Rust would have done; only UDP, flush, swap/tuples/heap, JSON strictness, CEL and the operator-line hazard are marked as counting against pomar
- Criterion 3 holds: every claim cites a record (all 50 prior learnings read, the decisions, gate.jsonl, the closed slices through dp dig) or darg-pomar's records as darg-pomar:<path>; std gaps checked against pomarlang v0.1.2's source, and the operator-line hazard reproduced with pomar 0.1.2 (pomar check --deny-warnings passes, the program prints 10)
- Criterion 4 is the owner's to confirm: the verdict (keep pomar), its reasons and the risks that would change it come first, phone-sized
- Criterion 5 holds: the findings not yet learnings are recorded on their dimensions with attribution: L-QOMVWHCSGFUU5BKG (correctness, language), L-SZ53P3KWBO5EP66F (toolchain, library), L-IZZOOWSF6KHSDAI6 (correctness, library), L-MHF2K35BZTR73L4Y (friction, library), L-SYBFOU4YDMT7VOOW (toolchain, language)

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] backlog: the owner decides which upstream fixes to ask pomar for (docs/m0-evaluation.md, After M0); none is filed
- [ ] process: D-LRKL7YDBLC24CA6T is accepted and its Why says the owner chose our CEL subset over a comparison, but its Consequences still says the status is proposed with an open question about measuring a Rust CEL crate; the owner settles which holds
- [ ] process: the milestone's open Harvest item on whether pomar's threading needs a job system is answered by L-5WB3JRGUEWTIHQZC (no)

## Log
- 2026-12-19 initialized
- 2026-12-19 rescoped slice/s-evaluation → slice/s-evaluation (parent U-X2R623NFC4KSJKA2 → U-CU3XTACESHQUN24O)
- 2026-12-19 owner: asked about C3 as a fallback and kept Rust as the only comparison
- 2026-12-19 phase initialize → execute
- 2026-12-19 drafted docs/m0-evaluation.md and recorded five learnings; independent review and the owner's exit sheet next

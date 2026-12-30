---
phase: finalize
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; claude lead
created: 2026-12-29
success_criteria:
  - A one-file commit takes under 10 s on gpc21 at a load of 15 or less
  - In a scratch clone, a push to main is refused for unchecked code that came by merge, fast-forward or direct commit, and accepted for checked code and for a records-only change
  - A release client or server built after 'build, edit, build, undo the edit' is a fresh build, and one with nothing changed since a clean build is skipped
  - GitHub still runs every suite on each push to main
---

# slice/s-fast-commits

## Purpose
A commit takes seconds, the tests run once for each version of the code, and GitHub's main takes only code whose tests have passed. The owner asked for it on 2026-12-29, since a one-file commit took over four minutes.

## Scope
In: the git hooks, the check tasks, a task that lands a branch on main, a guard on pushes to main, and skipping release builds of the client and server whose code has not changed.
Out: what the tests cover and how long each takes, GitHub's workflows beyond their comments, and skipping debug builds or anything that measures.

## Context & constraints
- Static analysis still gates every commit (PILLARS.md); only the tests move.
- Several leads share the main checkout, so nothing may hold its index for minutes or run over their staged files.
- The hooks come from each worktree (`core.hooksPath` is relative), so open worktrees change only when they merge main.
- The tests' cost is in running them, not in compiling: debug builds take under 0.2 s, release builds of the client about 10 s.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->
Nothing: all is on main when this is closed.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Commit time: 2.4, 2.5 and 2.3 s for a one-file commit on gpc21, each at a load of 10.0 (2026-12-29); the hook before took 264 s.
- An independent review found that the records check read the checkout and not what is staged, so one agent's unfinished record blocked another's commit; the hook now checks the records in its own copy, and the three cases it was shown with behave.
- Merge commits at a load of about 45 took 6.7 and 7.6 s (2026-12-30).
- The gate, tried through the real `pre-push` hook on a scratch clone and a bare origin (2026-12-30): unchecked code is refused as a direct commit, by fast-forward and by merge; a docs-only commit and code with a recorded pass are accepted. The pass was written by `record_pass`, the function a passed run calls.
- The gate in use: `mise run land` took two branches to GitHub on 2026-12-30, in 4.6 and 4.8 s (`8c7e2dcd`, `038890aa`).
- A second review found four ways to earn a pass that a commit's own files did not deserve; the tests now run on a copy of the commit, and all four are refused.
- GitHub's linux workflow passed on `038890aa` with every suite (run 52641726223). The three runs before it were cancelled by newer pushes, not failed.
- Release builds, with the real compiler in a scratch clone (2026-12-30): build, edit, build, undo, build made each program afresh, and with nothing changed the build was skipped, in 0.05 to 0.2 s where the client takes 10 to 11 s and the server 5 to 10 s. `toolchain/release-test.sh` holds these cases.
- A third review, by one who did not write it, found that the new test could commit to the real repository when a rebase in a linked worktree ran it, a skip for source that git hides from its status, and two smaller faults. All four were run again after the fixes and behave.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

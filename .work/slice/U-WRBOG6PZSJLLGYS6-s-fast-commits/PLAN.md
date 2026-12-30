# Plan

The owner approved this on 2026-12-29 (dert sheet drive-calls/2026-12-29-fast-commits: `main-gate: lookup`, `release-builds: played`, `fastpath-branch: retire`, `start: yes`, fast commits first).

## Steps
- [x] Fast commits, landed on their own: `check:static` splits into `check:quick` and `check:tests` and keeps its name for both, since GitHub calls it. `pre-commit` and a new `pre-merge-commit` run `check:quick` and `dp check` on a copy of what is staged, and no tests. A bad record blocks the commit, as a bad check does.
- [x] The branch `pre-commit-docs-fastpath` is deleted here and on GitHub once fast commits are on main.
- [x] Tests once per version of the code: `mise run check` records a fingerprint of git's tree without `.work/` and `docs/` in `HAS_BUILD` when everything passes on a copy of the commit, and skips the tests of a fingerprint it holds. The suites run side by side here, with a longer limit per test, and in sequence with today's limits on GitHub.
- [x] Two full checks at once are measured, to decide whether they must queue. They do: side by side they end no sooner, and tests go over their time limits.
- [x] The gate on main: `mise run land <branch>` refuses a merge result whose tests have not passed, makes the merge commit away from the shared checkout, moves main forward to it and pushes that commit. `pre-push` runs the quick checks on a commit pushed to main and refuses a fingerprint that is neither recorded nor GitHub's own; it runs no tests.
- [x] `client-release` and `server-release` skip a build whose stamp matches (fingerprint, pomar, C compiler, SDL package, build settings) and whose program exists. The stamp goes before each build and comes back only after a clean success; extra arguments always build and leave none. Whatever measures always builds.
- [x] D-7DO6DI24HRMFYMX5 replaces the decision to run the tests in the hook, and `AGENTS.md`, `README.md` and the comments that say otherwise follow.

## Children
None: one worker takes the steps in order, and each lands when it is reviewed.

## Verification
- Commit time: a one-file commit timed on gpc21, with the load beside it.
- The gate and the stamps: tried in scratch clones with a local bare repository as origin, one case for each line of the criteria.
- GitHub: the linux workflow's run on main after each landing.

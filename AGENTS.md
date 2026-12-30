commit often ; commit coherently ; commit as you go
adhere to the project's rules and pillars (PILLARS.md)
do not take short cuts for code that will be merged

The game is pre-pre-alpha: no compatibility (saves, wire formats), balance or unchanged outcomes are owed to anybody. Take the simpler or faster design, and do not hold a change to an old digest.

Work here runs through dev-proc: run `dp status` before changing anything.

Everything runs through `mise` tasks (`mise tasks ls`), so the pinned pomar is the one used, and on Linux clang with the flags it needs, where a `pomar build` by hand takes the host's `cc`; `mise run hooks` once per clone to make git run the quick checks at each commit. A worktree runs the hooks of its own branch, so merge main into an old branch before anything else: without `pre-push` it can push untested code to main. The hooks run no tests, and a push to main is refused until the tests have passed on the merged code: commit, merge main into the branch, `mise run check`, then `mise run land <branch>`. A fresh Linux host needs the packages in `toolchain/apt-packages.txt` first. `.githooks` already runs dp's checks, so `dp hooks install` is not needed.

Build output and caches go under `$HAS_BUILD`, never into any other directory.

The world, its names and its look are our own. Never copy another game's content into the repo.

## Drive

- parallel: set per clone in @AGENTS.local.md (git-ignored); 2 when it is absent
- test: `mise run check`, with everything committed and main merged in, so that the pass is for the code that landing makes
- light-test: a records-only change (only `.work/`, docs) runs `dp check` and `reuse lint`
- integrate: `mise run land <branch>` after review, which merges to main and pushes; never a plain `git merge` on main, since untested code in the local main blocks everybody's push. A records-only commit made on main goes out with `git push origin main`, or with `mise run land main` when origin has moved on
- owner-only: art direction and look, feel and balance, scope and cornerstone calls, the M0 exit call
- review: the unit's `## Evidence`; owner calls go on a dert sheet under the shelf's drive-calls/

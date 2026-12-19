commit often ; commit coherently ; commit as you go
adhere to the project's rules and pillars (PILLARS.md)
do not take short cuts for code that will be merged

Work here runs through dev-proc: run `dp status` before changing anything.

Everything runs through `mise` tasks (`mise tasks ls`), so the pinned compiler is the one used; `mise run check` before a commit, and `mise run hooks` once per clone to make git run it. A fresh Linux host needs the packages in `toolchain/apt-packages.txt` first. `.githooks` already runs dp's checks, so `dp hooks install` is not needed.

Build output and caches go under `/scratch/$USER/horse-and-sword`, never into the checkout, /tmp or ~.

The world, its names and its look are our own. Never copy another game's content into the repo.

## Drive

- parallel: set per clone in @AGENTS.local.md (git-ignored); 2 when it is absent
- test: `mise run check` once s-toolchain provides it; until then, review only
- light-test: a records-only change (only `.work/`, docs) runs `dp check` and `reuse lint`
- integrate: merge to main after review and the checks that apply, then push
- owner-only: art direction and look, feel and balance, scope and cornerstone calls, the M0 exit call
- review: the unit's `## Evidence`; owner calls go on a dert sheet under the shelf's drive-calls/

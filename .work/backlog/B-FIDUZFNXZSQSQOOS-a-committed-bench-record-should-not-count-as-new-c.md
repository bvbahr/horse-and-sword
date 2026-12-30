---
created: 2026-12-30
---

# B-FIDUZFNXZSQSQOOS A committed bench record should not count as new code

## Why
`bench/results/gate.jsonl` counts as code in the fingerprint (toolchain/passed.sh), so committing a gate record, which no test reads, costs a new test run before landing and a new build of the release client and server.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
Leaving it out needs what `docs` and `.work` have: the test copy goes without it, so that a test which starts to read it fails (toolchain/check-copy.sh).

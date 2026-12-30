---
needs: owner
created: 2026-12-19
---

# B-SW7ZGT6S6AWHW3MX File the owner's three pomar asks upstream: the statement-split warning, a public stdout flush, a strict JSON decode

## Why
The owner chose these three of the evaluation's seven on the M0 exit sheet (drive-calls/2026-12-19e). The owner files them under their own account; drafts are made on dert first.

## Done-when
- each of the three is filed upstream, or the owner drops it
- the evaluation's upstream-stall trigger (four weeks without a fix or reply) is dated from the first filing

## Notes
Sources: L-QOMVWHCSGFUU5BKG, L-GDSGKC43TNDNTCXZ, L-HUG73255Z5KKZ3EI, L-L7M6IKQHQ7FZMTYG.
- 2026-12-20: the owner filed the statement-split ask as https://github.com/bbodi/pomarlang/issues/5 (2026-12-19 23:11 UTC); the upstream-stall trigger counts four weeks from then, to 2027-01-16. The flush and strict-JSON asks wait, by the owner's choice, until the maintainer's reception of #5 is clear; drafts on the dert shelf's pomar-asks/.
- A fourth ask, from s-headless-host (2026-12-20): std/log's put should end its print call, so log lines survive while threads run (rt/rt.c's per-thread buffer); see L-GDSGKC43TNDNTCXZ.
- 2026-12-25: #5 is answered by pomar 0.1.3, six days after the filing, so the upstream-stall trigger is off and the reception is clear. The flush and strict-JSON drafts are run again on 0.1.3 and hold; a fourth draft covers the one kind of split line 0.1.3 still takes. All on the dert shelf's pomar-asks/, for the owner to file.
- 2026-12-29: 0.2.0 settles #5 in full: the split in a block's value, which the owner added to the issue on 2026-12-25, is refused too, so the fourth draft is done with. The issue is still open for the owner to close. The flush and strict-JSON drafts are run again on 0.2.0 and hold (the JSON example needs a let _ before its second decode).
- 2026-12-29: the owner closed #5. What is left to file is the flush and the strict-JSON drafts, both brought to 0.2.0 on the shelf.
- 2026-12-30: a new draft on the shelf, pomar-asks/5-clang-release-aliasing.md: with clang a release build can return a stale value, since one struct has another name in each C file. It counts for more than the flush and the JSON ask, because the result is wrong without a word.
- 2026-12-30: and pomar-asks/6-clang-float-cast.md: with clang pomar's own test of unchecked float casts fails in a release build.

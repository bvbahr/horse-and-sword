---
created: 2026-12-20
---

# B-WJT5OYMVPWV72KF4 Re-run the follow-camera render gate on a quiet gpc21

## Why
TODO: the need or problem, and who has it.

## Done-when
- bench-runner reports render-gate-follow from a quiet gpc21

## Notes
render-gate-follow (an extra periodic gate; render-gate-crush stays the gate of record) was measured on a shared gpc21 at load 10-12, before the script walked from its first second: p99 3.0-3.8 ms against 33.3 ms. A quiet bench-runner run is owed, with the full-detail level in the entry if it is to be quoted. Found in U-4LC6PAOCZDNK57BQ.
- 2026-12-23: the owner ruled gpc21 out for measurements, since it is always loaded, and named deb15.lan; its GPU waits for the owner's root step (U-RZFZBSQMAH5J23SH), and which machine and limits count is still to be asked.
- 2026-12-23: deb15.lan's graphics chip is about 14 times too slow for this gate (L-WIQTFDSEZWY7XQXT); the owner is asked which machine and limits count.
- 2026-12-23: the owner dropped 5,000 soldiers on deb15.lan and asked for 1,000: those take 61 ms far off, and close up give no frame at 1080p (L-WIQTFDSEZWY7XQXT). The owner is asked whether gpc21 judges frame times after all, a run that passes under load counting and one that fails being run again.

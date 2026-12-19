---
created: 2026-12-19
---

# B-5HD763YECWHFWHNX Per-tick determinism check, including a Windows run, before netcode relies on replay

## Why
Netcode by lockstep or replay needs every host to compute the same tick; one digest at the end of a run cannot say where two hosts first part.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
Compare a per-tick digest between two runs, at different thread counts, and on the Windows CI build.
- From U-YXL6UXBTDOJOZX52: the campaign tick needs the same check (Linux, Windows, arm64) if its state must match on every host; decide a float-contraction flag (-ffp-contract) with pomar. See L-WGJOKQOQQFJ2IAEV.
- From U-KB27BQXETOFSWKRS (s-windows): covered now are end-of-run digests at 15 checkpoints, at 1/3/4 threads, on two EPYC models plus gpc21 and deb19, gcc/glibc against MSVC/UCRT. Not covered: per-tick digests and arm64.

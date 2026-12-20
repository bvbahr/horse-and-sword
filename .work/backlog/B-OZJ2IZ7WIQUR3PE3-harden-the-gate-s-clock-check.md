---
created: 2026-12-20
---

# B-OZJ2IZ7WIQUR3PE3 Harden the gate's clock check

## Why
TODO: the need or problem, and who has it.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
Low findings from the review of t-gate-paced (bench/runner/main.pmr):
- only the governor's name is judged: a `performance` host with `scaling_max_freq` capped below `cpuinfo_max_freq`, or turbo off, passes; refuse that too;
- a core without a cpufreq folder (offline) is left out of the every-core check;
- the clock is read once per runner run and copied to every record; a sim run lasts well over 25 minutes, so re-read it per record;
- the refusal comes before the bench-name check and before `--dry-run`, so a typo'd bench name reports the governor and a dry run cannot try the pipeline on a refused host;
- `Clock.read` fails the run on a host with no /sys/devices/system/cpu even when that host has no clock policy;
- the refusal says "as root on agent1@deb19.lan"; name the host, not the ssh login;
- `refuse_unheld` is a pure function a test could pin, if D-D4FZG3W2Q7WUFBOS's exceptions cover gate integrity.

---
created: 2026-12-29
---

# B-TADOIBLC6CFR6SAG Find what made the one-thread battle tick 40 % dearer since 27 December

## Why
The one-thread crush battle costs about 40 % more at the median than on 2026-12-27: on deb38, both built with pomar 0.1.3, p50 / p99 went from 2.58 / 3.43 ms at 55fe027e31 to 3.64 / 4.29 ms at 08edabd30e. The gate's 8 ms at p99 still holds, so nothing complained, and from 2026-12-28 the battle benches could not run at all, because the files sent to the host lacked `content/render`. M1 puts more load on the same tick.

## Done-when
- The changes that cost it are named, each with what it costs on one host
- Each of those costs is either brought down or judged worth it

## Notes
- The two are not the same fight: foot speeds were halved and the contact shapes replaced in between, so compare each phase of the tick, not only the total.
- The compiler does not explain it: 0.2.0 and 0.1.3 take the same time on the same code.

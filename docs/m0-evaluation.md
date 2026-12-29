# M0 language evaluation: pomar 0.1.2, against Rust

The M0 exit call stands on this (D-IOSZ6IHYW35NDQXJ). It judges only what the language causes; a missing library counts against pomar only if this game needs it within M0 and Rust would provide it (D-QW32LQPJMJ5U6ITM). The form is darg-pomar's: five dimensions, each finding attributed to the language, a library or our design (darg-pomar D-ZGDPJIVDXUXGOJBF). Every claim cites its record. Rust was not raced on the spikes (the milestone's DESIGN), so the Rust side is expectation, not measurement.

## Verdict

**Keep pomar**, the owner's call on 2026-12-19 (D-IOSZ6IHYW35NDQXJ). Every M0 gate passed with room, and no failure was the language's. pomar cost compile rounds, 1 to 7 % of a sim tick for its release-mode overflow and conversion checks, a few small std bugs and gaps, all worked around and passing, and a compiler flag that must pin float contraction off before any arm64 build, macOS on Apple Silicon included (L-WGJOKQOQQFJ2IAEV).

Rust would have saved a UDP shim, part of the strict content reader and maybe the rule evaluator, all already written. It would have cost the 40 to 70 ms build behind the 0.14 s restart that keeps the battle, the loop the owner named pomar's big win in darg-pomar (darg-pomar L-2YDXHQ7MKJVGSTXM).

What would change it, each with its trigger:

- **The silent statement split.** A line that starts with `-` or `&` (operators that are also prefix operators) silently starts a new statement in 0.1.2, even under `--deny-warnings`; other leading operators are compile errors (L-QOMVWHCSGFUU5BKG). None is in our code. Closed since: `mise run check` refuses such lines, and from 0.2.0 the compiler refuses every one that drops a value.
- **Upstream stalls.** pomar is six days past 0.1.0 and still 0.x (L-SYBFOU4YDMT7VOOW). Trigger: no fix or reply within four weeks of the first upstream report, or a release that breaks the gates with no way back but the old pin. The first report, of the split above, was answered by a release in six days.
- **A need no C shim can meet.** Every gap so far closed with pomar or one C file. CEL had no implementation with a C ABI, only C++, Go, Rust and TypeScript ones (L-T6SFZE6KIAQNHZAJ); we wrote ours. Trigger: a dependency the game needs that has no C ABI and would take more than the CEL evaluator's ~1,100 lines, or about two weeks, to write.

## The gates

| Gate (bar) | Result | Margin |
|---|---|---|
| Sim, 5,000 agents, deb19, 4 threads (p99 ≤ 8 ms) | 3.49 ms | 2.3x |
| Sim, same, 1 thread | 4.11 ms | 1.9x |
| Render, 5,000 agents, crush path, with the host, gpc21 (p50 ≤ 16.7, p99 ≤ 33.3 ms) | 0.92 / 1.48 ms | 18x / 22x |
| Campaign daily tick, deb19 (p99 ≤ 50 ms) | 3.10 ms | 16x |
| Rule evaluator (≥ 1 M conditions/s) | 16.75 M/s | 17x |
| Campaign per frame (≤ 2 ms) | 0.155 ms | 13x |
| Order delay, 8 players, 100 ms round trip, 20 ms jitter, 1 % loss (p99 ≤ 250 ms) | 233 ms | 17 ms |
| Upload a player (≤ 3 Mbit/s) | 0.94 mean, 1.68 worst s | 1.8x |
| Restart that keeps the battle (≤ 1 s) | about 0.14 s | 7x |
| Owner's laptop, 1,000 agents (60 fps, p99 ≥ 30) | 1.09 / 1.58 ms | 15x / 21x |

Sources: the sim, render and campaign rows are bench/results/gate.jsonl at 0c54d3c and b7f3c63 (render-gate-crush is the gate of record, D-4RELTDOUQEOXWSWY); the two netcode rows D-HIF5COZLUTITDA4D; the restart L-TWUAJJ2YKNTXSYSC; the laptop U-TDKFPLVQOBGNZ6VX's Evidence (`dp dig`). On a hosted Windows runner the server, client, sim and netcode were built and run, and the sim and net hashes match Linux (L-GXIFPSDTL62FGHUQ, L-MGV5NNWPDZRJRH4D).

At a 200 ms round trip the order delay is over the bar under either netcode model: 359 ms p99 for snapshots (measured at 100 ms interpolation, before the cut to 66) and 291 for lockstep, so a bad link costs the design, not the language (D-HIF5COZLUTITDA4D, L-4JO4GDILLNCVHJCV). The thin margins are design: an order's delay is the sum of its stages (L-PZYOGZD4NCFPK4H3), and the sim moves more with content tuning than with the language (L-XEHXHN3PGFJNZRYU).

## Findings

**Counts** marks what counts against pomar under the gate's rule.

### Toolchain

- **One pin, one binary.** The archive carries compiler, std and the SDL3, GL and stb bindings; one binary checks, formats and tests. *Language, for pomar*; cargo pins as well, with more parts. (L-QK7SFFJXDRE4ZOIA)
- **Builds in tens of milliseconds.** A 9,700-line debug build takes 40 to 70 ms, release 1.24 s, so the restart is 0.14 s. *Language, for pomar.* Rust's incremental debug rebuild at this size is expected to take seconds (an expectation; not measured in M0), so the restart would likely miss its 1 s bar. No incremental build in pomar, which does not matter at this size. (L-TWUAJJ2YKNTXSYSC)
- **Windows unchanged** with MSVC on a hosted runner. *Language*; Rust likewise. (L-GXIFPSDTL62FGHUQ)
- **std is enough for tooling**: the bench runner is pomar only. *Library, for pomar.* (L-ET2KBFFBKG3NLIDZ)
- **Small bugs, one round each.** `build -o` does not make its folder; bare imports resolve from where `check` runs; `read_file` reports NotFound for procfs files, since it seeks to the end to size the read and procfs refuses the seek, while std's `read_all` works. *Toolchain and library*; cargo and Rust's file reads have none. Fixable upstream. (L-7YZAA2G2DMCQ5WP5, L-67JM3XTFZF6VASZG, L-SZ53P3KWBO5EP66F)
- **Young upstream.** Two fix releases in five days; 0.1.2's deterministic C gives reproducible builds (cross-platform hash equality rests on the sim's IEEE-exact arithmetic instead). *Language*; Rust is mature. A risk, no cost so far. (L-SYBFOU4YDMT7VOOW, L-EOXN2QQK25MEQHQW)
- *No language weight:* SDL3 pinned twice (L-PYKJ4F7LKGPFOMAQ), a CI action on Node 20 (L-M75JRD5KK2AJRT2K), SDL3's offscreen driver (L-KHQHNS7XFNZXOZKE), bisecting a desync (L-ARLB2PIAHUFGAJOG).

### Development friction

- **Errors that teach**: line, column and usually the fix, so each mistake costs one round. *Language, for pomar*; darg found the same (darg-pomar L-AW2FYPJ4AN6OMJFC). (L-23CA2RHMCKIAM2L7)
- **Rules that cost rounds**: call-site mutability marks, three spellings for passing a pointer on, parenthesised `and`/`or` operands that compare arithmetic or a range, warnings that fail because we pass `--deny-warnings`, some of it churn. *Language, and our --deny-warnings for the warnings*; Rust's borrow checker and lints cost rounds too, so it does not count. (L-KHJS5GEKJI53MEUC, L-RHUDYI4JCJ4XKOUH, L-KHVQV6F4F5P33QRQ)
- **No swap, no tuples.** A named struct per multi-value result; `mem::replace` exists. std does have a priority queue (std/collections/binary_heap.pmr); core/graph.pmr keeps its own because std's has no clear or try_push. *Library, and the language by design (no tuples).* **Counts**, small. (L-CLSPHBMBMESCAZSF)
- **println is buffered to a file and std has no public flush**, so status goes to stderr. *Library.* Rust's stdout is line-buffered. **Counts**, small. (L-GDSGKC43TNDNTCXZ)
- **No signals**: the dev loop polls a file, up to a 33 ms tick late. *Library*; Rust's std has none either. Does not count. (L-5NYOI4FDPSFP2PMK)
- **JSON ignores unknown keys** and BadJson names no file, so strictness is our reader plus a round-trip key check. *Library.* serde can refuse unknown keys, but our reader's range and name checks stay ours and serde's errors name no file either. **Counts**, small. (L-LWAZIIKS3D3XNEP3, L-HUG73255Z5KKZ3EI, L-L7M6IKQHQ7FZMTYG, L-MHF2K35BZTR73L4Y)
- **No CEL library**: about 1,100 lines of evaluator. *Ecosystem*; Rust has CEL crates. **Counts**, the largest cost, though the owner chose our subset and no crate comparison is planned (D-LRKL7YDBLC24CA6T). (L-T6SFZE6KIAQNHZAJ)
- **A spawned thread allocates only in memory it is given.** It cannot make an arena or spawn a thread (both are `#alloc`), so the single-player host could not start the sim's workers and steps the sim on one thread (2.7 ms p99 against a 33 ms tick). A multi-threaded host has main make its workers and arenas and pass them in. *Language, by design:* only setup takes memory from the OS. Rust needs no such setup layer. One layer of setup; costs nothing in M0. (L-YIIHWFQG5A7WSGL2)
- **`return` in a `#block` leaves the enclosing function**, as documented (pomarlang doc/spec/blocks.md); one function became three. *Language, by design.* Small. (L-NVI7BF6VVCABPI4V)
- **Fork-join and arenas suffice**: no job system; at 4 threads the median tick gains 3.2x but the p99 only 1.2x (4.11 to 3.49 ms, gate.jsonl at 0c54d3c, whose five repeats spread 1.99 to 4.29 ms), so threads buy the median, not the tail the gate judges; the tail's cause is unmeasured. *Language and library, for pomar.* (L-5WB3JRGUEWTIHQZC) An arena's lazily committed range let the net bench keep every datagram with no tuning, no edge over Rust's allocator. *Library.* (L-J44ENVW7JXK5K4NG)

### FFI

- **One C file, no build change.** The UDP/Winsock shim and the Windows pacer each went in through `#c_source` and a library link. *Language, for pomar*; Rust needs a build script and the cc crate. (L-W6J6LRMKBFCKW4BQ)
- **No UDP in std/net**, so we own that shim (truncation, connection resets on Windows). *Library*; Rust's std has UDP. **Counts.** Fixable upstream. (L-PQ22PYD7BFSTAY45)
- **Bundled SDL3 and GL bindings** drew headless on Linux, on the GPU with no display, and through Mesa on Windows; a frame's GL submit costs 0.03 to 0.04 ms. *Library, for pomar.* (L-PKBEUB4WWSWITTC4, L-P4LSXLG2Z6JWSG7D, U-KZ2BU6NYPVNDI2LD's Evidence)
- **Known from darg, not met here**: no C-layout struct; a 3.4-only SDL call fails at link, not check. *Language and library*; Rust's `repr(C)` covers the first, and its SDL crates pin their own version. (darg-pomar L-6NEBALFX6AOT6CNW, L-C3CAWMSP5DYYDVDO)
- No Vulkan binding costs nothing while OpenGL suffices (D-QW32LQPJMJ5U6ITM).

### Correctness

- **Checks stay on in release**: overflow, bounds, divide and conversion fail loudly; the evaluator uses wrapping operations so a mod's rule cannot crash a tick. *Language, for pomar.* Rust's release builds wrap silently on overflow unless the profile turns checks on. (L-EOXN2QQK25MEQHQW, L-TVAMIPS675BW72RQ)
- **The silent statement split** (see the verdict). *Language*; Rust has no equivalent. **Counts.** (L-QOMVWHCSGFUU5BKG)
- **Races are the programmer's to prevent.** pomar does not check shared memory between threads: spawn accepted a pointer to the caller's local (L-LWAZIIKS3D3XNEP3), and "an allocator is not synchronized" (pomarlang doc/spec/threads.md). M0's fork-join writes disjoint ranges and stayed bit-equal at 1 and 4 threads (L-5WB3JRGUEWTIHQZC). *Language.* Rust refuses data races at compile time. No failure in M0, so it does not count; it grows with every new piece of parallel code.
- **A self-calling enum equality passes the checker** and overflows the stack. *Language*; darg only. Rust warns on it. (darg-pomar L-K73TE4YXGC5QXIZR)
- **Trig differs between C runtimes**: glibc's sin was one ulp off Windows', and the net hash parted until the sim got its own trig. *Library*: the C runtime is the cause (L-2WBD3TEPZOA4AU25). Rust's std calls the same runtimes. Does not count. (L-MGV5NNWPDZRJRH4D, L-IZZOOWSF6KHSDAI6)
- **Float contraction is not pinned** in release builds: pomar compiles the program's C in GCC's default GNU mode (`-std=c99` applies only to the library, cross-target and prebuilt debug runtimes, not to a release build's runtime), where GCC fuses `a * b + c` on any target with FMA, so an arm64 build, which macOS on Apple Silicon is, would differ from x86-64 in the sim's trig polynomials and the campaign's distances; that matters for the cross-host hash check and any lockstep or replay, not for host-authoritative snapshots (D-HIF5COZLUTITDA4D). *Toolchain (language)*; Rust does not contract floats. **Counts**, latent until an arm64 build. (L-WGJOKQOQQFJ2IAEV)
- *Our design, no language weight:* L-6JUZWPG7GIBFD742, L-2PRYT3LOLVGLOTUM, L-64ZGT6IKAA4TAI7C, L-WOHG5J7H6X2YY4HE, L-PZYOGZD4NCFPK4H3.

### Performance

- **Overflow and conversion checks cost 1 to 7 %** of a sim tick in release (`--unchecked` removes only these; bounds and divide checks stay in every build); the C is plain scalar. *Language.* That is what a Rust release build drops, so Rust would pay about that much less, by giving up the overflow safety above. Irrelevant at a 2x margin. (L-XEHXHN3PGFJNZRYU)
- **Hot code is fast enough**: posing is 44 ns a block, so no LOD is needed on the CPU. *Language and our design*; Rust's optimiser would likely do as well or better, unneeded at these margins. (L-TCFLOCUJEL6IB7JO)
- **The headroom is design** and would carry to Rust: bytecode rules over flat arrays, delta snapshots with tiers, a cheap encoder. (L-B5HJVZ4LDHNSWO2Q, L-APLPD2C7ZUNUSSLQ, L-TLE3OITEX6BRTKCD)
- *Not language measurements:* L-SFICYCHI5GPYPTBL, L-FXA3JBU3CBDUFSKN, L-RYKQ5EI35IDEL772, L-UYSWFZZEQBIVWCNK.

## What Rust would change

**Better.** UDP, flush, swap, tuples and strict decoding come with it, and CEL crates exist (L-MHF2K35BZTR73L4Y). Later needs (audio, compression, platform services) would be crates, not shims. Data races are refused at compile time, and there is no silent statement split. A thread can make its own memory and threads, with no setup layer from main. Floats are not contracted, so no flag is needed before an arm64 build (L-WGJOKQOQQFJ2IAEV). The compiler is mature, with many maintainers.

**Worse.** Builds of seconds rather than milliseconds (expected, not measured), so the 0.14 s restart would likely go. Overflow wraps silently in release by default. C interop needs build scripts. The borrow checker has its own rounds. It would not fix the trig divergence, signals or file-named JSON errors (L-IZZOOWSF6KHSDAI6, L-MHF2K35BZTR73L4Y).

**Switching cost.** About 11,500 lines of pomar and 179 of C would be rewritten; pillars, content, decisions and measurements carry over (D-IOSZ6IHYW35NDQXJ). The counted gaps are already paid for, so switching trades a sunk cost for a recurring one, the slower loop.

## After M0

Upstream fixes worth asking for; the owner decides which to file:

1. A warning for an expression statement whose value is dropped, or for a line starting with a prefix-capable operator (L-QOMVWHCSGFUU5BKG).
2. UDP in std/net (L-PQ22PYD7BFSTAY45).
3. A public stdout flush, or line buffering to files (L-GDSGKC43TNDNTCXZ).
4. A strict JSON decode, and the document named in BadJson (L-HUG73255Z5KKZ3EI, L-L7M6IKQHQ7FZMTYG).
5. `read_file` reading to the end; `build -o` making its folder; imports resolved from the main file (L-SZ53P3KWBO5EP66F, L-7YZAA2G2DMCQ5WP5).
6. Portable transcendentals in std/math and a pinned float-contraction flag (L-IZZOOWSF6KHSDAI6, L-WGJOKQOQQFJ2IAEV).
7. Signal handling in std (L-5NYOI4FDPSFP2PMK, L-23CA2RHMCKIAM2L7).

To watch:

- Every pin bump reruns the gates and the Windows workflow (L-SYBFOU4YDMT7VOOW).
- Build time as the game grows; revisit if a debug build passes half a second (L-TWUAJJ2YKNTXSYSC).
- A real Windows GPU driver, which llvmpipe does not prove (L-P4LSXLG2Z6JWSG7D).
- macOS, which comes after Windows and has not been built (D-C53ANT7UUF3ZO2YD).
- The first parallel work that allocates (path queries): its arenas are made in main and sized at setup (L-5WB3JRGUEWTIHQZC, L-YIIHWFQG5A7WSGL2).

## Other repositories' records cited

- darg-pomar D-ZGDPJIVDXUXGOJBF: darg-pomar:.work/decisions/D-ZGDPJIVDXUXGOJBF-the-pomar-line-matches-the-goose-line-s-milestone.md
- darg-pomar L-2YDXHQ7MKJVGSTXM: darg-pomar:.work/learnings/L-2YDXHQ7MKJVGSTXM-the-owner-s-retrospective-on-pomar-so-far-the-fast.md
- darg-pomar L-AW2FYPJ4AN6OMJFC: darg-pomar:.work/learnings/L-AW2FYPJ4AN6OMJFC-pomar-friction-in-the-binding-slice-constructors-m.md
- darg-pomar L-6NEBALFX6AOT6CNW: darg-pomar:.work/learnings/L-6NEBALFX6AOT6CNW-pomar-s-ffi-against-sdl3-in-s1-plain-externs-only.md
- darg-pomar L-C3CAWMSP5DYYDVDO: darg-pomar:.work/learnings/L-C3CAWMSP5DYYDVDO-pomar-s-sdl3-and-gl-bindings-everything-crossed-sd.md
- darg-pomar L-K73TE4YXGC5QXIZR: darg-pomar:.work/learnings/L-K73TE4YXGC5QXIZR-pomar-friction-in-s3-module-layout-equality-loops.md

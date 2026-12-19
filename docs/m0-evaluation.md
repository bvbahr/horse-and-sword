# M0 language evaluation: pomar 0.1.2, against Rust

This is the evaluation the M0 exit call stands on (D-YYKSCS6TKRTJYGEJ, D-QKUEHKSELVD4AB6Y). It judges only what the language causes; a missing library counts against pomar only if this game needs it within M0 and Rust would provide it (D-QW32LQPJMJ5U6ITM). Its form is darg-pomar's: five dimensions, each finding attributed to the language, a library or our design (darg-pomar D-ZGDPJIVDXUXGOJBF). Every claim cites the record it comes from. The Rust side is not measured: M0 did not race Rust on the spikes (the milestone's DESIGN, Alternatives), so what Rust would have done is stated as an expectation.

## Verdict

**Keep pomar.** Every M0 gate passed with room, and no failure was the language's. What pomar cost was compile rounds, a 10 to 13 % price for release-mode checks, and a few small std bugs and gaps, all worked around and passing.

Rust would have saved a UDP shim, part of the strict content reader and possibly the rule evaluator: code that is already written. It would have cost the 40 to 70 ms build behind the 0.14 s state-preserving restart, which is the advantage the owner values and named pomar's big win in their darg-pomar retrospective (darg-pomar L-2YDXHQ7MKJVGSTXM).

What would change this:

- **A silent miscompile bites.** A line that starts with an arithmetic operator still silently starts a new statement in 0.1.2, past `--deny-warnings` (L-QOMVWHCSGFUU5BKG). It is the one known class of silent wrong code the language causes. None is in our code today; a warning upstream would close it.
- **Upstream stalls or breaks.** pomar is six days past 0.1.0 and still 0.x (L-SYBFOU4YDMT7VOOW). Fixes come fast now; if they stopped, we would own the compiler's bugs.
- **A need no C shim can meet.** Every gap so far closed with pomar or a small C file. A dependency that exists only in C++ or Rust (as CEL did, L-T6SFZE6KIAQNHZAJ) and is too big to rewrite would be the case where Rust wins outright.
- **Parallel work that allocates.** A spawned thread cannot allocate (L-YIIHWFQG5A7WSGL2). The sim does not need to today (L-5WB3JRGUEWTIHQZC); path queries or a multi-threaded host will, and then every worker must be handed its arenas from main.

## The gates

All gates were run by the bench runner and appended to bench/results/gate.jsonl, except the netcode, restart and laptop figures, which come from their slices.

| Gate (bar) | Result | Margin |
|---|---|---|
| Sim, 5,000 agents, deb19, 4 threads (p99 ≤ 8 ms) | p99 3.49 ms | 2.3x |
| Sim, same, 1 thread | p99 4.11 ms | 1.9x |
| Render, 5,000 agents with the host, gpc21 (p50 ≤ 16.7, p99 ≤ 33.3 ms) | 0.92 / 1.48 ms | 18x / 22x |
| Campaign daily tick, deb19 (p99 ≤ 50 ms) | p99 3.10 ms | 16x |
| Rule evaluator (≥ 1 M conditions/s) | 16.75 M/s | 17x |
| Campaign per frame (≤ 2 ms) | p99 0.155 ms | 13x |
| Netcode order delay, 8 players (p99 ≤ 250 ms) | p99 233 ms | 17 ms |
| Netcode upload a player (≤ 3 Mbit/s) | 0.94 mean, 1.68 worst second | 1.8x |
| Restart that keeps the battle (≤ 1 s) | about 0.14 s | 7x |
| Owner's laptop, 1,000 agents (hand check, 60 fps, p99 ≥ 30) | 1.09 / 1.58 ms | 15x / 21x |

Sources: gate.jsonl records at 0c54d3c and b7f3c63 (render-gate-crush is the gate of record, D-4RELTDOUQEOXWSWY); netcode D-HIF5COZLUTITDA4D; restart L-TWUAJJ2YKNTXSYSC; laptop U-TDKFPLVQOBGNZ6VX's Evidence (`dp dig`). Windows builds and runs the server, client, sim and netcode on a hosted runner, and its sim and net hashes match Linux (L-GXIFPSDTL62FGHUQ, L-MGV5NNWPDZRJRH4D).

The thin margins are design, not language. The netcode's order delay is the sum of its stages, and the stage that was cut is interpolation (L-PZYOGZD4NCFPK4H3). The sim's headroom moves more with content tuning than with the language (L-XEHXHN3PGFJNZRYU). The campaign's headroom comes from bytecode over flat arrays (L-B5HJVZ4LDHNSWO2Q).

## Findings by dimension

Each finding reads: what happened, what caused it, what it cost us, and what Rust would have done. **Counts** marks the few that count against pomar under the gate's rule.

### Toolchain

- **One pin, one binary.** The release archive carries compiler, std and the SDL3, GL and stb bindings for every platform; one binary type-checks, formats and tests the whole project. *Language, for pomar.* Rust's cargo and rustup are as good at pinning, with more parts. (L-QK7SFFJXDRE4ZOIA)
- **Builds in tens of milliseconds.** A debug build of the 9,700-line dev program takes 40 to 70 ms, a release build 1.24 s, so a restart that keeps the battle takes 0.14 s. *Language, for pomar.* Rust's builds of this size take seconds, not milliseconds (an expectation; the owner's Rust project mork has a 117 s cold test build, a larger codebase, mork L-FBDGKHULZJHTMU7T). There is no incremental build, which does not matter at this size. (L-TWUAJJ2YKNTXSYSC, L-QK7SFFJXDRE4ZOIA)
- **Windows with no source change.** pomar built the server, client and release bench with MSVC on a hosted runner. *Language, for pomar.* Rust would do the same. (L-GXIFPSDTL62FGHUQ)
- **std is enough for tooling.** The bench runner (ssh, scp, JSON records, flags) is pomar with std only. *Library, for pomar.* (L-ET2KBFFBKG3NLIDZ)
- **Bugs, each one round.** `build -o` does not create its folder; bare imports resolve against where `check` runs; `os::read_file` returns nothing for procfs files, while std's own `read_all` works. *Language toolchain and library.* Cargo and Rust's file reads have none of these. Each cost one compile round or one surprise. Fixable upstream. (L-7YZAA2G2DMCQ5WP5, L-LWAZIIKS3D3XNEP3, L-67JM3XTFZF6VASZG, L-SZ53P3KWBO5EP66F)
- **Young upstream.** 0.1.0 on 2026-12-13, two fix releases since; 0.1.2 made generated C deterministic, which the cross-platform hash comparison relies on. *Language.* Rust is mature. This is a risk, not a cost so far. (L-SYBFOU4YDMT7VOOW, L-EOXN2QQK25MEQHQW)
- *Our design and others' libraries, no weight:* SDL3 pinned in two places (L-PYKJ4F7LKGPFOMAQ), the CI action on Node 20 (L-M75JRD5KK2AJRT2K), SDL3's offscreen driver for headless benches (L-KHQHNS7XFNZXOZKE), a way to bisect a desync (L-ARLB2PIAHUFGAJOG).

### Development friction

- **Errors that teach.** Mistakes are compile errors with the line and usually the fix, so each costs one round. *Language, for pomar.* darg-pomar found the same (darg-pomar L-AW2FYPJ4AN6OMJFC, L-XQDDHPBCQB47IGTU). (L-23CA2RHMCKIAM2L7)
- **Rules that cost rounds.** Mutability marks at call sites, three spellings for passing a pointer local on, parenthesised `and`/`or` operands, and failing warnings (short names, "stays mut") cost many rounds in new modules, and some renames were churn. *Language.* Rust's borrow checker and lints have their own rounds, so this does not count. (L-KHJS5GEKJI53MEUC, L-RHUDYI4JCJ4XKOUH, L-KHVQV6F4F5P33QRQ, L-LWAZIIKS3D3XNEP3)
- **No swap, no tuples, no priority queue.** It cost a hand-written heap and one-field result structs. *Library, and the language by design (no tuples).* Rust has all three. **Counts**, small. (L-CLSPHBMBMESCAZSF)
- **println is buffered to a file and std has no flush.** A program another process waits on reports on stderr. *Library.* Rust's stdout is line-buffered and flushable. **Counts**, small. Fixable upstream. (L-GDSGKC43TNDNTCXZ)
- **No signals.** The dev loop asks for a restart through a polled file, up to a 33 ms tick late; the server has no clean shutdown on a signal. *Library.* Rust's std has none either (a crate would add it), and M0 did not need one. Does not count. (L-23CA2RHMCKIAM2L7, L-5NYOI4FDPSFP2PMK)
- **JSON without a schema.** std/json ignores keys nothing reads, so strict loading is our reader plus a round-trip key check, and BadJson does not name the file. *Library.* serde can refuse unknown keys; its errors do not name the file either. The strictness part **counts**, small: the reader also checks ranges and names, which serde would not. (L-LWAZIIKS3D3XNEP3, L-HUG73255Z5KKZ3EI, L-L7M6IKQHQ7FZMTYG, L-MHF2K35BZTR73L4Y)
- **No CEL library.** The rule evaluator is about 1,100 lines of our own. *Ecosystem.* Rust has CEL crates. **Counts**, the largest single cost. Whether a crate would have met the restricted, kind-checked subset at 16x the throughput bar is unmeasured, and the owner chose our subset over that comparison (D-LRKL7YDBLC24CA6T). (L-T6SFZE6KIAQNHZAJ)
- **A spawned thread cannot allocate.** The host steps the sim on one thread (2.7 ms p99 against a 33 ms tick); a multi-threaded host must get its workers and arenas from main. *Language, by design.* Rust's threads allocate freely. Costs nothing in M0; a constraint later. (L-YIIHWFQG5A7WSGL2)
- **`return` in a `#block` leaves the enclosing function.** It is the documented semantics (pomarlang doc/spec/blocks.md), not a bug; it split one function into three. *Language, by design.* Small. (L-NVI7BF6VVCABPI4V)
- **Fork-join and arenas are enough.** std threads gave 2.6 to 3.4x at 4 threads with no job system; never freeing in an arena served a 40 s eight-machine run. *Language and library, for pomar.* (L-5WB3JRGUEWTIHQZC, L-J44ENVW7JXK5K4NG)

### FFI

- **One-file C with a platform split.** A BSD-sockets and Winsock UDP shim, and later a Windows pacing timer, each went in as one C file through `#c_source` and a library link, with no build change. *Language, for pomar.* Rust needs a build script and the cc crate for the same. (L-W6J6LRMKBFCKW4BQ, U-TDKFPLVQOBGNZ6VX's Evidence)
- **No UDP in std/net.** So the netcode's datagrams go through that shim, which we own (truncation, connection-reset reports on Windows). *Library.* Rust's std has UDP sockets. **Counts**: the shim is small, the ownership is the cost. Fixable upstream. (L-PQ22PYD7BFSTAY45)
- **SDL3 and GL bindings ship with pomar.** They drew the real render headless on Linux, on the GPU without a display, and through Mesa on the Windows runner. Every raw GL call is `#unsafe` and lazily resolved; submitting a frame costs 0.03 to 0.04 ms, so the wrapper costs nothing that matters. *Library, for pomar.* Rust has SDL and GL crates. (L-PKBEUB4WWSWITTC4, L-P4LSXLG2Z6JWSG7D, L-KHQHNS7XFNZXOZKE, U-KZ2BU6NYPVNDI2LD's Evidence)
- **Gaps known from darg.** No C-layout struct, and the SDL3 binding is generated from 3.4 headers, so a 3.4-only call fails at link, not at check. *Language and library.* M0 did not meet either. (darg-pomar L-6NEBALFX6AOT6CNW, L-C3CAWMSP5DYYDVDO)
- The missing Vulkan binding costs nothing while OpenGL suffices (D-QW32LQPJMJ5U6ITM).

### Correctness

- **Checks stay on in release.** Overflow, bounds, divide and conversion checks make bugs panics, not wrong numbers; the rule evaluator uses explicit wrapping operations so a modder's rule cannot crash a tick. *Language, for pomar.* Rust also needs explicit checked operations for that. (L-EOXN2QQK25MEQHQW, L-TVAMIPS675BW72RQ)
- **A silent statement split.** See the verdict. *Language.* Rust has no equivalent. **Counts**; fixable upstream with a warning. (L-QOMVWHCSGFUU5BKG)
- **The checker accepts a self-calling enum equality.** It overflows the stack at run time. *Language.* Found in darg, not here; Rust warns on unconditional recursion. (darg-pomar L-K73TE4YXGC5QXIZR)
- **Trig differs between C libraries.** glibc's sin was one ulp off the Windows runtime's, and the net battle's hash parted until the sim got its own trig. *Library (the C runtime).* pomar's trig calls the C library, as Rust's std does, so Rust would have met it too. Does not count; cost two CI rounds and a small file. Snapshot netcode does not need bit-equal floats anyway (D-HIF5COZLUTITDA4D). (L-MGV5NNWPDZRJRH4D, L-2WBD3TEPZOA4AU25, L-IZZOOWSF6KHSDAI6)
- **Float contraction is not pinned.** Release builds pass no `-ffp-contract` flag, so arm64 could differ from x86-64. *Toolchain; the learning puts it on our design.* darg found pomar compiles C in ISO mode, where GCC does not contract (darg-pomar L-3N4AVYYDKHPOP5PS), so the risk is low and unproven. (L-WGJOKQOQQFJ2IAEV)
- **Bit-equal across thread counts and CPUs.** Same state at 1 and 4 threads, on two Intel generations and two EPYC models. *Our design, which the language did not get in the way of.* (L-5WB3JRGUEWTIHQZC, L-2WBD3TEPZOA4AU25)
- *Our design, no language weight:* the GPU timer needs a flush (L-6JUZWPG7GIBFD742), a spline camera went underground (L-2PRYT3LOLVGLOTUM), the load average counts the bench (L-64ZGT6IKAA4TAI7C), a save holds only what the next tick reads (L-WOHG5J7H6X2YY4HE), and an order is measured by what the player sees (L-PZYOGZD4NCFPK4H3).

### Performance

- **Release checks cost 10 to 13 %** of a sim tick against `--unchecked`; the generated C is plain scalar. *Language.* Rust drops overflow checks in release but keeps bounds checks, so its price would be lower, not zero. Irrelevant at a 2x margin. (L-XEHXHN3PGFJNZRYU)
- **Hot code is fast enough.** Posing costs 44 ns a block on one core, so 5,000 agents need no LOD on the CPU; the instance upload is 0.13 ms. *Language and our design.* (L-TCFLOCUJEL6IB7JO)
- **The headroom is ours.** Campaign rules as typed bytecode over flat arrays, snapshots as deltas with near and far tiers, a cheap 20 Hz encoder: the margins come from design, which would carry to Rust unchanged. (L-B5HJVZ4LDHNSWO2Q, L-APLPD2C7ZUNUSSLQ, L-TLE3OITEX6BRTKCD, L-4JO4GDILLNCVHJCV, L-P7EOVJCQ5HU5TVP5)
- *Not language measurements:* llvmpipe's 34 fps on the Windows runner (L-SFICYCHI5GPYPTBL), the laptop's figure (L-FXA3JBU3CBDUFSKN), the noise of four threads on four cores (L-RYKQ5EI35IDEL772), and a gate that must keep agents in contact (L-UYSWFZZEQBIVWCNK).

## What Rust would change

**Better with Rust.** The counted gaps would not exist: UDP, flush, swap, tuples and a heap are in its std, serde refuses unknown keys, and CEL crates exist (L-MHF2K35BZTR73L4Y). Its ecosystem would cover later needs (audio, compression, platform services) with crates instead of C shims. Its compiler has no silent statement split, warns on unconditional recursion, and is mature with many maintainers. Threads allocate freely.

**Worse with Rust.** The build would go from tens of milliseconds to seconds, so the 0.14 s restart, and the loop the owner judged pomar's big win, would not hold. C interop needs build scripts where pomar needs one `#c_source` line. Its borrow checker costs compile rounds of its own. It would not have fixed the trig divergence, signals or file-named JSON errors (L-IZZOOWSF6KHSDAI6, L-MHF2K35BZTR73L4Y). The spike code would be rewritten; pillars, content, decisions and measurements carry over (D-YYKSCS6TKRTJYGEJ).

**Already paid.** Every counted cost is code that is written, reviewed and passing: the UDP shim, the strict reader, the CEL evaluator. Switching now would trade a sunk cost for a recurring one, the slower loop.

## After M0

Upstream fixes worth asking for, in order of value; the owner decides whether to file them:

1. A warning for a line that starts with a binary operator (L-QOMVWHCSGFUU5BKG).
2. UDP in std/net (L-PQ22PYD7BFSTAY45).
3. A stdout flush, or line buffering to files (L-GDSGKC43TNDNTCXZ).
4. A strict JSON decode that refuses unknown keys, and the document named in BadJson (L-HUG73255Z5KKZ3EI, L-L7M6IKQHQ7FZMTYG).
5. `read_file` reading to the end; `build -o` creating its folder; imports resolved from the main file, not from where `check` runs (L-SZ53P3KWBO5EP66F, L-7YZAA2G2DMCQ5WP5).
6. Portable transcendentals in std/math, and a pinned float-contraction flag (L-IZZOOWSF6KHSDAI6, L-WGJOKQOQQFJ2IAEV).
7. Signal handling in std (L-5NYOI4FDPSFP2PMK).
8. A way for a spawned thread to allocate, such as a thread that owns an arena from birth: a language change, so ask rather than expect (L-YIIHWFQG5A7WSGL2).

To watch:

- Every bump of the pin reruns the gates and the Windows workflow (L-SYBFOU4YDMT7VOOW).
- Build time as the game grows: there is no incremental build, so revisit if a debug build passes about half a second (L-TWUAJJ2YKNTXSYSC).
- A real Windows GPU driver, which the runner's llvmpipe does not prove (L-P4LSXLG2Z6JWSG7D); macOS later (D-C53ANT7UUF3ZO2YD).
- The first parallel work that allocates, which tests the thread rule (L-5WB3JRGUEWTIHQZC).
- Each new need first checked for a C library a shim can reach; one that exists only in C++ or Rust is the case to bring back to this decision.

## darg-pomar records cited

- darg-pomar D-ZGDPJIVDXUXGOJBF: darg-pomar:.work/decisions/D-ZGDPJIVDXUXGOJBF-the-pomar-line-matches-the-goose-line-s-milestone.md
- darg-pomar L-2YDXHQ7MKJVGSTXM: darg-pomar:.work/learnings/L-2YDXHQ7MKJVGSTXM-the-owner-s-retrospective-on-pomar-so-far-the-fast.md
- darg-pomar L-AW2FYPJ4AN6OMJFC: darg-pomar:.work/learnings/L-AW2FYPJ4AN6OMJFC-pomar-friction-in-the-binding-slice-constructors-m.md
- darg-pomar L-XQDDHPBCQB47IGTU: darg-pomar:.work/learnings/L-XQDDHPBCQB47IGTU-pomar-friction-in-s1-a-fast-loop-whose-costs-are-c.md
- darg-pomar L-6NEBALFX6AOT6CNW: darg-pomar:.work/learnings/L-6NEBALFX6AOT6CNW-pomar-s-ffi-against-sdl3-in-s1-plain-externs-only.md
- darg-pomar L-C3CAWMSP5DYYDVDO: darg-pomar:.work/learnings/L-C3CAWMSP5DYYDVDO-pomar-s-sdl3-and-gl-bindings-everything-crossed-sd.md
- darg-pomar L-K73TE4YXGC5QXIZR: darg-pomar:.work/learnings/L-K73TE4YXGC5QXIZR-pomar-friction-in-s3-module-layout-equality-loops.md
- darg-pomar L-3N4AVYYDKHPOP5PS: darg-pomar:.work/learnings/L-3N4AVYYDKHPOP5PS-an-exact-sign-of-a-sum-of-products-in-pomar-needs.md
- mork L-FBDGKHULZJHTMU7T: mork:.work/learnings/L-FBDGKHULZJHTMU7T-the-cold-test-build-s-critical-path-is-mork-core-s.md

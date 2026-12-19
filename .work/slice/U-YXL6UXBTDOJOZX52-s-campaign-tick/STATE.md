---
phase: finalize
parent: U-XXRNP3EOL6VJ6M6X
owner:
  - BR
  - claude
created: 2026-12-19
success_criteria:
  - The restricted CEL subset the spike implements is written down in the spike's report
  - A CEL evaluator and a typed effects vocabulary run in pomar, and bad content is rejected by content validation at load
  - A daily tick of 1,000 settlements, 500 AI parties with route planning and about 20,000 rule evaluations runs within 50 ms at p99 on deb19, single-threaded (D-SI2UIL3H3IARI4KM)
  - The rules evaluator runs at least 1 million typical conditions per second on deb19 on one thread (D-SI2UIL3H3IARI4KM)
  - Party movement between daily ticks, together with the reactions of parties in a player's bubble, costs at most 2 ms per frame for all parties, and the bubble-reaction cost is reported separately so the owner can judge whether 2 ms holds
  - Pomar's lack of a CEL library is recorded as evidence for the evaluation
  - Findings are recorded as learnings on the evaluation dimensions (toolchain, friction, FFI, correctness, performance), each attributed to the language, a library or our design
---

# slice/s-campaign-tick

## Purpose
Show that a campaign daily tick (AI parties pathing on the map, with the effects and events vocabulary and a restricted CEL evaluator evaluating rules) fits a budget, since pomar has no CEL today. It merges the former campaign throughput spike (D-QXUL6AZECWKWIQO5).

## Scope
In: Pathing on a campaign map, rule and effect evaluation, and the daily tick's throughput.
Out: Campaign design (time model, party model) and any scripting beyond CEL.

## Context & constraints
The only CEL implementation found is skelly's, the TypeScript @marcbachmann/cel-js; mork has CEL decision records and no implementation, and none with a C ABI was found, so pomar needs its own evaluator, and a Rust path would not. That is evidence the evaluation weighs. Parties near players re-decide between daily ticks (the owner's request, D-SI2UIL3H3IARI4KM). If the time box is tight, this spike is reduced, not dropped, because the rule vocabulary is a pillar.

## Next
Owner judges the findings; the spike is measured on deb19 and its report is with the lead

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
Measured with `mise run bench:campaign-{tick,eval,frame}` (release build; the binary and `content/campaign` copied to deb19, i5-7500, one thread, load average 0.21 before and 0.36 after). 1,000 settlements, 500 parties, 34 rules, no rule ran into a fault.
- Daily tick, 20,500 rule evaluations, ~5,200 effects, ~270 route plans: p50 2.54 ms, p99 3.14 ms (gate 50 ms). Every party planning a cross-map route on one day: p50 13.7 ms, p99 15.2 ms; every party seeking: p50 7.8 ms.
- Evaluator alone, the real conditions over real stats: 16.5 million conditions/s median, worst round 15.4 (gate 1 million).
- Per frame, 4 players, bubble radius 60, a re-decide every 0.1 s of campaign time: movement p99 0.004 ms, bubble reactions p99 0.151 ms (20 parties re-deciding per frame), both 0.155 ms. With every party in a bubble re-deciding every frame (82 per frame): reactions p99 0.167 ms. Gate 2 ms.
- The frame that also runs the daily tick takes 2.2 ms (p50, max 2.5 ms over 10 such frames) with the tick, which is over the 2 ms: the day's rules land on one frame unless the host spreads them.
- Bad content is rejected at load with file, place and reason: CEL type error, unknown variable, a name of the wrong kind, an unknown name, an old function name, unknown effect, a key nothing reads, weight and count both given, bad stat range, bad JSON.
- `pomar test core`: 6 semantics tests pass, and `mise run check` runs them. 
- Pomar has no CEL library; no CEL implementation with a C ABI was found; skelly uses @marcbachmann/cel-js (TypeScript) and mork has only decision records, so the evaluator (about 1,100 lines of pomar) was written here.

### The CEL subset, and where it deviates from CEL
Types int, double, bool, and name (an archetype id). Grammar, precedence and associativity are CEL's: `||`, `&&`, relations (chaining to the left, `a == b == c` is `(a == b) == c`), `+ -`, `* / %`, unary `! -`, and `c ? a : b` with a `||`-level middle and a ternary on the right. Whitespace is ASCII whitespace. Variables are dotted paths fixed at compile time. Functions are `int(x)`, `double(x)`, `math.least(a, b)`, `math.greatest(a, b)`, `math.abs(x)`, `math.floor(x)`, `math.ceil(x)`. Compiled at load to a typed stack bytecode; limits: 512 characters, 128 ops, nesting 16, 8 `&&` or `||` in a row.

Error semantics are CEL's: integer overflow, division or remainder by zero and an int conversion out of range are error values, which spread through what is computed from them; `||` and `&&` are commutative over errors (`error || true` is true, `false && error` is false); `?:` does not evaluate the branch not taken. A rule whose condition ends in an error does not fire, and its host counts it against the rule and names it (`take_faults`).

Deviations that remain:
- An int meets a double by being converted (arithmetic, relations, `math.least`/`greatest`, `math.floor`/`ceil`, and where a double is wanted); CEL has no conversion and compares int and double exactly, so an int past 2^53 can compare differently.
- Doubles are IEEE as in CEL (`1.0 / 0.0` is infinity), with one more rule: a double that is not finite is an error where it leaves the evaluator as an effect's argument, because a stat cannot hold it.
- Bools are ordered as in CEL; names only by `==`/`!=`, and a name literal must be of the kind of the variable it meets (settlement or party archetype), which CEL's strings have no notion of. Strings are only archetype names: no escapes, concatenation, `size`, `startsWith`, `matches`, and no `?:` between names.
- `math.least`/`greatest` take two arguments, not a list or more; no other math extension function (`sqrt`, `pow`, `sign`, ...).
- No uint, bytes, null, list, map, timestamp or duration, no `in`, `has`, macros, comments, hex, exponent or `u` literals, `.5` or `5.`; the smallest int has no literal.
- ASCII whitespace includes the vertical tab, which CEL's does not.

Narrowness of the vocabulary (a finding, not a gap to close in the spike): five mechanisms (add or set one stat, emit one event, seek the best settlement in a radius, return home), two kinds of entity (settlement, party) with a flat row of f64 stats each, a rule that sees only `self`, the settlement a party is at (`other`), the day, and a few host values. No other-party targets, no spawning or removing, no timers or per-entity state beyond stats, no conditions over sets (a count of nearby parties), no per-player or faction state, no scripted sequences. Anything of those is a new mechanism in code or a bigger evaluator.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [x] decision: …   → record decision
     - [x] learning: …   → record learning
     - [x] backlog: …    → record backlog
     - [x] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: the owner sets the campaign size and daily-tick budget (set in D-SI2UIL3H3IARI4KM)
- [x] decision: the owner sets the rules evaluator throughput (set in D-SI2UIL3H3IARI4KM)
- [x] decision: keep a restricted CEL as the rule language: CEL's grammar and error semantics, with the deviations listed under Evidence (int-to-double conversion, IEEE doubles with a finite check at effect arguments, archetype names as the only strings and kind-checked, two-argument math.least/greatest, no lists, maps, macros or other types)
- [x] decision: effects are named presets over a few code mechanisms, defined in content, so a mod adds an effect without code; the mechanisms are the narrow part (see Evidence), and widening them is a code change per mechanism
- [x] decision: bubble re-decisions are timed in campaign time (a period in seconds), and rules scale amounts by `world.elapsed`, so outcomes do not depend on the frame rate
- [x] learning: performance (our design, with the language): the daily tick uses 6% of its 50 ms budget and the evaluator runs 16x its gate, because rules are compiled at load to typed bytecode and the world is flat arrays; pomar's release code (C at -O2) did not limit it
- [x] learning: friction (ecosystem): no CEL library exists for pomar, so the evaluator was written from scratch, about 1,100 lines
- [x] learning: friction (library): std has no swap and no tuples exist, which cost a hand-written heap and one-field result structs; typed JSON decode gave path-bearing errors for free
- [x] learning: friction (toolchain): warnings that fail the check (short names, bare `true` arguments, `let mut` settled early) forced many renames and restructurings, some of which made the code better and some of which only moved it
- [x] learning: correctness (language): integer overflow checks stay on in release, so the evaluator uses explicit wrapping ops and its own error value to keep a bad rule from crashing the tick
- [x] learning: correctness (library): std/json ignores keys that nothing reads, so a typo in an optional key passes load; the loader finds them by writing the decoded value out again and diffing the keys, which needs no list of keys beside the structs
- [x] learning: toolchain (library): `std/os` whole-file reads find nothing on procfs files (size 0), so reading /proc/loadavg needs a read-until-end loop
- [x] learning: correctness (our design): float results that decide a route or a rule are not bit-identical across platforms unless the build says so: `pomar build --release` compiles the C with `-O2` and no `-ffp-contract` flag, so a target with fused multiply-add (arm64) may differ from x86-64; libm's hypot was replaced by an own sqrt, which IEEE pins
- [x] backlog: spread the daily tick over frames, or run it off the frame thread: it costs 2.5 to 3.1 ms on one frame, over the 2 ms frame budget
- [x] backlog: check cross-platform determinism of the campaign tick (Linux, Windows, arm64) if the campaign state must be identical on every host, and decide on a float-contraction flag with pomar
- [x] backlog: no mod-stack merging yet; one content pack is loaded
- [x] backlog: the effect vocabulary is narrow (see Evidence); a campaign design will need more mechanisms (other-party targets, spawn, set conditions)

## Log
- 2026-12-19 initialized
- 2026-12-19 rescoped slice/s-rules → slice/s-campaign-tick
- 2026-12-19 phase initialize → execute
- 2026-12-19 spike built: cel, graph, content loader, campaign tick, benches; measured on deb19
- 2026-12-19 review fixes: CEL grammar and error semantics, tests in the check, bubble in campaign time, faults named per rule, unknown content keys rejected; benches re-run on deb19
- 2026-12-19 phase execute → finalize

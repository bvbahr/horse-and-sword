---
phase: execute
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
CEL exists only in skelly (TypeScript) and mork (Rust), so pomar needs its own evaluator, and a Rust path would not. That is evidence the evaluation weighs. Parties near players re-decide between daily ticks (the owner's request, D-SI2UIL3H3IARI4KM). If the time box is tight, this spike is reduced, not dropped, because the rule vocabulary is a pillar.

## Next
Owner judges the findings; the spike is measured on deb19 and its report is with the lead

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
Measured with `mise run bench:campaign-{tick,eval,frame}` (release build; the binary and `content/campaign` copied to deb19, i5-7500, load 0.30 before and 0.35 after, one thread). 1,000 settlements, 500 parties, 34 rules.
- Daily tick, 20,500 rule evaluations, ~5,200 effects, ~270 route plans: p50 2.47 ms, p99 3.03 ms (gate 50 ms). Every party planning a cross-map route on one day: p50 17.6 ms, p99 19.0 ms; every party seeking: p50 7.7 ms.
- Evaluator alone, the real conditions over real stats: 18.7 million conditions/s (gate 1 million).
- Per frame, 4 players, bubble radius 60: movement p99 0.004 ms, bubble reactions p99 0.043 ms (23 parties re-deciding per frame). With every party in a bubble re-deciding every frame (143 per frame): reactions p99 0.144 ms. Gate 2 ms.
- Bad content (CEL type error, unknown variable, unknown archetype literal, unknown effect, syntax error, bad stat range, unknown event, bad JSON) is rejected at load with file, rule, column and reason.
- `pomar test core/cel`: 4 semantics tests pass. `mise run check` passes.
- Restricted CEL subset: types int, double, bool and name (an archetype, compared with == and != only); literals, dotted variables fixed at compile time, `! -`, `* / %`, `+ -`, `< <= > >= == !=`, `&&`, `||`, `?:`, and `min max abs int double floor ceil`. No lists, maps, macros, member calls, `in` or string operations. An int meeting a double is promoted. Limits: 512 characters, 128 ops, nesting 16. Overflow, division by zero and non-finite results set a fault and yield 0, so a rule never crashes the tick. Compiled to a typed stack bytecode at load.
- Pomar has no CEL library; CEL exists only in skelly (TypeScript, cel-js) and mork (Rust, records only), so the evaluator (~900 lines of pomar) was written here.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] decision: the owner sets the campaign size and daily-tick budget (set in D-SI2UIL3H3IARI4KM)
- [x] decision: the owner sets the rules evaluator throughput (set in D-SI2UIL3H3IARI4KM)
- [ ] decision: keep a restricted CEL subset (no lists, macros or strings) written down as the rule language, with int-to-double promotion as the one deviation from CEL
- [ ] decision: effects are named presets over a few code mechanisms, defined in content, so a mod adds an effect without code
- [ ] learning: performance (language): the tick uses 5% of its 50 ms budget and the evaluator runs 18x its gate, so pomar's release code is fast enough for the campaign rules with room to spare
- [ ] learning: friction (language): a CEL-like evaluator must be written from scratch in pomar, about 900 lines for parse, check and VM; no CEL library exists
- [ ] learning: friction (language): strict `mut` and `&mut` marks at each call, no tuples, no closures and no swap in std cost rewrites of the heap and of helpers returning two values; warnings that fail the check (short names, bare `true` arguments) forced many small renames
- [ ] learning: correctness (language): integer overflow checks stay on in release, so the evaluator uses explicit wrapping ops and its own fault flag to keep a bad rule from crashing the tick
- [ ] learning: toolchain (language): `std/os` whole-file reads find nothing on procfs files (size 0), so reading /proc/loadavg needs a read-until-end loop
- [ ] learning: friction (library): `std/json` decode into typed structs gives path-bearing errors for free, which carried most of the load-time validation
- [ ] backlog: a content error for an archetype literal is checked against all archetype names, not those of the scope the rule runs in
- [ ] backlog: no mod-stack merging yet; one content pack is loaded

## Log
- 2026-12-19 initialized
- 2026-12-19 rescoped slice/s-rules → slice/s-campaign-tick
- 2026-12-19 phase initialize → execute
- 2026-12-19 spike built: cel, graph, content loader, campaign tick, benches; measured on deb19

---
phase: execute
owner:
  - BR
  - Astra
created: 2026-12-21
success_criteria:
  - A two-muster fixture reorders the roster and replaces one soldier. The returning soldier retains identity, displayed name and appearance seed across clients and resume; the replacement inherits neither identity nor events.
  - An inspectable host after-action record attributes resolved hits, blocks and falls to the actual participants and distinguishes player control from autonomous action. Check ordinary melee, host-adjudicated strikes, handover, release, simultaneous blows and no-contact cases.
  - Save/resume at a supported boundary preserves the record without duplicates. Replays of the same accepted inputs agree across supported worker counts; combat results are unchanged. Older saves migrate or fail loudly with a reason.
  - Show bounded memory and save growth, no per-tick network event stream and before/after costs on the existing battle benchmarks within project gates. Report exact totals and mark any truncated samples.
---

# slice/soldier-record

## Purpose
Make it possible to discover what one ordinary soldier actually did away from a player, and recognise the same person next time. Deliver a testable roster → battle → after-action readout → remuster path, not a campaign simulator.

## Scope
In: host-owned person key independent of battle index, slot, seat and appearance. Explicit return/replacement mapping in a two-muster fixture; stable name and look from content. Compact per-person battle summaries plus bounded supporting facts. An opt-in developer readout resolves names, sides, counterpart, tick, controller and result for retained facts; show two actual examples and a quiet battle. A fallen soldier is not necessarily dead.

Out: production campaign integration, genealogy, promotion, judgement of bravery or cowardice, witness inference, report selection and player-facing cards. Word of mouth is a proposed follow-up; do not make a combat log public. No change to combat, order semantics or current milestone scope.

## Context & constraints
BR chose discovering an unseen effort in the Roll Call debrief. One fighter can pass between AI and player control (D-V5EETXPLO65INUOS, D-PQ6D7VC7AEH45S56). A player issuing a formation order is not steering every member. A battle agent index is not a permanent person key. Never reuse a departed soldier's identity for a replacement. Identity need not imply a unique face or name.

Baseline bf42521: inspect core/net/roster.pmr (formation-local layout), client/faces.pmr (index hashing), core/battle/world.pmr (handover/release), core/battle/sim.pmr (resolve/land), core/net/fight.pmr (host adjudication), core/save/battle.pmr. Recheck after concurrent melee work. Observe accepted resolutions exactly once, not predicted attacks, presentation effects or queued attempts. Stamp participants and control at action time; preserve decision tick separately for deferred results. Count a fall only on crossing from standing to fallen, not each hit on an already fallen target. No inferred rescue, death, intention or witness. Do not retain all events for an unbounded fight. Keep identities separate from combat randomness and maintain host authority; version changed formats. Content owns names and tuning, not hard-coded examples.

## Next
Use Ulf #2980 from the pinned trial as a concrete remuster check: new slot, fresh recruit in old slot, same person and prior record after resume, no special game logic. Durable roll, shared client appearance, N1–3 and scale evidence outstanding. Revisit names before shipping; no expanded ledger or player cards requested.

## Evidence
- Carbon medium review of a8904a4: no blockers in the domain increment. Follow up arena retention, lookup bounds and exact replacement tests. Battle integration, save lifetime and performance measurements still pending.
- Review shelf c1981f1, society/soldier-record.md and dert-checked soldier-record.ask.json. Examples hypothetical.
- BR approved independent facts-only scope (shelf 40e98c3). core/battle/muster_test.pmr: two musters, same-name and same-look replacement, changed slots, absences and duplicate/unknown id refusal. Domain tests only; not yet wired into battle or saves.
- Shelf b467630 society/Muster.html: temporary logging in a8904a4 fixture captured [1,0] → [0,2], both Ivens seed 37. Logging removed; illustrative portraits. Chromium reveal/hide and sizing passed at 360 and 1200 px.
- Identity commits 7637ecc and 006ccb7 pushed, pending independent Opus review. Facts through 03a57c0 pushed, still in progress. No integration claimed.
- Opus 5.6 high accepted f1d1b53..006ccb7, no blockers; previous Carbon issues resolved. Neon reports mise run check passed including 5,000-person fixture. Review on shelf society/identity-review-006ccb7.md. Review saw stale copied unit; lead worktree is authoritative.
- Facts branch pushed through 2fb9c8a, Opus review underway. Lead rechecked mise run check and net:hash. Neon reported unchanged combat digests but noisy 5,000-agent crush 1t tick p99 (4.551 → 8.430 ms); retest before gate. Existing save test does not yet cover facts.
- Opus 5.6 high review of 2fb9c8a (shelf society/facts-review-2fb9c8a.md): ordinary blows sampled the previous position unlike host judgement. M1 blocks merge; five low follow-ups.
- Identity 8c39f8e pushed for Opus re-review. Lead rechecked mise run check (66 core and 74 client); boundary cases and pinned seed vectors now present.
- Opus 5.6 high accepted 8c39f8e on re-review, all five identity findings fixed, independent lead check passed. Identity integrated on slice branch only.
- Facts 5d1f36f: lead check 69 core + 74 client, net:hash agrees 0x657a9f6485ec381b, save:resume 300 ticks equal (combat only). Opus re-review confirms M1 fixed, flags saved target validation plus two nits; shelf society/facts-recheck-5d1f36f.md.
- Enlistment branch 7f2fbe4: independently verified 72 core and 74 client tests, including both 5,000-agent room and server fixtures; net:hash agrees 0x657a9f6485ec381b. Opus review pending. Saved-target fix pushed on soldier-save at ba5d2ef.
- Opus accepted host setup 7f2fbe4 with follow-ups (shelf society/enlist-review-7f2fbe4.md). Same-content regeneration must be tested, and cannot alone preserve identities under edited content.
- 89195be lead verification: check 76 core + 74 client, net:hash agrees; save:resume 300/300 world and facts ticks at 1t/4t, 3,337,596 bytes. At tick 2715 3,509/4,402 active records truncated: label samples explicitly. See shelf society/resume-89195be.md. No saved roll yet.
- Opus reviewed 89195be: R1–3 resolved. F1 blocks integration: fixed 64-mark history insufficient for permitted long windows and rapid seat swaps. Also check corrupt ticks/sides, edited content and maximum scratch budget (shelf society/save-review-89195be.md).
- Opus accepted d64a4e4, all five enlistment findings closed. Lead independently verified 73 core + 74 client, net:hash and save:resume. Fresh SameContent host compares 5,040 identities including after release; not proof of durable edited-content identity.
- Fresh hosted report 78f8238 independently reproduced: 167 tests; dev:readout byte parity 1t/4t, 5,040 participants, West at 1896, 64,481 blows, facts 0xd7ef509f98e792b2. Selected records on shelf society/first-battle.md. Opus review pending.
- Lead verified 9eee7ec: 83 core + 74 client, rapid handovers test, net:hash agrees, 300/300 world and facts ticks 1t/4t. Opus reviewing. Export review accepted counts and attribution (shelf society/readout-review-78f8238.md) but bot guard state needs correction before representative run.
- Opus accepted 9eee7ec (society/save-recheck-9eee7ec.md), F1–4 and I1 closed. Handle D1 edited-window attribution and D2 shared history depth at integration; P1 pre-existing shortened cock hold refusal. Integrating reviewed facts up to aad4795, not the exporter.
- 462e59c fresh coop reproduced by lead: 88 core + 74 client + 9 dev tests, 1t/4t identical 28,383,936 bytes; West tick 1900, 64,272 resolved, zero in flight. All sample counterpart links and totals audited. Versus 78f8238, 769 changed standing status for net −1 (shelf society/two-runs.md); alternative inputs, not remuster.
- Opus accepted 462e59c for fresh shipped coop (shelf society/readout-recheck-462e59c.md); audit SHA-256 43c43dd16afedee23f009ce2f6270b3f676fb6d5a85373662e6118aac2cf351c. N1: first resolved samples not last, exact totals combine control modes. N2 first bot action stamp and N3 custom ID sizing still need fixes; separate core guard-state question.
- Lead independently verified joined saves a695595: 102 core + 74 client, build + build:dev-battle, net:hash unchanged, 300/300 world and facts ticks 1t/4t with identical 3,337,596-byte saves. Fresh SameContent host test now checks all 5,040 identities with populated facts. Opus review pending; not yet merged or durable roster.
- Field Ledger: shelf society/field-ledger/Battle.html (462e59c input), all 5,040 people and 37,338 samples. Lead ran 5/5 generator/Node tests and real Chromium 360/1280px namesakes, Ulla #139 → Rasmus → back, field and seat tabs. 1,357 explicit fellers, 1,522 not recorded. Owner feedback sheet after.ask.json.
- Opus accepted 55c4b13 (society/join-recheck-55c4b13.md). Integrated lead 104 core + 74 client + 9 dev passed, net:hash unchanged, save:resume 300/300 world and facts 1t/4t, dev:readout identical to pinned 462e59c bytes. Viewer review (field-ledger/review.md) found offscreen dossier; Chromium confirmed row 40 at y=-2014. Withhold handoff until fixed.
- Field Ledger review M1–4/L1–7 addressed, HTML d943313ab4bca8cec971d57040c421255f43454813c0c3135dcc304b31afbbcb. Lead 6/6 tests using integrated JSON; Chromium 360, 1120, 1280: row 40 dossier visible (desktop y=12), Dora fall, Ulf impact labels, exact Ida vs Frida, reset and mobile filtering; 360/1280 Ulla → Rasmus → back, formation and seat tabs.
- BR approved the 80 × 100 names pool for trial only; revisit before shipping, not a culture decision. In Field Ledger BR would seek Ulf Thatch #2980 next muster and needed no more detail for now. Suggested starting point, not blind discovery. Verified 462e59c East 2 standing, 23 landed, five felled, no seat control.

## Harvest
None yet.

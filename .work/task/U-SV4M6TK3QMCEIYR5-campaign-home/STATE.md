---
phase: execute
owner:
  - BR
  - Astra
created: 2026-12-21
success_criteria:
  - Ground a playable campaign question in current campaign primitives and distinguish proposed additions.
  - Get BR’s preferred starting perspective before scheduling implementation.
---

# task/campaign-home

## Purpose
Explore what makes a co-op campaign region feel alive independently of battle record work.

## Scope
In: discuss perspective, scale and a small counterfactual; draft a feature-to-primitive map and a proposed order of playable experiments.
Out: milestone scope, code changes and prescribing a canonical map.

## Context & constraints
Parallel design thread only. Reuse earlier valley findings and inspect content/campaign before choosing mechanisms.


## Next
Agree a small opening playtest before implementation: compare overlapping and complementary proficiencies, and test the optional tutorial versus direct map entry. Preserve one shared mode (D-56PH74KVVMEHJP6V). No production commitment. Crossing closed.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- Shelf 5296fff, society/home.md and dert-checked home.ask.json. Compared content/campaign scenario and rules at b7ffb5b with proposed route choices.
- Shelf a642813, society/first-muster.md and checked first-muster.ask.json. Compared a field summons with the existing daily garrison levy. Proposed shared convoy test, no implementation.
- BR’s first-muster answers applied on shelf 5b7f9f7. First start on personal means only; other origins later. Delegation can use existing officials such as quartermasters; lieges already have several. No budget or equipment fixed.
- Delayed Seven Blankets feedback (shelf rapport/after-the-thaw.md): BR recalled Eda, valued insufficient time to help everyone, felt torn but kept the plan, and would return to check on someone. Test whether a voluntary visit follows the convoy even without recruitment benefits. No inferred promise or automatic penalty for a missed visit.
- High Water follow-up (rapport/after-the-thaw.md): BR stayed in player mode, said the advocates changed how people were seen, and would seek Eda next spring. Eda reported Renn’s advocacy, not her own. In a future voluntary return test distinguish actor, messenger and person sought; do not infer why Eda mattered.
- BR selected travelling companions in an unfamiliar region, geography and strategic value first (society/home.ask.json). In the separate Ford tabletop BR guaranteed only the second load if Oren falls short; no expedition agreed. Keep this existing household power distinct from newcomers.
- Shelf society/campaign-comparisons.md and campaign-comparisons.ask.json: Warband and Bannerlord comparison, eight adjacent games and questions on replay, fatigue and reference choices.
- BR’s campaign-comparisons answers: visible incremental progress from nothing toward chosen goals, then room for unrelated ambitions. All six fatigue risks matter, including routine early quests. Explore much rarer wars, house building, court intrigue and deep crime. Shelf society/after-the-goal.md compares Warband, Bannerlord, Battle Brothers and Pirates! first; includes Diplomacy, Banner Kings, Fourberie and Serve as Soldier as study questions, not verified feature lists.
- Read all four Nexus pages via crwl. Shelf society/after-the-goal.md now distinguishes author descriptions and change logs from design questions. Test war frequency separately from duration and whether political pressure can succeed without a battle.
- Shelf 11de071, society/campaign-plan.md and checked campaign-plan.ask.json: mapped nine features to eight responsibilities, surveyed campaign, rules and save seams at a7ac3d6, and proposed a staged co-op test with reuse, refusal and resume criteria.
- Read-only Claude Opus 5.6 xhigh review attached to campaign-plan.ask.json (society/campaign-plan-opus-review.md). Checked generated graph, movement, battle room and co-op trust constraints. Separate authored headless fixture and atomic exchange from later network, UI and world-save work.
- BR selected crossing and facts with optional personal pins. Shelf 3e81d67 applies campaign-plan answers and sets up the checked crossing-turn sheet, competing interests, clock, consent, fallback and observable failure conditions. No runs yet at publication.
- Shelf 95a135b: solo rehearsal A. BR preferred the straightforward bridge immediately; Kit agreed without spending. Six-hour journey, no further decisions, exact deadline paid (driver 9, Kit 7). No pin or new aim volunteered. A forced route change in B alone cannot prove interesting choice.
- Shelf 5b0e5b8: A ends with tools and 1 coin. BR bought despite uncertainty about value; test whether the journal needs a known use or price comparison. B: simultaneous enquiries disclosed a 07:00–12:00 shift and removable loom rails; no return agreed. Solo rehearsal only.
- Shelf 35d42e4: B conditional labour offer accepted after Kit agreed to steady the ferry for written return passage. Depart 14:00, deliver 16:00, driver 9 and Kit 7. Driver owes overnight stay and 07:00–12:00 rope check. Same cash as A before shopping, different rights and obligations.
- Shelf d834071: B asked about tool use; no purchase assumed. C conditional paid passage secured Kit’s return without a shift. Harvest L-BG6RMWZRFK2WWQ4C separates the solo result from co-op and wealth claims. New Game sheet checked.
- BR endorsed exploring thirty days and asked how to playtest it. Shelf society/first-morning.md proposes a short self-directed opening, resume, real pair and changed terrain comparison. No test yet; New Game choices still open. Keep crossing closed and game implementation gated.
- New Game answers 2026-12-23: shared purpose without binding quest; personal attributes and skills; all actors have skills (combat, social, cunning, engineering; theology tentative). Complementary strengths useful, overlap valid. Start together on the ground, likely optional tutorial or campaign map. Shelf society/first-morning.md distinguishes proposed tests from owner direction.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

---
read_if:
  - you are deciding whether a value belongs in content or in code
  - you are adding or changing a mod mechanism, a rule or effect vocabulary, or a content type
  - you write or review a doc, a comment or a commit
  - you add a check, a lint, a hook or a performance budget
---

# Pillars

Rules every change is held to. Each states its reason, because a rule without one is followed until it is inconvenient.

## Content holds values, code holds mechanisms

A number a designer or a modder might want different is content, and a mechanism that uses it is code. Then a new entry needs no engine edit, and strategic depth, which is mostly numbers and rules, grows without programmers.

Bad content is an error at load, never a silent fallback: a fallback hides a content mistake as a bug somewhere else, and agents copy the fallbacks they find.

## Typed moddability

The game is a mod stack: base game, then mods, then scenarios, and the base game is shipped as mods like any other. A mod states only what it changes, because restating content to change part of it freezes the base as of that writing. Clashing changes fail closed: they are errors, never a silent winner.

The rule vocabulary (conditions, effects, events) must not assume a mundane world, so that magic or anything else can arrive through mods without engine changes.

## Zero drift

A sentence a code change can make false, without anyone touching it, will eventually be false, and readers act on it. So code, types and tests hold what and how, and prose holds only why. Prose cues code by path and symbol, a superseded sentence is replaced and never amended, and where two files must agree a test says so.

## Maintainability over churn

Tech debt compounds, so the proper design now costs less than the shortcut and its interest. Where a trade-off is made, its reason is recorded as a decision in `.work/decisions/`.

## Static analysis gates every commit

A defect found before a test or a player costs least, so the checks run in the hooks and in CI, and a failing check blocks.

## Our own world, names and look

The game must be sellable and freely moddable, so its world, names and look are ours and no other game's content enters the repo.

## The host is authoritative and never pushes code

One authoritative host decides the state, and single player is no exception. A server that could push code to clients would be an attack path, so servers send data and clients run only what the player installed.

## Saves and content move forward

A new content entry that selects an existing mechanism must work without a code edit, and saves and content from an earlier version must keep loading, or fail loudly at load with a reason. Otherwise every change strands mods and campaigns that players have invested in.

## One reference machine

Performance budgets are set against a single named machine, so a number is a measurement and not an argument. A budget is judged on that machine or not at all. Which machine it is lives in a decision.

## Single player is co-op with one player

Single player runs the same host-authoritative server as co-op, over local loopback. Otherwise multiplayer becomes a rewrite later, and the two modes drift apart.

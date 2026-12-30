---
read_if:
  - you design the world, its history or its characters, or weigh the cost of simulation depth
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

The game is a mod stack: base game, then third-party mods, then scenarios, all of them mods. A mod states only what it changes, because restating content to change part of it freezes the base as of that writing. Clashing changes fail closed: they are errors, never a silent winner.

The rule vocabulary (conditions, effects, events) must not assume a mundane world, so that magic or anything else can arrive through mods without engine changes.

## Zero drift

A sentence a code change can make false, without anyone touching it, will eventually be false, and readers act on it. So code, types and tests hold what and how, and prose holds only why. Prose cues code by path and symbol, a superseded sentence is replaced and never amended, and where two files must agree a test says so.

## Maintainability over churn

Tech debt compounds, so the proper design now costs less than the shortcut and its interest. Where a trade-off is made, its reason is recorded as a decision in `.work/decisions/`.

## Static analysis gates every commit

A defect found before a test or a player costs least, so the checks run in the hooks and in CI, and a failing check blocks.

## Our own world, names and look

The game must be sellable and freely moddable, so its world, names and look are ours and no other game's content enters the repo.

## Worldbuilding

Use the worldbuilding cornerstone (D-JE37QJWEUEGQUURT) to judge added depth. A past event that changes what a particular person does can make a world feel alive where a thousand unobserved details cannot.

## Saves and content move forward

Saves and content from an earlier version must keep loading, or fail loudly at load with a reason. Otherwise every change strands the mods and campaigns players have invested in.

## Named reference hosts

Performance budgets are judged only on the named reference hosts, never on an ad hoc machine, and only on quiet runs, so a number is a measurement and not an argument. Which hosts they are lives in a decision.

## The host is authoritative, in single player too

One host decides the state, and single player is the same host-authoritative server as co-op, over local loopback. Otherwise multiplayer becomes a rewrite later and the two modes drift apart. A server that could push code to clients would be an attack path, so servers send data and clients run only what the player installed.

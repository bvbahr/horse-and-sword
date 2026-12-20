---
created: 2026-12-20
---

# B-XJB3DN4YQP352DRQ Load a scenario from beside the game's content, so tests and mods need no copies or links

## Why
TODO: the need or problem, and who has it.

## Done-when
- a scenario can be loaded from a folder of its own over the shipped rules, and core/net/testdata holds no links

## Notes
`content::Content.load` reads the rules and the scenarios from one folder, so the host fuzz test's tiny scenario (core/net/testdata) reaches the shipped rules through symlinks. A Windows clone without symlink support gets text files there, and `mise run check` fails in it (Windows CI runs no core tests, so it does not see this). A mod adding a scenario would need the same. Found in t-quick-fuzz (U-ZQAAB7OGU53XSDOW).

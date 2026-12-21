---
created: 2026-12-21
---

# B-I3NQQ3HSV5SJYFID Editor help for content: a JSON Schema generated from the loaders' structs, and comments in content files ## Why
Content and mods are plain JSON (D-IXVTAKKSGLMVXCRF), and a wrong key or value is caught only when the game loads. The owner asked on 2026-12-21 whether TypeScript would be better. We agreed to keep JSON as what the game reads, and to get the editor help a typed language would give from a schema instead, so modders need no new toolchain.

## Done-when
- A task generates one JSON Schema per content kind from the structs the loaders decode into, so the schema cannot drift from the code
- Every content file names its schema with "$schema", and an editor gives completion, hover docs and errors on a wrong key or type
- check fails when a generated schema is out of date
- The load-time check stays the final word: the schema only adds editor help

## Notes
Support work: it waits for a free support slot. Option, the owner to choose when the item starts: allow comments (JSONC) in content files, if std/json can take them or through a small pre-pass that strips them. The content digest (D-BJRFY5OY2O774ZOM) hashes the text, so comments would change it.

## Why
TODO: the need or problem, and who has it.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
TODO

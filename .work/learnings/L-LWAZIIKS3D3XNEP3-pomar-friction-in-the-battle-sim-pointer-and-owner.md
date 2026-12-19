---
date: 2026-12-19
read_if:
  - you judge pomar's friction dimension or write content loaders
refs:
  - core/content/reader.pmr
---

# L-LWAZIIKS3D3XNEP3 pomar friction in the battle sim: pointer and ownership marks, root-relative imports, schema-less JSON

## Observation
Language: threads needed `mut` on a worker parameter to read its pointers, `let own` for an Array of Threads, and accepted a pointer to the caller's local at spawn; each took one compile round. Imports without a leading dot resolve from the project root, so `import "content"` in core/battle found the root content folder. Library: std/json decodes into a tree or into structs, but ignores keys nothing reads and checks no range, so strict loading (keys required, unknown keys refused, ranges, names) is our own reader, about 170 lines then and about 240 now. serde could refuse unknown keys; the range and name checks would stay ours in Rust too.

## Why it matters
Friction evidence for the evaluation; the strict reader is shared by every content loader.

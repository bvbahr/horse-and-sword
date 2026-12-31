---
created: 2026-12-31
---

# B-EU2XSLGY7W6ZGSJS Give each refused save of a test memory of its own

## Why
`host_refusal_with_digest` in core/save/host_test.pmr takes some 15 MB from its caller's arena each time, and `test_save_v30` calls it about 30 times, so each growth of the forms brings that test nearer to its 512 MB.

## Done-when
- A call leaves nothing behind in the caller's arena, and the test runs in half the memory

## Notes
TODO

---
created: 2026-12-20
---

# B-KIWYQ4OHRSNCR76X Free a silent player's seat: a silence timeout and a leave message in Seating

## Why
TODO: the need or problem, and who has it.

## Done-when
- a seat whose client has been silent for a time set in content is freed for the AI, and a leave frees it at once

## Notes
For M1 slice 7 (s-ai-side). `Seating` has no silence timeout, so a client that goes away holds its seat (`Place.peer`) until the host ends; `leave` would be a new message kind after KIND_REFUSE. The timeout is the real mechanism and leave only speeds it up (D-UMJTEI2HUZCMKOKL). Found in U-QTPFPC4R5OD27VSN.

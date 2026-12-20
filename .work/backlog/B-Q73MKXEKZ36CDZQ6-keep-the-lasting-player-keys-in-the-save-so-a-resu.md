---
created: 2026-12-20
---

# B-Q73MKXEKZ36CDZQ6 Keep the lasting player keys in the save, so a resumed battle re-seats its players

## Why
TODO: the need or problem, and who has it.

## Done-when
- after a save and resume, each returning player gets their seat back by their key

## Notes
For M1 slice 8 (s-battle-save). The host keeps a lasting key per seat (`Place.key` in core/net/seating.pmr); a save keeps them, the resumed host preloads them with no peer, and `Seating.join` re-seats a returning key. `content_digest` and `digest::Digest` can digest the save's content too (B-SC6LYDIAIAVD5UTK). Found in U-QTPFPC4R5OD27VSN.

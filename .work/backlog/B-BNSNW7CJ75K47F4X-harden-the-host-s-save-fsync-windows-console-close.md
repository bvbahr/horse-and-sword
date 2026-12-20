---
created: 2026-12-20
---

# B-BNSNW7CJ75K47F4X Harden the host's save: fsync, Windows console close, and what the digest covers

## Why
TODO: the need or problem, and who has it.

## Done-when
- a save survives a power cut once renamed
- a Windows host saves on console close
- a save refuses a different seat map without the host's agreement

## Notes
From s-battle-save (U-V4KWMU3NJXZ2N7HM):
- A save is renamed into place without an fsync of the file first, so a power cut can leave a renamed save with missing data.
- On Windows the server catches Ctrl+C but not a console close or Ctrl+Break, so it does not save on those; the periodic save covers them.
- The hosting's seat map is not in the content digest, so a save resumes under another seat map unless the seat count differs.
- The dev loop's digest after a reload that mixes live and restart documents describes neither the old content nor the new (only mislabels a dev save).

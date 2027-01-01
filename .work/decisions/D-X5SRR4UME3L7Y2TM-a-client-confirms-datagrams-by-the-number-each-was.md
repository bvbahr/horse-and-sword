---
status: accepted
date: 2027-01-01
read_if:
  - you change how a client confirms what it holds, or what the host makes of it
  - you put something else into the datagrams that carry the battle
refs:
  - core/net/snapshot.pmr#say_taken
  - core/net/snapshot.pmr#note_sent
  - core/net/seal.pmr#WINDOW
---

# D-X5SRR4UME3L7Y2TM A client confirms datagrams by the number each was sealed under, and not the blocks in them

## Context
A client said which blocks of the battle it held, run by run, and each three times. Far blocks come every other one, so the runs were short and filled 448 bytes of every packet up. At 20 frames a second or fewer there were more of them than packets to carry them: thousands were never said, and the host sent those blocks whole again for nothing.

## Decision
A datagram is known by the number its seal already counts. The host remembers which blocks each one held, and a client says which of the last 128 numbers it has taken in, in every packet it sends.

## Why
Who sent a datagram knows what was in it, so the client need not say it back. What it does say has one length, whatever the frame rate and however long a frame took, so nothing has to be chosen, put in order or left out, and a lost packet costs nothing while a later one still names the number.

128 and not 64, because the datagrams of a join come in one burst while a weak computer is still drawing its first frame. With 64, a frame of half a second lost the first of them.

The seal keeps a window of its own against datagrams said twice. It is not what goes up: it counts those the client then refuses as well, and a block confirmed that the client does not hold has soldiers drawn in the wrong place.

A number of its own for each snapshot was turned down, as it would be a second count, and more bytes, for a name that is there already.

## Consequences
- A datagram is confirmed whole or not at all, so a client must not mark one before all of it is written down.
- The host's notes have to last as long as its history of the battle. More datagrams a second, or a longer history, need more of them.
- Whatever else comes to ride in the same datagrams, missiles for one, is confirmed by the same few bytes.
- A real client at 60 frames sends 6 kB a second where it sent 32.

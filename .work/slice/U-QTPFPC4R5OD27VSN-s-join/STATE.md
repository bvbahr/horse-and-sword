---
phase: finalize
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - A client on one LAN machine joins a host on another by address (client --join host:port, host --address), and single player goes through the same join over the loopback
  - Every datagram starts with a prefix whose layout never changes (protocol id, version); a client of another version or another content digest is refused with a reason it shows
  - Accept carries the seat and the roster (each formation's side, unit and agents); the client builds the battle from it, not from spawning its own content
  - The host hands each player a lasting key at join; client-to-host datagrams carry it, one without a valid key is dropped, and a valid key from a new address moves that seat
  - The host sends from the address it serves on (B-2J6JODETGNK7Q6GS)
  - The time from starting the client to its first snapshot is measured on the LAN, with the join's round trip in it
---

# slice/s-join

## Purpose
Players join a host on another machine by address, through the session layer's join (D-UMJTEI2HUZCMKOKL), and learn the battle from the roster the host sends

## Scope
In: the prefix, join, accept, refusals, content digest, lasting player key, `--join host:port`, `--address`, single player through the same join.
Out: the cookie, a `hear` budget and encryption (B-ZKFYLQWY6ML4LXL5); silence timeout and leave (row 7); the key in the save (row 8); hostnames.

## Context & constraints
The snapshot and command codecs stay as they were; the session layer wraps them. Room.restart_seat is the one room change, kept to admission and seats.

### Origin
Promoted from backlog: B-TOCQUX5LCQ72PTCX Send the roster at join

### Why
The host sends each agent's side and unit at join; today the client spawns the battle from the content both ends hold to learn it.

### Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

### Notes


## Next
Review, then merge. The LAN numbers below predate the merge of main (the accept then carried no avatar); rerun them on deb19 and gpc21 if the owner wants them after it.

## Evidence
- `pomar fmt`, `mise run check` (19 tests, among them the fuzz of the join and accept decoders and the frozen refusal bytes `57 53 41 48 07 00 05 01`) and `mise run smoke` pass on the branch after main was merged in (8e949da); `dp check` runs inside check.
- Avatar seat from the accept: `--hosting` and `SeatNotHosted` are gone from client/main.pmr. `Served.join` takes no seat; the seat, the avatar's agent and its start x, y come from the accept (`handshake::Accept` agent, x, y, filled from `room.avatars[seat]`), and the predictor, avatar and roster are built from the accept alone, with no world spawned. Smoke shows `joined seat 0` for the hosted client and for `--join 127.0.0.1:17777`.
- Real LAN join, host on deb19 (`server --address 10.11.1.19`), client on gpc21 (headless, xvfb, llvmpipe), before the merge: 10 runs, join round trip 1-6 ms; join to first snapshot p50 190 ms, worst 214 ms; client start to first snapshot p50 553 ms, worst 577 ms. The wait is for a snapshot that places every agent: far blocks go out every 4th snapshot at 20 Hz.
- Refusals from the deb19 host: another session.version gave "the host speaks another version of the protocol"; one changed tuning.json value gave "the host's content is not the content this client holds"; a second player when the one seat was taken gave "every seat of the battle is taken". No key file is written for a refused client.
- Seat moved by key: ten runs kept one key file (`player.key`, hex); each run came from a new port and the host logged `seat 0 taken by 10.11.1.21:<port>` for the one seat.
- Bytes: +6 per snapshot datagram, +14 per command (prefix 6, key 8); the smallest datagram that takes a seat is the 23-byte join. At about 327 bytes per datagram the prefix costs about 25 kbit/s of the 1.39 Mbit/s the battle sends, under 1% of the 3 Mbit/s budget. The accept grew 12 bytes with the avatar; it is sent once.
- Keys come from `std/rand::os_bytes` (getentropy, BCryptGenRandom), not a /dev/urandom shim; a key is nonzero and unique among the seats.
- The client keeps the key in its state folder (`$XDG_STATE_HOME`, else `%LOCALAPPDATA%`, else `~/.local/state`), under `horse-and-sword/keys/<host>-<port>.key`, one per host, and only when it joins by `--join`; `--key-file` names another. A lock on a `.lock` file beside it (a small C shim, `client/c/player_key.c`, flock or LockFileEx) refuses a second client on the same key: tried with two clients on one host, the second ended with "another client is playing with the player key in ...".
- Review fixes: the protocol version is `handshake::VERSION`, no longer in net.json; the digest is added to by the loaders as they read (`Reader.load_hashed`), so a document a loader reads cannot escape it, and covers net.json too; the roster is built from the host's world at `Run.open` (chosen over an agreement test, since a second account of the layout cannot then drift); a command's key is checked before it is decoded; a seat's move is logged once a second at most; tests: the sizes counted equal the sizes written, and seating (a lost accept answered alike, a known key from a new address moves its seat, an unknown key is dropped, a full battle refuses).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] backlog: row 7 needs a silence timeout that frees `Seating` `Place.peer` (and the key if wanted); `Seating` has none, and `leave` is a new kind after KIND_REFUSE.
- [x] backlog: row 8 keeps `Place.key` per seat in the save; preload keys with `peer` none and `Seating.join` re-seats a returning key. `content_digest` and `digest::Digest` can digest a save's content as well.
- [x] backlog: hostnames are not resolved, only dotted IPv4; a lookup needs a C shim or a std/net that has one.
- [x] backlog: a join with a stale unknown key gets a fresh key and seat, since the host treats it as none; say so in the UI when it matters.
- [x] backlog: the anti-flood concern is unchanged (a 23-byte join takes a seat and triggers snapshots): B-ZKFYLQWY6ML4LXL5.
- [x] decision: owner to judge the digest being FNV-1a 64 over the files' text (not cryptographic), and the prefix cost of about 1% of the budget.
- [x] learning: friction/language: a `_test` file shares its module's import graph, so a test that imports a module importing the tested one makes an import cycle; keep such a test in a file of its own.
- [x] learning: friction/language: a method on a module's own type must be declared `fn Type.name`.
- [x] learning: correctness/library: `std/rand::os_bytes` serves keys and panics if the OS fails.
- [x] learning: friction/toolchain: `ssh host 'nohup cmd &'` hangs until stdout and stderr are redirected.
- [x] backlog: the digest covers all of net.json, including client-only settings (interpolation, retry times, the test link), so tuning one refuses a join; split what the sim depends on from what it does not.
- [x] backlog: a seat move is logged like a new player and is not in the host's report; a new client that reuses a departed client's address with key 0 gets that seat without a reset.
- [x] backlog: rerun the LAN timing after the merge, in the next two-machine run (slice 9 or 10).

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 joined by address; main merged in, the avatar seat comes from the accept
- 2026-12-20 phase execute → finalize

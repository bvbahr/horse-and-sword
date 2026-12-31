# Plan: only who was asked

Read DESIGN.md first; it says what and why, this says in what order. Its tables are the specification: where this plan and a table differ, the table holds, and the difference is a question for the lead.

For every step:

- In each fresh shell `. /scratch/agent1/horse-and-sword/scratch/drive/env.sh`. Everything through `mise` tasks, build output only under `$HAS_BUILD`.
- The tree builds and its tests pass at the end of the step, and the step is one commit or a few coherent ones, each with `Work: U-OEMJQUXPKDAA5JMN`. The commit hook runs the quick checks. While at work run the tests of the files you touch; the whole suite is step 10's.
- Each new test is seen to fail once, by breaking the line it is there for, before it is committed. "Fails when" below names that break.
- The comments at the head of `handshake.pmr`, `cookie.pmr`, `seating.pmr`, `serve.pmr`, `player_key.pmr`, and the one in `uplink.pmr` on a player whose client goes on talking across a resume, describe the rules this changes. They change with the code, in the same commit.
- `content/render/prompt.json` and the words in `client/failure.pmr` and `server/failure.pmr` only gain lines; the owner is still judging those that are there. What an error adds for whoever helps the player may change.
- No code in a log, an error, a test's message or an argument of the server.

Names below are proposals; behaviour is not.

## 1. The hash and the code's letters

Nothing uses the two new files yet but their tests, and the cookie's hash.

**`core/net/cookie.pmr`**: `siphash`, `absorb`, `stir`, `turned` go; `of_window` hashes the same words through `std/hash#SipHasher.with_key_24`, the lowest byte first, so every cookie stays the same.

**`core/net/invite.pmr`**, new: what a friend is sent.
- `Code { key: [2]u64 }`: the 16 bytes as SipHash takes a key, bytes 0 to 7 and 8 to 15, each the lowest first. `NO_CODE` is zero.
- `Code.of(drawn: [2]u64) -> ?Code`, none for zero, and `Code.drawn()`, which draws from the system's random source until `of` gives one. `Code.written` (30 letters), `Code.parse -> ?Code`, none for zero too. The 150 bits are the 16 bytes, the first bit of the first byte first, then the low 22 bits of their CRC-32C, the highest first; five bits a letter.
- `Invite { host: udp::Written, code: ?Code }`, `Invite.parse(text) -> Invite | NotAHost | BadCode`: cut at the first `/`; no `/` is no code; an empty rest is a `BadCode`. A host whose name is itself a written code is `NotAHost`, since a name is looked up and shown. Neither error carries any of the text. `Invite.written`.

**`core/net/seal.pmr`**, new:
- `BYTES = 16`, `Way { Up, Down }`, `Ends { code, run: u64, asker: u64 }`.
- `close(ends, way, counter: u64, bytes)` puts counter and tag after `bytes`; `whole(ends, way, bytes) -> bool`; `counter(bytes) -> ?u64`, none for what is shorter than a seal; `body(bytes)`, all before the seal.
- `Window { newest: u64, seen: u64 }` with `fresh(counter)` and `mark(counter)`; asking changes nothing.

| Test | Fails when |
|---|---|
| `cookie_test.pmr`: the paper's value stays (`a129ca6149be45e5` for the key 00..0f and the 15 bytes 00..0e), now of the library | the library is called with other rounds or its key halves swapped |
| the code 00..0f is written `000g40r40m30e209185gr38e1wj27b`, sixteen ff `zzzzzzzzzzzzzzzzzzzzzzzzzyyk0g`, and each is read back, in upper case and with `o`, `i`, `l` too | bits or bytes are in another order |
| sixteen 00 are written `0000000000000000000000000316qa`, a test of the writing alone; `parse` refuses that line, and `of` refuses zero | zero is let in as a code |
| of one written code, each of its 30 letters changed to each other letter, and each shorter length, is refused | the check is not compared, or the length not looked at |
| a line with a name, with an address, without a code, with a cut code; with the slash missing, with `:`, `#`, a blank or `\` in its place; a bare code, and a code where the host belongs | the wrong error is given |
| a leave of version 29, key `2122232425262728`, code 00..0f, run `0102030405060708`, asker `1112131415161718`, up, counter 9: the tag is `b4eb0580a242c16c` (made apart from this code; numbers are written high digit first and go out lowest byte first) | the order or width of what is hashed changes |
| one bit changed anywhere in a sealed datagram, or another way, run, asker or code: not whole | a field is left out of the hash |
| the window: newer, 1 to 63 behind and unheard, 64 behind, twice, a jump of over 64, and the counters past 2^32 | a shift is off by one; a counter is cut to 32 bits |

Disproved by: any cookie that differs from the one before the step.

## 2. A player is known by key and by asker, and a host answers only joins

VERSION 29 and the save's VERSION 33 (`core/save/header.pmr`), each moved once for the whole unit. No seal and no counters yet.

**`handshake.pmr`**: `Join` gets `asker: u64` and `cookie: cookie::Cookie { made_at: u64, mac: u64 }`; the cookie datagram carries both; `Reason.Taken` (and `Code`, `NoCode`, which nothing says before step 6, added now so the numbers are settled) with their words in `describe`.

**`cookie.pmr`**: `made(from, asker, now)`, `good(said, from, asker, now)`: the mac, and not older than the life; `unspent(said)`: made after `spent`; `spend(said)`, which only ever raises it. The windows go.

**`seating.pmr`**: `Place` gets `asker` (0 for none) and loses `left_at`. `offer(key, asker, goes_on)` gives the lines of the design's table by the first that fits: a seat with whether its player begins to sit, `Taken` or `Full`. An asker the save brought goes on for now, as today; to begin anew there needs the client's half too, which is step 3. `sit` writes the asker. `lapse` and `leave` both keep key and asker; `leave` notes `left`, which `sit` and `get` clear. A newcomer gets the first seat no key holds, else the first whose player left, else the first whose player is gone. `put` and `get` carry the asker beside the key, and not `left`; a seat with an asker and no key is `Corrupt`. What the AI does with the men asks nothing of the key: `room.free_seat` hands them over at a leave as now. After a save a seat whose player had left is waited for and handed over once more, as one whose player fell silent is today.

**`serve.pmr`**: `answer` in this order: the cookie; a new cookie for who sits nowhere or begins with a spent one; content; the seat; the answer; then `spend`, for a seat, `Taken`, `Full` and `Content` alike. The seat and `spend` only once the answer is `Posted.Sent`, as today. A `goes_on` with an unknown key is no longer met with silence. The `challenge` after a command goes. A command from elsewhere than the seat's address, or for a seat whose player is gone, is dropped before it is decoded; a leave is taken from anywhere.

**`client/served.pmr`**: the asker is drawn in `Asking.start` and kept in `Served`. It goes by `retry::Retry` for its joins, as `Asking` does, after `join_retry_ms` of silence. `take` says a join for a cookie only while a join said since the host's last news waits for its answer; today it does so for every cookie. `Taken` ends the joins and commands at any time, and the battle the client shows; the other two do from step 4 on, when they are signed. **`client/rejoin.pmr`** goes with its test, and `ahead` in `core/net/snapshot.pmr#Client`, which nothing else reads, with `snapshot_test.pmr#test_news_beyond_the_reach_is_told_from_what_is_damaged`: that such news is dropped and the next is taken, the test before it holds. `reach` and `vouch` stay as they are.

**What the player reads**: `notice::Why.Taken`, `cannot_join.taken`. `client/main.pmr#watch` goes from the battle to `ask` with the refusal, which shows the notice as for any other; a run no one watches ends with `JoinRefused` and not `HostSilent`.

| Test | Fails when |
|---|---|
| `seating_test.pmr`: one test a line of the table | that line is left out or two change places |
| the tests there that go by addresses are rewritten: a client whose answers are all lost keeps to one seat **by its asker**, from another port each time; a new player at an address somebody had gets a seat of their own | the seat is looked for by address |
| two askers with one key, **both of whom have heard their accept**, so both go on; the second sits, a save, a new seating from it: the first is `Taken` and the second has the seat, **in either order of asking** | the save forgets the asker |
| a player leaves: a newcomer gets a seat no key holds before theirs, and theirs before that of one who is gone. If nobody took it, a new asker with the key has it again, begun anew; if somebody did, that asker gets another seat under a new key, or `Full` | `leave` clears the key; the order of the three |
| the tests that see a leave by `seating::keys_held` (`serve_test.pmr`, `seating_test.pmr`) ask for the seats whose players left | |
| an asker with key 0 is seated, a save before the client has heard of it, a new seating from it: the same asker, still with key 0, has the same seat **and is told the same key** | the key is asked before the asker |
| `cookie_test.pmr`: good for its address, port and asker, and for its life, not after; not one of another run; a spent one and an older one are not `unspent`; spending an older one after a newer changes nothing | any of them is left out of the hash; `<` for `<=`; `spent` goes back |
| `serve_test.pmr`: a join taken, a leave, a newcomer in that seat who leaves too; then the same bytes of the first join again from the same socket: a cookie, and nobody seated | `spend` is not called |
| the same with a join said again **after a lost accept**, whose cookie is newer than the one the seat was taken with | `spend` is called only for who begins to sit |
| all seats held: a join answered `Full`; one player leaves; the same bytes again: a cookie, and the seat stays free. The same for `Taken` | `Full` does not spend |
| the older of two clients with one key is told `Taken` at its next join, and the seat stays where it is | the older is answered with the seat |
| `test_an_address_that_says_no_cookie_back_is_sent_no_more_than_it_sent`: the command from a new address is now answered with **nothing** | the challenge is still there |
| a command with an order and a blow, from a new address, ten times: `Room.admit` is not reached, and no acknowledgement is owed | a command from elsewhere is taken in |
| an order: after the join from the new address, however late, the client's next command has it carried out, once | the client says an order only once |
| a blow, apart from it: after a join within `rewind_ms` it is judged as any other, once; after a later one it is acknowledged and is a miss, and the client says it no more | a late blow is never acknowledged, so every blow after it waits |
| `served_test.pmr`: a client that heard a moment ago says no join, one in silence says them, at first often and seldom once the silence is long; one whose clock stood still while the host's ran on joins too, and then believes the host | it joins only when it doubts; the long wait is not looked at |
| `served_test.pmr`: after `Taken` a client in the middle of a battle says nothing more | it goes on joining |
| `served_test.pmr`: a client that hears its host is handed a cookie: no join. In silence, after a join: one join back | every cookie is said back, the way a stranger has a seat sent elsewhere |

Disproved by: `main_test.pmr#test_a_player_no_snapshot_reaches_until_their_seat_has_lapsed_still_gets_the_battle` with another seat or key, or two seats for one client anywhere.

## 3. A host that started again is a new beginning

**`serve.pmr`**: `run` is drawn in `Run.open`, never 0, and told in the cookie. An asker's first join in this run of the host begins the seat anew (`room.restart_seat`), also when the save brought the asker: `Place.heard_in_run`, false after `get`.

**`served.pmr`**: `Served` ends when a cookie it may answer names another run than the one it was seated in, and says so. `Asking.again(own Served)` takes over the socket, the asker, the key, the digest and the cookie, and says the join. **`client/main.pmr#watch`** becomes the loop ask, join, show, and goes round while `Served` ends that way. The controls card is for the first time only; the camera begins behind the avatar, as at every join.

**Memory.** Each beginning makes the client's battle anew, and all of it comes from `on_stage.keep` today, which is freed only at the end of the program. It gets an arena of its own, `Stage.battle` beside `Stage.keep`, made in `main.pmr#run` beside `setup_arena` and emptied before each beginning.
- **It holds** what `Served.join` takes (4.5 MB of snapshots at five thousand soldiers, and the rest), `join_battle`'s first views and what the battle's frames add, `Prompt.open`'s, and what `client/stage.pmr#show` takes for each show: the crew, the views, the bodies, the blocks, the markers, the emitters, the frames not yet final and the tally.
- **It does not hold** what outlives a beginning: `Asking`, with the socket and what it has yet to say, the key's file, and the pages of `renderer.upload`, whose list lives as long as the renderer (`client/block_store.pmr#upload`). They stay with `keep`.
- **What `watch` returns** (the tally with its times and rows, `decode_ns`, the view clock's histogram) is read in `run` after `watch` is over (`bench::report`, `write_rows`, `Hosted.print`). It is the last beginning's, and the arena is not emptied after that one, so it stays good to the end of the program.

| Test | Fails when |
|---|---|
| `main_test.pmr`, a host and a client over the loopback: an order and a blow, both acknowledged; a save; the battle goes on for two seconds, with one more of each acknowledged; the host goes back to the save. The client has the same seat; it shows a snapshot older than its last **before the host's tick has come that far again**; and the first new order and the first new blow are taken, by their first arrival, and acknowledged | the host keeps the counts the save brought, or the client its own; the client waits for the tick: this is how it is on main |
| the same with a save that is newer than the client's last news | the new beginning goes by ticks and not by the run |
| an accept lost and the host started again from a save made after it: the same seat and the key the save holds for it | as in step 2, here through the whole path |
| two joins of one asker in the same run, the first accept lost: the seat is begun anew once | "first in this run" is not kept |
| a cookie of the run the client is in, in silence: a join back, and the battle on the screen goes on | every cookie begins anew |
| twenty beginnings in the largest battle: neither arena holds more than after two | the arena is not emptied, or a beginning takes from `keep` |
| a run drawn through two beginnings (`mise-tasks/smoke`'s way of drawing one): the second is drawn whole, and the figures it returns are read after it | the renderer's pages, or what is returned, went with the arena |

Disproved by: any wait of the client for a tick or an order number of the run before.

## 4. Every datagram is sealed

All with `NO_CODE`: what this step proves is the counters, the run and the sizes.

**`handshake.pmr`**: the counted sizes (`JOIN_BYTES`, `accept_bytes`, ...) take in the seal. Readers are given `seal::body`.

**Host** (`serve.pmr`, `seating.pmr`): `Place` gets the window and the counter of what is said to it, neither in the save; a window that has heard nothing takes the place of `heard_in_run`. A join is checked under run 0; it needs a counter newer than the seat's `newest` if its asker sits there. `Join.decode` gives none for what is not as long as a join. `hear` follows the design's table, in its order: address, counter, seal, then decoding. A leave marks its counter, and the seat keeps its window. What `hear` does with one datagram becomes a function of its own, `take_in`, which the bench below calls too. Everything to a seat is sealed as it is posted, `tell_fights` and `send_all_by` too; `prepare_outcome` gives the outcome, and each seat's is encoded and sealed for it. `Taken`, `Content`, `Full` are sealed under the run with the join's counter; the cookie under run 0. `RECEIVE_BYTES` becomes `content::DATAGRAM_BYTES_MOST`, here and in the client.

**Client** (`served.pmr`): one counter from `Asking.start` on, one window that begins anew with another run, and `answered`, which news taken in, and a cookie of another run than the last, raise to the newest join said; it takes the place of step 2's rule for cookies. The counter and `answered` go on through `Asking.again`. The order is the design's table. Every signed refusal is now the last word at any time; the rule that a seated client lets `Full` pass goes, since `answered` does it.

**Hints**: a refusal of 8 bytes is a hint, of 24 bytes sealed. `Asking.hint` and `Served.hint` end no wait; news clears them. **`client/field.pmr`**: `Step.Waits` gets `why: ?notice::Why`; a notice that is there takes the new reason in place of the old. **`main.pmr#ask`**: a hint is a `Waits` with its `why`; a run no one watches ends on it after `give_up_s`, told as `JoinRefused`, and one in a battle after `silence_ms` the same. **`client/prompt.pmr`**: `Line.NotLetIn` and `prompt.json`'s `not_let_in`, in place of `Unanswered` while there is a hint.

**Sizes**: every place in the design's list. `serve.pmr`'s `report.bytes` and `seat_bytes` go on counting what the game writes, without prefix and seal, and `seat_wire` counts both.

**The cost**: `bench/net/seal_run.pmr`, `bench-net --model seal`, over `seal.pmr` and `serve.pmr` as they are. Step 10 runs it.
- **The dearest second of a host with eight players**, by the mix the first look reckoned: 2500 snapshots of 1200 bytes and 240 fights of 1179 closed, 480 commands of 895 found whole and marked, each player with their own asker and window.
- **The dearest turn**: 1024 datagrams as long as the longest command (895 bytes) through `take_in`, each under a seated player's address and key with a new counter and a false tag, so that each is hashed whole. And beside it 1024 joins of 1232 bytes and 1024 of the first kind at 1232 bytes, which must cost next to nothing.
- 200 rounds of each, the median and the worst, and "OVER" beside a worst above its bound: 10 ms for the second, 3.3 ms for each turn.

| Test | Fails when |
|---|---|
| `handshake_test.pmr#test_the_refusal_layout_never_changes`, untouched, for 8 bytes; and one that a sealed refusal begins with the same 8 | the seal is put before the reason |
| `#test_the_sizes_counted_are_the_sizes_written`: cookie 47 (55 once step 5 has put the battle in), join 65, both counted and written, and the cookie not longer than the join | a field is added without its count |
| `serve_test.pmr`: said twice, a command counts once; one with a changed byte, of a wrong run, of another asker, and one cut short: no order carried out, no word of the player's counted (their seat lapses when only such come) | the seal or the counter is not asked |
| a forged datagram with a counter far ahead, then the player's next word: it is taken | the counter is marked before the seal is checked |
| a copy of the player's command from another address, before the real one: the real one is taken in and counts as their word | a word from elsewhere marks the counter |
| a leave of the run before, and of an asker before, under the player's key: the seat stays; the player's own from a new address: the seat is given up | run or asker is not hashed; a leave is asked for its address |
| after a leave: the same leave again, the join that sat, a join said before the leave and arriving after it with a cookie never spent, and a command likewise: a cookie for the joins, nothing for the rest, and the seat stays given up | the leave's counter is not marked, or the window goes with the player |
| a join with one byte more, its seal whole over all of it: nothing, not even `Code` | `Join.decode` lets the rest pass |
| `served_test.pmr`: an accept, a snapshot, an outcome, a cookie, each twice, altered, of another asker, of the run before: not taken in; the first cookie of a new run is, and what follows it | the window is not begun anew; `answered` is not kept |
| a cookie of the run before, said again to a client that is in the next: no new beginning | cookies are taken by their seal alone |
| two joins open in a battle; the new host's cookie for the first, then the old host's for the second, both before the new accept: one new beginning and no second, and the join after it carries the new host's cookie. The other way round the new host's cookie is dropped, and its answer to the next join makes the one beginning | `answered` goes only to the join that was answered, or begins anew in `Asking.again` |
| `main_test.pmr#test_a_player_refused_while_they_wait_for_the_battle_is_told_why`: told as `JoinRefused` at the end of the wait; and a new one: a forged refusal while joining, and the battle still begins | a hint ends the wait |
| in a battle: a hint while the host is heard shows nothing; in silence the line comes after `silence_ms`, and goes with the next news; the battle does not end | hints are not kept in the battle, or not cleared |
| a host started again with other content: the client in the battle reads the notice for it | `Content` counts only before the first news |
| `content_test.pmr`: a net content whose `datagram_bytes` leaves no room for the seal is refused for a fight, a command and an accept, at one byte below each; 95 formations fit an accept of 1200 bytes, 96 do not | a size is counted without the seal |
| `snapshot_test.pmr`, `fight_test.pmr`, `bench/net/wheel_run.pmr` count the seal; `bench/net/snapshot_run.pmr` counts prefix and seal, on the link and in `header_bytes`; where a test's size was tuned (98, 90), it grows by 16 | |

**After the review of the sealed wire** (gpc21:/opt/coding/share/horse-and-sword/only-who-was-asked/reviews/wire-review-r1.md), before step 5; the design's text is changed to match:

| Mend | Test, and what it must fail on |
|---|---|
| `seating.pmr`: a seat that begins, or begins anew, counts from 64 (`seal`'s window) above the highest `said` of any seat in this run. A counter of 0 is dropped as it is read, by either end and for every kind | an asker whose accepts are all lost, who hears 65 and more snapshots, whose seat goes to another and who is given a new one: the first accept of it is taken. Fails when a seat begins at 1 |
| `served.pmr`: an accept, whole and fresh, that names another seat or key than the client's begins the battle anew, by the way a new run does; what the console says of it is true of both | the accepts of the old seat and of the new one, in both orders: the client ends in the new seat, under its key, and its next order is carried out. Fails when such an accept is ignored, and when less than the window lies between the two seats' counters |
| `serve.pmr#take_in`: nothing longer than the longest command is hashed, joins aside | a command of that length is taken in; one byte more, its seal whole over all of it, is dropped. Fails without the check |
| `field.pmr`: a notice that is there stays there, with the words of the hint there is now, and without one at once with those of a long wait (as it was, for a host of one's own, which gives no hint) | a forged `Version` before the battle, then a sealed cookie: the words of the hint are gone and those of the wait stand there. Fails when the headline stays |
| `main.pmr`: what the player holds of the battle, the mouse first, is let go of as the battle leaves the screen: before the client asks again, and before a refusal is shown | whatever can be tested without a window; the rest is said in the report. Fails when it waits for the next accept |
| `served.pmr`: only an accept and a snapshot not older than the newest answer the joins said so far, as before the review; a fight and an outcome do not. The review's fifth finding is so dropped, and its cost taken: a client that hears fights and no snapshots may say one join more than it needs | the snapshots are beyond the client's reach, its cookie has run out, and between each join and the cookie for it come a fight and an outcome: the cookie is answered, and the client is back. Fails when either of them answers a join |
| The tests' own host answers with the counters of the joins it was sent, not with counters from 1000; the two runs of a host go through `Asking.again`; `serve_test`'s helper checks the seal of what it opens, under the asker and counter it stands for; the matrix of altered, repeated and foreign datagrams has the cookie too | each is seen to fail once: `answered` forgotten in `Asking.again`, a seat's snapshot or outcome sealed for another seat, a cookie taken unchecked |

The four findings of low weight go along where their files are open anyway: a code with a dot after it is no host name (step 6, `invite.pmr`); the sizes 47 or 55 and 65 written out, and the accept's and the command's own bound to the byte (step 5); the blow in time judged once, the late one said no more, and the order carried out at its first arrival after a restart (step 8).

`fight_test`'s and `served_test`'s helpers that play a host or a client (`send_loopback_snapshot`, `send_loopback_down`, `send_loopback_accept`, `Caller`, `command_of`, the relay of `main_test`) get their `Ends` from the client or the join they stand opposite, in one helper each, and not in each test.

Disproved by: `mise run net:hash` with another hash than before the step (the battle must not notice), or a datagram over 1200 bytes in `mise run bench:net`.

## 5. The battle has a number, and the key stays with it

**`seating.pmr`**: `Seating.battle: u64`, drawn in `open`, never 0; `put` and `get` carry it before the keys, and 0 in a save is `Corrupt`. The cookie datagram carries it.

**`client/player_key.pmr`**: `locate(named, battle)`: `<state>/keys/<battle in 16 hex digits>.key`. `Keys` holds the one file taken: `of(battle)` lets go of another battle's, takes, locks and reads this one's; `keep(key)`; `close`. Nothing deletes a key.

**`served.pmr#Asking`**: `start(key: ?u64)`: with none it says its first join with 0, keeps the battle the cookie names, and says no second join until it has been given the key for that battle; another battle's number takes the key away again, and `goes_on` with it, also after a battle has been shown. **`main.pmr#ask`** gives it from `Keys`; the client's own host starts with `some(0)`.

**What the player reads**: a client that said a key and was given another shows `Line.NewPlace` for `new_place_s` (8.0, beside the line in `prompt.json`), after a silent host's lines and before those of the fallen; one that said a key and reads `Full` gets `notice::Why.FullSince`, `cannot_join.full_since`.

| Test | Fails when |
|---|---|
| `player_key_test.pmr`: two battles, two files; the same battle, the same; `--key-file` goes before; the second client of one battle is told `KeyInUse` | |
| `served_test.pmr`: no join with a cookie before the key is given; a second cookie naming another battle asks for the key again, and the first battle's file is not written to | the key is taken once for good |
| `main_test.pmr`: two hosts, one after the other, from one save, on two ports: the same seat and key for the same state folder; a host of a new battle on the first port, while the client plays: a new key and no `Taken`, and the first file unchanged | the file goes by the address; `goes_on` is kept |
| a player quits, the leave arrives, and they come back: their own seat and men, and no word of a new place. The same when the leave is lost, and when the host was stopped in the same moment and goes on from its save | the key goes with a leave, at either end |
| a player quits, somebody else takes the seat, and they come back: `new_place`, or `full_since` when nothing is free. The same for one who was gone and did not quit | the line goes by the seat's number, or by the leave |
| `host_test.pmr`: the number comes back with the keys; 0 is refused | |

`bench/save-resume/main.pmr#Played.open` sets the number as it sets the keys, since two of its runs must save the same bytes; the tests in `host_test.pmr` that compare whole saves likewise, and set the askers.

Disproved by: `mise run save:resume` or `dev/smoke-resume.sh` failing.

## 6. The code

**`core/net/udp.pmr`**: `at_home(address)`: the loopback's and the four ranges of the design.

**`core/net/code_file.pmr`**, new: a line of the battle's number in 16 hex digits, a blank and the code's 30 letters. `kept(path, battle)` gives its code if the number is the battle's, none if it is another or there is no file, and `BadCodeFile` for a file that holds no number and code, or a code of zero. `keep(path, battle, code)` writes it by `core/save/disk.pmr#write_lasting` with `Mode.Private`.

**`serve.pmr`**: `Job.asks: ?Asks { kept_in: ?Str, keep_in: ?Str }`, none for a host at home and the client's own.
- `serve` chooses the code after `Run.open`, since only then is the battle's number known: the one kept, else a new one. It writes it after the socket is open and before anything is heard, and says it beside the port in `Job.ready`, with whether a battle that goes on got a new one. `Failed` gains `BadCodeFile`; a file that cannot be written is a `WriteError`, and the start fails.
- With no code, `hear` drops what is not from home before it reads it and logs the first: `host: somebody outside this network tried to join from <address>, and was not answered: a battle is opened to the internet with --internet`.
- A join whose seal is not whole is refused with `Code` or `NoCode`, unsealed, through `reply`.

**`client/main.pmr`**: `Options.join: ?invite::Invite`. `failure.pmr`: `BadJoin` carries nothing any more and says only what belongs after `--join`; `BadCode` the same, with the words in the design. An unknown flag that begins with `join` is a `BadJoin`, since the flag library repeats the name of a flag it does not know, and a line pasted without the blank is one. `notice::Why.of(refusal, has_code)` gives `CodeMissing`, `CodeWrong`, `CodeUnwanted`; their three texts in `prompt.json`. `--join`'s help names the code.

**`server/`**: `--internet NAME-OR-ADDRESS[:PORT]`, without a port the one the host listens on.
- With it the job's `Asks`: kept in `<resume>.code` and to be kept in `<save>.code`, each if that option is given. When a battle that goes on got a new code, `eprintln`: "server: this battle has a new code, as none was kept for it. A line you sent for it before lets nobody in any more: send your friends the new one." `server/failure.pmr` for `BadCodeFile`: "The code in <path> is damaged. Delete that file and start the server again: it makes a new code. Then send your friends the new line."
- Once the host listens, `println` of the lines, each `<join-command> <host>:<port>/<code>`: for friends outside, and, if it differs, for this network (`--address`). Then `eprintln`, which must come after, since it is what empties standard output into a pipe or a file (pomar's `rt.c#temit`): "server: whoever has a line printed above can join: the first from outside, the second in this network. Send it to your friends and to nobody else."
- Without `--internet`: as today, and a line that only this network can join. An `--address` that is not of a home: `BadOption`, "be this computer's address in your own network, such as 192.168.1.5. To open the battle to friends outside, add --internet and the address they reach your router by". With a loopback address and `--internet` it starts and says as today that only this machine can join.

**`toolchain/player-readme.txt`**: Join: `--join LINE`, "the end of the line your friend sends you". Host: `--internet`, that the router must forward the port, that the line is for friends only, that `battle.save.code` keeps it and is not to be handed on with the save, and that deleting it shuts out who had the old line. The sentence that anyone who finds the address can join goes. **`mise-tasks/run/host`**, `run/join`: their descriptions.

| Test | Fails when |
|---|---|
| `udp_test.pmr`: the first and last address of each range and the ones beside them | a mask is wrong |
| `serve_test.pmr`: the test of strangers runs a second time against a host with a code, the strangers without it: no cookie at all, only `Code`, no more bytes than they sent, and nobody seated; with one bit of the code wrong the same | the code is not in the hash |
| a client with a code at a host without: `NoCode` | |
| `hear`'s rule for home as a function of address and code (no test can send from outside) | it is asked after the version, so a stranger is answered |
| `invite`/`main_test.pmr`: each of the three notices comes for its case and goes again when the battle begins | |
| `failure_test.pmr`: a line with the slash missing, with `:`, `#`, a blank or `\` in its place, with a cut code, a bare code, a code in the host's place, and `--join` and the line without the blank between: in the text for the console and in the box's there are no eight letters in a row of the code, nor the host's name | an error carries what was given |
| `serve_test.pmr`, a host with a code's file that goes on from a save it cannot read, and one whose port is in use, each once with the file of this battle and once with that of another: the start fails, and the file has the bytes it had | the code is chosen before the battle is opened, or written before the port is there |
| `code_file_test.pmr` and `serve_test.pmr`: internet battle A saved, a home battle B saved over it, B gone on with `--internet`: not A's code. A with its own file: its code. No file: a new code and the words. A new battle B with `--internet` over A's save, ended before B's first save, then A gone on: a new code and the words | the number is not compared |
| a damaged file and one with a code of zero are refused and left as they are; the file is readable by its owner alone (Unix) | |
| `server/signals_test.pmr`'s way of starting a server, or a test beside it: with `--internet` and standard output **a pipe**, the line is read from it with a deadline **while the server runs**, and only then is it told to end; standard error and the save's bytes do not have the code | `eprintln` for `println`, or before it; the code goes into the save |

Disproved by: `mise run run:client` and `mise run run:host` behaving in any way differently for a player who gives no new option at home.

## 7. A silent player's seat waits

**`content/net/net.json`** `session.seat_kept_ms: 300000`, read in `Session` (0 to 86,400,000). **`seating.pmr`**: `Place.gone_at: ?Instant`, set by `lapse` and by `get`; `offer` gives a newcomer the seat of a player who is gone only when they were gone for longer than that. The order stays step 2's.

| Test | Fails when |
|---|---|
| all seats held, one gone: `Full` at 1 ms before, the seat at 1 ms after, and its old player then reads `Taken` | the comparison; the clock starts at the last word heard |
| the player themselves gets it back at any time before, with their key, and with their asker | |
| after a save each held seat waits from the host's start, before any player has come, also one whose player had left | it waits for the battle to begin, which a lone newcomer then never sees |
| all seats held, one player leaves: a newcomer has that seat at once, and before one whose player is gone for longer than `seat_kept_ms` | a leave waits as a silence does |

## 8. End to end, on both systems

- **`mise-tasks/smoke`**, `dev/smoke_run.py`: a part `render_gate_code`: the server with `--internet 127.0.0.1`, its standard output kept in a file of the run's private folder, the client joined by the end of the printed line. The runner gets the kind of argument for it beside `port_template`, and its test. Fails when the printed line does not join.
- **`dev/smoke-resume.sh`**: both servers with `--internet`; the line of the first joins the second, with the port changed, and no `--key-file`: the state folder is the run's own. It already demands that the player is seated by their key.
- **`.github/scripts/check-server-ends.ps1`**: the same two things for one of its ways, so that Windows writes, locks and reads the code's and the key's file, and reads the line from a pipe while the server runs.

Disproved by: a code in any log the runs keep. `rg` for the printed code in the run's folder must find it in the standard output and the `.code` file alone.

## 9. The attack tools

A copy in `/scratch/agent1/horse-and-sword/scratch/only-who-was-asked/tools`, from `scratch/a-join-proves-its-address/tools`; the old ones speak the old version and stay. `main` is a checkout of main for the comparisons, `branch` this worktree. **Write `bounds.txt` first**, with the lines below, and run nothing before.

| Tool | Changes |
|---|---|
| `proto.py` | version 29 for `branch`; `seal`, `whole` with SipHash from the system's libcrypto (`EVP_MAC` SIPHASH, 8 bytes) and not from ours; the code's letters; `Host` starts with `--internet 127.0.0.1` and takes the code from its standard output; `Player` counts, seals, begins again on a new run, and stops the run at any datagram of the host's whose seal or counter is wrong |
| `link.py` | the offsets it reads stay, as the seal is at the end; it can also send a datagram into either end under the other's address, and keeps all it saw whole |
| `forge.py` | the strangers have no code; and once more as readers, who send copies of everything the player and the host say |
| `cases.py` | the cookies: also spent (by a seat and by `Full`), older than 5 s, of another asker, of the run before |
| `flood.py` | also `sealed`: datagrams as long as the longest command under a player's own address with their real key, counters far ahead and false tags, the most a stranger can make the host hash |
| `joins.py` | only through `proto.py` |
| `moves.py` | the new bound |
| `back.py` | also from a save older than orders the client has seen acknowledged, with one more order after; with two windows on one seat; `forgot`: the client is told `Taken` |
| `twins.py`, `tug.py` | the older of the two reads `Taken`; the seat moves once |
| `stranger.py`, new | see below |

`stranger.py` plays an evening of two players through links that keep every datagram both ways: joining, orders, a port change, one leave and return, a decided battle. Then, against hosts of the same battle and code:
1. **Same run:** every datagram again, in order and shuffled, to the end it was meant for and to the other, under its own address and from a stranger's.
2. **Next run**, from the save: the same, while the two players play on.
3. **Altered:** of one datagram of each kind each byte changed, and cut at each length.
4. **The relay:** the players' commands and joins sent on from the stranger's address, and what comes back sent to the player, while the player hears their host; and once with the copies arriving first at a join, which the design gives up.
5. **The leave**, alone, to a host whose player came back.

| Bound, to be written down first | Reason | Disproved by |
|---|---|---|
| In 1 to 3 and 5, and in 4 while the player hears their host: no seat taken, moved, left or lapsed, no order carried out, no client's run ended or begun again, and each player's longest time without news as in the same evening without the stranger + 50 ms | the unit's third and fourth criteria | one line of the host's log, one order, one client |
| No address without a taken cookie is sent more bytes than it sent | as before | one address at one moment |
| Floods at 1k, 10k, 50k a second, `sealed` too: late ticks at most those of the quiet run + 1 %, none left out, no seat lapses, no player 250 ms without a command heard | as before, `sealed` within the tenth of a tick the design allows a turn | more |
| A join, first word to first snapshot: main's median + 5 ms, at 0 and at 100 ms round trip | the same two round trips, one more file opened | more |
| A port change at 100 ms: the longest time without news at most 620 ms, without loss | 250 of silence, two frames of 17, two round trips of 100, two joins that each meet a tick of 33 on the host, and two ticks of 33 between snapshots, which is the most that 20 snapshots at 30 ticks a second leave | more, another seat or key, an order lost |
| Back from a save: news within 620 ms of the new host being up if it was away for less than 5 s, else within 1370 ms | the same, with the wait for the next join in place of the silence: 250 ms, and a second once the silence is long | later, or an order given after it that is not carried out |
| Two clients, one key: the older told within 1 s of the newer sitting | 250 ms, two round trips | later, or a second move |

The results and the tools' commit of the tree they ran against go to the lead for `## Evidence`. A bound that does not hold is a fault to mend or to report, never a number to change.

## 10. The cost, the checks, Windows

- **What signing costs**, against the 10 ms of a second that the design allows. and the 3.3 ms of a turn: step 4's bench, a release build, on deb19 (D-BVLTGV3LTDOXIAG7), quiet by `content/bench/hosts.json`'s own measure, built here and copied over as `bench:gate` does it, five times. The worst round of the five runs counts, for each of its figures. What the floods do to the ticks is step 9's. Copies and folders on deb19 are gone afterwards. If it does not hold, the lead hears of it before anything is changed.
- **What it adds on the wire**: `mise run bench:net` on main and on the branch by turns, five times each: bytes a player a second at most 2 % over main's, main's counted with the 6 bytes of prefix that `snapshot_run` leaves out there (16 bytes in 1200 are 1.4 %, and a little more for datagrams that are not full).
- **The largest datagrams**: `--hosting crush`, five thousand soldiers, with a player who joins late, every datagram's size taken by `link.py`: none over 1200 bytes.
- `mise run check:traps`, `save:resume`, `net:hash`, `net:udp`, `smoke`.
- Main merged into the branch, everything committed, then `mise run check`.
- `gh workflow run windows.yml` on the branch, started by the lead.
- Then the review.

Scratch builds and hosts are gone at the end; `bounds.txt`, the tools and their output stay.

## Where this meets other work

`task/a-window-on-any-desktop` changes `client/display*.pmr`, `client/ui/options*.pmr`, `content/render/options.json` and `.github/workflows/windows.yml`; nothing here touches them. The texts of `task/told-why` stay as they are.

# Plan: only who was asked

Read DESIGN.md first; it says what and why, this says in what order. Its tables are the specification: where this plan and a table differ, the table holds, and the difference is a question for the lead.

For every step:

- In each fresh shell `. /scratch/agent1/horse-and-sword/scratch/drive/env.sh`. Everything through `mise` tasks, build output only under `$HAS_BUILD`.
- The tree builds and its tests pass at the end of the step, and the step is one commit or a few coherent ones, each with `Work: U-OEMJQUXPKDAA5JMN`. The commit hook runs the quick checks. While at work run the tests of the files you touch; the whole suite is step 9's.
- Each new test is seen to fail once, by breaking the line it is there for, before it is committed. "Fails when" below names that break.
- The comments at the head of `handshake.pmr`, `cookie.pmr`, `seating.pmr`, `serve.pmr`, `rejoin.pmr`, `player_key.pmr` describe the rules this changes. They change with the code, in the same commit.
- `content/render/prompt.json` and the words in `client/failure.pmr` and `server/failure.pmr` only gain lines; the owner is still judging those that are there.
- No code in a log, an error, a test's message or an argument of the server.

Names below are proposals; behaviour is not.

## 1. The hash and the code's letters

Nothing uses the two new files yet but their tests, and the cookie's hash.

**`core/net/cookie.pmr`**: `siphash`, `absorb`, `stir`, `turned` go; `of_window` hashes the same words through `std/hash#SipHasher.with_key_24`, the lowest byte first, so every cookie stays the same.

**`core/net/invite.pmr`**, new: what a friend is sent.
- `Code { key: [2]u64 }`: the 16 bytes as SipHash takes a key, bytes 0 to 7 and 8 to 15, each the lowest first. `NO_CODE` is zero.
- `Code.drawn()` from the system's random source, `Code.written` (30 letters), `Code.parse -> ?Code`. The 150 bits are the 16 bytes, the first bit of the first byte first, then the low 22 bits of their CRC-32C, the highest first; five bits a letter.
- `Invite { host: udp::Written, code: ?Code }`, `Invite.parse(text) -> Invite | NotAHost | BadCode`: cut at the first `/`; no `/` is no code; an empty rest is a `BadCode`. `Invite.written`.

**`core/net/seal.pmr`**, new:
- `BYTES = 12`, `Way { Up, Down }`, `Ends { code, run: u64, asker: u64 }`.
- `close(ends, way, counter, bytes)` puts counter and tag after `bytes`; `whole(ends, way, bytes) -> bool`; `counter(bytes) -> ?int`, none for what is shorter than a seal; `body(bytes)`, all before the seal.
- `Window { newest: int, seen: u64 }` with `fresh(counter)` and `mark(counter)`; asking changes nothing.

| Test | Fails when |
|---|---|
| `cookie_test.pmr`: the paper's value stays (`a129ca6149be45e5` for the key 00..0f and the 15 bytes 00..0e), now of the library | the library is called with other rounds or its key halves swapped |
| the code 00..0f is written `000g40r40m30e209185gr38e1wj27b`, sixteen 00 `0000000000000000000000000316qa`, sixteen ff `zzzzzzzzzzzzzzzzzzzzzzzzzyyk0g`, and each is read back, in upper case and with `o`, `i`, `l` too | bits or bytes are in another order |
| of one written code, each of its 30 letters changed to each other letter, and each shorter length, is refused | the check is not compared, or the length not looked at |
| a line with a name, with an address, without a code, with a cut code | the wrong error is given |
| a leave of version 29, key `2122232425262728`, code 00..0f, run `0102030405060708`, asker `1112131415161718`, up, counter 9: the tag is `19d3d93154972c7e` (made apart from this code; numbers are written high digit first and go out lowest byte first) | the order or width of what is hashed changes |
| one bit changed anywhere in a sealed datagram, or another way, run, asker or code: not whole | a field is left out of the hash |
| the window: newer, 1 to 63 behind and unheard, 64 behind, twice, a jump of over 64 | a shift is off by one |

Disproved by: any cookie that differs from the one before the step.

## 2. A player is known by key and by asker, and a host answers only joins

VERSION 29, moved once for the whole unit. No seal and no counters yet.

**`handshake.pmr`**: `Join` gets `asker: u64` and `cookie: cookie::Cookie { made_at: u64, mac: u64 }`; the cookie datagram carries both; `Reason.Taken` (and `Code`, `NoCode`, which nothing says before step 4, added now so the numbers are settled) with their words in `describe`.

**`cookie.pmr`**: `made(from, asker, now)`, `good(said, from, asker, now)`: the mac, and not older than the life; `unspent(said)`: made after `spent`; `spend(said)`. The windows go.

**`seating.pmr`**: `Place` gets `asker` (0 for none) and loses `left_at`. `offer(key, asker, goes_on)` gives the lines of the design's table by the first that fits: a seat with whether its player begins to sit, `Taken` or `Full`. `sit` writes the asker. `leave` clears it, `lapse` keeps it, `get` leaves none.

**`serve.pmr`**: `answer` in the order of the design: cookie, content, seat, a new cookie for who begins with a spent one, accept, then `spend`. The seat and `spend` only once the accept is `Posted.Sent`, as today. A `goes_on` with an unknown key is no longer met with silence. The `challenge` after a command goes; the command is taken in as before.

**`client/rejoin.pmr`**: `asks` goes by the silence alone, and by `retry::Retry` for when the next is due, in place of its own `retry_s`; `doubted` stays for the log. **`client/served.pmr`**: the asker is drawn in `Asking.start` and kept in `Served`. `take` says a join for a cookie only while a join said since the host's last news waits for its answer; today it does so for every cookie. `Taken` ends the joins and commands, at any time; `unanswered()` is then true, and `refusal()` gives it whatever `newest` is.

**What the player reads**: `notice::Why.Taken`, `cannot_join.taken`; `Line.Taken` and `prompt.json`'s `taken`, which `Prompt.step` says before any other line when it is told so, and `Prompt.open` makes room for. `client/main.pmr#given_up` gives a run no one watches the refusal and not `HostSilent`.

| Test | Fails when |
|---|---|
| `seating_test.pmr`: one test a line of the table | that line is left out or two change places |
| the tests there that go by addresses are rewritten: a client whose answers are all lost keeps to one seat **by its asker**, from another port each time; a new player at an address somebody had gets a seat of their own | the seat is looked for by address |
| `cookie_test.pmr`: good for its address, port and asker, and for its life, not after; not one of another run; a spent one and an older one are not `unspent` | any of them is left out of the hash; `<` for `<=` |
| `serve_test.pmr`: a join taken, a leave, then the same bytes of the join again from the same socket: a cookie, and nobody seated | `spend` is not called |
| the same with a join said again **after a lost accept**, whose cookie is newer than the one the seat was taken with | `spend` is called only for who begins to sit |
| the older of two clients with one key is told `Taken` at its next join, and the seat stays where it is | the older is answered with the seat |
| `test_an_address_that_says_no_cookie_back_is_sent_no_more_than_it_sent`: the command from a new address is now answered with **nothing**, and its order is carried out; the join from there moves the battle | the challenge is still there; the command is dropped |
| `rejoin_test.pmr`: a client that heard a moment ago says no join, one in silence says them though it doubts nothing, at first often and seldom once the silence is long | `doubted` still decides; the long wait is not looked at |
| `served_test.pmr`: after `Taken` a client in the middle of a battle says nothing more | it goes on joining |
| `served_test.pmr`: a client that hears its host is handed a cookie: no join. In silence, after a join: one join back | every cookie is said back, the way a stranger has a seat sent elsewhere |
| `prompt_test.pmr`, `notice` words: `Taken` goes before silence | the order in `Said` |

Disproved by: `main_test.pmr#test_a_player_no_snapshot_reaches_until_their_seat_has_lapsed_still_gets_the_battle` with another seat or key, or two seats for one client anywhere.

## 3. Every datagram is sealed

All with `NO_CODE`: what this step proves is the counters, the run and the sizes.

**`handshake.pmr`**: the counted sizes (`JOIN_BYTES`, `accept_bytes`, ...) take in the seal; the cookie carries `run`. Readers are given `seal::body`.

**Host** (`serve.pmr`, `seating.pmr`): `run` is drawn in `Run.open`, never 0. `Place` gets the window and the counter of what is said to it. A join is checked under run 0; it needs a counter newer than the seat's `newest` if its asker sits there. `hear` follows the design's table, in its order: counter, seal, then decoding; the counter is marked only for a word from where the player sits, and for a leave. Everything to a seat is sealed as it is posted, `tell_fights` and `send_all_by` too; `prepare_outcome` gives the outcome, and each seat's is encoded and sealed for it. `Taken`, `Content`, `Full` are sealed under the run with the join's counter; the cookie under run 0. `RECEIVE_BYTES` becomes `content::DATAGRAM_BYTES_MOST`, here and in the client.

**Client** (`served.pmr`): one counter from `Asking.start` on, one window that begins anew with another run, and `answered`, which news taken in raises to the newest join said; it takes the place of step 2's rule for cookies. The order is the design's table. A refusal of 8 bytes is a hint, of 20 bytes sealed. `Asking.hint`, `Served.hint`: it ends no wait. `answers_cookie` stays. The rule that a seated client lets `Full` pass goes: `answered` does it.

**`client/field.pmr`**: `Step.Waits` gets `why: ?notice::Why`; a notice that is there takes the new reason in place of the old. **`main.pmr#ask`**: a hint is a `Waits` with its `why`; a run no one watches ends on it after `give_up_s`, told as `JoinRefused`.

**Sizes**: every place in the design's list. `serve.pmr`'s `report.bytes` and `seat_bytes` go on counting what the game writes, without prefix and seal, and `seat_wire` counts both. `server/main.pmr` says `host transmit per snapshot` at its end, as the client's own host does (`client/main.pmr`): sealing falls into it, and step 9 needs it.

| Test | Fails when |
|---|---|
| `handshake_test.pmr#test_the_refusal_layout_never_changes`, untouched, for 8 bytes; and one that a sealed refusal begins with the same 8 | the seal is put before the reason |
| `#test_the_sizes_counted_are_the_sizes_written`: cookie 43 (51 once step 5 has put the battle in), join 61, both counted and written, and the cookie not longer than the join | a field is added without its count |
| `serve_test.pmr`: said twice, a command counts once; one with a changed byte, of a wrong run, of another asker, and one cut short: no order carried out, no word of the player's counted (their seat lapses when only such come) | the seal or the counter is not asked |
| a forged datagram with a counter far ahead, then the player's next word: it is taken | the counter is marked before the seal is checked |
| a copy of the player's command from another address, sent before the real one: the real one still counts as their word | a word from elsewhere marks the counter |
| a leave of the run before, and of an asker before, under the player's key: the seat stays | run or asker is not hashed |
| `served_test.pmr`: an accept, a snapshot, an outcome, a cookie, each twice, altered, of another asker, of the run before: not taken in; the first cookie of a new run is, and what follows it | the window is not begun anew; `answered` is not kept |
| a cookie that answers no join newer than `answered` has no join said | cookies are taken by their seal alone |
| a client hears a host that was started again from its save, and goes on from its news, with no doubt cast on any | the client joins only when it doubts |
| `main_test.pmr#test_a_player_refused_while_they_wait_for_the_battle_is_told_why`: told as `JoinRefused` at the end of the wait; and a new one: a forged refusal while joining, and the battle still begins | a hint ends the wait |
| `content_test.pmr`: a net content whose `datagram_bytes` leaves no room for the seal is refused for a fight, a command and an accept, at one byte below each | a size is counted without the seal |
| `snapshot_test.pmr`, `fight_test.pmr`, `bench/net/wheel_run.pmr` count the seal; where a test's size was tuned (98, 90), it grows by 12 | |

`fight_test`'s and `served_test`'s helpers that play a host or a client (`send_loopback_snapshot`, `send_loopback_down`, `send_loopback_accept`, `Caller`, `command_of`, the relay of `main_test`) get their `Ends` from the client or the join they stand opposite, in one helper each, and not in each test.

Disproved by: `mise run net:hash` with another hash than before the step (the battle must not notice), or a datagram over 1200 bytes in `mise run bench:net`.

## 4. The code

**`core/net/udp.pmr`**: `at_home(address)`: the loopback's and the four ranges of the design.

**`serve.pmr`**: `Job.code: ?invite::Code`. With none, `hear` drops what is not from home before it reads it and logs the first: `host: somebody outside this network tried to join from <address>, and was not answered: a battle is opened to the internet with --internet`. A join whose seal is not whole is refused with `Code` or `NoCode`, unsealed, through `reply`.

**`client/main.pmr`**: `Options.join: ?invite::Invite`. `failure.pmr`: `BadJoin` repeats what was given only up to the first `/`; `BadCode`, which repeats nothing, with the words in the design. `notice::Why.of(refusal, has_code)` gives `CodeMissing`, `CodeWrong`, `CodeUnwanted`; their three texts in `prompt.json`. `--join`'s help names the code.

**`server/`**: `--internet NAME-OR-ADDRESS[:PORT]`, without a port the one the host listens on.
- `server/code_file.pmr`, new. With `--internet` only: the code of `<resume>.code` if there is one, else a new one; written to `<save>.code` if `--save` is given, before the host listens, by `core/save/disk.pmr#write_lasting` with `Mode.Private`. A new battle over an old save so replaces its code. A file that is there and holds no code: `BadCodeFile`: "The code in <path> is damaged. Delete that file and start the server again: it makes a new code. Then send your friends the new line."
- Once the host listens, `println` of the lines, each `<join-command> <host>:<port>/<code>`: for friends outside, and, if it differs, for this network (`--address`). Then `eprintln`, which must come after, since it is what empties standard output into a pipe or a file (pomar's `rt.c#temit`; L-GDSGKC43TNDNTCXZ): "server: whoever has a line printed above can join: the first from outside, the second in this network. Send it to your friends and to nobody else."
- Without `--internet`: as today, and a line that only this network can join. An `--address` that is not of a home: `BadOption`, "be this computer's address in your own network, such as 192.168.1.5. To open the battle to friends outside, add --internet and the address they reach your router by". With a loopback address and `--internet` it starts and says as today that only this machine can join.

**`toolchain/player-readme.txt`**: Join: `--join LINE`, "the end of the line your friend sends you". Host: `--internet`, that the router must forward the port, that the line is for friends only, that `battle.save.code` keeps it and is not to be handed on with the save, and that deleting it shuts out who had the old line. The sentence that anyone who finds the address can join goes. **`mise-tasks/run/host`**, `run/join`: their descriptions.

| Test | Fails when |
|---|---|
| `udp_test.pmr`: the first and last address of each range and the ones beside them | a mask is wrong |
| `serve_test.pmr`: the test of strangers runs a second time against a host with a code, the strangers without it: no cookie at all, only `Code`, no more bytes than they sent, and nobody seated; with one bit of the code wrong the same | the code is not in the hash |
| a client with a code at a host without: `NoCode` | |
| `hear`'s rule for home as a function of address and code (no test can send from outside) | it is asked after the version, so a stranger is answered |
| `invite`/`main_test.pmr`: each of the three notices comes for its case and goes again when the battle begins | |
| `failure_test.pmr`: no `BadJoin` or `BadCode` holds a letter after the `/` | |
| `server/code_file_test.pmr`: new, kept over `--resume`, replaced by a new battle, a damaged one refused and left as it is, readable by its owner alone (Unix) | |
| `server/signals_test.pmr`'s way of starting a server, or a test beside it: with `--internet`, standard output has the lines, standard error and the save's bytes do not have the code | `eprintln` for `println`; the code goes into the save |

Disproved by: `mise run run:client` and `mise run run:host` behaving in any way differently for a player who gives no new option at home.

## 5. The key stays with the battle

**`seating.pmr`**: `Seating.battle: u64`, drawn in `open`, never 0; `put` and `get` carry it before the keys, and 0 in a save is `Corrupt`. **`core/save/header.pmr`** VERSION 33. The cookie datagram carries it.

**`client/player_key.pmr`**: `locate(named, battle)`: `<state>/keys/<battle in 16 hex digits>.key`. `Keys` holds the one file taken: `of(battle)` lets go of another battle's, takes, locks and reads this one's; `keep(key)`; `close`.

**`served.pmr#Asking`**: `start(key: ?u64)`: with none it says its first join with 0, keeps the battle the cookie names, and says no second join until it has been given the key for that battle; another battle's number takes the key away again. **`main.pmr#ask`** gives it from `Keys`; the client's own host starts with `some(0)`. A player whose key was not known any more reads it in the client's log ("your earlier place in this battle is another's now").

| Test | Fails when |
|---|---|
| `player_key_test.pmr`: two battles, two files; the same battle, the same; `--key-file` goes before; the second client of one battle is told `KeyInUse` | |
| `served_test.pmr`: no join with a cookie before the key is given; a second cookie naming another battle asks for the key again, and the first battle's file is not written to | the key is taken once for good |
| `main_test.pmr`: two hosts, one after the other, from one save, on two ports: the same seat and key for the same state folder; a host of a new battle on the first port: a new key, and the first file unchanged | the file goes by the address |
| `host_test.pmr`: the number comes back with the keys; 0 is refused | |

`bench/save-resume/main.pmr#Played.open` sets the number as it sets the keys, since two of its runs must save the same bytes; the tests in `host_test.pmr` that compare whole saves likewise.

Disproved by: `mise run save:resume` or `dev/smoke-resume.sh` failing.

## 6. A silent player's seat waits

**`content/net/net.json`** `session.seat_kept_ms: 300000`, read in `Session` (0 to 86,400,000). **`seating.pmr`**: `Place.gone_at: ?Instant`, set by `lapse` and by `get`; `offer` gives a newcomer a seat that holds a key and no player only when it was gone for longer than that, after those no key holds.

| Test | Fails when |
|---|---|
| all seats held, one gone: `Full` at 1 ms before, the seat at 1 ms after, and its old player then reads `Taken` | the comparison; the clock starts at the last word heard |
| the player themselves gets it back at any time before, with their key, and with their asker | |
| after a save each held seat waits from the host's start, before any player has come | it waits for the battle to begin, which a lone newcomer then never sees |
| a leave frees it at once | |

## 7. End to end, on both systems

- **`mise-tasks/smoke`**, `dev/smoke_run.py`: a part `render_gate_code`: the server with `--internet 127.0.0.1`, its standard output kept in a file of the run's private folder, the client joined by the end of the printed line. The runner gets the kind of argument for it beside `port_template`, and its test. Fails when the printed line does not join.
- **`dev/smoke-resume.sh`**: both servers with `--internet`; the line of the first joins the second, with the port changed, and no `--key-file`: the state folder is the run's own. It already demands that the player is seated by their key.
- **`.github/scripts/check-server-ends.ps1`**: the same two things for one of its ways, so that Windows writes, locks and reads the code's and the key's file.

Disproved by: a code in any log the runs keep. `rg` for the printed code in the run's folder must find it in the standard output and the `.code` file alone.

## 8. The attack tools

A copy in `/scratch/agent1/horse-and-sword/scratch/only-who-was-asked/tools`, from `scratch/a-join-proves-its-address/tools`; the old ones speak the old version and stay. `main` is a checkout of main for the comparisons, `branch` this worktree. **Write `bounds.txt` first**, with the lines below, and run nothing before.

| Tool | Changes |
|---|---|
| `proto.py` | version 29 for `branch`; `seal`, `whole` with SipHash from the system's libcrypto (`EVP_MAC` SIPHASH, 8 bytes) and not from ours; the code's letters; `Host` starts with `--internet 127.0.0.1` and takes the code from its standard output; `Player` counts, seals, and stops the run at any datagram of the host's whose seal or counter is wrong |
| `link.py` | the offsets it reads stay, as the seal is at the end; it can also send a datagram into either end under the other's address, and keeps all it saw whole |
| `forge.py` | the strangers have no code; and once more as readers, who send copies of everything the player and the host say |
| `cases.py` | the cookies: also spent, older than 5 s, of another asker, of the run before |
| `flood.py` | also `sealed`: datagrams of 1232 bytes with a seat's real key, counters far ahead and false tags, the most a stranger can make the host hash |
| `joins.py` | only through `proto.py` |
| `moves.py` | the new bound |
| `back.py` | `forgot`: the client is told `Taken` |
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
| In 1 to 3 and 5, and in 4 while the player hears their host: no seat taken, moved, left or lapsed, no order carried out, no client's run ended, and each player's longest time without news as in the same evening without the stranger + 50 ms | the unit's third and fourth criteria | one line of the host's log, one order, one client |
| No address without a taken cookie is sent more bytes than it sent | as before | one address at one moment |
| Floods at 1k, 10k, 50k a second, `sealed` too: late ticks at most those of the quiet run + 1 %, none left out, no seat lapses, no player 250 ms without a command heard | as before, `sealed` within the third of a turn the bench allowed | more |
| A join, first word to first snapshot: main's median + 5 ms, at 0 and at 100 ms round trip | the same two round trips, one more file opened | more |
| A port change at 100 ms: the longest time without news at most 570 ms, without loss | 250 ms of silence, two round trips of 100, two frames of 17, one snapshot interval of 50, one turn of the host held up by a tick of 33 | more, another seat or key, an order lost |
| Back from a save: news within 570 ms of the new host being up if it was away for less than 5 s, else within 1320 ms | the same: a join may just have been said to nobody, and the next comes 250 ms later, or a second | later |
| Two clients, one key: the older told within 1 s of the newer sitting | 250 ms, two round trips | later, or a second move |

The results and the tools' commit of the tree they ran against go to the lead for `## Evidence`. A bound that does not hold is a fault to mend or to report, never a number to change.

## 9. The cost, the checks, Windows

- **Cost.** `mise run bench:net` on main and on the branch by turns, five times each: bytes a player a second at most 2 % over main's (12 bytes in 1200, and a little for datagrams that are not full). A release server with eight of `proto.py`'s players, main (with the one line of step 3 that says the transmit time added in the scratch checkout) and branch by turns, five times: eight times the median of `host transmit per snapshot` at most 0.33 ms over main's; late ticks not above main's + 1 %. gpc21 is loaded, so only the two beside each other are compared, and the load is written down.
- **The largest datagrams**: `--hosting crush`, five thousand soldiers, with a player who joins late, every datagram's size taken by `link.py`: none over 1200 bytes.
- `mise run check:traps`, `save:resume`, `net:hash`, `net:udp`, `smoke`.
- Main merged into the branch, everything committed, then `mise run check`.
- `gh workflow run windows.yml` on the branch, started by the lead.
- Then the review.

Scratch builds and hosts are gone at the end; `bounds.txt`, the tools and their output stay.

## Where this meets other work

`task/a-window-on-any-desktop` changes `client/display*.pmr`, `client/ui/options*.pmr`, `content/render/options.json` and `.github/workflows/windows.yml`; nothing here touches them. The texts of `task/told-why` stay as they are.

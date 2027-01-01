# A client confirms datagrams

Design for U-2OPAANABK6VBWEQW. "Today" is main at ba75eed7. What landed since (b60b1f94, a host that stalls again)
changes neither the snapshots nor the seal, and was read only. The numbers come from a trial build of this design. Its
patch and what was measured are on the shelf, in joins/confirms-trial/ (`trial.patch` applies to b60b1f94), the review
in joins/reviews/confirm-datagrams-design.md. It shows what was measured and is not the code to
merge: its ring is fixed at 1,024, and it has no tests, no new version and no `battle/seated` or `save-resume`.

## The idea

Every datagram already ends in a number: the seal's counter, which rises by one with each datagram to a player. The host
remembers which blocks each numbered datagram held. The client says back which numbers it took in, as the newest and a
bit for each of the 128 up to it. That is 24 bytes, always, where a full list of blocks takes 449.

It is worth doing. A real client at 60 frames sends 6.0 kB a second in place of 32.1, and one at 20 frames or fewer no
longer leaves thousands of confirmations unsaid.

## 1. What names a datagram, and what the host keeps

The name is the seal's counter (`seating::next_counter`), so nothing new goes down the wire. Fights, outcomes and accepts
take numbers from the same count. A datagram that did not go out may burn one too. Both are only gaps in what a client
confirms.

A note is written only for a datagram that went out (`Posted.Sent`). One the socket could not reach anybody with
(`Unreached`) goes on counting as sent for the schedule and the ration, as D-VLJP2HYTE7DP36G7 asks, but leaves no note:
nobody can have received it, so nobody can confirm it.

The host keeps, for each seat, a ring of notes in `snapshot::Book`: number, tick and a bit for each block. A note lies at
its number modulo the ring's length, and counts only if the number it holds is the very one asked for.

- **How many:** 16 for each tick of the history, so 1,024 with the shipped 64 ticks, and never fewer than the 128 a client
  can confirm, or the join's burst of 53 would push out its own first notes where the history is short. A confirmation is
  of use only while the history holds its tick. In that time a player at the full budget of 3.0 Mbit is sent about 800
  datagrams, fights counted. That is an estimate from bytes: datagrams that are not full use up numbers as well. So a
  test counts the numbers that a seat really uses up in one history at the full budget, with fights between.
- **Memory:** 40 bytes a note with 158 blocks: 41 kB a seat, 328 kB for eight, allocated once.
- **How long:** until the ring comes round. Nothing expires by time: `baseline` already ignores a tick that has left the
  history.
- **A confirmation of one it has forgotten** says nothing. The datagram then counts as lost, which is safe: its blocks go
  again. A note is spent once confirmed, so the two or more repeats of a confirmation cost one comparison each.

## 2. What the client sends up

Every command carries the window, in place of `ack_count` and the acks:

    command: kind u8, newest input u32, steers (u8 + 3 each), orders (u8 + up to 12 each),
             taken: newest u64, seen 2 x u64,
             turn_ack u32, seen u32, verdict_ack u16, events (u8 + up to 12 each), watching u8, stance u32

Bit `n mod 128` stands for number n, for the 128 numbers up to the newest. This is `seal::Window` as it is, made two
words wide, with `heard` to read it. There is no count, no length to check, and nothing to sort or leave out.

- **When it speaks** stays as it is in effect: each snapshot taken in is worth `input_redundancy` (3) packets, and every
  packet sent for another reason says the same. `Client.owes` and `Client.say_taken` take the place of `take_acks`.
- **What a lost packet costs:** nothing, as long as one of the packets sent while the number is among the last 128
  arrives. That is about 2 to 6 seconds of play, or 0.4 s at the full budget. Today a confirmation is said three times
  and then never again.
- **Why 128 and not 64:** the join's burst is 53 datagrams, and the real client's first frame after it took 437 ms on a
  software renderer. With some 50 datagrams a second in a fight that makes 75. In the probe 64 loses nothing up to
  250 ms, and 13 to 15 datagrams at 500 ms, which is worse than today; 128 loses none up to 1,500 ms. It costs 8 bytes.

Real client, shipped battle of 5,040, `coop` hosting, through a relay, headers counted:

| Frames a second | Packets up | Bytes up a second | Bytes a packet |
|---|---|---|---|
| 144 | 70.0 -> 70.0 | 33,250 -> 7,980 | 475 -> 114 |
| 60 | 59.5 -> 52.4 | 32,091 -> 5,972 | 539 -> 114 |
| 20 | 19.9 -> 19.9 | 10,739 -> 2,271 | 539 -> 114 |
| 10 (software renderer) | 9.9 -> 9.9 | 5,349 -> 1,131 | 539 -> 114 |
| 60, 30 in 100 lost both ways | 50.3 -> 46.9 | 23,934 -> 5,350 | 476 -> 114 |

## 3. A datagram taken in only in part, or refused

None is taken in in part: `Client.receive` reads the whole datagram into `staged` and writes the history only once all of
it has read. It marks the number there, after the last write and nowhere else. Whatever is refused (damaged, too old, too
far ahead, a baseline the client lacks) is not confirmed, so the host takes it for lost and sends its blocks again.

For this reason `Exchange.news`, the window that keeps a datagram from being heard twice, must not be what goes up. It
marks every datagram whose seal is whole, before anybody has looked at the content, and the fights as well. It has the
same type and another meaning. `exchange::Heard` gains `number`, which `served.pmr` hands to `receive`.

## 4. What falls away

`Ack`, `ACKS_MOST`, `ACK_BLOCKS_MOST`, `ACK_BYTES`, `Owed`, `owe`, `waiting_since`, `take_acks` with its order,
`said_in`, `takings`, the merging into runs, the guard against an ack of a tick to come, and `room::capture_and_snapshot`,
which only tests and benches call and which cannot know the numbers. The longest command falls from 895 to 470 bytes.

The ration of D-ZQKWEDUTD6SUH5CU stays as it is. It counts blocks sent whole while unheard (`note_sent`) and blocks heard
(`confirm`), and both still happen block by block. In 18 runs of 300 s with large datagrams dropped and 24 runs of a
battle that sets off or a line that turns bad, every figure is the same before and after, to the kilobit.

Records: a new decision (datagrams are named by the seal's counter and the host remembers what each held; why not the
blocks, why 128). D-ZQKWEDUTD6SUH5CU keeps its decision but loses the consequence that a client "has to say every
confirmation once before it says any again", and its ref to `take_acks`. L-S4WC6AIEBLZPS2IM keeps its observation and
moves its ref to `snapshot.pmr#say_taken`. B-T5JI6WSLC3UPJU4J closes.

## 5. Missiles

The same way. They are not on the wire yet. D-5EHJMYBNWY2UI3IH has them travel as blocks with a revision under the same
budget. If they ride in the same sealed datagrams, the note also lists (missile block, revision), and the one window
confirms both. That gives what the decision asks for: receipts are matched against exact recent revisions, and a
duplicate is confirmed again by itself. Nothing is built for it now.

## 6. A hostile client, or a stranger

- **A stranger** is not heard: the seal fails first, and a command said again is dropped by its counter.
- **A false confirmation** hurts the sender alone. Notes and books are per seat. The host then sends deltas from states
  that client does not have, which its own `receive` refuses. Confirming less than one got is what a bad line does, and
  the ration bounds it. A client can no longer confirm single blocks, or a tick it was never sent.
- **Work per packet:** at most 128 look-ups, plus one pass over the blocks of each datagram not confirmed before. So each
  block sent is confirmed at most once, however much is said. Today one packet can have 64 x 255 blocks walked, every
  time. Memory per packet: none, since the window is a fixed part of the command.
- **Any newest and any bits** are valid to decode. A number never sent, or 2^64 - 1, finds no note.

## 7. Saves, seats, joining again, wrapping

- **A seat begun anew** (another player, a new run of the client): `Host.forget` clears the notes with the rest. Its
  counters start one `seal::WINDOW` above every seat's, as now, and widen with it.
- **A player who goes on sitting** (moved, back, join said twice) keeps client, counter and notes.
- **Resume:** the host begins with empty notes and counters, under a new run that seals nothing of the old one. Every
  client begins anew. The save holds none of this and its version stays 33.
- **A host that stood still** moves neither its tick nor the count, so a confirmation that waited is as good as before.
- **Wrapping:** u64 numbers do not wrap. The tick is an int in the note, compared as it is today.

## 8. Versions

`handshake.pmr#VERSION` goes from 29 to 30, for the command's layout. `COMMAND_FIXED_BYTES`, and with it
`worst_command_bytes` and both checks in `content.pmr`, follow from `seal::WORDS`. Nothing else has to go up.

## 9. Tests, and the break each one catches

| Test | Where | Fails when |
|---|---|---|
| a confirmed datagram confirms every block it held, and no other | `snapshot_test` | a whole tick is confirmed by one of its datagrams, or a bit is off by one |
| a confirmation of what is not remembered changes nothing: never sent, spent, overwritten, sent before `forget`, newest 2^64 - 1 with every bit set | `snapshot_test` | the note's number is not compared, or `forget` leaves the notes |
| the numbers one seat uses up in one history at the shipped budget, fights and half-full datagrams counted, fit the ring; with a history of 2 the join's burst fits too | `serve_test` or `snapshot_test` | the history or the budget grows and the ring does not |
| two snapshots of one tick under different numbers, each with its own blocks; confirmations that come out of order across a place in the ring used twice | `snapshot_test` | a note is found by its tick or its place alone |
| a datagram that reached nobody (`Unreached`) counts as sent and cannot be confirmed (extends `serve_test.pmr:2407`) | `serve_test` | the note is written for whatever was tried |
| one snapshot on a line that loses the first two commands after it: the third confirms it, and its blocks become what the next delta starts from; a later command for another reason says it still, and owes nothing more for it | `snapshot_test` | a confirmation is said once, or saying it again makes a new debt |
| a confirmation under way as its player comes back to the seat (`Sat.Back`) counts, and one as the seat begins anew (`Sat.Anew`) does not; after a resume a sealed command of the old run whose number the new run has used again is refused | `serve_test` | the notes are cleared too seldom or too often |
| after a cut longer than the seat's timeout, with the first join again lost, the client has every agent to draw once more | `serve_test` or `served_test` | what is said after the cut stands in the way of the whole battle |
| a datagram taken in is said by every packet until 128 later ones, and a command is as long with 53 owed as with none (replaces `test_owed_confirmations_fit_one_command`) | `snapshot_test` | marking a newer number clears too much, or the packets owed are miscounted |
| a dropped datagram is not confirmed (added to `test_a_damaged_datagram_...`) | `snapshot_test` | the number is marked before all of it has read |
| a player on a good line, at 60 to 10 frames and with a frame of 1,000 ms as the join's burst arrives: every (number, tick, block) taken in is confirmed, counted one by one (sharpens `test_a_player_on_a_good_line_...`) | `snapshot_test` | the window is 64 wide; today's code fails it at 20 frames and below |
| the two tests of a line that drops large datagrams and of a lossy line, now through real commands that are lost as well; the lossy one has to get the whole battle, where today it passes without | `snapshot_test` | a line that never gets back what it lost |
| what a client confirms over loopback is what the host noted, with fights between and after a refusal for want of room | `serve_test` | `note_sent` is given a count of its own in place of the seal's |
| the client confirms a snapshot and never a fight or a refused snapshot | `served_test` | `Exchange.news` is sent up |
| the window is 128 wide: 127 back is heard, 128 back is not, a jump clears what it passes | `seal_test` | the words are mixed up |
| the longest command is 470 bytes | `serve_test` | the layout and its count part |

## Measured against what was written down first

`disproof.txt` was written before the trial was built.

- **Whole battle as soon as today:** 18 rows (60, 30, 15 takings; 100, 200 ms; 0, 10, 30 in 100 lost; 200 seeds), each with
  the join, the near blocks at the join, a 3 s cut, and the near blocks after it. No mean is later by two standard errors,
  neither there nor in the six rows at 30 in 100 repeated with 500 other seeds. There the joins differ by -16 to +5 ms of
  991 to 1,764. The most that can hide is in the near blocks after a cut at that loss: over both sets 14 ms later, standard
  error 8, of about 970. The largest single row is 60 takings at 100 ms, 54 and 28 ms (1.9 and 1.6 errors). One join in
  the first 200 seeds of the slowest row took more than 4 s after the change; none of the 3,000 others did, before or after.
- **Good line:** in 48 rows of 30 s, from 144 to 10 takings a second, near and far, 2 and 100 ms, with and without
  hitches of 250 ms, no confirmation is let go unsaid and no block goes whole again. Today leaves up to 8,279 unsaid at
  20 frames and 25,865 at 10.
- **Large datagrams dropped:** the same as today in every row; worst second 2.39 Mbit of 3.0. My own bound of 1.5 Mbit from
  the fourth second on is broken by both alike (2.08 at 900 bytes): the bound was wrong about today, not the design.
- **The host's tick:** the notes cost 1.0 us a tick more, and taking in the commands 4.7 us less (11.2 -> 6.5), for eight
  players. `bench:net`'s p50 moves by up to 1 % either way from build to build (2.149 -> 2.172 ms in one pair of builds,
  2.180 -> 2.172 in another), so it cannot show this; the parts timed alone can.
- **`bench:net`:** 0 agents inexact, 0 datagrams unusable, 0 blocks late, in both scenarios. Order p99 245 -> 234 ms with
  eight players, 220 -> 227 with five. Upload to a player 0.484 -> 0.480 Mbit. Up 16,032 -> 3,231 bytes a second a client.

## What the trial does not show, and the build has to

The review (GPT 6.3 astra, 2027-01-01) found no way for an honest client to confirm what it does not hold. It found two
gaps in what was measured, both where the line is worst:

- **The cut** in the probe left the player in the seat and went on sending after 3 s. On a real host a seat is taken for
  lost after just that time: nothing is sent and nothing heard until the client has joined again. And a real client goes
  on sending its steering all the while. So the cut is measured again with the seat's own life in it: cuts of 2 and 5 s,
  the first join again lost in some, before and after.
- **"The whole battle"** counted each block once it had ever arrived. A client waits until it can draw every agent at one
  moment. So that is what is measured: the first frame at which every agent is there, at the join and after the cut, and a
  join that has not ended as the cut begins is told apart from the cut.

Also, `bench:net` leaves the 8 bytes of the player's key out of what goes up, so its 16,032 -> 3,231 bytes a second are
each too low by 8 a packet. The real client's figures above are whole.

What would disprove the claim is as in `disproof.txt`: a mean later than before by more than two standard errors.

## 10. Commits, each passing the checks

1. The seal's window is 128 wide and can be asked what it heard (`seal.pmr` and its test).
2. `bench:net` prints what the clients send up, the key's 8 bytes counted, and what taking it in costs the host. Before the
   change, so that the same tool shows both sides.
3. Tests take in and confirm through one helper a file (`hear`, `confirm`), with today's code behind it. About 150 places
   call `receive`, `take_acks` or build an `Ack` by hand, and five `capture_and_snapshot`; without this step they would
   bury the change. A test that only wants a player in reach notes one datagram and confirms it. Two tests do what cannot
   be said any more, and are written anew: one confirms some blocks of a datagram and not the others
   (`snapshot_test.pmr:1107`), one confirms before the sending is noted (`:1914`).
4. The change: `snapshot`, `uplink`, `uplink_code`, `room`, `serve`, `exchange`, `served`, the version, the benches
   (`net/*`, `battle/seated`, `save-resume/main`) and the tests above. Both ends of the wire cannot be split.
   `seal_to` returns the number it used and `send_all_by` hands it to `note_sent` for each datagram. `link::Datagram`
   carries the pair's count, so that a simulated line has numbers too. The refs of D-ZQKWEDUTD6SUH5CU and
   L-S4WC6AIEBLZPS2IM go along in this commit, because its check looks for what they name.
5. The records' text and the new decision, by the lead once it has landed.

## Turned down

- **The seal's own window as the confirmation:** it marks what the client then refuses.
- **A number of its own in the snapshot's header, or (tick, index):** more bytes down and a second count, for a name that
  is there already.
- **The newest in 16 or 32 bits:** saves 4 to 6 bytes of 114, for a rule on widening and wrapping.
- **A mask as long as needed, or ranges as in QUIC:** a length to check and a cap to choose, to save at most 16 bytes.
- **Notes that expire by time:** a second rule for what `baseline` already decides.
- **Better runs of blocks:** far blocks go every other one, so runs stay short; the list stays a list.
- **Sending again as soon as a gap shows:** changes what goes into a snapshot and when, which is out of scope.
- **Confirming only in packets that go anyway:** 20 a second less at 60 frames, but it changes how often a client speaks,
  which is out of scope. Worth a line in the backlog.

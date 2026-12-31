# Design: only who was asked

## Why

Whoever finds a host on the internet can take every seat of it today, and the seat of a player who was silent for four seconds; that player then hears nothing at all (`core/net/serve.pmr#answer` returns without a word when `goes_on` is said with a key it does not know). A friend whose host has a new address has no key for it, since the key's file is named after the address (`client/player_key.pmr#locate`).

The owner asked for a code and no encryption (D-LJ5O5VU4TKOGTEES), and for play at home and alone to stay as easy as it is.

## The threat

| Who | What they have | What must hold |
|---|---|---|
| A stranger who finds the address | can send anything from addresses of their own | no seat, no order, nobody's game ended; the host's ticks stay on time; no address is sent more than it sent |
| One who reads the traffic | also every datagram, tonight's and last night's | the same |
| One who repeats, alters and sends under any address | also the player's and the host's own addresses | the same, and the player's screen shows nothing the host did not say to this run of their game |
| A friend with the code | the code | not defended, see below |

Not defended, and said so:

- **A friend with the code** can take several seats, take another player's seat if they can also read that player's key off the wire, or hand the code on. The code says "was asked", not who.
- **Anyone who can hold traffic back** can cut a player off; no signature helps against that. One who only copies traffic, but whose copies arrive sooner than the originals, can put themselves in the path of a player who is just joining, or whose news has already failed for 250 ms, and then hold it back. They still cannot change a word of it. QUIC accepts the same (RFC 9000 §9.3.3).
- **What is said can be read.** The keys, too; they are worth nothing without the code.
- **That a host is there** can be found out. The refusal of another version has always told that.
- **Notices can be faked for a moment.** The three refusals nobody can sign (below) can be forged by a stranger who knows the player's address and port. They change what the notice says and end nothing.

## The code

**128 bits from the system's random source** (`core/net/cookie.pmr#drawn`), and they are the key itself. SipHash is so fast that a short code or a chosen word would be guessed at home from one datagram read off the wire.

**Written** as 30 letters after the address, `mill.example.org:7777/000g40r40m30e209185gr38e1wj27b`:

- Crockford's Base32: digits and letters without `i l o u`, in lower case, read in either case, with `o` read as 0 and `i`, `l` as 1. No letter of it, nor the `/`, means anything to a chat program, bash, PowerShell or Command Prompt.
- 128 bits of code, then 22 bits of check: the low bits of the code's CRC-32C (`std/hash#crc32c`). A line cut short fails by its length. A mistyped one passes once in four million. The player so reads "the code is cut short or mistyped" without a host being asked, and "not this battle's code" means just that.

**It stays with the battle.** A new battle draws a new code, so whoever was asked to last month's battle is not asked to this one. A saved battle keeps its code: a friend who comes back next week pastes the line they have, as long as the address in it is still right. A run without `--save` has a code for that run. To shut somebody out of a saved battle, the owner deletes the code's file and sends the new line round.

**Where it is kept:** in `<save>.code` beside the save, private to the owner, and not in the save, since saves are handed on.

**Where it is shown:** on the server's standard output, as the whole line to send, and nowhere else. The server's log is standard error (`server/main.pmr`), so a log kept or sent for help does not hold it. It is never an argument of the server, never on the player's screen (the notices name host and port), and never echoed in an error: `client/failure.pmr#BadJoin` repeats what stood after `--join` today and must stop at the `/`.

One place remains: a friend who types the line has the code in their own shell's history and process list. The screen it will be pasted into ends that (B-GXOPPJMY5OJFB2AY), and takes the text after `--join` as its form.

## When a host asks for the code

- **Alone** (the client's own host, on the loopback): never.
- **At home** (the server as it is started today): never. In return the host takes in nothing from outside: only datagrams from the loopback, `10/8`, `172.16/12`, `192.168/16` and `169.254/16`. The rest is dropped unread, and the log says once that somebody outside tried, and how to open the battle.
- **On the internet**: the owner adds `--internet NAME-OR-ADDRESS[:PORT]`, the name or address their friends outside reach the router by. The host then asks everybody for the code, at home too, and prints one line for friends outside and one for friends in this network, as many routers do not lead their own public address back inside.

So a forwarded port alone opens nothing, which is the accident to fear: today it opens the battle to everybody. `--address` with an address that is not one of a home, without `--internet`, does not start and says what to add. `100.64/10` counts as outside: it is what providers put their customers behind, strangers to each other. Who plays over a VPN with such addresses uses `--internet`.

Holes left: a router or proxy that writes a home address on what comes from outside; and a provider that lets through a forged home address, whose sender hears no answer and so never has the cookie a seat takes.

## On the wire

Every datagram but three refusals ends in a **seal** of 12 bytes: a counter (u32) and a tag (u64). All that stands before it keeps the place it has today (`core/net/handshake.pmr`), the frozen refusal too.

    tag = SipHash-2-4(code; way (u8), run (u64), asker (u64), every byte of the datagram before the tag)

| Hashed, not sent | What it is | Why |
|---|---|---|
| way | 0 from client to host, 1 from host to client | nothing said one way can be said back the other |
| run | drawn by the host as it starts | codes and keys outlive an evening |
| asker | drawn by the client as it starts to ask, never 0, one for as long as it runs | news of an earlier run of the client is not taken for news of this one; and it tells the host one run from another |

**SipHash-2-4 with 64 bits, as published** (Aumasson and Bernstein, 2012; a keyed function of a message of any length, for which the authors name the authentication of network traffic). A forged tag passes once in 2^64. A host looks at 1024 datagrams a turn (`hear_most`) and has at most a thousand turns a second (`serve.pmr#POLL_S`), a million tries: half a million years for all tags. A tag of 128 bits would cost 8 bytes more in each datagram against nothing that exists.

`cookie.pmr#siphash` takes whole words only, so it does not do. Pomar's `std/hash#SipHasher.with_key_24` is the same function over bytes, in pieces; it gives OpenSSL 3.5's values (measured, below). `cookie.pmr`'s own is deleted and both uses take the library's.

A host at home and the client's own host use a code of zero. There the seal keeps out strays and not forgers, as today; one format and one path are worth more than its cost.

Layouts (protocol VERSION 29); **new fields bold**, `seal` is counter and tag:

| Datagram | Bytes | Sealed with |
|---|---|---|
| join | prefix 6, key 8, kind 1, digest 8, flies 1, goes on 1, **asker 8**, **cookie 16**, seal 12 = **61** | run 0 |
| cookie | prefix 6, kind 1, **run 8**, **battle 8**, **cookie 16**, seal 12 = **51** | run 0 |
| accept | as today + 12 | run |
| snapshot, fight, outcome | as today + 12 | run |
| command, leave | as today + 12 | run |
| refusal: Content, Full, **Taken** | prefix 6, kind 1, reason 1, seal 12 = **20** | run |
| refusal: Version, **Code**, **NoCode** | prefix 6, kind 1, reason 1 = **8**, no seal | nobody can: the two ends share no version, or no code |

- **How the client comes to the run's value.** It cannot know it as it says the first join, so joins and cookies are sealed with 0 in its place. The cookie tells it, sealed under the code. A join is bound to the run all the same, by the cookie in it, which is made under a secret of the run.
- **The counter** starts at 1 and counts every datagram of one end to the other, whatever its kind. The client's goes on for as long as it runs, over new addresses and a host started again. The host has one per seat and asker. A cookie and a signed refusal have no seat yet: their counter is that of the join they answer.
- **The cookie** is `made_at` (u64, ns since the host's start) and SipHash-2-4 under the run's secret of `made_at`, the address, the port and the asker. It carries its own time, so the two windows of today go; it is good for `join_give_up_ms`.
- **battle** names the battle, for the player's key (below).
- `Reason` gets `Code`, `NoCode`, `Taken` at its end, as its rule demands.

**The largest datagrams.** A fight at its worst is 1163 + 12 = 1175 of 1200 bytes, a command 879 + 12 = 891, and an accept holds 95 formations in place of 96. A snapshot fills what the seal leaves, so there is about 1 % more of them. Every check that counts `PREFIX_BYTES` must count the seal: `core/net/content.pmr` (`check_blocks`, `fit`), `core/net/snapshot.pmr` (its `budget`), `core/net/fight_code.pmr#DOWN_FRAMED_WORST_BYTES`, `core/net/uplink_code.pmr#worst_command_bytes`, `handshake.pmr#accept_bytes`, `core/net/serve.pmr` (the bytes reported), `bench/net/wheel_run.pmr`.

## What each end keeps

- **Host, per run:** code, run, the cookies' secret, `spent` (when the newest cookie was made that a join was taken with), battle.
- **Host, per seat:** the player's key; and of who sits there: the asker, the last counter said to them, the newest counter heard and which of the 63 before it, their address, and since when they are gone.
- **Client:** code, asker, run (from the newest cookie taken), its own counter, the newest counter of the host's and which of the 63 before it (begun anew when the run changes), and `answered`: the counter of the newest join it has had an answer to. A cookie and a signed refusal answer the join they name; the host's news, once taken in, answers every join said before it.

A host still keeps nothing for an address it has only heard.

**Which older datagrams are taken.** One that is newer than all before, or one of the 63 before the newest and not yet heard, a window of 64 (RFC 4303 §3.4.3; DTLS prefers it as well). The rest is dropped before it is hashed. A datagram that 64 later ones overtook counts as lost, which every message here is made for. The counter is marked only once the seal is found whole, or a forged one would shut out the real one. A counter of 32 bits lasts 38 days of full bursts to one seat; past its end nothing more is said under it, and the player joins anew.

## What a host does with a datagram

In this order; "drop" is without a word.

| It is | The host |
|---|---|
| from outside a home, on a host without a code | drops it; logs the first |
| longer than 1232 bytes, or not ours by its prefix | drops it |
| of another version | says `Version`, 8 bytes |
| a join whose seal is not whole | says `Code` if it has a code, else `NoCode`, 8 bytes |
| a join whose cookie is not good for this address and asker | says a cookie, 51 bytes |
| a join of other content | says `Content`, signed |
| a join, otherwise | seats, or says a cookie or a signed refusal: next table |
| anything else, with a key no seat has | drops it, nothing hashed |
| with a counter heard before or too old | drops it, nothing hashed |
| whose seal is not whole under the seat's asker | drops it, one hash |
| a leave | frees the seat |
| a command from where the player sits | marks the counter, counts as their word, takes it in |
| a command from elsewhere | takes it in, marks nothing, answers nothing |

**A host so answers a join, and a datagram of another version, and nothing else.** Today it also answers a command from a new address with a cookie. That goes: a stranger could send a player's command on from their own address, pass the cookie they get to the player, copy the join the player answers it with, and so have the battle sent to them and not to the player. Without it a player whose address changed joins once they have heard nothing for 250 ms. The price is about half a second without news at a round trip of 100 ms, in place of a quarter, in the rare moment a router gives a player another port. A command from elsewhere is still taken in, so no order is lost meanwhile; it marks no counter, or a copy that overtook the real one would silence the player.

A join with a whole seal and a good cookie, by the first line that fits:

| Its asker | Its key | It goes on | The host |
|---|---|---|---|
| sits in a seat | any | either | that seat, nothing begun anew, if the counter is newer than all heard from them; else a cookie |
| sits nowhere | holds a seat | no | that seat, begun anew for this run of the client |
| sits nowhere | holds a seat in which nobody has sat since the save | yes | that seat, going on |
| sits nowhere | holds a seat | yes | `Taken`: a newer run of the player's game has it |
| sits nowhere | holds none | yes | `Taken` |
| sits nowhere | holds none, or is 0 | no | a free seat, or one kept long enough, under a new key; else `Full` |

A player taken to be gone still sits in their seat by this table, until another has it.

**An asker who begins to sit needs a cookie made after `spent`,** or gets a new cookie. Every join that is taken raises `spent` to its cookie's `made_at`. So no copy of a join can seat anybody a second time, not even in the seconds its cookie is still good and after the player left. When friends join in the same moment, one of them now and then waits for the next join, a quarter of a second.

The asker takes over what the address did in `core/net/seating.pmr#offer`: to know a client whose answers were all lost. `Place.left_at` and all matching by address go. Players behind one router differ by asker and key, and a port that a router hands on to somebody else means nothing.

## What a client does with a datagram

First: from the host's address, no longer than 1232 bytes, of its version (a refusal of any).

| It is | The client |
|---|---|
| an unsigned refusal | keeps it as a hint of why there is no seat, while it has none, and goes on asking; drops it once the battle's news has come |
| a cookie or signed refusal, whose counter is not newer than `answered` | drops it |
| a cookie | takes its run, and says one join back at once, as today |
| `Content`, `Full`, before the battle's first news | that is the last word |
| `Taken`, at any time | that is the last word: it says no more joins and commands |
| accept, snapshot, fight, outcome | the counter, then the seal, then as today |

It says a join while it asks, as today, and once seated whenever the host has been silent for 250 ms (`join_retry_ms`), and again as often as while it asks: every 250 ms, and every second once the silence is long (`client/retry.pmr`), since whoever has the address by then may be no host. `client/rejoin.pmr#asks` does so only when news was doubted, which would leave a client deaf to a host that was started again: its commands are sealed for a run that is over, and no host answers a command. `doubted` stays for what `served.pmr#answered` logs.

A client that hears its host has no join open, so it answers no cookie, whoever hands it one; today it answers each (`client/served.pmr#take`). That is what keeps a stranger from having a player's seat sent elsewhere.

**Hints.** An unsigned refusal is no proof, so it ends nothing: a run someone watches shows the notice and goes on asking, which also lets them in once the friend has mended it; a run no one watches ends after `join_give_up_ms`, as on a silent host, and says the hint. Today any refusal ends the wait (`client/field.pmr#Step.Refused`).

## What a player reads

New lines beside those in `content/render/prompt.json`; none there is changed. Under `cannot_join`:

- `code_missing`: "This battle is only for those who were asked, and there is no code after the address you gave. Ask your friend for the whole line, and copy all of it. The game goes on trying while this is open."
- `code_wrong`: "The code after the address is not the one of this battle. Your friend may have begun a new battle since. Ask for the line their server shows now. The game goes on trying while this is open."
- `code_unwanted`: "Your friend's battle asks for no code, and there is one after the address you gave. Your friend may have started it in another way since. Ask for the line their server shows now. The game goes on trying while this is open."
- `taken`: "Your place in this battle is another player's now, or your friend has begun the battle again. Close the game and join once more: you get another place if one is free."

And over a battle that runs, in place of `unanswered`: `taken`: "Your place is gone or another's now. {key}: close the game". It says "gone" since a host that goes on from a save made before the player came does not know them either.

The host says one thing, `Code`, for a wrong code and a missing one, and the client knows which it was. The client never leaves its code out by itself: a stranger's forged `NoCode` would else have it play unsigned.

**No way to test codes.** Who sends a guess learns that it is wrong, 8 bytes, unsigned. Silence would hide nothing: a right guess is answered with a cookie either way. What protects the code is that 2^128 of them cannot be tried, here or at home. Without the answer, a friend with last month's line would read that the host is down.

In `client/failure.pmr`, for a line that cannot be right, `BadCode`: "The code at the end of the line is cut short or mistyped. Copy the whole line your friend sent you, and paste it again."

The server's own words for `--internet`, a home's `--address` and a damaged code file are in the plan.

## The seat of a player who fell silent

Today a newcomer gets it after `seat_silence_ms` (3 s) if no other is free. Now a newcomer is a friend, but so is the one whose Wi-Fi dropped, and their seat is where their men are.

**A silent player's seat is kept for five minutes** (`seat_kept_ms`, 300000, in net.json's `session`); the AI has it after 3 s as now. Then a newcomer may have it if no other is free; until then they read `Full`. After a save the five minutes count from the host's start, for each seat a key holds. A player who closes the game gives the seat up at once, as now. This is the owner's to choose: see the end.

## The player's key

**The file is named after the battle**, `<state>/keys/<battle>.key`, 16 hex digits. The battle's number is 64 random bits, drawn with a new battle, kept in the save beside the seats' keys (`core/net/seating.pmr#put`, save VERSION 33), and told in the cookie, which comes before the join that needs the key. So the same battle at another address, over the internet or at home, finds the same key, and a new battle at an old address finds none.

The first join says key 0. Once a cookie has named the battle, the client takes that file, locks it as now, and says the join with its key. If a later cookie names another battle before it is seated, it lets go of the file and takes the other. The client's own host needs no file.

**Two players on one machine:** two accounts have two state folders. Two windows of one account: the second reads that the game is already running, as now, and `--key-file` gives it a key of its own. To find a free file by itself would be worse: a player whose first window hangs would silently sit in a new seat.

A friend who hosts could name another battle's number and so read a player's key to it. They would need that battle's code as well, and then are a friend with the code.

## The content's digest

It need not resist forgery (it settles what D-BJRFY5OY2O774ZOM left open). It only ever refuses. The seal keeps strangers from altering it, and who has the code could say any digest they like: a client that lies about its content hurts its own view of the battle, since the host decides everything.

## What it costs

Measured before this was written, against bounds written before that (`/scratch/agent1/horse-and-sword/scratch/U-OEMJQUXPKDAA5JMN-planner/`: `bounds.txt`, `seal-bench/main.pmr`, `seal-bench.log`). A release build, on gpc21 under a load of 19 to 32 for its 16 threads, so upper bounds; three runs of 200 rounds, the medians:

| | Bound | Signed | The same bytes only summed |
|---|---|---|---|
| Eight players, one second at the full budget: 3220 datagrams, 3.7 MB, each signed or checked | 10 ms, 1 % of a core, 0.33 ms a tick | 2.5 to 4.8 ms | 0.5 to 0.8 ms |
| A turn of 1024 forged datagrams of 1232 bytes that reach the hash | 3.3 ms, a tenth of a tick | 0.9 to 1.4 ms | 0.2 ms |
| A turn of 1024 forged joins | 3.3 ms | 0.07 to 0.08 ms | 0.02 ms |
| The library's hash against OpenSSL's, 8 lengths | equal | equal | |

12 bytes a datagram: at most 39 kB/s for all eight players together, 1 % of the budget. A forged join costs what a join costs today, one short hash and one short answer; a forged command costs a table look-up, or one hash if it carries a seat's key and a new counter. To hold that, the host takes in no datagram longer than 1232 bytes (`core/net/content.pmr#DATAGRAM_BYTES_MOST`; 2048 today).

## Walked through

1. **A join.** Join 1: key 0, cookie 0. Cookie, counter 1: run and battle. The client takes the key's file. Join 2 with key and cookie: seat, accept under run and asker, the seat's counter 1. If the accept is lost, join 3 finds its asker in the seat and is answered again.
2. **Back after the host went on from a save.** The host has a new run and secret; the seat has its key and no asker. The client's commands fail the seal and are dropped. After 250 ms it says a join with its old cookie or none; the cookie tells it the new run, and its window begins anew; the join goes on, with a cookie newer than `spent`: the seat, going on. If the friend started the game again meanwhile, their key brings them to the same seat, begun anew.
3. **An address that changes in the battle.** News goes to the old address. Commands from the new one are taken in, and do not count as the player's word where they sit. After 250 ms a join; a cookie for the new address; a join with it, whose asker sits there and whose counter is the newest: the seat moves. A late join from the old address has an older counter and moves nothing back.
4. **A leave repeated a day later.** The seat was given up, so its key is not known: dropped. If the player came back, they are a new asker: the seal fails. If the host started again, it is another run: the seal fails. If the same client is still playing, that leave was never said.
5. **Two players behind one router.** One address, two ports, two askers, two keys: two seats. If the router gives one's old port to the other, their join names their own asker, and what still comes for the first fails the seal.
6. **A stranger with every datagram of last night.** A join: its seal is whole, its cookie is of another run, too old, or for another address, so it gets a cookie for an asker and address it cannot sign a join for. In the same run with the same address and a cookie still good: its asker sits there and the counter is old, or its cookie is spent. Commands and leaves: as 4. The host's datagrams to a player: another asker, another run or an old counter. A host's datagram sent to the host: the way differs. A cookie or refusal of last night: not newer than `answered`.

## Left out

- **Encryption**: the owner's word. The seal could be exchanged for an authenticated cipher in one place later.
- **A key for each player in place of one code.** It would stop friends from taking each other's seats, for a second round of secrets to hand out.
- **A key exchange.** Without encryption there is nothing for it to protect that the run's and the asker's values do not.
- **Hiding the host**, limits per address, and a command that renews the code: deleting a file does it.
- **Clearing out old key files**: a file of 17 bytes for each battle joined.
- **Remembering who was refused, or a list of players**: names are out of scope.

## Decisions this changes

- D-ZL3OJD4D4VSXN474: a command from a new address is taken in as before and no longer answered; the cookie is good once for whoever begins to sit; two clients with one key no longer take the seat in turns; a key that is not known is answered.
- D-UMJTEI2HUZCMKOKL: a player is known by their key, and one run of their client by its asker, never by an address.
- D-X7UDGXGBNMTM4BTB: a client joins again through every silence, not only when it doubts the news; an unsigned refusal does not end a wait.
- D-BJRFY5OY2O774ZOM: its open question is settled.

## For the owner

**How long is the seat of a friend who dropped out kept for them, when all others are taken?**
Recommended: **five minutes.** It covers a restart of the game, of the computer or of the router, and an eighth friend who comes late waits no longer than that for a place that has become free. The others: not at all, as today (the late friend sits at once, and the one who dropped out finds their men given away), or for as long as the battle lasts (nobody ever loses a seat, and one crash blocks a place for the evening). It is one number in net.json, so the work does not wait for the answer.

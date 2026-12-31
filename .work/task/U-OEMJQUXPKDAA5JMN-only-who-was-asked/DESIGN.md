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
- **Notices can be faked for a moment.** The three refusals nobody can sign (below) can be forged by a stranger who knows the player's address and port. They change what a player reads while their host is silent, and end nothing.

## The code

**128 bits from the system's random source** (`core/net/cookie.pmr#drawn`), and they are the key itself. SipHash is so fast that a short code or a chosen word would be guessed at home from one datagram read off the wire. Zero means "no code" throughout, so it is never drawn, and refused in a file and in a friend's line.

**Written** as 30 letters after the address, `mill.example.org:7777/000g40r40m30e209185gr38e1wj27b`:

- Crockford's Base32: digits and letters without `i l o u`, in lower case, read in either case, with `o` read as 0 and `i`, `l` as 1. No letter of it, nor the `/`, means anything to a chat program, bash, PowerShell or Command Prompt.
- 128 bits of code, then 22 bits of check: the low bits of the code's CRC-32C (`std/hash#crc32c`). A line cut short fails by its length. A mistyped one passes once in four million. The player so reads "the code is cut short or mistyped" without a host being asked, and "not this battle's code" means just that.

**It belongs to one battle.** A new battle draws a new code, so whoever was asked to last month's battle is not asked to this one. A saved battle keeps its code: a friend who comes back next week pastes the line they have, as long as the address in it is still right. A run without `--save` has a code for that run. To shut somebody out of a saved battle, the owner deletes the code's file and sends the new line round.

**Where it is kept:** in `<save>.code` beside the save, private to the owner, and not in the save, since saves are handed on. The file holds the battle's number (see "The player's key") beside the code, because a path is no battle: another battle may have been saved over it since, and its friends would be asked to this one. A battle that goes on and finds a code of another number, or none, gets a new code, and the server says that a line sent earlier no longer lets anybody in. So the host can choose the code only once it has opened the battle, and it writes the file only once it has its port: a start that fails, on a save it cannot read or a port in use, would else shut out the friends of a battle that still stands.

**Where it is shown:** on the server's standard output, as the whole line to send, and nowhere else. The server's log is standard error (`server/main.pmr`), so a log kept or sent for help does not hold it. It is never an argument of the server and never on the player's screen (the notices name host and port). **No error repeats anything of what stood after `--join`**: a line whose `/` was lost or mistyped has the code in a place where no rule looks for it (`client/failure.pmr#BadJoin` repeats the whole today, on the console and in the box).

One place remains: a friend who types the line has the code in their own shell's history and process list. The screen it will be pasted into ends that (B-GXOPPJMY5OJFB2AY), and takes the text after `--join` as its form.

## When a host asks for the code

- **Alone** (the client's own host, on the loopback): never.
- **At home** (the server as it is started today): never. In return the host takes in nothing from outside: only datagrams from the loopback, `10/8`, `172.16/12`, `192.168/16` and `169.254/16`. The rest is dropped unread, and the log says once that somebody outside tried, and how to open the battle.
- **On the internet**: the owner adds `--internet NAME-OR-ADDRESS[:PORT]`, the name or address their friends outside reach the router by. The host then asks everybody for the code, at home too, and prints one line for friends outside and one for friends in this network, as many routers do not lead their own public address back inside.

So a forwarded port alone opens nothing, which is the accident to fear: today it opens the battle to everybody. `--address` with an address that is not one of a home, without `--internet`, does not start and says what to add. `100.64/10` counts as outside: it is what providers put their customers behind, strangers to each other. Who plays over a VPN with such addresses uses `--internet`.

Holes left: a router or proxy that writes a home address on what comes from outside; and a provider that lets through a forged home address, whose sender hears no answer and so never has the cookie a seat takes.

## On the wire

Every datagram but three refusals ends in a **seal** of 16 bytes: a counter (u64) and a tag (u64). All that stands before it keeps the place it has today (`core/net/handshake.pmr`), the frozen refusal too.

    tag = SipHash-2-4(code; way (u8), run (u64), asker (u64), every byte of the datagram before the tag)

| Hashed, not sent | What it is | Why |
|---|---|---|
| way | 0 from client to host, 1 from host to client | nothing said one way can be said back the other |
| run | drawn by the host as it starts | codes and keys outlive an evening |
| asker | drawn by the client as it starts to ask, never 0, one for as long as it runs | news of an earlier run of the client is not taken for news of this one; and it tells the host one run from another |

**SipHash-2-4 with 64 bits, as published** (Aumasson and Bernstein, 2012; a keyed function of a message of any length, for which the authors name the authentication of network traffic). A forged tag passes once in 2^64. A host looks at 1024 datagrams a turn (`hear_most`) and has at most a thousand turns a second (`serve.pmr#POLL_S`), a million tries: half a million years for all tags. A tag of 128 bits would cost 8 bytes more in each datagram against nothing that exists.

**The counter has 64 bits**, so that it has no end and no rule is needed for one.

`cookie.pmr#siphash` takes whole words only, so it does not do. Pomar's `std/hash#SipHasher.with_key_24` is the same function over bytes, in pieces; it gives OpenSSL 3.5's values (measured, below). `cookie.pmr`'s own is deleted and both uses take the library's.

A host at home and the client's own host use a code of zero. There the seal keeps out strays and not forgers, as today; one format and one path are worth more than its cost.

Layouts (protocol VERSION 29); **new fields bold**, `seal` is counter and tag:

| Datagram | Bytes | Sealed with |
|---|---|---|
| join | prefix 6, key 8, kind 1, digest 8, flies 1, goes on 1, **asker 8**, **cookie 16**, seal 16 = **65** | run 0 |
| cookie | prefix 6, kind 1, **run 8**, **battle 8**, **cookie 16**, seal 16 = **55** | run 0 |
| accept | as today + 16 | run |
| snapshot, fight, outcome | as today + 16 | run |
| command, leave | as today + 16 | run |
| refusal: Content, Full, **Taken** | prefix 6, kind 1, reason 1, seal 16 = **24** | run |
| refusal: Version, **Code**, **NoCode** | prefix 6, kind 1, reason 1 = **8**, no seal | nobody can: the two ends share no version, or no code |

- **How the client comes to the run's value.** It cannot know it as it says the first join, so joins and cookies are sealed with 0 in its place. The cookie tells it, sealed under the code. A join is bound to the run all the same, by the cookie in it, which is made under a secret of the run.
- **The counter** starts at 1 and counts every datagram of one end to the other, whatever its kind. The client's goes on for as long as it runs, over new addresses and a host started again. The host has one per seat, and whoever begins to sit, or sits anew, begins it 64 above the highest it has given any seat in this run. For an asker can sit twice in one run: their accepts are lost, another gets the seat, and they are given a new one. Counted from 1 again, the new seat's first news would be older than what they heard of the old one; and with less than the window's width between, a late accept of the old seat would pass for the newer. 0 is no counter. A cookie and a signed refusal have no seat yet: their counter is that of the join they answer.
- **The cookie** is `made_at` (u64, ns since the host's start) and SipHash-2-4 under the run's secret of `made_at`, the address, the port and the asker. It carries its own time, so the two windows of today go; it is good for `join_give_up_ms`.
- **battle** names the battle, for the player's key (below).
- **goes on** says that the client has been taken into this battle before.
- `Reason` gets `Code`, `NoCode`, `Taken` at its end, as its rule demands.

**The largest datagrams.** A fight at its worst is 1163 + 16 = 1179 of 1200 bytes, a command 879 + 16 = 895, and an accept holds 95 formations in place of 96, which is then 1200 to the byte. A snapshot fills what the seal leaves, so there are about 1.4 % more of them. Every check that counts `PREFIX_BYTES` must count the seal: `core/net/content.pmr` (`check_blocks`, `fit`), `core/net/snapshot.pmr` (its `budget`), `core/net/fight_code.pmr#DOWN_FRAMED_WORST_BYTES`, `core/net/uplink_code.pmr#worst_command_bytes`, `handshake.pmr#accept_bytes`, `core/net/serve.pmr` (the bytes reported), `bench/net/wheel_run.pmr`, and `bench/net/snapshot_run.pmr`, which counts not even the prefix today.

## What each end keeps

- **Host, per run:** code, run, the cookies' secret, `spent` (when the newest cookie was made that a join was answered for good with), battle.
- **Host, per seat:** the player's key and the asker who sits there, both also in the save; and of this run, the last counter said to them, the newest counter heard and which of the 63 before it, their address, since when they are gone, and whether they left.
- **Client:** code, asker, run (from the newest cookie taken), its own counter, the newest counter of the host's and which of the 63 before it (begun anew when the run changes), and `answered`: the counter of the newest join it has had an answer to. A cookie and a signed refusal answer the join they name; what ends the silence, an accept or a snapshot that is not older than the newest, and a cookie that names another run than the last answer every join said before them. A fight and an outcome do not: they come on while the snapshots are beyond the client's reach, and a join is then the only way back, which must not lose its cookie to the next fight.

A host still keeps nothing for an address it has only heard.

**Which older datagrams are taken.** One that is newer than all before, or one of the 63 before the newest and not yet heard, a window of 64 (RFC 4303 §3.4.3; DTLS prefers it as well). The rest is dropped before it is hashed. A datagram that 64 later ones overtook counts as lost, which every message here is made for. The counter is marked only once the seal is found whole, or a forged one would shut out the real one.

## What a host does with a datagram

In this order; "drop" is without a word.

| It is | The host |
|---|---|
| from outside a home, on a host without a code | drops it; logs the first |
| longer than 1232 bytes, or not ours by its prefix | drops it |
| of another version | says `Version`, 8 bytes |
| a join that is not 65 bytes long | drops it, nothing hashed |
| a join whose seal is not whole | says `Code` if it has a code, else `NoCode`, 8 bytes |
| a join whose cookie is not good for this address and asker | says a cookie, 55 bytes |
| a join, otherwise | seats, or says a cookie or a signed refusal: next table |
| anything else, longer than the longest command (895 bytes) or with a key no seat has | drops it, nothing hashed |
| a command from elsewhere than where the player sits | drops it, nothing hashed |
| with a counter heard before or too old | drops it, nothing hashed |
| whose seal is not whole under the seat's asker | drops it, one hash |
| a leave, from anywhere | marks the counter, and gives the seat up |
| a command | marks the counter, counts as the player's word, takes it in |

**A host so answers a join, and a datagram of another version, and nothing else.** Today it also answers a command from a new address with a cookie. That goes: a stranger could send a player's command on from their own address, pass the cookie they get to the player, copy the join the player answers it with, and so have the battle sent to them and not to the player. Without it a player whose address changed joins once they have heard nothing for 250 ms. The price is about half a second without news at a round trip of 100 ms, in place of a quarter, in the rare moment a router gives a player another port.

**A command from elsewhere is dropped**, so a stranger's copy can do nothing whatever, and no order is lost by it: a client repeats each until it is acknowledged (`client/served.pmr#say`), so it arrives with the first command after the join and is carried out. Blows are repeated too, but one may be too old by the time it is heard: the host rewinds 500 ms at most (`core/net/fight.pmr#hear`), so it acknowledges an older one and counts it a miss, as after any gap so long. Meanwhile the avatar stands after `extrapolation_ms`, as on the player's own screen. A leave is taken from anywhere, since it is the last thing a client says and nobody would repeat it.

A join with a whole seal and a good cookie, by the first line that fits:

| Its asker | Its key | It goes on | The host |
|---|---|---|---|
| sits in a seat | any | either | that seat. It begins anew if this is the asker's first join in this run of the host; else nothing does, and the counter must be newer than all heard from them, or they get a cookie |
| sits nowhere | any | yes | `Taken` |
| sits nowhere | holds a seat | no | that seat, begun anew: the player started their game again |
| sits nowhere | holds none, or is 0 | no | a seat for a newcomer, under a new key: one no key holds, else one whose player left, else one whose player is gone for longer than `seat_kept_ms`; else `Full` |

A join of other content is refused with `Content` before the table is asked. Whoever is gone or has left still sits in their seat by this table, until another has it. So who quits and comes back has their men again if nobody took them, and only who truly lost their place is told that they did.

**The save keeps each seat's asker beside its key.** So whoever sat there when it was made finds their seat after a restart, also if the accept that would have told them their key was lost with the old host, and whoever had lost it by then reads `Taken`, whichever of the two asks first. That holds for two who had both heard their accept. Two windows that say one key within the quarter of a second in which the first one's accept was lost are both newcomers to the host: the one that asks last has the seat, the other reads `Taken`, and nothing moves after that. The save's word makes one case worse: a host that broke down goes on from a save made before somebody sat down. That player reads `Taken`, though nobody has their place; they start the game again, and have the seat their key holds, or a free one. A save is made every minute and at each orderly end, so it takes a crash, and then hits who came in the last minute.

**An asker who begins to sit, or sits nowhere, needs a cookie made after `spent`,** or gets a new cookie. Every join that is answered with a seat or a signed refusal raises `spent` to its cookie's `made_at`, and nothing lowers it. So no copy of a join can seat anybody a second time: not in the seconds its cookie is still good after somebody else took the seat of a player who left, and not after a `Full` that the player has long read, when a place comes free. When friends join in the same moment, one of them now and then waits for the next join, a quarter of a second.

The asker takes over what the address did in `core/net/seating.pmr#offer`: to know a client whose answers were all lost. `Place.left_at` and all matching by address go. Players behind one router differ by asker and key, and a port that a router hands on to somebody else means nothing.

## What a client does with a datagram

First: from the host's address, no longer than 1232 bytes, of its version (a refusal of any).

| It is | The client |
|---|---|
| an unsigned refusal | keeps it as a hint of why there is no news, and goes on asking; drops it as soon as news comes |
| a cookie or signed refusal, whose counter is not newer than `answered` | drops it |
| a cookie | if it names another run than the last, `answered` goes to the counter of the newest join said, and a client that was seated begins again, see below; then one join back at once, as today |
| a signed refusal, at any time | that is the last word: it says no more joins and commands, and shows the notice |
| accept, snapshot, fight, outcome | the counter, then the seal, then as today |
| an accept that names another seat or key than the one the client sits by | begins again, as for another run: the host has given its seat away and it another, and commands under the old key are dropped |

It says a join while it asks, as today, and once seated whenever the host has been silent for 250 ms (`join_retry_ms`), and again as often as while it asks: every 250 ms, and every second once the silence is long (`client/retry.pmr`), since whoever has the address by then may be no host. `client/rejoin.pmr` does so only when news was doubted, which would leave a client deaf to a host that was started again: its commands are sealed for a run that is over, and no host answers a command. With the silence as the one reason, nothing is left of that file.

A client that hears its host has no join open, so it answers no cookie, whoever hands it one; today it answers each (`client/served.pmr#take`). That is what keeps a stranger from having a player's seat sent elsewhere.

**A host that started again is a new beginning for both ends.** A host that goes on from a save may be behind what the client has seen. Today the client then takes its snapshots for old until its tick has passed the client's, and worse, the host waits for ever for the number of an order it has lost, so every later order and blow of that player goes unheard (`core/net/uplink.pmr#accept`, `core/net/fight.pmr#hear`). The client now knows a new run when a cookie names it, so it does what it does at its start: it leaves the battle it shows, asks with the same asker and key, and builds everything both ends count from the accept. Only its counter and `answered` go on, and the joins it had open count as answered: one of them may have reached the old host in its last moment, whose cookie would otherwise take the client back to a run that is over. The host begins the seat anew at the same moment, by the table's first line. A client says no command under a run before that run's accept, so the two cannot disagree. The player sees the empty field for a moment and then their men; what they had ordered and the old host had not acknowledged is gone, as it is after any long silence. Everything a new run may bring is so already answered as it is at a first join: other content, a full battle, a lost place. If the cookie names another battle, the client asks for a place there as somebody new.

**Hints.** An unsigned refusal is no proof, so it ends nothing. Before the battle, a run someone watches shows the notice and goes on asking, which also lets them in once the friend has mended it; a run no one watches ends after `join_give_up_ms`, as on a silent host, and says the hint. Today any refusal ends the wait (`client/field.pmr#Step.Refused`). In the battle, a friend whose host came back with another code or version would else look at a silent host for ever, though it answers: once the silence is as long as the one after which the game says how to close it, the line says so. Whatever the host says under seal takes the hint away, and its words go with it: a notice over the empty field, once it is there, stays till the battle comes, and says the hint there is now or else the plain words of a long wait; the line in the battle goes back to its own.

## What a player reads

New lines beside those in `content/render/prompt.json`; none there is changed. Under `cannot_join`:

- `code_missing`: "This battle is only for those who were asked, and there is no code after the address you gave. Ask your friend for the whole line, and copy all of it. The game goes on trying while this is open."
- `code_wrong`: "The code after the address is not the one of this battle. Your friend may have begun a new battle since. Ask for the line their server shows now. The game goes on trying while this is open."
- `code_unwanted`: "Your friend's battle asks for no code, and there is one after the address you gave. Your friend may have started it in another way since. Ask for the line their server shows now. The game goes on trying while this is open."
- `taken`: "The place you had in this battle is gone, or another player has it now. Close the game and join once more: you get a place if one is free."
- `full_since`, in place of `full` for who said a key: "The place you had in this battle is gone, or another player has it now, and every other one is taken. Ask your friend if one will come free, and then join again."

Over the battle:

- `not_let_in`, in place of `unanswered` while there is a hint: "The game's host does not let you in now. {key}: close the game, and join again". The notice then says why.
- `new_place`, for the first 8 seconds, for who said a key and was given another: "This is a new place in the battle, not the one you had before".

Each is true whether somebody else has the old place or nobody, since the client cannot know. A player whose place went to another so reads it in the window in each of the ways it can come out: they play on and are told `Taken`, they come back and find a new place, or they come back and find none.

The host says one thing, `Code`, for a wrong code and a missing one, and the client knows which it was. The client never leaves its code out by itself: a stranger's forged `NoCode` would else have it play unsigned.

**No way to test codes.** Who sends a guess learns that it is wrong, 8 bytes, unsigned. Silence would hide nothing: a right guess is answered with a cookie either way. What protects the code is that 2^128 of them cannot be tried, here or at home. Without the answer, a friend with last month's line would read that the host is down.

In `client/failure.pmr`, for a line that cannot be right, `BadCode`: "The code at the end of the line is cut short or mistyped. Copy the whole line your friend sent you, and paste it again."

The server's own words for `--internet`, a home's `--address`, a new code and a damaged code file are in the plan.

## The seat of a player who fell silent

Today a newcomer gets it after `seat_silence_ms` (3 s) if no other is free. Now a newcomer is a friend, but so is the one whose Wi-Fi dropped, and their seat is where their men are.

**A silent player's seat is kept for five minutes** (`seat_kept_ms`, 300000, in net.json's `session`); the AI has it after 3 s as now. Then a newcomer may have it if no other is free; until then they read `Full`. A player who closes the game gives the seat up at once, as now, but gets it back if nobody took it meanwhile. After a save the five minutes count from the host's start, for each seat a key holds, also one whose player had left: the save does not tell the two apart, and it is too little to add a field for. This is the owner's to choose: see the end.

## The player's key

**The file is named after the battle**, `<state>/keys/<battle>.key`, 16 hex digits. The battle's number is 64 random bits, drawn with a new battle, kept in the save beside the seats' keys (`core/net/seating.pmr#put`, save VERSION 33), and told in the cookie, which comes before the join that needs the key. So the same battle at another address, over the internet or at home, finds the same key, and a new battle at an old address finds none.

The first join says key 0. Once a cookie has named the battle, the client takes that file, locks it as now, and says the join with its key. If a later cookie names another battle, it lets go of the file and takes the other. The client's own host needs no file.

**No client ever deletes its key.** A leave is said once and can be lost, and a host that stops for the evening is silent just as its players close the game. The key is then their only way back to their men next week, and a client cannot tell whether it was heard.

**Two players on one machine:** two accounts have two state folders. Two windows of one account: the second reads that the game is already running, as now, and `--key-file` gives it a key of its own. To find a free file by itself would be worse: a player whose first window hangs would silently sit in a new seat.

A friend who hosts could name another battle's number and so read a player's key to it. They would need that battle's code as well, and then are a friend with the code.

## The content's digest

It need not resist forgery (it settles what D-BJRFY5OY2O774ZOM left open). It only ever refuses. The seal keeps strangers from altering it, and who has the code could say any digest they like: a client that lies about its content hurts its own view of the battle, since the host decides everything.

## What it costs

**What is allowed:** a host with eight players signs and checks everything it says and hears in at most **10 ms of a second**, 1 % of a core and 0.33 ms a tick. A turn of 1024 datagrams that a stranger makes as costly as they can takes at most 3.3 ms, a tenth of a tick.

**Whether it holds** is measured on the quiet one of the hosts the pillars mean (deb19, D-BVLTGV3LTDOXIAG7), by a bench that has the finished code do just these two things: the dearest second there can be, and the dearest turn. A battle that is played shows neither, since hardly a second of it is full. A client has an eighth of the first to do.

Measured so on `a9b5f881` (2026-12-31, five runs of 200 rounds, each begun at a load of 0.30 or less):

| | Allowed | Median | Worst of each run |
|---|---|---|---|
| Eight players, one second at the full budget: 3220 datagrams, 3.7 MB, each signed or checked | 10 ms | 7.6 ms | 8.0 to 8.5 ms |
| A turn of 1024 forged datagrams of 895 bytes, the longest that reach the hash | 3.3 ms | 2.0 ms | 2.1 ms |
| The same of 1232 bytes, which do not | 3.3 ms | 0.07 ms | 0.13 to 0.14 ms |
| A turn of 1024 forged joins | 3.3 ms | 0.07 ms | 0.10 to 0.16 ms |

Both are within. The turn is so only because the host hashes nothing longer than the longest command, 895 bytes, which no player's datagram exceeds: while it hashed all that came, 1232 bytes took 2.7 ms, and 3.6 ms in the worst round of one run.

16 bytes a datagram: at most 52 kB/s for all eight players together, 1.4 % of the budget. A forged join costs what a join costs today, one short hash and one short answer; a forged command costs a table look-up, or one hash if it comes under the player's own address with their key and a new counter. To hold that, the host takes in no datagram longer than 1232 bytes (`core/net/content.pmr#DATAGRAM_BYTES_MOST`; 2048 today), and no join that is not as long as a join: `Join.decode` lets bytes after it pass today, and a stranger's join of 1232 bytes would be hashed whole.

## Walked through

1. **A join.** Join 1: key 0, cookie 0. Cookie, counter 1: run and battle. The client takes the key's file. Join 2 with key and cookie: seat, accept under run and asker, the seat's counter 1. If the accept is lost, join 3 finds its asker in the seat and is answered again, also if the host was started again from a save in between.
2. **Back after the host went on from a save.** The host has a new run and secret; the seat has its key and its asker. The client's commands fail the seal and are dropped. After 250 ms it says a join; the cookie names a new run, so the client leaves the battle it shows and asks again; its asker sits there and has not been heard in this run: the seat, begun anew. Orders count from one at both ends, whether the save is of the last tick or a minute old. If the friend started the game again meanwhile, their key brings them to the same seat. If two windows had fought over the seat, the one the save names has it, and the other reads `Taken`.
3. **An address that changes in the battle.** News goes to the old address, and commands from the new one are dropped. After 250 ms a join; a cookie for the new address; a join with it, whose asker sits there and whose counter is the newest: the seat moves, nothing begins anew, and the next command brings every order not yet acknowledged. A blow struck early in the gap may be older than 500 ms by then, and misses. A late join from the old address has an older counter and moves nothing back.
4. **A leave repeated a day later.** The seat still has its key and its asker, and that counter was heard: dropped. What the leave overtook on its way does as little: a join has an older counter, and gets a cookie; a command comes from where nobody sits any more. If somebody else took the seat, the key is not known: dropped. If the player came back, they are a new asker: the seal fails. If the host started again, it is another run: the seal fails. If the same client is still playing, that leave was never said.
5. **Two players behind one router.** One address, two ports, two askers, two keys: two seats. If the router gives one's old port to the other, their join names their own asker, and what still comes for the first fails the seal.
6. **A stranger with every datagram of last night.** A join: its seal is whole, its cookie is of another run, too old, or for another address, so it gets a cookie for an asker and address it cannot sign a join for. In the same run with the same address and a cookie still good: its asker sits there, or has left and nobody else came, and the counter is old; or it sits nowhere and its cookie is spent, whatever it was answered then. Commands from a stranger's address: dropped; under the player's own: a counter heard before, another asker or another run. Leaves: as 4. The host's datagrams to a player: another asker, another run or an old counter. A host's datagram sent to the host: the way differs. A cookie or refusal of last night: not newer than `answered`, so no old cookie can make a client begin again.

## Left out

- **Encryption**: the owner's word. The seal could be exchanged for an authenticated cipher in one place later.
- **A key for each player in place of one code.** It would stop friends from taking each other's seats, for a second round of secrets to hand out.
- **A key exchange.** Without encryption there is nothing for it to protect that the run's and the asker's values do not.
- **Hiding the host**, limits per address, and a command that renews the code: deleting a file does it.
- **Going on without a break after a restart.** Both ends would have to wind their counts back to the save's, each by a rule of its own, for a moment of empty field that comes once in an evening.
- **Clearing out old key files**: a file of 17 bytes for each battle joined.
- **Remembering who was refused, or a list of players**: names are out of scope.

## Decisions this changes

- D-ZL3OJD4D4VSXN474: a command from a new address is neither answered nor taken in; the cookie is good once for whoever begins to sit; two clients with one key no longer take the seat in turns; a key that is not known is answered.
- D-UMJTEI2HUZCMKOKL: a player is known by their key, and one run of their client by its asker, never by an address; a leave gives the seat up to newcomers and no longer takes the player's key from it.
- D-X7UDGXGBNMTM4BTB: a client joins again through every silence, not only when it doubts the news; a host gone on from an older save is no longer taken for silent until its tick has passed the client's, but is begun with anew; an unsigned refusal does not end a wait.
- D-BJRFY5OY2O774ZOM: its open question is settled.

## For the owner

**How long is a friend's place kept for them when they drop out and all others are taken?**

A friend's computer crashes in a battle with all eight places taken. After 3 seconds the AI leads their soldiers on. The place itself stays theirs for a while, and nobody else can have it. Who quits the game frees their place for others at once, and gets it back if nobody took it. If you stop the battle and go on another evening, the time starts anew for every place: a newcomer is turned away for that long, even if nobody has come back yet.

- **Five minutes** (recommended): enough to restart the game, the computer or the router.
- Not at all, as today: a late friend sits at once, and the one who dropped out finds their men given away.
- For the whole battle: nobody ever loses their place, and one crash blocks it for the evening.

It is one number in net.json, so the work does not wait for the answer.

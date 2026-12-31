# Plan: play alone, join or host

Read DESIGN.md first. Its tables and texts are the specification, the texts word for word: where this plan and DESIGN.md differ, DESIGN.md holds, and the difference is a question for the lead.

**Step 1 is built at once**: new files and a hook for its pictures. **Steps 2 to 7 wait until U-OEMJQUXPKDAA5JMN has landed.** The screen goes live in step 6, when all three choices work; until then no player meets it.

For every step:

- In each fresh shell `. /scratch/agent1/horse-and-sword/scratch/drive/env.sh`. Everything through `mise` tasks, build output only under `$HAS_BUILD`. Main is merged in before a step begins.
- The tree builds and its tests pass at the end of the step, in one commit or a few coherent ones, each with `Work: U-3BKRM5JP4FZYRD4R`.
- Each new test is seen to fail once, by the fault named beside it, before it is committed.
- **Logs:** the host's name and address may stand on the console, as today. The code, and everything else that was pasted, stands in no log, no error, no argument and no test's message.
- Comments that say the game closes where it now goes back to the screen change with the code: at the head of `client/ui/notice.pmr`, `client/field.pmr`, `client/main.pmr`, `client/failure.pmr`.

A test that needs a window opens SDL's offscreen one, as `client/render_linux_test.pmr` does, and closes it or presses its keys with `sdl3::push_event`. Names below are proposals; behaviour is not.

## 1. The window, and its pictures

**`content/render/start_screen.json`**, new: all texts of the two pages and of what is told on them, with `{key}`, `{address}` for their gaps, read strictly.

**`client/ui/start.pmr`**, new, after the pattern of `client/ui/notice.pmr`: a `build` that is pure and a `frame` that draws it.
- `Start { page: First | Hosting, over_battle: bool, says: ?Str, reason: Str, home: ?Str, outside: ?Str, ... }`, the lines as plain text.
- `frame` gives what was pressed: `Nothing, Alone, Join, Host, Options, Quit, CopyHome, CopyOutside, PasteHome, PasteOutside, Back, Begin, End`. It does nothing itself: the clipboard, the network and the host are the caller's, and so is `mistaken`, the row whose pasted text was no address. A page is changed only by `open`, which begins the focus anew: "End the battle" stands where "Begin" was.
- Only `window`, `paragraph`, `choice`, `foot` and `button` of `client/ui/widgets.pmr`.

**`client/ui/cut.pmr`**, new: a text with each run of blanks and line ends made one blank, cut to a length, and each word longer than 24 parted, as the design has it. `Start` puts `says` (320) and `reason` (100) through it.

**`client/ui/demo.pmr`**: `--ui-fixture` takes `start`, `start_failed`, `hosting`, `hosting_pasted`, `hosting_no_home` and `hosting_battle`. The first five are drawn over the empty field (`client/field.pmr#WAITS_AT`, no soldiers), the last over the battle; with the atlas of the options' text sizes and the shipped texts. The line's code is 30 letters that fail their check.

| Test (`client/ui/start_test.pmr`, `cut_test.pmr`) | Fails when |
|---|---|
| each button of each page is reached and pressed by keys alone, and by a click where it is drawn, and gives its own answer | two rows share an id; a button is not given to the focus |
| "Friends outside" is there only with an address; without one at home the row has its text and Paste, and the router's sentence no address; over a battle the foot has "End the battle" and "Back to the battle" | a line is drawn without an address in it |
| each page in each of its states, with the longest line (`255.255.255.255:7777/` and a code), stands whole at 800 by 600, 1280 by 720, 1366 by 768, 1600 by 860, 1920 by 1080 and 3840 by 2160, at every interface size the options screen is held at there. The tallest is a paste that was no address, over a battle, with none at home and one for outside | a text gets a line longer |
| the first page the same, with an explanation that has a long path of numbered folders near its start and such a path as reason, and with one that has 40 line ends in a row. With 4096 of the font's widest letter as explanation and as reason it is held only that they are cut and parted | nothing is cut, a word is not parted, or a line end is kept |
| `cut`: 320 and 321 characters, a word of 24 and of 25, an empty text, blanks at the cut, line ends and tabs in the middle | the end is off by one; what was cut is not marked by `...` |
| every text of `prompt.json`'s `cannot_join` and of `client/failure.pmr#words` that has no path in it is within 320, with the longest host's name | a shipped text is cut |

**The pictures** the design lists for the sheet, by `--ui-fixture X --shots DIR`, go to the lead. That is the end of the step.

Disproved by: a picture in which a player would have to guess what to do next.

## 2. What was pasted

**`client/pasted.pmr`**, new and pure:
- `invitation(text) -> invite::Invite | NoInvitation | ManyInvitations | CutCode`, by the design's table. Two are the same if port and code are, and the host without regard to case. The errors carry nothing.
- `address(text) -> ?Pasted { Home, Outside }`, by the rule for a pasted address.

**`client/clipboard.pmr`**, new: `text(allocator) -> Str`, at most 4097 bytes, empty when there is none, SDL's copy freed on every path; `put(text) -> bool`. The one file that touches the clipboard.

| Test (`client/pasted_test.pmr`) | Fails when |
|---|---|
| the same line comes out of: itself; blanks, tabs, CR LF and zero width spaces around it; the whole command for bash and for PowerShell; `--join=`; quotes of each kind, `<>`, backquotes, a full stop or a bracket after it; `http://` before it; a link of a chat with the line twice, `[line](http://line)`; the host once in capitals; a message with a time of day, a web address and the line in the middle | the text is taken whole, or only blanks part it |
| two whole lines with another host, another port or another code: `ManyInvitations`. A cut one and a whole one: the whole one | the first wins |
| `https://example.org:8443/` and `http://mill.lan:7777`: `NoInvitation`. `mill.lan:7777/`, and it with 29 letters or one letter wrong: `CutCode` | the scheme or the slash is dropped before an address without a code |
| `mill.lan:7777` alone, in quotes, and after `--join` in a command, there also with `http://wiki.lan:8080/page` before it: joined. The same in the middle of a message, beside another address, and after `--join` with a whole code behind it that a blank or a `#` parts from it: not | an address without a code is taken wherever it stands; the web address is read as a cut code; a code that lost its slash is passed over |
| a code alone, or with a blank for the slash: `NoInvitation` | |
| a name with a letter from U+00C0 to U+07FF in it, and the line straight after such a letter: `NoInvitation`. The line straight after a Chinese sign, a no-break space or a curly quote: joined | what is outside ASCII parts every word, or none |
| empty, blanks, 4096 bytes with the line at the end, 4097 bytes, bytes that are no UTF-8, NUL | a slice runs over; the limit is not looked at |
| `/etc/passwd`, `--save x`, `--content-dir /tmp`, `$(id)`, `;`, a path with a colon: `NoInvitation`; beside a whole line they change nothing of it | a flag is looked at |
| addresses: with words around it; twice the same. Two different, the loopback, 0.0.0.0, 224.0.0.1, IPv6, a name, `1.2.3`, `256.1.1.1`: none. Zeros before a number are gone from what is shown. The first and last of each home range: `Home`. 100.64.0.7 and 203.0.113.7: `Outside` | `at_home` is not asked, or takes the loopback |

## 3. The host

**`core/net/udp.pmr`, `core/net/c/udp.c`**: `route_from(far) -> ?u32`, the address this computer speaks to `far` from: a UDP socket is connected to it, which sends nothing, and asked for its own name. `outward() -> ?u32` is that for 203.0.113.1, an address kept for examples, and none for 0.0.0.0 or the loopback's.

**`core/net/serve.pmr`**: `Job.asks` is one of three: nothing, the code's files, or a code that is given and neither read nor written. `Job.own: ?u64`: until the client that asks under that number has once been seated, a join of any other gets no answer at all, neither a cookie nor a refusal, and changes nothing the host keeps. After that the number means nothing more, and cookies are made, spent and grow old as for every host. **`client/served.pmr#Asking.start`** takes the number to ask under, or draws it. The client gives both for every battle it hosts.

**`client/main.pmr#HostedOutcome.host_battle`** takes its address, port and code from the caller, and its two arenas, which the caller makes once in a run and empties before each battle with `free_all(release = true)`. Not after: a bench reads the host's report once it is over. An arena made here is never given back, and a process may have 1024.

**`client/failure.pmr#words`**: for the host's own bind `PortTaken` and `PortDenied` get the design's texts. The client asks for port 0 everywhere else, and an error with that port keeps today's.

| Test | Fails when |
|---|---|
| `udp_test.pmr`: `route_from` the loopback is the loopback; `outward` is what `route_from` 203.0.113.1 gives, but none for 0.0.0.0 or the loopback's, and a socket opens on it | it always gives none; the far end is asked for in place of the near one, or the bytes are swapped |
| `serve_test.pmr`: a host given a code seats who has it, refuses who has none, and leaves no file | the code is drawn anew, or kept |
| `serve_test.pmr`: more clients with the code than there are seats ask from before the host listens; the own player's join is held back for a second. Until it comes nobody is seated and nobody hears anything; then the own player has a seat, the others fill the rest without a new start, and what is over reads `Full` | the first to ask is seated; a cookie or a refusal is said while the seat is kept |
| the own player's first accept is lost: they ask again and have the same seat. They leave and a friend joins after that: seated | the seat counts as taken by who has not heard of it; who has sat is waited for again |
| a friend left waiting by one battle, and the next one's host stopped before its own player sat: the friend still holds the key's file of the first | the friend is told of a battle that never began |
| `main_test.pmr`: three hosted battles in a row from the same two arenas, each with its first snapshot; what the host's arena holds after the third is what it held after the first | it is not emptied |
| `failure_test.pmr`: port 7777 held by another socket gives the text for taken, a denied one that for denied, and each of the two with port 0 today's | the text goes by the error alone |

Disproved by: another hash from `mise run net:hash`.

## 4. Ways out, reasons and the name lookup

**`client/field.pmr#wait`, `client/main.pmr`**: every wait and every battle ends in one of `Came` (a wait only), `Closed` (the window), `Left` (the player went back, by whatever button or key) or an error. `Closed` and `Left` of a wait bring the last `why` and reason it had, if it had one: a notice, a refusal behind the open options, a hint. A window closed while a notice is up is `Closed`. One function says of each end whether a leave is said, by the design's table, in place of `quit`.

A flagged run ends as today with each: with a reason as `field::Told` does, without one as a closed window does. The one thing that changes for it: who gives a silent host up says a leave too.

**`client/seek.pmr`**: one worker for the whole run, started at the first name.
- Its one place is made at the start of the run and never emptied: a mutex, the number of the newest request, a copy of its name (253 bytes, the most DNS has; a longer one is told as not found without asking), and the newest answer with its number and at most 100 characters of the system's words.
- The worker copies the name to a buffer of its own under the mutex, ended by the NUL that `core/net/udp.pmr#lookup` allocates for today, and does not hold the mutex while the system looks. So asking for the next name never waits, and never changes the one being looked for.
- The worker takes the newest request only, and an answer whose number is not the newest is dropped. A name asked for while the system still looks for the last one waits for that; a second worker for those seconds is not worth having.
- It is given the function that asks the system, so that a test can hold it back.

**`content/render/prompt.json`, `client/ui/notice.pmr`**: the design's table of texts. The notice shows `goes_on` as a paragraph of its own, only while the wait goes on, and puts what it says through `cut`.

| Test | Fails when |
|---|---|
| `main_test.pmr`: a seat given to a player whose key cannot be written: the leave is said, and the seat is free for the next | a failure never says a leave |
| `field_linux_test.pmr`: the window closed, and Back, each while a name is looked up, while a host is asked with nothing said yet, with a notice, with a refusal, with the options open over a refusal that came behind them, while the own host is made ready, and in a battle, also a silent one: `Closed` for the one and `Left` for the other, with the reason in the stages that have one and with none in the others; and whether a leave was said | a closed window with a notice gives what Back gives; the reason is taken from what is on the screen |
| `seek_test.pmr`: a name held back, given up, a second one asked for, then both answered: the second's answer, and the first's nowhere | the numbers are not compared |
| 1100 names asked for and given up, the first held back: one thread more than before the first (`/proc/self/task`), and the last one is answered | a thread or an arena for each: an arena each ends the process at 1024 |
| the text a request was made from is overwritten while the worker holds it: the name asked for is the old one | the name is borrowed |
| `notice_test.pmr`: `goes_on` is there for a wait and not for a refusal; no other text of `cannot_join` has it | it stands in the texts |

Disproved by: `mise run smoke` or `run:spar` ending in any other way, or with another exit code, than before.

## 5. Round after round

**`client/main.pmr#show_battle`** loads and warms up as now, and what follows becomes a function of its own, a *round*: alone, or by an invitation, until it ends in one of step 4's ways. A flagged run is one round. Tests run many.

What is made in a round goes by this table; the pages the renderer has are the only thing left in `Stage.keep`.

| Where | Emptied | Holds |
|---|---|---|
| `main.pmr#run`'s `setup` | never | the content, the screen's texts; the code, the two pasted addresses, the reason that is shown, in buffers of a fixed size; the lookup's place |
| `Stage.keep` | never | the renderer's pages, which grow until each kind of block has been drawn |
| `Stage.round`, new | as a round begins | the address joined, the words with the host's name in them, `Asking`, and `Keys` with the path of the one file it holds. A later beginning uses their buffers again: `Asking.again`, which takes a new one for `unsent` each time, takes over the old |
| `Stage.battle` | before each beginning, now before the wait for it | what U-OEMJQUXPKDAA5JMN has in it, and that wait's prompt and notice |
| the host's two arenas | before each battle hosted | what `serve` takes |
| the frame's scratch | each frame | the layout; the clipboard's text while it is read |

- The reason is copied to `setup` before `battle` or `round` is emptied.
- What `invite` parses borrows from the clipboard's text, which the frame's scratch holds. So as a round begins `round` is emptied, then the host's name copied into it, and only then may the scratch be used again.
- The socket and the key's file are closed by the way out of a round, not by an arena.
- As a round ends SDL's relative mode is turned off, before anything forgets that it was on: a battle can end while the mouse is held, and the empty field asks nobody whether to let it go.
- Between two rounds these begin anew: `Driving` (camera, held controls, picked men), the HUD's force bar, state and timings, and the options screen's focus and drag. These stay: the HUD's level, the interface size, every choice.

**`client/prompt.pmr`, `client/ui/notice.pmr`**: the host's name goes into their words when a round begins and not at load.

| Test | Fails when |
|---|---|
| one process, a host of the test's own: join, leave, join again by the same line: the seat is given up at once and is the same again; the key's file is free for another process between the two and taken again after the cookie | leaving says no leave; the first round still holds the file |
| a join to a port nobody listens on, given up, a join to a host that sends cookies and no accept, given up, then alone: the first snapshot comes, and `/proc/self/fd` has as many as before | a socket or a key's file is left open |
| a friend left waiting while the host begins twenty battles, each with another number: neither `round` nor `battle` holds more in the last than in the second | a beginning takes from `round`, or a prompt from `keep` |
| twenty rounds by turns alone, joined, and given up while a name is held back, in one fixed scene: `keep`, `setup`, threads and sockets are after the last what they were after the third | something of a round is left behind |
| a round that failed with a path in its error, then twenty more allocations in the next round's arenas: the reason still reads the same | it is not copied |
| a round by a name that is held back, with the frame's scratch filled over before the answer comes: the name on the screen and the host joined are the ones asked for | the name is still the clipboard's |
| the host falls silent while the mouse is held in the battle, and the player goes back from there: relative mode is off | only the options screen lets the mouse go |
| `prompt_test.pmr`: two rounds with two hosts name each its own | the name is filled in once |
| a level of the HUD and an interface size chosen in the first round are there in the second; a slider held and a formation picked as the first ended are not | the reset takes too much or too little |

Disproved by: `mise run smoke` or `bench:render` behaving in any way other than before.

## 6. The screen goes live

**`client/main.pmr`**:
- `shows_first(args)`: nothing after the program's name. Only such a run loads the hosting and the screen's texts, and is a loop: the screen, a round, the screen. `Closed` and Quit end it.
- `stage::ShowError` and `card::CardFailed` end the game as now. Any other error is said on the console as now, and shown by `failure::words` with its reason at the foot; `client/failure.pmr#tell` shows no box for it. An end with a reason shows that. An end without one shows none.
- Join: `clipboard::text`, `pasted::invitation`, then the round. Host: `Code.drawn()` the first time in a run, and `udp::outward` each time the page opens, unless an address of a home was pasted. Begin: `host_battle` with the hosting's seats, 0.0.0.0, port 7777 and the code; the own player joins over the loopback with the code and no key's file.
- As the screen shows, the window's title is the game's name.

**`content/render/start.json`** gets a `hosting` (`coop`) beside `scenario`, and **`client/scenario.pmr#opening`** gives both. If the hosting's battle has another digest than the scenario's, a run that has the screen fails as for any bad content: the host's own player would be refused.

**`client/ui/options.pmr#Screen`** shows a page of `client/ui/start.pmr` in place of the options when it is given one, and `open` is true for both. So the screen, the page over a battle and the options have one guard: `Moment.screen_open`, `Driving.asked`, `settling`. Closing the options goes back to the page they were opened from. The options' foot gets the design's button in a run that has the screen, and `fits` measures it there, also while there is nothing to leave, so that the interface keeps its size as a battle begins. **`client/field.pmr`**: a wait without an end, for the screen, which has the same field.

| Test | Fails when |
|---|---|
| `main_test.pmr`: `shows_first` for no argument, for each kind of flag, for `--join` and for an empty argument | a flagged run stops at the screen |
| `scenario_test.pmr`: the shipped scenario and hosting have one battle; two that have not are refused in a run with the screen, and a flagged run with the same content starts | they are not compared, or always |
| `main_linux_test.pmr`, by pushed keys: each of the three choices; the window closed, and Back, on the first page, on the host's page, on that page over a battle, and with the options open over each | Back ends the game; a closed window comes back as the screen |
| a refusal that arrives while the options are open, then "Leave the battle": the first page has its reason. A battle left, and a wait left in its first second: none | the reason goes by what was drawn |
| the page over a live battle, opened with a move key and the blow's button held: the avatar stands and strikes no blow, the mouse is free (SDL's relative mode is off) and stays so; Copy, Paste and Back work; after Back what is still held does nothing until it is let go | the guard is asked for the options alone |
| on a free port in place of 7777: a second client, which has asked since before Begin, is in the battle beside the own player; the host ends it and begins the next, and the second client is in that one without a word from its player | the port or the code is another one; the host's socket is still open |
| the port held by another socket: the first page with the port's text, and after it is let go hosting works | the failure ends the game |
| the computer's address changes between two openings of the page (`route_from` given by the test): the line has the new one; with a home address pasted, that one | the address is asked for once |
| `options_test.pmr`, with the button and without: the sizes held at the windows of its table, which now has 1600 by 860, at 1.0 with it; whole at 800 by 600 | the button is not in `fits`, or is in it for a flagged run |

Disproved by: any difference in a run with flags but the texts and the leave of step 4.

## 7. End to end, the texts, both systems

- **Two games on one virtual display**, release builds without flags, each with an `XDG_STATE_HOME` of its own, driven by XTEST (L-T3ZMOHZ5BIOQCF2Q), a script in the unit's scratch folder. One presses Host, copies the line for home, and waits; the other has pasted it and asks already; the first begins, and both are in the battle. The second leaves, joins again, and has its seat again. The host ends the battle; the other reads that the host does not answer, and is in the next battle when it begins. Then the window's X at each of those places. Then once by keys alone. Then Join with `rm -rf /`, with a picture and with nothing in the clipboard. Disproved by: anything typed in a terminal, a window's X that does not end the game, or a line in either game's output with the code, or with a word that stood beside the line in the message (`rg -f`, the patterns in a file and not in the command).
- **`toolchain/player-readme.txt`**: Play, Join and Host are now the screen's. What stays for the terminal is the server, for a battle that is to be saved. Host says which port the router must pass on and to which computer; that some homes cannot be reached from outside without a public IPv4 address, which a provider can be asked for; and that with a VPN or two networks the line for friends at home may have the wrong address, which copying the right one and pressing Paste mends. What it says of Windows' firewall holds for the game too. **`.github/scripts/play-packed.ps1`** goes on trying the lines the text still has. The descriptions of `mise-tasks/run/client`, `run/join` and `run/host`.
- **On a Windows machine**, by hand or by the tools B-AFV4ZAFMIY4Q52MJ names: host, copy, paste into another program, join from a second computer or window; what the firewall asks at Begin, and whether the game's window comes back from it; which of the two texts a port gets that a second window of the game holds; what `outward` gives.
- `mise run check:traps`, `net:hash`, `smoke`; main merged in and everything committed, then `mise run check`; `gh workflow run windows.yml` on the branch, started by the lead; then the review, and the owner's word on the sheet.

Scratch builds, displays and state folders are gone at the end.

## What this unit changes in U-OEMJQUXPKDAA5JMN's work

| There | Here | Step |
|---|---|---|
| `Job.asks` has the code's files or nothing | a code can be given | 3 |
| `serve.pmr#answer` seats whoever has a good cookie | the own player first (`Job.own`) | 3 |
| `Asking.start` draws the number it asks under | it can be given | 3 |
| the texts `not_let_in`, `taken`, `code_wrong`, `code_unwanted`, and the last sentence of `code_missing` | the design's | 4 |
| `Asking`, the key's file and a wait's prompts are in `Stage.keep`; `Stage.battle` is emptied before a beginning | `Stage.round`; `battle` is emptied before the wait for a beginning | 5 |

## Where this meets other work

- **U-5PVN43U2HC7HESMF** (`told-why`): `unanswered`, `unfound`, `no_answer` and `cannot_join.close` are among the texts the owner is judging. The sheet of this unit shows the new ones beside what was judged.
- **B-DE43ADGDZOQLPFN4** (the wait for the shaders at the start): it ends where the screen begins, whichever way it is settled.

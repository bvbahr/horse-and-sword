# Plan: play alone, join or host

Read DESIGN.md first. Its tables and texts are the specification, the texts word for word: where this plan and DESIGN.md differ, DESIGN.md holds, and the difference is a question for the lead.

**Steps 1 and 2 stand on their own** and can be built before U-OEMJQUXPKDAA5JMN has landed. Steps 3 to 6 need it: its line and code (`core/net/invite.pmr`), `udp::at_home`, `Stage.battle` with the loop in `client/main.pmr#watch`, `Keys`, and `Job.asks`.

For every step:

- In each fresh shell `. /scratch/agent1/horse-and-sword/scratch/drive/env.sh`. Everything through `mise` tasks, build output only under `$HAS_BUILD`.
- The tree builds and its tests pass at the end of the step, in one commit or a few coherent ones, each with `Work: U-3BKRM5JP4FZYRD4R`.
- Each new test is seen to fail once, by the fault named beside it, before it is committed.
- No code in a log, an error or a test's message, and nothing of what the clipboard held.
- Comments that say the game closes where it now goes back to the screen change with the code: at the head of `client/ui/notice.pmr`, `client/field.pmr`, `client/main.pmr`, `client/failure.pmr`.

Names below are proposals; behaviour is not.

## 1. This computer's address, and a host that can begin twice

**`core/net/udp.pmr`, `core/net/c/udp.c`**: `outward() -> ?u32`, the address this computer has in its own network. A UDP socket is connected to 203.0.113.1, an address kept for examples, and asked for its own name; connecting a UDP socket sends nothing. None if there is no way out, or the answer is 0 or the loopback's.

**`client/main.pmr#HostedOutcome.host_battle`** takes its two arenas from the caller, who makes them once in a run and empties them before each battle with `free_all(release = true)`. Not after: a bench reads the host's report once it is over. An arena made here is never given back, and a process may have 1024.

| Test | Fails when |
|---|---|
| `udp_test.pmr`: `outward` is none, or an address a socket opens on, and not 203.0.113.1 | the far end is asked for in place of the near one, or the bytes are swapped |
| `main_test.pmr`: three hosted battles in a row from the same two arenas, each with its first snapshot; what the host's arena holds after the third is what it held after the first | it is not emptied |

Disproved by: another hash from `mise run net:hash`.

## 2. The window

Drawn by its tests alone until step 4.

**`content/render/start.json`**: beside `scenario` a `hosting` (`coop`) and `words`, all the texts of the design's two pages. **`client/scenario.pmr#opening`** gives all three.

**`client/ui/start.pmr`**, new, after the pattern of `client/ui/notice.pmr`: a `build` that is pure and a `frame` that draws it.
- `Start { page: First | Hosting, over_battle: bool, says: ?Str, reason: Str, home: Str, outside: ?Str, note: ... }`.
- `frame` gives what was pressed: `Nothing, Alone, Join, Host, Options, Quit, CopyHome, CopyOutside, Paste, Back, Begin, End`. It does nothing itself: the clipboard, the network and the host are the caller's.
- Only `window`, `paragraph`, `choice`, `foot` and `button` of `client/ui/widgets.pmr`. The host's own line is the `says` of its row.

| Test (`client/ui/start_test.pmr`) | Fails when |
|---|---|
| each button of each page is reached and pressed by keys alone, and by a click where it is drawn, and gives its own answer | two rows share an id; a button is not given to the focus |
| "Friends outside" is there only with an address; over a battle the foot has "End the battle" and "Back to the battle" | the row is always there, with an empty line |
| in 1280 by 720, 1366 by 768, 1600 by 860, 1920 by 1080 and 3840 by 2160, at every interface size the options screen is held at there: both pages with their longest texts, the longest reason of `client/failure.pmr` and the longest line (`255.255.255.255:7777/` and a code) have every word and edge in the window | a text or row is added that makes a page taller than the options screen |

## 3. What was pasted

**`client/pasted.pmr`**, new and pure:
- `invitation(text) -> invite::Invite | NoInvitation | CutCode`, by the design's table. The errors carry nothing.
- `address(text) -> ?u32`, by the rule for a pasted address.

**`client/clipboard.pmr`**, new: `text(allocator) -> Str`, at most 4097 bytes, empty when there is none, SDL's copy freed on every path; `put(text) -> bool`. The one file that touches the clipboard.

| Test (`client/pasted_test.pmr`) | Fails when |
|---|---|
| the same line comes out of: itself; blanks, tabs, CR LF and zero width spaces around it; the whole command for bash and for PowerShell; `--join=`; quotes of each kind, `<>`, backquotes, a full stop or a bracket after it; `http://` before it; a message of two lines with a time of day, a web address and the line in the middle | the text is taken whole, or only blanks part it |
| two lines: the first. A cut one, then a whole one: the whole one. Only a cut or mistyped one: `CutCode`. A code alone, or with a blank for the slash: `NoInvitation` | the first word with a colon wins |
| an address without a code: taken as the last word, not in the middle | a time of day or a web address is joined |
| empty, blanks, 4096 bytes with the line at the end, 4097 bytes, bytes that are no UTF-8, NUL | a slice runs over; the limit is not looked at |
| `/etc/passwd`, `--save x`, `--content-dir /tmp`, `$(id)`, `;`, a path with a colon: `NoInvitation`; beside a whole line they change nothing of it | a flag is looked at |
| addresses: with words around it; the first and last of each home range, the loopback, 0.0.0.0, IPv6, a name, `1.2.3`, `256.1.1.1`: none; 100.64.0.7 and 203.0.113.7 are taken | `at_home` is not asked |

## 4. The screen first, and back to it: alone and by a line

**`client/main.pmr`**:
- `shows_first(args)`: nothing after the program's name. `comes_back(...)`: played, no `--frames`, not `--observe`, a battle with a seat, and the scenario that `start.json` names. A run for which it does not hold goes through as it does today.
- `show_battle` loads and warms up as now, and is then a loop: the screen, unless the first round is to go past it; what was chosen; back. `--join` and playing alone are the first rounds of runs with flags.
- Join: `clipboard::text`, `pasted::invitation`, then the path `--join` takes. An error stands on the page as `says`.
- What ends a round: `field::Told` and leaving show the screen without a reason. `stage::ShowError` and `card::CardFailed` end the game as now. Any other error is said on the console as now, and shown by `failure::words` with its reason at the foot. `client/failure.pmr#tell` shows no box for it.
- As the screen shows: the mouse is let go (`Driving.captured`), the window's title is the game's name, and what a new beginning resets is reset, by the same function U-OEMJQUXPKDAA5JMN's step 3 has for it.
- A left battle says its leave, as a closed window does (`quit`).

**Memory.** `Stage.round`, an arena beside `Stage.battle`, emptied each time the screen shows. It takes what one round leaves in `Stage.keep` after that unit: `Asking`, the key's path, the lookup's channels, prompts and notices, the host's name in the words. Only the renderer's pages stay in `keep`. `client/seek.pmr` detaches a thread that may still be looking a name up: its `Desk` and channels live in an arena that is not emptied while it runs, so that a round that was given up cannot be written over.

**`client/prompt.pmr`, `client/ui/notice.pmr`**: the host's name goes into their words when a round begins and not at load. **`content/render/prompt.json`**: the design's table of new texts.

**`client/stage.pmr`**: `Fed.notice` becomes the window that is open over the scene: the notice or the screen. **`client/field.pmr`**: a wait without an end for the screen, which has the same field and options.

**`client/ui/options.pmr`, `options.json`**: one more button in the foot, only while there is a battle or a wait for one to leave, "Leave the battle". `fits` measures it always. `field::wait` and the battle's frames both end on it.

| Test | Fails when |
|---|---|
| `main_test.pmr`: `shows_first` for no argument, for each kind of flag and for an empty one; `comes_back` for each of its conditions | a bench or `--frames` stops at the screen |
| one process, a host of the test's own: join, leave, join again with the same line: the seat is given up at once and is the same again | leaving says no leave; the key's file is still held by the first round |
| a join to a port nobody listens on, given up, then playing alone: the first snapshot comes | a socket or key file is left open |
| twenty rounds, by turns alone, joined and given up while a name is looked up: `keep` holds no more after the last than after the second, and the lookup's answer to a round that is over is not taken | something of a round is taken from `keep`; the lookup writes into an emptied arena |
| `prompt_test.pmr`: two rounds with two hosts name each its own | the name is filled in once |
| `options_test.pmr`: the sizes held at the windows of its table, which now has 1600 by 860 at 1.0 | the button is not in `fits` |

Disproved by: `mise run smoke`, `bench:render` or `run:spar` behaving in any way other than before.

## 5. Hosting

**`core/net/serve.pmr`**: `Job.asks` is one of three: nothing, the code's files as U-OEMJQUXPKDAA5JMN has them, or a code that is given and neither read nor written.

**`client/main.pmr`**:
- The hosting that `start.json` names is loaded with the content. If its battle's digest is not that of the scenario's battle, the start fails as for any bad content: the host's own player would be refused.
- `Code.drawn()` once in a run, the first time Host is pressed.
- Host: `udp::outward`, else the reason on the first page. Begin: `host_battle` with the hosting's seats, 0.0.0.0, port 7777 and the code; the own player joins over the loopback with the code and no key file.
- "Hosting" in the options screen in place of "Leave the battle" opens the page over the battle, which goes on; the mouse is free while it is open, as with the options screen. The pasted address stays from one battle to the next.

**`client/failure.pmr#words`**: `PortTaken` and `PortDenied` get the design's text. The client asks for a port of its own nowhere else.

| Test | Fails when |
|---|---|
| `serve_test.pmr`: a host given a code seats who has it, refuses who has none, and leaves no file | the code is drawn anew, or kept |
| `main_test.pmr`, on a free port in place of 7777: the own player has a seat; a second client with the line has another; the host's player ends the battle and begins the next: the second client, which was left waiting, is in it without a word from its player | the port or the code is another one; the host's socket is still open |
| the port held by another socket: back with the port's text, and after it is let go hosting works | the failure is told as a lost network, or ends the game |
| a content whose hosting has another battle than its scenario is refused at load | the two are not compared |

## 6. End to end, the texts, both systems

- **Two games on one virtual display**, release builds without flags, each with an `XDG_STATE_HOME` of its own, driven by XTEST (L-T3ZMOHZ5BIOQCF2Q), a script in the unit's scratch folder: one hosts, copies the line for home and begins; the other presses Join and is in the battle. It leaves, joins again, and has its seat again. The host ends the battle; the other reads that the host does not answer, and is in the next battle when it begins. Then once by keys alone. Then Join with `rm -rf /`, with a picture and with nothing in the clipboard. Disproved by: anything typed in a terminal, or a code in either game's output (`rg` for it must find nothing).
- **The pictures** the design lists for the sheet, by the same script.
- **`toolchain/player-readme.txt`**: Play, Join and Host are now the screen's. What stays for the terminal is the server, for a battle that is to be saved. Host says which port the router must pass on, that a home without an IPv4 address of its own cannot have friends from outside, and where Windows' firewall asks. **`.github/scripts/play-packed.ps1`** goes on trying the lines the text still has. The descriptions of `mise-tasks/run/client`, `run/join` and `run/host`.
- **On a Windows machine**, by hand or by the tools B-AFV4ZAFMIY4Q52MJ names: host, copy, paste into another program, join from a second computer or window; what the firewall asks at Begin, and whether the game's window comes back from it.
- `mise run check:traps`, `net:hash`, `smoke`; main merged in and everything committed, then `mise run check`; `gh workflow run windows.yml` on the branch, started by the lead; then the review and the owner's sheet.

Scratch builds, displays and state folders are gone at the end; the script and its pictures stay for the sheet.

## Where this meets other work

- **U-OEMJQUXPKDAA5JMN** (`only-who-was-asked`): steps 3 to 6 change what it adds: `Job.asks`, the arena of a beginning, and four of its texts.
- **U-5PVN43U2HC7HESMF** (`told-why`): `unanswered` and `cannot_join.close` are among the texts the owner is judging. The sheet of this unit shows the new ones beside what was judged.
- **B-DE43ADGDZOQLPFN4** (the wait for the shaders at the start): it ends where the screen begins, whichever way it is settled.

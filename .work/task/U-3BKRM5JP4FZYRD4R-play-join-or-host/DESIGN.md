# Design: play alone, join or host

## Why

A friend who starts the game gets a battle of their own, and needs a terminal to join another's; who hosts needs two. The owner wants a screen for it, and "keep it super simple". So whatever can be left to the clipboard, to the chat the friends already have, or to a second press, is.

It stands on U-OEMJQUXPKDAA5JMN: its line, `host:port/code`, is all that passes between friends.

## The screen

One window in the look of the options screen, made of the widgets that has, over the empty field a player already sees while they wait for a battle. Keyboard, mouse and every interface size so work as they do there, and there is no art to judge.

| Row | Says | Button |
|---|---|---|
| Play alone | A battle of your own. | Play |
| Join a friend | Copy the line your friend sent you, then press Join. | Join |
| Host a battle | Friends fight beside you, in a battle on this computer. | Host |

Title "Horse and Sword". At the foot "Options ({key})" and "Quit". When something has brought the player back, the reason stands under the title, and the program's own words for it small at the foot, as in the window of a failed join.

**Everything is loaded before the screen shows**, the warm-up frame too, as it is before a battle today. A press then begins at once, and the wait for the shaders stays in one place, whatever becomes of it (B-DE43ADGDZOQLPFN4).

## Join

**Only by the clipboard, with no field to type in.** The line has a code of 30 letters that nobody types; a field would need a cursor, a selection, key repeat and every keyboard layout, for a line that is copied anyway. Who must type has `--join`.

**The clipboard is read when Join is pressed and never else.** What lies in it is the player's own business, and on X11 another program has to hand it over, which can take a moment.

What is taken of it, by the first rule that fits. A *word* is a run of letters, digits and `. - _ : /`; all else parts words: blanks, line ends, quotes, `=`, anything outside ASCII. Of a word, what stands up to a `//` is dropped, since chat programs make a link of the line, and so is what is no letter or digit at its ends.

| The text | What happens |
|---|---|
| is longer than 4096 bytes | no invitation |
| has a word that is an address with a whole code | join by the first such word |
| has a word that is an address with a code that is cut short or mistyped | told so |
| ends in a word that is an address without a code | join by it: a server at home asks for none |
| anything else, or nothing | no invitation |

So a whole command, a message around the line and a line in quotes all do. An address without a code counts only at the end, where a command has it, since a message may well hold a time of day or a web address.

| Told | Text |
|---|---|
| no invitation | There is no line to join by in what you copied. Copy the whole line your friend sent you, then press Join. |
| code cut or mistyped | The code at the end of the line is cut short or mistyped. Copy the whole line your friend sent you, then press Join. |

Nothing of the line is kept, on disk or for the next try: it is still in the chat, and a kept code is one more to look after.

## Host

**The game itself is the host**, on the thread that hosts a player alone today, with the seats of the hosting `coop`. A server started beside it would be a second program to find, watch and end, on two systems.

**It always asks for the code and always listens on the whole network**, so there is nothing to choose. The code is what keeps strangers out; without a port opened in the router nobody outside reaches it anyway.

**Port 7777, always.** A router is told once which port to pass on, so another port each evening, or a free one when this is taken, would shut friends out without a word.

**One code for as long as the game runs**, in memory only. The line can be shown before there is a battle, and the next battle that evening has the same line: friends whose game still waits come into it by themselves. A new start of the game has a new line, so last month's guests are not this month's.

### The page

Host does not begin the battle; it turns the window to a second page, since the line has to go out, and an address may have to be found, before anybody can come. A battle's clock starts with the first player in it.

Title "Host a battle". Under it: "Send each friend the line for where they are. They copy it, start the game and press Join. You can begin at once, as they can come in at any time."

| Row | Says | Button |
|---|---|---|
| Friends at home | the line with this computer's address in its own network | Copy |
| Your address | Friends outside your home need it. Search the web for "my IP address", copy the four numbers with dots between them, then press Paste. | Paste |
| *once pasted* | {address}. Paste again if it changes. | Paste |
| Friends outside, *once an address is pasted* | the line with that address | Copy |

Then: "For friends outside, your router must send UDP port 7777 on to this computer. If Windows asks whether the game may use the network, allow it."

At the foot, "Whoever has a line can join until you close the game.", and "Back" and "Begin". After Copy it says "Copied. Paste it into your chat.", or "This could not be copied. Press Copy again."

- **Its address at home** the game asks of the system: the one it would speak to the internet from. Nothing is sent for it. With none, the player stays on the first page: "This computer is on no network, so nobody could join you. See that it is connected, then press Host again."
- **Its address on the internet** only somebody outside can tell. The host is the one player who has to open a port in a router, so looking up a number is the smaller half of it. It is asked for again at each start of the game: an address that has changed since looks right, and friends would wait at it with nobody knowing why.
- **What is taken of a pasted address:** the first word that is four numbers with dots and is no address of a home (`udp::at_home`), of the loopback or 0.0.0.0. Else, and the address before stays: "What you copied is no address on the internet. Copy the four numbers with dots between them, such as 203.0.113.7, then press Paste." Addresses of a VPN such as 100.64.0.7 do.
- **Whether the router lets friends in** the game cannot know, so it says what the router must do and does not claim that it works.

If port 7777 cannot be had, back to the first page: "Another program on this computer uses UDP port 7777, which the game needs to host. It may be a second window of this game, or a server you started. Close it, then press Host again. If you find none, restart the computer."

### While they play

The options screen gets one button in its foot. For who hosts it is "Hosting", which opens the page over the battle, with "End the battle" and "Back to the battle" in place of "Begin" and "Back". A friend who comes late, or an address that changed in the night, so needs no new battle. For everybody else it is "Leave the battle". One button is what there is room for (D-5GSBB2TQV5VTDPVW): it takes the interface size of 1.25 from a window of 1600 by 860, where a second one would take a size from 1920 by 1080 and 2560 by 1440 too, and no longer fit 1280 by 720.

**When the host ends the battle, it ends for everybody.** Friends read that the host does not answer. They can go back, or wait, and are in the host's next battle when it begins.

**It is not saved.** A battle is a matter of minutes, and a save needs a list to choose from, a name and a place. Left out by that: going on another evening, and a battle outliving a crash of the host's game. The server program does both, as before.

## Back to the screen

Whoever plays comes back to it, also when flags took them past it at the start; only closing the window and Quit end the game. Which runs have no screen is said under "Starts with flags".

| What happened | What the screen says |
|---|---|
| "Leave the battle", "End the battle", or going back from a window or line that said why | nothing: they chose it, or have just read it |
| a battle or a wait for one failed, and the window still draws | the words `client/failure.pmr#words` has for it |
| the window cannot draw any more | nothing: the game ends as today |

- **A join that fails** goes on being told where it is today, in the window over the empty field, because most of them mend themselves while it is open. Its button now leads back to the screen.
- **A battle that is decided** goes on being shown, as today, until the player leaves it.
- **Leaving is not asked about twice.** A friend who joins again has their place back unless somebody took it, and a host's button is two presses deep already.
- **While somebody waits for a host** the options screen has "Leave the battle" too: a wait shows no window for its first seconds.

Texts that say today that the game closes, or mean a terminal, change for everybody, so that there is one wording:

| In `content/render/prompt.json` | New text |
|---|---|
| `unanswered` | The game's host does not answer. {key}: go back |
| `cannot_join.close` | Back ({key}) |
| `not_let_in` | The game's host does not let you in now. {key}: go back, and join again |
| `cannot_join.taken` | The place you had in this battle is gone, or another player has it now. Go back and join once more: you get a place if one is free. |
| `cannot_join.code_wrong` | The code after the address is not the one of this battle. Your friend may have begun a new battle since. Ask them for the new line. The game goes on trying while this is open. |
| `cannot_join.code_unwanted` | Your friend's battle asks for no code, and there is one after the address you gave. Your friend may have started it in another way since. Ask them for the new line. The game goes on trying while this is open. |

## Starts with flags

**The screen shows first when nothing stands after the program's name.** Any flag goes past it, to what that flag means today. No flag is added: whoever writes one has already chosen, and a script that forgot a new one would hang on a screen.

**It is there to come back to** in a run that somebody plays, without `--frames`, in the battle that `content/render/start.json` names. Benches, screenshots, the smoke run, observers and the trial fights (`--scenario spar` and its like) end as they do today; in a trial fight "go back" so ends the game, which only who builds the game will meet.

A picture or a test of the screen itself starts the release client without flags on a virtual display and presses its keys (L-T3ZMOHZ5BIOQCF2Q).

## What a pasted text can do at worst

It comes from a chat, so it may be anybody's.

- It is only ever read as an address and a code. It is no command line: no flag in it is looked at, no file named, nothing run, no option changed.
- **The worst line** has the game look up a name of the sender's choice, and send that address a join of 65 bytes, four a second and later one, until the player goes back. A link in the same chat can do more.
- What of it is shown is the host's name alone, cut and in printable ASCII as `client/prompt.pmr#spelt` does it. The text and the code are in no log and no error.
- A host behind the line can say what any host can; that is U-OEMJQUXPKDAA5JMN's to hold.
- The host's own line is on their screen, on the one page they open for it. Who streams their game shows it there and nowhere else.

## Left out

- **Asking an outside service for the address**, and keeping the last one: see the owner's questions.
- **A name in place of the address**, another port, and VPNs whose addresses are those of a home: the friend can change the line in the chat, or the host starts the server program.
- **IPv6**: the game speaks IPv4 only. A provider that gives a home no IPv4 address of its own leaves its host without friends outside; the player text says so.
- **Who is in the battle**, and turning somebody away.
- **A choice of battles.** The screen plays the one of `start.json`.
- **Telling friends that the host has ended it**: a word more on the wire, for what the silence tells after some seconds.

## Decisions this changes

- D-Y2CTB5SOQUWWXMAL: a player's own game can be a host others join. Single player stays what it is.
- U-OEMJQUXPKDAA5JMN's "a code belongs to one battle" and "never on the player's screen": for a battle hosted from the screen the code belongs to one run of the game, and the page shows it.
- D-X7UDGXGBNMTM4BTB: a player who gives a silent host up is back at the screen, and the game goes on.

## For the owner

Pictures for the sheet, from the finished game: the first page; the first page with a reason; the host's page before and after an address is pasted, and over a battle; the options screen with its new button; the first and the host's page in a window of 1280 by 720, and at the largest size on 4K.

**1. Will the screen do as it is, in look and words?**

- **Yes** (recommended): it looks like the options screen, so there is one look to change later.
- Yes, but with other words: say which.
- No, it needs a look of its own first: the first evening then waits for that.

**2. How does the host learn the address that friends outside need?**

- **They copy it from a web page, once each time they start the game** (recommended): nobody outside is told anything, and it works as long as the web does.
- The game asks a public service: one step less, but strangers' computers learn who hosts, and hosting depends on them.
- The game keeps the last one pasted: nothing to do on most evenings, but when the provider has changed it, friends wait and nobody sees why.

To tell and not to ask: a battle hosted here is not saved.

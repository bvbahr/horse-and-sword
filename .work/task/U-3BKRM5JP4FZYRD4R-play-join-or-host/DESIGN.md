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

Title "Horse and Sword". At the foot "Options ({key})" and "Quit". When there is a reason to tell, it stands under the title, and the program's own words for it small at the foot, as in the window of a failed join.

**The screen shows when nothing stands after the program's name, and only then.** A start with any flag, `--join` too, stays what it is today but for some words: it goes past the screen, never comes to it, and going back leads to where the line was typed. Whoever writes a flag has chosen already, and a script would hang on a screen.

**Everything is loaded before the screen shows**, the warm-up frame too, as it is before a battle today. A press then begins at once, and the wait for the shaders stays in one place, whatever becomes of it (B-DE43ADGDZOQLPFN4).

**What a window can hold bounds its texts.** The program's own words may have a path or a name of any length in them. Line ends and runs of blanks in them become one blank, an explanation is cut to 320 characters and the program's reason to 100, and in both a word longer than 24 is parted after each 24th, since the layout breaks none. With that the tallest page stands whole in a window of 800 by 600, the smallest the options screen is held to, with words and paths such as people have; 320 of the font's widest letter would not, and nobody has a path of those. The console has every word.

## Join

**Only by the clipboard, with no field to type in.** The line has a code of 30 letters that nobody types; a field would need a cursor, a selection, key repeat and every keyboard layout, for a line that is copied anyway. Who must type has `--join`.

**The clipboard is read when Join is pressed and never else.** What lies in it is the player's own business, and on X11 another program has to hand it over, which can take a moment.

What is taken of it, by the first rule that fits. A *word* is a run of letters, digits and `. - _ : /`, without any `. - _ :` at its ends; all else parts words: blanks, line ends, quotes, brackets, `=`, and what is outside ASCII. Only the letters of alphabets that write with blanks (U+00C0 to U+07FF) belong to the word they stand in, though no address has any: `büro.example` would else be taken for `ro.example`, which is another's.

| The text | What happens |
|---|---|
| is longer than 4096 bytes | no invitation |
| has words that are an address with a whole code, a `scheme://` before it left out | all the same: join by it. Different ones: more than one |
| has an address without a code as its only word, or as its last one straight after `--join`, those two dashes included | the same: a server at home asks for none |
| has a word that is an address, a slash, and no whole code | cut short |
| anything else, or nothing | no invitation |

So a whole command, a message around the line, a line in quotes and one that the chat made a link of all do. An address without a code is so plain that a message may hold one by chance, a web address or a time of day, so it counts only where nothing else can be meant. A code that has lost its slash stands after it as a word of its own, and so is not taken for none. Which of two lines is the right one only the player knows: last week's still stands above today's in the chat.

| Told | Text |
|---|---|
| no invitation | There is no line to join by in what you copied. Copy the whole line your friend sent you, then press Join. |
| more than one | There is more than one line in what you copied. Copy only the newest one that is meant for you, then press Join. |
| cut short | The code at the end of the line is cut short or mistyped. Copy the whole line your friend sent you, then press Join. |

Nothing of the line is kept, on disk or for the next try: it is still in the chat, and a kept code is one more to look after.

## Host

**The game itself is the host**, on the thread that hosts a player alone today, with the seats of the hosting `coop`. A server started beside it would be a second program to find, watch and end, on two systems.

**It always asks for the code and always listens on the whole network**, so there is nothing to choose. The code is what keeps strangers out; without a port opened in the router nobody outside reaches it anyway.

**Port 7777, always.** A router is told once which port to pass on, so another port each evening, or a free one when this is taken, would shut friends out without a word.

**One code for as long as the game runs**, in memory only. The line can be shown before there is a battle, and the next battle that evening has the same line: friends whose game still waits come into it by themselves. A new start of the game has a new line, so last month's guests are not this month's.

**The host's own player sits down first.** Friends may be asking long before the host begins, and could take every seat and leave the host to stop the battle for all. Until the host's own player is seated, nobody else is answered, not with a cookie either, and they go on asking as they did. So a battle that fails before its host sits in it has drawn nobody out of the one before. The game knows its own player by the number each client asks under, which it draws itself and tells the host it starts. That a player asks from this computer would not do: a second window does too.

### The page

Host does not begin the battle; it turns the window to a second page, since the line has to go out, and an address may have to be found, before anybody can come. A battle's clock starts with the first player in it.

Title "Host a battle". The page has, in this order:

| | Says | Button |
|---|---|---|
| | Send each friend their line. They copy it, start the game and press Join. If Windows asks about the network when you begin, allow it. | |
| Friends at home | the line with this computer's address in its own network | Copy |
| *without that address* | The game could not find this computer's address in your network. Copy it from the network settings, then press Paste. | Paste |
| | For friends outside, your router must send UDP port 7777 to this computer, {address}. Some providers give a home no address that can be reached from outside. Ask yours for a public IPv4 address then. | |
| Your address | Search the web for "my IP address", copy the four numbers with dots between them, then press Paste. | Paste |
| *once pasted* | {address}. Paste again if it changes. | Paste |
| Friends outside, *once that is pasted* | the line with that address | Copy |

Without an address at home the router's sentence ends at "to this computer". At the foot stand "Whoever has a line can join until you close the game.", and "Back" and "Begin". After Copy the foot says "Copied. Paste it into your chat.", or "This could not be copied. Press Copy again."

- **What the router must do comes before the line for outside**, with the address it must send to, since a line sent before that lets nobody in. Whether it is done the game cannot know, and does not claim.
- **The address at home** the game asks of the system each time the page opens, since a computer moves between networks: the one it would speak to the internet from. Nothing is sent for it. Without one the battle can begin all the same, as a network at home may have no way out. With a VPN or two networks it can be the wrong one, which the player text tells, and Paste mends.
- **The address on the internet** only somebody outside can tell. It is asked for again at each start of the game: an address that has changed since looks right, and friends would wait at it with nobody knowing why.
- **Paste takes either kind.** An address of a home (`udp::at_home`) takes the place of the one for friends at home, and holds until the game closes; any other is the one for friends outside. One button that knows the difference needs no explaining.
- **What is taken of a pasted text:** the one word that is four numbers with dots, however often it stands there, and is not of the loopback, 0.0.0.0 or from 224.0.0.0 up. Else its row says "That is no address. Copy the four numbers with dots, then press Paste.", and the address from before stays.

If port 7777 cannot be had, the player is back on the first page:

| Port 7777 is | Text |
|---|---|
| taken | Another program on this computer uses UDP port 7777, which the game needs to host. It may be a second window of this game, or a server you started. Close it, then press Host again. |
| denied | This computer does not let the game have UDP port 7777, which it needs to host. The system or another program keeps it for itself. Restart the computer, then press Host again. |

A client that gets no port of its own says what it says today: the port there is any that is free, so neither advice would help.

### While they play

The options screen gets one button in its foot. For who hosts it is "Hosting", which shows the page in the same window, with "End the battle" and "Back to the battle" in place of "Begin" and "Back". A friend who comes late, or an address that changed in the night, so needs no new battle. For everybody else it is "Leave the battle". Being a page of the options screen, it has the guard of that screen: the keys and the mouse are its own, and what was held as it opened is let go of first.

One button is what there is room for (D-5GSBB2TQV5VTDPVW): it takes the interface size of 1.25 from a window of 1600 by 860, where a second one would take a size from 1920 by 1080 and 2560 by 1440 too, and no longer fit 1280 by 720.

**When the host ends the battle, it ends for everybody.** Friends read that the host does not answer. They can go back, or wait, and are in the host's next battle when it begins.

**It is not saved.** A battle is a matter of minutes, and a save needs a list to choose from, a name and a place. Left out by that: going on another evening, and a battle outliving a crash of the host's game. The server program does both, as before.

## Back to the screen

Closing the window ends the game; going back ends only the battle, or the wait for one.

| What ends it | The host is told that the seat is free, if the player had one | Then |
|---|---|---|
| the window is closed, or Quit | yes | the game ends |
| "Leave the battle", "End the battle", "Back", or the key that goes back | yes | the screen |
| the key of a seat just given cannot be kept | yes, as today: without it nobody could come back to the seat | the screen |
| it failed in any other way | no: the seat is kept for who comes back | the screen |
| the window cannot draw any more | no | the game ends as today |

**The screen says why there is no battle, by one rule: when a join or a wait ends without one, by whatever way, the reason the program last had stands there, if it had one.** So nobody has to remember what was read, and a reason that came while the options were open is not lost. A battle that failed says why too. Leaving a battle, or a wait that had no reason yet, shows none.

- **A join that fails** goes on being told where it is today, in the window over the empty field, because most of them mend themselves while it is open. That it goes on trying is true only there, so it is a line of its own that only the window shows.
- **A battle that is decided** goes on being shown, as today, until the player leaves it.
- **Leaving is not asked about twice.** A friend who joins again has their place back unless somebody took it, and a host's button is two presses deep already.
- **While somebody waits for a host** the options screen has "Leave the battle" too: a wait shows no window for its first seconds.

Texts that say today that the game closes, or that would read wrong on the screen, change for everybody, so that there is one wording:

| In `content/render/prompt.json` | New text |
|---|---|
| `unanswered` | The game's host does not answer. {key}: go back |
| `not_let_in` | The game's host does not let you in now. {key}: go back, and join again |
| `cannot_join.close` | Back ({key}) |
| `cannot_join.goes_on`, new | The game goes on trying while this is open. |
| `cannot_join.taken` | The place you had in this battle is gone, or another player has it now. Join once more: you get a place if one is free. |
| `cannot_join.code_wrong` | The code after the address is not the one of this battle. Your friend may have begun a new battle since. Ask them for the new line. |
| `cannot_join.code_unwanted` | Your friend's battle asks for no code, and there is one after the address you gave. Your friend may have started it in another way since. Ask them for the new line. |
| `cannot_join.unfound`, `no_answer`, `code_missing` | as they are, without their last sentence |

## What a pasted text can do at worst

It comes from a chat, so it may be anybody's.

- It is only ever read as an address and a code. It is no command line: no flag in it is obeyed, no file named, nothing run, no option changed.
- **The worst line** has the game look up a name of the sender's choice, and send that address a join of 65 bytes, four a second and later one, until the player goes back. A link in the same chat can do more.
- The host's name and address stand on the console, as today: they are what one needs to look for a fault. The code, and whatever else was in the clipboard, is in no log and no error. On the screen the name is cut and in printable ASCII, as `client/prompt.pmr#spelt` does it.
- A host behind the line can say what any host can; that is U-OEMJQUXPKDAA5JMN's to hold.
- The host's own line is on their screen, on the one page they open for it. Who streams their game shows it there and nowhere else.

## Left out

- **Asking an outside service for the address**, and keeping the last one: see the owner's questions.
- **A name in place of the address, and another port**: the friend can change the line in the chat, or the host starts the server program.
- **IPv6**: the game speaks IPv4 only.
- **Who is in the battle**, and turning somebody away.
- **A choice of battles.** The screen plays the one of `start.json`.
- **Telling friends that the host has ended it**: a word more on the wire, for what the silence tells after some seconds.

## Decisions this changes

- D-Y2CTB5SOQUWWXMAL: a player's own game can be a host others join. Single player stays what it is.
- U-OEMJQUXPKDAA5JMN's "a code belongs to one battle" and "never on the player's screen": for a battle hosted from the screen the code belongs to one run of the game, and the page shows it.
- D-X7UDGXGBNMTM4BTB: a player who gives a silent host up is back at the screen, and the game goes on.

## For the owner

Pictures for the sheet, with a line that joins nothing: the first page; the first page after a failed join; the host's page before and after an address is pasted, without an address at home, and over a battle; the first page after a failed join and the host's fullest page at 800 by 600, and both at the largest size on 4K.

**1. Will the screen do as it is, in look and words?**

- **Yes** (recommended): it looks like the options screen, so there is one look to change later.
- Yes, but with other words: say which.
- No, it needs a look of its own first: the first evening then waits for that.

**2. How does the host learn the address that friends outside need?** None of these can say whether friends get in: that hangs on the router and the provider, and shows when the first one tries.

- **They copy it from a web page, once each time they start the game** (recommended): that page learns their address, as every page one opens does, but not that they host, and the game depends on nobody's service.
- The game asks a public service: one step less, but that service learns each time that somebody at this address is about to host, and when it is down the step is back.
- The game keeps the last one pasted: nothing to do on most evenings, but when the provider has changed it, friends wait and nobody sees why.

To tell and not to ask:

- The line stays the same until the host closes the game. Friends come into the next battle by themselves, and so does whoever else has the line.
- A battle hosted here is not saved.

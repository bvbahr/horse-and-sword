---
status: accepted
date: 2027-01-01
read_if:
  - you change how a player says whom to join
  - you read the clipboard, or add a field to type in
refs:
  - client/pasted.pmr#invitation
  - client/front.pmr#join
  - client/clipboard.pmr
---

# D-FVUHJJ6N3LAN5COK A friend's line comes from the clipboard alone, and what else lies there is refused, not guessed at

## Context
The line a friend sends holds a code of thirty letters (D-LJ5O5VU4TKOGTEES). It lies in a chat, often with words around it, and last week's stands above today's.

## Decision
The screen has no field to type in. Join and Paste read the clipboard when they are pressed and never else. Two different lines in it, a line cut short or an address that might be anything are each refused with their own words.

## Why
- Nobody types thirty letters, and a field needs a cursor, a selection, key repeat and every keyboard layout.
- What lies in the clipboard is the player's own business, and on X11 another program has to hand it over, which can take a moment.
- Only the player knows which of two lines is the right one. A wrong guess has them wait at a battle that is over.
- The text may be anybody's: it is read as an address and a code and as nothing else, and no log or error repeats it.

## Consequences
- Who must type has `--join`.
- An address without a code counts only where nothing else can be meant, since a message may hold a web address or a time of day.

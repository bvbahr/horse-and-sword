---
created: 2026-12-26
---

# B-2FNZ2PLRVUS2VZDR A double click on the game in Windows opens no black console window beside it

## Why
A double click on the game in Windows opens a black console window beside it, and closing that one ends the game. The player text explains it, but a game that brings a black window looks broken to someone who has never seen one.

## Done-when
- Started by a double click the game shows no console window that stays
- Started in PowerShell or Windows Terminal it still says there what it says today, and a script still reads it
- A start that fails is still told to the player

## Notes
- The program can let go of the console when it is the only one in it (FreeConsole after GetConsoleProcessList); the window then flashes for a moment. Built as a window program it would have no console at all, and then nothing to say in PowerShell.
- Whether it goes, and whether the program gets an icon, is the owner's to see on a sheet, together with the words of the messages.
- A server started by a double click has the opposite trouble: its window closes before its words are read.
- The console also takes the keyboard from the box of a failed start, and the game once opened behind it (U-IAHDIR6G2A4NV6GU, on GitHub's runner).

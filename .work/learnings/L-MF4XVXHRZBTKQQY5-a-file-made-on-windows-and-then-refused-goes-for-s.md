---
date: 2027-01-01
read_if:
  - a call on Windows makes a file and may have to take it away again
  - you open a lock file, or change what rights it is opened with
refs:
  - core/save/c/disk_windows.c#pmr_win_open_lock_file
  - client/c/choices.c#choices_open_shared_handle
---

# L-MF4XVXHRZBTKQQY5 A file made on Windows and then refused goes for sure only by a handle that had DELETE from its making

## Observation
To remove a file through its handle the handle needs DELETE. Asked for later, by `ReOpenFile`, it is refused while any program holds the file without sharing deletion, as pomar's std/os does (L-3VYBH3HVTY6L5URN) and a backup or virus scanner may; the file then stays and nothing says so. Held from `CREATE_NEW` on, it cannot be lost: such a program is refused instead (error 32). On exFAT, which keeps no rights, the game refuses the lock file it has just made, and one that stayed was refused again at every later start.

## Why it matters
A player's game no longer started. DELETE is asked for only on a file the call makes: asked of a file that is there, it could refuse one that grants a lock all it needs.

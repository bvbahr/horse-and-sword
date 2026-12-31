---
status: accepted
date: 2026-12-28
read_if:
  - you change when or how the client writes the player's options
  - you add a value the client could pick by itself where the player picked none
  - you change how lasting save or options files use partial paths or file locks
refs:
  - client/choices.pmr#keep_unwritten
  - core/save/disk.pmr#write_lasting
supersedes:
  - D-T4TFBEYAMAZWVY4N
---

# D-IKDENXIJMUHXGM4Z Options files serialize reads and writes under a sidecar lock, name picked shares only, and all lasting writes use exclusive unique partials

## Context
A client that cannot read its options file refuses to start (D-GRVDG3CFSUYPW372). Earlier work (D-T4TFBEYAMAZWVY4N) made options writes atomic on disk once a drag ended and made interface size optional, but left concurrent options writes unlocked, wrote look and flick shares even when untouched, and left lasting battle/host/writer saves sharing one `.partial` filename.

## Decision
Options reads and read-modify-write updates serialize on a sidecar lock beside `options.json` while still preserving read-only legacy loads when no sidecar exists; `look_share` and `flick_share` follow `ui_size` in being omitted from the file until explicitly chosen; and every lasting write across saves and options uses an exclusively created, process- and writer-unique partial path that cleans up on post-create failure.

## Why
- Serializing reads and writes under a sidecar lock eliminates lost concurrent option changes between clients on one machine and prevents concurrent readers from colliding with `MoveFileExW` on Windows, beating unlocked last-writer-wins renames without slowing ordinary frames (writes still wait until a drag ends).
- Omitting unpicked `look_share` and `flick_share` lets future content defaults reach players who left those sliders alone, whereas writing `1.0` eagerly freezes old defaults for anyone who touched another option.
- Exclusive unique partial files (`create_new`) isolate concurrent hosts or writers targeting one path and refuse to clobber pre-existing files or symlinks, beating a shared `.partial` path.

## Consequences
- A client killed mid-drag still loses changes made since the mouse button went down.
- Pre-rename write failures leave the target untouched and remove the created partial; a post-rename directory-sync failure on Unix still reports an error even though the rename took place.
- Legacy `options.json` files in read-only directories remain loadable without silently falling back to defaults, while corrupt files and unreadable lock paths still fail closed.

# Design: no thread of a battle waits for what reads its lines

## What was found
The trial's Windows run 53073088391 and its counterparts on Linux, against bounds written first (`bounds.txt` of the coder's scratch folder, copied into the evidence).

- Text selected in the classic Windows console (conhost, which Windows 10 gives a player) stops a thread at its next written line until the selection is let go. Ctrl+S on a Linux terminal and a full pipe that nobody reads do the same. Windows Terminal stops nothing.
- The host's thread writes in battle (a seat silent, a save made), so the whole battle stands still: 9 s, 29 s, as long as the text stays selected. A client that hosts for itself also stops its own window when its main thread writes.
- A host asked to end while it is stuck is killed by Windows after 5 s without a save, or goes on until the selection is let go. One that is not stuck saves at once and then hangs on its last words.
- pomar's print holds one lock for the whole process while it writes, and its exit takes that lock too. So one stuck line stops every thread that prints, whatever stream it prints to.
- A host whose network goes for 12 s and comes back met every bound, on Linux and Windows, by each way it can go. Nothing is mended there.

## The mend
One module, `core/lines.pmr` with its C beside it, takes the lines of the server, the host and the client:

- **Handing over never waits.** A line is copied into one queue of a fixed size, under a lock that is never held across a write. One queue for both streams, so that their order stays.
- **One thread writes**, straight to the system's handle and not through pomar's print or C's stdio, so that while it is stuck it holds no lock that anything else takes.
- **A full queue drops the newest lines and counts them.** As soon as there is room the count takes its place in the queue, where the gap is, and the lines after it are taken again. A line is taken whole or not at all, however long: the save's orders and the line for friends have no bound on theirs.
- **Ending waits a bounded time**, one second, until nothing is queued, dropped and not told of, or being written. Every way out of the server and the client comes by it, after the save. Should an end take so long that Windows kills the program while it waits, only lines are lost: the save is on the disk.
- **A reader that has gone away** (a closed pipe) ends neither the battle nor the program.

What is written is byte for byte what was written before, but for the client's line that names the graphics card: it went through `std/log`, which put a time, a level and a source before it.

## What it does not do
- If the console is still shut as the program ends, the lines left in the queue are lost and nothing can say so. Ending within five seconds goes first: Windows kills what does not, and by then the save is on the disk.
- pomar's panics and what SDL or a driver writes still go straight to the console, and can wait for it. A panic has ended the battle already.
- Selecting text, and QuickEdit, stay as the player has them: the line for a friend is copied from there.

## One place, and a check that holds it
One print that is forgotten brings the whole fault back, since it takes pomar's lock. So a quick check refuses every way pomar has to write to the two streams (`print`, `println`, `eprint`, `eprintln`, `std/log`, a writer on a stream) in `core/`, `server/` and `client/`, apart from tests, developers' tools and the one use that comes before any battle (`--help`).

## Steps
They land together: the words for a start that failed (`core/told.pmr`) are the server's and the client's, and a program that hands them over has to wait for them as it ends.

1. The module with its tests, and the lines of `core/` and `server/`. First of all it is tried on Windows that a program can end from inside while its writer is stuck in a console with text selected, by a return from `main` and by `os::exit`, which pomar ends in two ways: the design rests on it, and it is not proven.
2. The lines of `client/`, after `play-join-or-host` has landed, since it changes the same files; then the check on prints.
3. What the weekly Windows run keeps: the host with text selected goes on, and ends with its save when asked by Break and by Close; the client that hosts for itself keeps its picture and ends. Each case reads the console while the text is selected, to show that the line has not come, and again once it is let go, to show that it has, in order: a selection that failed, a line that was never said and a writer that never started cannot pass. Nothing of the network's trial is kept: the tests hold already that an unreachable player does not stop the host, and the rest is Windows's own behaviour.

## Turned down
- **Both streams sent into a pipe of our own that a thread empties.** It catches every print without touching its caller, SDL's too. But pomar ends a Windows process at once, so a panic's words would die in the pipe, and those are what a player sends to whoever helps.
- **Asking before each line whether text is selected.** It misses Ctrl+S, Pause and full pipes, races the player's hand, and still needs the queue.
- **Turning QuickEdit off.** The player copies the line for their friends from that console.

---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - claude
created: 2026-12-24
success_criteria:
  - '`--join <name>:<port>` joins a host by its name'
  - a name that cannot be looked up, or has no IPv4 address, is refused by name with what to do, and does not hang the client without a word
  - an address in dotted form joins as before, with no lookup
---

# task/join-by-name

## Purpose
At a playtest on a LAN each player types the host's address; a name is easier to tell and to type, and does not change with the router.

## Scope
In: `--join` takes a name as well as an address; what the player reads when a name does not work.
Out: IPv6, finding hosts by themselves, names for the host's own `--address`, a join screen.

## Context & constraints
- Our sockets speak IPv4 only, and their C is our own (core/net/c/udp.c); std/net can look a name up but keeps the address to itself.
- The client also builds and runs on Windows (.github/workflows/windows.yml).
- The pull requests 10 and 11 change client/main.pmr, so the change there stays to the lines that read `--join`.

### Origin
Promoted from backlog: B-JIWSI3PS6N5CWGQI Resolve host names when joining

### Done-when
- `--join <name>:<port>` joins a host by its name

### Notes
`--join` takes only a dotted IPv4 address; a name needs a lookup, which needs a C shim or a std/net that has one. Found in U-QTPFPC4R5OD27VSN.


## Next
A coder builds it on the branch join-by-name; then a review, a run of the Windows workflow, and merge.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

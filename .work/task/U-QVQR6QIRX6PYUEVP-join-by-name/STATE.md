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
Built on the branch join-by-name (474d872) and reviewed by the lead, nothing above low. The Windows workflow runs on the branch (GitHub run 51671024870); its step "Send a datagram over loopback UDP" looks localhost up and does not decide the job, so read its log. Then merge and close.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- 2026-12-24, df8bad4, a real server and client on gpc21: joined by localhost, by the machine's name with and without .lan, and by its dotted address, the last without a lookup.
- nosuch.invalid is refused as "no host is known by the name …" in 0.13 s; an unreachable name server and a name with only an IPv6 address each have a message of their own (tried in a network namespace). "looking up <name>" is printed before the lookup starts.
- 192.168.1, 1.2.3.4.5, 300.1.1.1, a name without a port and port 0 are refused without a lookup, held by core/net/udp_test.pmr. check, smoke, net:hash and save:resume pass; mise run net:udp looks localhost up.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] backlog: a player's key file is named after the host's address, also when they joined by its name, so a host whose router gives it a new address seats them anew

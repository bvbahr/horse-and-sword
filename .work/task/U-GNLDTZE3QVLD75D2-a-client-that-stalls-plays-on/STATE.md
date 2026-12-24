---
phase: finalize
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - claude
created: 2026-12-24
success_criteria:
  - time the client spent stalled does not count as the host's silence
  - a host that is really gone still ends the client in time
  - A client whose own frame took 8 s goes on in the battle it was in, commanding its own formations
  - A datagram size that the internet's links would split is refused at load, and the room for datagrams that arrive while a client or host is busy is set where it helps
---

# task/a-client-that-stalls-plays-on

## Purpose
A player whose machine stands still for some seconds, because a window is dragged, a driver compiles or the disk is busy, loses the battle today: their client ends and says that the host went quiet. They should find themselves back in the fight they were in. Wanted before the owner's playtest on the LAN (step 7 of the milestone).

## Scope
In:
- how a client tells its own standing still from a host that is gone, in the frame loop and while it waits for the first snapshot;
- what a client that was away longer than the host waits for a silent seat finds when it is back, up to its own seat again;
- the size of the socket's buffers, from net.json, on the client and the host; a ceiling for `wire.datagram_bytes` (the open points of B-5I4LN2D23MH7D6K4, whose third point is done: the host counts `unsent`).

Out:
- how long the host waits for a silent seat, and what the AI does with it meanwhile (D-CJHKOA7RONOCTFXD);
- a client that is out of reach for good, and one failed send that ends it (B-BBHSTYPLLDDYCRV3);
- a message on the screen: an owner's call.

## Context & constraints
- The client measures the silence as the time since the last snapshot it took in (client/served.pmr#silent_s), so its own long frames count as the host's.
- The host hands a seat to the AI after `session.seat_silence_ms` (3 s) and sends snapshots to seated players only (core/net/serve.pmr#free_silent), so a client back after 4 s may meet a host that really says nothing to it.
- Seen on 2026-12-24 in smoke at a load of 85: a frame of 4.3 s, 1,041 snapshots that never came, then three frames in 7 s without one, and HostSilent.
- Two branches wait for the owner and touch the same files: spectate-gate-races (client/main.pmr, client/served.pmr) and fluid-formations (the same, core/net/session.pmr, uplink.pmr). Keep the change small where they are.

### Origin
Promoted from backlog: B-3QLGUH2LO4UI4A6M A client that stalls does not blame the host for the silence

### Why
A client whose own frame stalls for silence_ms (5 s) reads no packets meanwhile, then ends with HostSilent, which blames the host for the client's own stall.

### Done-when
- time the client spent stalled does not count as the host's silence
- a host that is really gone still ends the client in time

### Notes
Seen once on llvmpipe with a 5677 ms first frame, before the warm-up. From U-WVQFQIJCMKDBFEQX.


## Next
<!-- The cursor of the unit being worked: what is about to happen, and for a held unit the reason first.
     Rewrite it freely. A unit with open children keeps none: its present is its children. -->

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->
- A joined client and one that hosts for itself, stopped for 8 and for 20 s, go on in the same battle in their own seat, and every order they gave was acknowledged; before, both ended with HostSilent. The coder and the independent reviewer each ran it, the reviewer also two stalls in a row and one before the first snapshot.
- A host that is killed or stopped ends the client after 5.05 s, after 5.17 s when it dies during the client's own stall, and a fresh host on the same port after 5.06 s; a client that draws a frame every 1.6 s notices after 8.0 s.
- A datagram size above 1232 bytes is refused as net.json loads. The sockets keep the system's buffers: a larger one only holds older news, so the criterion, which first asked for a setting, was changed by the lead.
- On the merged tree check, net:hash and save:resume pass; the review found nothing in the change at medium or above. What is left is in two backlog items.
- Smoke passes on the merged tree at a load of 22 to 27.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

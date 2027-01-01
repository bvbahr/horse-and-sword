---
status: accepted
date: 2026-12-31
read_if:
  - you change who a host listens to, or what the server is started with
refs:
  - core/net/udp.pmr#at_home
  - core/net/code_file.pmr#kept
  - core/net/serve.pmr#Asks
  - server/main.pmr
---

# D-QWUTR7SHZFE2VKVS Only a host opened to the internet asks for a code, and any other hears its home alone

## Context
A code asks one more thing of everybody who plays (D-LJ5O5VU4TKOGTEES), and play at home and alone was to stay as easy as it was. A host that asks nobody for a code must then not be reachable from outside by accident.

## Decision
A host asks for a code only if its owner opened it to the internet. One that was not takes in nothing from outside a home network, and says so in its log. Opened, it asks everybody, at home too.

## Why
- The accident to fear is a port left forwarded in the router: it alone now opens nothing.
- Two rules on one host, a code for some and none for others, would hang on telling who is at home, which a router that writes its own address on what comes from outside defeats.
- The addresses providers put their customers behind count as outside, since those customers are strangers to each other.

## Consequences
- Who plays over a VPN with such addresses has to open the battle to the internet.
- A provider that lets forged home addresses through still reaches a host at home, but hears no answer and so gets no seat.
- A battle keeps its code for as long as it is saved. To shut somebody out, the host goes on from the save with `--new-code` and sends the new line round. Nobody has to delete a file beside the battle's own.
- The new code is kept beside the save the battle came from too, so that going on from that one again does not let the old line in. A copy an earlier run saved under another name keeps the old code.

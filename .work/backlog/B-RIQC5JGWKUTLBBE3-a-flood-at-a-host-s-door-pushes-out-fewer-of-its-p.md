---
created: 2026-12-31
---

# B-RIQC5JGWKUTLBBE3 A flood at a host's door pushes out fewer of its players' commands

## Why
At 50,000 datagrams a second from a stranger the system drops what the host's socket has no room for, the players' commands among them: one went unheard for 200 to 400 ms (measured on gpc21 on 2026-12-31 over the loopback, before the seal and after it). A command is said again until it is heard, so nothing is lost but time.

## Done-when
- Under the same flood no command goes unheard for more than 250 ms, or it is known what holds it up

## Notes
- A larger receive buffer is the first thing to try. The runs were made on a machine that was never quiet, so begin with the same run on a quiet one.
- From U-OEMJQUXPKDAA5JMN, whose tools go with it.
- The tools: gpc21:/opt/coding/share/horse-and-sword/only-who-was-asked/trials/ (README.md, flood.py).

---
date: 2026-12-19
read_if:
  - you add C code to the project or support another platform with FFI
refs:
  - core/net/c/udp.c
---

# L-W6J6LRMKBFCKW4BQ FFI (language): #c_source with a Windows-only library link made a BSD and Winsock shim one file

## Observation
A BSD-sockets shim with a Winsock branch went in as a single file through `#c_source` and a library link limited to Windows, with no build-system change. It crossed real loopback sockets on Linux and, in the Windows workflow, over Winsock.

## Why it matters
Evidence for the language evaluation: pomar's FFI handled a platform split without touching the build. The platform differences it did meet (a datagram longer than the buffer, a connection reset reported on a UDP socket, startup of the socket library) are the C code's, not the language's.

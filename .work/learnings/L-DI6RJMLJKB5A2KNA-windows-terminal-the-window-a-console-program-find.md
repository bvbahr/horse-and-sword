---
date: 2026-12-26
read_if:
  - you test how a program ends when its Windows console is closed
refs:
  - .github/scripts/ask-to-end.ps1
  - .github/scripts/check-server-ends.ps1
---

# L-DI6RJMLJKB5A2KNA Windows Terminal: the window a console program finds as its own is not the one its user closes

## Observation
On a Windows whose console opens in Windows Terminal, as on GitHub's hosted runner, the window `GetConsoleWindow` gives is a hidden one that takes no notice of a close message. The one a user closes is its root owner, `GetAncestor` with `GA_ROOTOWNER`; under the classic console the two are the same.

A process that closes another's console has to give up its own first and attach to the other's, so it runs as a process of its own.

## Why it matters
A test that sends its close message to the hidden window sees a server that goes on, and blames the server. And a server whose words go to a file does not show what one that writes to the closing console does, which is what a player has.

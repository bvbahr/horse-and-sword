---
status: accepted
importance: cornerstone
date: 2026-12-19
read_if:
  - you are changing hosting, persistence, session lifecycle or single-player startup
refs:
---

# D-Y2CTB5SOQUWWXMAL Host sessions with save and resume; single player is loopback

## Context
Owner's kickoff answer `session-model`, 2026-12-19: host sessions.

## Decision
A host runs the authoritative server, and a campaign can be saved and resumed. Single player is the same server on local loopback. A faction whose player is absent is held by AI or frozen, as the host's settings say.

## Why
It fits a small player count, lets any player host, and makes a dedicated server just a headless host. One server path for single and multiplayer avoids a later multiplayer rewrite.

## Consequences
Persistence and an absent-player policy are server features from the start, and no client-only single-player path may exist.

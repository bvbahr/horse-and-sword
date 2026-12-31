---
status: accepted
date: 2026-12-20
read_if:
  - you change how host and client agree on content
  - you digest a save's content
refs:
  - core/content/digest.pmr
  - core/content/reader.pmr
---

# D-BJRFY5OY2O774ZOM The join's content digest is a fast hash of each document's text

## Context
s-join (U-QTPFPC4R5OD27VSN) refuses a client whose content differs from the host's (D-UMJTEI2HUZCMKOKL).

## Decision
The digest is FNV-1a 64 over the text of every document the reader loads, added as each is read, with line endings ignored.

## Why
- A mismatch only ever refuses a join; it never admits a client, so the digest guards against accidents (a stale copy, a mod on one side), not against an attacker, and a cryptographic hash would buy nothing a LAN game among friends needs.
- Hashing in the reader means a document added to the loader cannot escape the digest, which a second list of files could.

## Consequences
- Whitespace or key order changed in a document refuses a join, though the content means the same; the fix is the same files on both sides.
- Over the internet it need not resist forgery either: the seal keeps strangers from altering it (D-U6XZWKBLOCO4CUXZ), and a friend who lies about their content spoils only their own view, since the host decides everything. Matchmaking among strangers has to look at it again.

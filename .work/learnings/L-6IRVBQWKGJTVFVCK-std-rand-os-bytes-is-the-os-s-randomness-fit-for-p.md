---
date: 2026-12-20
read_if:
  - you need unpredictable bytes in pomar
refs:
  - core/net/seating.pmr
---

# L-6IRVBQWKGJTVFVCK std/rand::os_bytes is the OS's randomness, fit for player keys

## Observation
pomar 0.1.2's `std/rand::os_bytes` draws from the OS (getentropy on Linux and macOS, BCryptGenRandom on Windows) and panics if the OS fails, so it serves keys and other values that must not be guessed; the seeded generators do not.

## Why it matters
Lasting player keys (D-UMJTEI2HUZCMKOKL) rest on it. Since 0.2.0 `std/crypto` has SHA-256, HMAC-SHA256 and ChaCha20, but none of them is a source of randomness.

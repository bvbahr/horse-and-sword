---
date: 2026-12-19
read_if:
  - you bump SDL3 or change the Linux packages or the Windows workflow
refs:
  - toolchain/apt-packages.txt
  - .github/workflows/windows.yml
  - mise-tasks/pack
---

# L-PYKJ4F7LKGPFOMAQ SDL3 is a system library pinned in three places that must agree

## Observation
Our design. SDL3 is not vendored: Linux takes Debian 13's 3.2.10 (toolchain/apt-packages.txt), Windows fetches the 3.2.10 VC package by digest (the Windows workflow), and the Linux zip builds 3.2.10 from its source (mise-tasks/pack, D-VCEKGV6WLZYSLYV2). The pack refuses to run where the client links another version; nothing checks that Windows agrees. pomar's binding was generated against 3.4.2 headers and still runs on 3.2.10. CI also needs the build folder set before mise reads its config, a pinned Python for reuse, and libmagic.

## Why it matters
A bump of one without the other gives the two platforms different SDLs silently; vendoring or a check would remove that, if it ever bites.

---
date: 2026-12-19
read_if:
  - you bump actions or the Windows runner image in the workflow
refs:
  - .github/workflows/windows.yml
---

# L-M75JRD5KK2AJRT2K Friction (library): the msvc-dev-cmd action still targets Node 20 after windows-latest moved to VS 18

## Observation
Library. windows-latest moved to VS 18; ilammy/msvc-dev-cmd, pinned by hash, still runs on Node 20 and the run warns about its deprecation.

## Why it matters
The pin needs a newer release or a replacement before Node 20 actions stop running, or the Windows job breaks without a code change; v1.13.0, the pinned one, is still the action's latest release.

---
status: accepted
date: 2026-12-20
read_if:
  - you add or mod a camera under content/render/cameras
refs:
  - content/render/cameras/follow_avatar.json
  - client/camera.pmr
---

# D-SG57SKTC2S3BOPNM A camera document names its kind

## Context
Slice s-avatar-control (U-4LC6PAOCZDNK57BQ) added a follow camera beside the path cameras.

## Decision
Every camera document carries `kind`, "path" or "follow", and one without it is refused at load.

## Why
A camera's fields differ by kind, so the reader must know which it reads before it reads them; guessing from the fields present would let a typo turn one kind into the other silently. Older or modded cameras without the key fail loudly at load, which the pillars prefer to a silent default.

## Consequences
- A new kind of camera is a new value of `kind` and its own reader, with no change to the others.
- A camera written before the follow camera, or by a mod that predates it, has to add the key.

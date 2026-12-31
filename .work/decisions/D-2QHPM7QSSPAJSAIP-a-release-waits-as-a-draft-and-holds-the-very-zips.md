---
status: accepted
date: 2026-12-31
read_if:
  - you change how a release is made, or where friends download the game
refs:
  - .github/workflows/release.yml
  - .github/scripts/draft-release.sh
---

# D-2QHPM7QSSPAJSAIP A release waits as a draft and holds the very zips that were played from

## Context
Friends download the game as a zip, and the repo is public: what is published there anybody can take. A tag is public the moment it is pushed.

## Decision
A tag only ever leads to a draft, which the owner publishes after trying it. The draft gets the files the trials unpacked and played from, handed on from job to job, and gets none of them unless both systems' trials passed. A tag pushed again replaces the zips of its draft and leaves the draft's words alone; a run that finds the release published changes nothing.

## Why
The owner chose to try the files before anybody else gets them (2026-12-28). Packed a second time for the release they would be other bytes than those tried, since the programs hold their build's folder. A friend who has a published version must be able to trust that its name means the same files tomorrow.

## Consequences
- A mistake in a published release takes a new tag.
- The zips keep the same names in every release, so a page can link to the newest for good.
- The owner's words in a draft survive a new try of the same tag.
- The draft is about quality and not secrecy: the source is open, and for a day anybody signed in to GitHub can take the zips from the run itself. They are not encrypted for that.
- Who publishes a draft in the second in which a run of the same tag puts its zips there has them replaced after all. GitHub's setting for immutable releases would close that, should runs ever be started again as a habit.

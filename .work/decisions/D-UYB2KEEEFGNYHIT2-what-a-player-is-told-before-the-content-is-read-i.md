---
status: accepted
date: 2026-12-31
read_if:
  - you write or move a text that a player or a host reads
  - you translate the game
refs:
  - core/told.pmr#NO_CONTENT
  - content/render/prompt.json
---

# D-UYB2KEEEFGNYHIT2 What a player is told before the content is read is code, and all else they read is content

## Context
A start or a join that fails is told in plain words. What a player reads is content otherwise, but some of these words tell that the content is not there.

## Decision
What may have to be told before the content is read is code. What only a running window shows, as the message of a failed join, is content.

## Why
- Words that lie in the content cannot say that the content is missing or damaged.
- Whatever can be content should be, so that it is changed and translated without a build.

## Consequences
- A translation of the game does not reach the words told before there is a window.

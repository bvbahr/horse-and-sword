---
date: 2026-12-19
read_if:
  - you report a content or json load error
refs:
  - core/content/reader.pmr#LoadError
  - dev/battle/reload.pmr#poll
---

# L-L7M6IKQHQ7FZMTYG Friction (library): std/json's BadJson does not name the document, so a reload names the files beside the reason

## Observation
Library: unlike our Invalid, std/json's BadJson carries no document name, so a reload that refuses a bad file reports the changed files next to the reason.

## Why it matters
A developer editing content live needs the file named; this sits in the reload path and would be simpler if the library named the document.

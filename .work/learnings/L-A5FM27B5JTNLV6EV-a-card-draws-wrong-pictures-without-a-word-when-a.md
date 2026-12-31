---
date: 2026-12-31
read_if:
  - you make a second shader program out of a shared text, or take noise from a picture
refs:
  - campaign_client/block_render.pmr
  - campaign_client/block_check.pmr
---

# L-A5FM27B5JTNLV6EV A card draws wrong pictures without a word when a uniform is unset or noise is halved before it is cut

## Observation
Three faults of the campaign's programs drew wrong pictures without any error of the card. A uniform nobody set reads zero. A program that only draws depths lacked a uniform that moves a vertex, so its depths did not match. Cracks and moss were cut at a threshold from a noise picture that had been halved, and halving blurs, so they vanished from afar.

## Why it matters
Only a comparison of pictures finds these. A second program made from the same text needs every uniform that moves a vertex, and anything cut at a threshold needs the unblurred noise.

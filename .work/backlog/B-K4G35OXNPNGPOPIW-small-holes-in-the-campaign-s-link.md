---
created: 2026-12-30
---

# B-K4G35OXNPNGPOPIW Small holes in the campaign's link

## Why
Found by the reviews of the campaign's new link (U-KP5QYBLBPWI2HXXB). None of them shows in ordinary play.

- A Hello that comes twice, the second after its client took leave, opens a session that nobody uses and holds a seat for up to 15 s.
- 128 waiting commands are shared by all seats (`core/campaign_net/host.pmr`), so one busy client can delay the others by a step.
- `send_patch` asserts that a patch is at most about 9.4 MB: the host of a very long campaign would stop.
- The numbers of occurrences, accounts, rights and debts run over all of the world, so gaps in them tell a changed client how much happens unseen.
- A party out of sight keeps its men, stacks and load in the mirror, and an empty report keeps the old prices. Nobody reads them while the party is not alive.

## Done-when
- A lost seat, a delay for others and a stop of the host can no longer be caused in these ways, each with a test
- It is decided whether the gaps in the numbers matter in play between strangers

## Notes
TODO

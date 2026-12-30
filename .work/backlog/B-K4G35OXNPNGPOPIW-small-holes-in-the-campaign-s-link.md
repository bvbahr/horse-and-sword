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
- On Linux the clock stands still while the machine sleeps, so after waking a client takes up to 15 s to notice that its host has given it up (`core/campaign_net/client.pmr`, `stood_still`).
- When the host gives a session up just as the stick moves, the order under way is dropped and `last_steer_dir` does not know: the company marches on until the stick moves again.
- With three or more players at a new host, a newcomer who is first at seat 0 can push a returning player into another's seat.

## Done-when
- A lost seat, a delay for others and a stop of the host can no longer be caused in these ways, each with a test
- It is decided whether the gaps in the numbers matter in play between strangers

## Notes
TODO

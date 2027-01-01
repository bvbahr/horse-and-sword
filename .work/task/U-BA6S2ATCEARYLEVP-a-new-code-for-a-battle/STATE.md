---
phase: execute
parent: U-JM45EQVSSFFE54JJ
owner:
  - BR; agent1's lead
created: 2027-01-01
success_criteria:
  - The server goes on from a save with a new code when it is asked to by a flag, prints the new lines, and whoever has the old line is not let in
  - Asked for where it cannot be meant, the flag is refused in words that say what to do, and nothing is opened or written
  - The player's readme names the flag and no longer has anybody delete a file
---

# task/a-new-code-for-a-battle

## Purpose
Whoever hosts a saved battle over the internet can shut somebody out of it. Today they have to find the code's file beside the save and delete it, which is easy to get wrong: the file beside it is the battle.

## Scope
In: a flag of the server for it, its refusals, its test, the readme's words.
Out: a button for it, which waits for what the owner says of the start screen (`U-3BKRM5JP4FZYRD4R`); shutting somebody out while the battle runs.
Out too: clearing the files that keep a player's place (`client/player_key.pmr`). One is a few bytes, a client cannot know that a battle will not go on, and whoever loses the file loses their men.

## Context & constraints
- Only a host opened to the internet has a code, kept beside the save (D-QWUTR7SHZFE2VKVS); every datagram is sealed under it (D-U6XZWKBLOCO4CUXZ).
- A start that fails leaves the old code good: the file is written only once the port is the host's (`core/net/serve.pmr`).
- The code stands on standard output and nowhere else.

### Origin
B-GHZY7NLQ2EOGQTRZ, from `U-OEMJQUXPKDAA5JMN`.

## Next
A coder builds the flag.

## Evidence

## Harvest
- [ ] decision: amend D-QWUTR7SHZFE2VKVS, whose consequences have the owner delete the code's file

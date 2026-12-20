# Plan

## Steps
Groups run 3 slices at once, each slice once its dependencies are done. The slices are created as they start.

| # | Slice | Purpose | Needs | Group |
|---|---|---|---|---|
| 0 | s-check-hygiene | `check` refuses pomar's silent statement split and leaves no build folder behind | — | any |
| 1 | s-melee-probe | Inside the net bench, measures directional melee for option a only (own swing predicted, hits and blocks rewound to the player's view tick) against the melee budget: own blow to result, and enemy blow shown to block accepted | D-FS6BUG4M7H6CJYBH, D-FGZVB444O5T66XOK | A |
| 2 | s-headless-host | One host tick function, a headless server, and seats read in one place | — | A |
| 3 | s-avatar-control | The client steers its avatar through the existing predictor, with a camera that follows it | — | A |
| 4 | s-melee-in-client | Moves the probe's directional melee onto the shared tick and into the client, which can play M0's link on loopback; **the owner's early feel sheet**: the input mapping for direction and block, the number of directions, telegraph legibility, the wind-up length, the agents' read chance and direction weights (placeholders until the owner calls them), how the kill pace changes from today's cooldown-only melee, and the crowd correction; per D-FGZVB444O5T66XOK: a result sent on the next tick, the defender's own block shown at once, judging at the first input from the landing on, the blow carrying where the attacker stood on their screen, and a held guard per agent | 1–3 | B |
| 5 | s-join | Joining a remote host by address, with the roster sent at join (so the client learns the battle from the host; it replaces s-headless-host's loopback `--join-port` and adds the host's `--address`); the session layer's join (D-UMJTEI2HUZCMKOKL): a fixed prefix (protocol id, version), a join carrying the content digest, an accept carrying the seat and roster, and a lasting player key | 2 | B |
| 6 | s-own-troops | The new scenario, seats owning formations, orders from the client, and the fallen avatar taking over a soldier | 2, 3, D-LKWEVU5MVMZVUFT5, D-RB4TO5AOHJ4AFRBW | B |
| 7 | s-ai-side | The AI commands through the orders path, holds empty seats and players who leave (the session layer's silence timeout and leave), and decides the result | 2, 6 | C |
| 8 | s-battle-save | Saves orders, avatars, melee and AI state, and re-seats players on resume by the lasting player key slice 5 hands out, kept in the save, with a per-tick digest | 4, 5, 7 | C |
| 9 | s-m1-gates | M0's gates on the new scenario, including the cost of per-agent melee state for 5,000 agents, plus the `late_ticks` run | 4, 6, 7 | C |
| 10 | s-playtest | The owner's LAN session on two machines: the feel and look calls | 4–7, 9 | last |

Slice 1 stays in the bench, so it runs beside slice 2's merge, and slice 4 ports it. That way melee latency is measured first, and felt before anything builds on it.

## Children
Slices 0–10 above.

## Verification
Criterion 1 by slices 5, 9 (the bots prove 8 seats) and 10; 2 by slices 6 and 9; 3 by slices 1 and 4; 4 by slice 9; 5 by slice 8; 6 and 7 by slice 10.

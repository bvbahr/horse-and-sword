---
created: 2026-12-20
needs: owner
---

# B-JZTYCLLROZAABBKC End or restart a hosted battle once it is decided

## Why
TODO: the need or problem, and who has it.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
The host serves on after the battle is decided until it is ended, so a playtest wanting a second battle restarts the host. A rematch, or an end after the result, would spare that (from s-playtest).
- held: The owner says what follows a decided battle on drive-calls/2026-12-25e-after-the-battle (next-battle). The reviewer's estimate for a battle that begins again by itself: a slice of about four tasks. The host sets its battle up again in place (core/net/serve.pmr, core/net/room.pmr); a word for how long until then and which battle it is (core/net/handshake.pmr, content/net/net.json), tied to B-7FEKDMSJXTDGFZ4E; the client throws away all it holds of the old battle, which is the main work, since it refuses ticks older than its newest (client/served.pmr, client/main.pmr); the countdown on the screen. Saves need no new format if the wait is counted in the host's ticks.

---
created: 2026-12-22
---

# B-QSCQIX5LHZMABM4G Run the parts of smoke at the same time

## Why
`mise run smoke` takes about 260 s, since its runs follow each other. On gpc21 under load 50 the same runs in seven parts, four at a time, each took under a minute (2026-12-22). Each part needs a display number and a port of its own: xvfb-run fails when it reuses a display that has not closed yet.

## Done-when
- `mise run smoke` makes every run it makes now, in under 90 s on gpc21, with the same exit code when any part fails

## Notes
- The run `render_gate_look` fails when it is squeezed: six at the same time lost scripted orders in 12 of 12 runs of 96381f2 and 5 of 12 of ca01bb9 (`OrdersLost`), and none when run alone. A script goes by the wall clock and a march is aimed from the camera as it stands in that frame (`controls::Script.at`), so frames of half a second aim it at the sky. Step a script by at most its next ask, or run this part by itself.
- A unit test too: test_a_watching_player_takes_no_soldier_and_can_give_one_up hit its 10 s limit once at a host load of about 80 and passed alone in 7.9 s (2026-12-23).
- Seen again 2026-12-23 at load 50: test_a_fallen_avatar_takes_over_the_same_soldier_every_run, test_a_watching_player_takes_no_soldier_and_can_give_one_up and test_a_player_who_flies_after_a_fall_takes_a_soldier_only_by_asking hit 10 s each; alone 1.2, 2.7 and 2.6 s. Run check apart from the smoke parts.
- 2026-12-23: the last part of smoke also fails now and then on GitHub's runner, where the parts run one at a time: OrdersLost(not_given = 1), one order asked for off the field, in 2 of that day's 10 runs of main that ended (51408767295, 51427159034), both on commits that touch records only.
- 2026-12-23: smoke's battle parts end with HostSilent above a load of about 90 on gpc21, main and branch alike (render_gate_follow by turns: both failed 2 of 2 at load 95 to 134 and both passed at 70 to 80).
- 2026-12-24: a whole run ended with HostSilent at load 69 to 83, another passed at 33 to 68.
- 2026-12-24: HostSilent again on 3121780 at a load of about 50; the runner drew a frame in 2 to 4.7 s.
- 2026-12-24: a client whose own frame stalls no longer ends with HostSilent (U-GNLDTZE3QVLD75D2), so the parts that ended so under load should pass now; a part that still does means a host that said nothing.
- 2026-12-25: at a load of about 40 the strike run ended with "the host ruled on none of the held strikes", drawn at 1920x1080 at 0.65 s a frame; main and branch alike side by side (51 and 52 frames, then 22 and 18, no blow struck), and both strike three times and are ruled on at 320x180. It draws the small window since.
- 2026-12-26: two worktrees that run smoke at the same time share the ports 17776 and 17777, so the second one's server does not start and its client joins the other's ("bind: Address already in use", then "the host's content is not the content this client holds"). Where the two hold the same content nothing is said, and the client is tested against the other worktree's host. Ports of the checkout's own would mend it.

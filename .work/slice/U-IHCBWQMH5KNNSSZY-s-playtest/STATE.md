---
phase: execute
parent: U-KS2HU2KWGHG3G3DG
owner:
  - BR
  - claude
  - 'TODO: person and/or agent'
awaiting: owner
created: 2026-12-20
success_criteria:
  - A player hosts the co-op battle on a LAN address and another joins it by one command each, and the host prints the command to join it
  - A player can see the controls in the game, read from the bindings the input uses
  - 'Rehearsed on two machines (host on deb19, client on gpc21): the client joins by address to its own seat and the battle plays until one side is beaten'
  - 'Feel and look (owner): M1''s criteria 6 and 7 are called after the owner plays on two machines'
---

# slice/s-playtest

## Purpose
The owner's LAN session on two machines makes M1's feel and look calls; it starts ready to play, rehearsed on two of our hosts, so the owner's time goes to the game

## Scope
In: one command each to host the co-op battle on a LAN address and to join it, optimised; the controls on screen, read from the bindings the input uses; a rehearsal on two of our hosts; the owner's playtest steps
Out: new gameplay, look work beyond the controls text, internet play, the owner's feel and look calls

## Context & constraints
The melee keys are proposed (D-3U5QR3BGKJDHHMYP, D-WOWQJTKSWEBSLYAT) and wait on the owner's feel sheet, so the card shows whatever content/render/controls.json binds and never a copy of it.


## Next
Awaiting the owner: their LAN playtest on two machines; the kit is merged and rehearsed (host on deb19, client on gpc21). Answers go on the sheet drive-calls/2026-12-20g-playtest on the shelf once they have played.

The owner's LAN playtest, which makes M1's feel and look calls (criterion 4, the owner's). Why: only play by a person tells whether melee, ordering and telling sides apart feel right; everything below is set up so the time goes to that.

Steps, on two machines on the same network, each with a clone of main:
1. On the machine that hosts, find its LAN address: on Linux `hostname -I`, on macOS `ipconfig getifaddr en0`, on Windows `ipconfig` (its IPv4 Address); give the 192.168.x.x or 10.x.x.x one, never 172.17.x.x, which is Docker's, then `mise run run:host -- --address <that address>`. It prints the line to type on the other machine, such as `mise run run:join -- --join 10.11.1.19:7777`. The battle starts when the first player joins.
2. On each machine that plays, type that line. The first run of either command builds for about a minute. Each player gets a seat of their own; the AI commands the seats no one takes, and any seat a player leaves.
3. The controls card shows for 12 s after joining; F1 shows or hides it.
4. Play until one side is beaten: the window's title then says who won, and a banner stands beside your avatar. Ctrl-C ends the host; it does not end by itself after the result. For another battle, start the host again.

What to try:
- Melee, for the questions on the sheet drive-calls/2026-12-20-melee-feel: guard with the arrow keys and strike with the left button against soldiers in front of you and beside you; whether you can read a blow coming in time; whether a guard should stay up once the key is let go; whether the bars read on the side you expect; whether the fighting pace feels right.
- Ordering while fighting: select a formation (1 to 8), march it with F to the ground under the mouse, hold it with H, all while your avatar fights.
- Telling troops apart: your own formation, an ally's (the other player's or the AI's on your side) and the enemy's, near and far.

If the other machine cannot join: a firewall must let in UDP on port 7777 on the host; and the address must be the host's own, as it printed.

## Evidence
- Criterion 1, host and join: `mise run run:host` and `mise run run:join` (mise.toml) build optimised (build:server-release, build:client-release) and pass their arguments through. On a non-loopback address the host prints the join command (server/main.pmr, `--join-command`, which run:host sets beside the task it names): `horse-and-sword server: to join from another machine, type: mise run run:join -- --join 10.11.1.19:7777`. Commit 3ac8dbb.
- Criterion 2, controls on screen: client/card.pmr draws the card from `controls::bound`, the bindings `controls::read` uses, as read from content/render/controls.json; card.json says what each does and must show every bound action (a card that leaves one out is refused at load: `card: rows must show every action the controls bind, of which card is missing`). Letters are content/render/font.json, a 5x8 bitmap font of our own. In play it shows at join for card.json's `show_s` (12 s), and the `card` key (F1) toggles it; a bench or screenshot run shows it only when asked with `--card`. Screenshot at 1920x1080, scale 2, from `client --scenario coop_players --card --shots …`: /scratch/agent2/horse-and-sword/U-IHCBWQMH5KNNSSZY/shots2/card/shot-7.0s.png (gpc21); the same run without `--card`: /scratch/agent2/horse-and-sword/U-IHCBWQMH5KNNSSZY/shots2/shot-7.0s.png, no card. No decision record changed; the melee keys are as proposed (D-3U5QR3BGKJDHHMYP). `mise run smoke` passed. Commit 7d1c51a.
- Criterion 3, rehearsal on two machines: the host on deb19 (release binary and content/ under /home/agent1/scratch/horse-and-sword/U-IHCBWQMH5KNNSSZY/, removed after), `./server --hosting coop --address 10.11.1.19 --port 7777 --seconds 330 --join-command 'mise run run:join -- --join'`; the client on gpc21, `SDL_VIDEO_DRIVER=offscreen mise run run:join -- --join 10.11.1.19:7777 --bench --warmup 60`. With no one at the keys, `--bench` lets the scenario's script steer the avatar (a march, a hold and a blow every 1.2 s) while the AI holds the other seven seats, so the result is the battle's own.
  - Client: `joined seat 0 of the host at 10.11.1.19:7777 after 1 ms`; `first snapshot 209 ms after the join began`; avatar fell and took over another soldier 7 times; `at 122.3 s the battle is decided: your side lost`; `the host acknowledged 2 of the 2 orders given`.
  - Host: `seat 0 taken by 10.11.1.21:46841`; `side 0 beaten at tick 3675: side 1 wins`; `seat 0 left, the AI commands it`; `server down: 7884 ticks, 0 late`; sim tick p50 3.195 ms, p99 9.142 ms; encode per snapshot p50 2.146, p99 3.932 ms. deb19 load 0.09 before, 0.37 after.
  - Client frames on gpc21 (RTX 3080 Ti, offscreen, 1920x1080, 4x MSAA, 5040 agents, 142273 frames): frame p50 1.19 ms, p99 2.29 ms; GPU p50 0.46, p99 0.87 ms. Taken before bench runs left the card out, so its first 12 s (about 6 % of the frames) include the card's one small copy over the frame. Provisional: gpc21's CPU is shared, load 3.23 / 12.75 / 22.16 (1, 5, 15 min) at the end.
  - Word of a blow at the avatar after it landed: p50 30.74, p99 64.49 ms over 126, over the LAN.
  - Nothing tripped: no firewall on deb19 for UDP 7777, no crash. The key file went to the default state folder, ~/.local/state/horse-and-sword/keys/10.11.1.19-7777.key (removed after).
- Criterion 4: open, the owner's.
- Owner's LAN playtest, 2026-12-20: host on deb19, the owner on turd1 (Iris Xe, Mesa), gpc21 joined a minute later on a virtual display (seat 1, unsteered). turd1 joined in 6 ms, first snapshot after 216 ms; 10 of 10 orders acknowledged; the last march ended 2.1 m from its flag. The owner's avatar fell at 65 s and took over agent 1; the battle was lost at 145.6 s (host tick 4373). Melee: the owner struck 8 blows (1 hit, 4 stopped, 3 missed; every verdict arrived before its blow landed) and stopped none of the 19 blows aimed at the avatar. The host logged no fault.

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [ ] backlog: the host serves on after the battle is decided until it is ended; a playtest wanting a second battle restarts it. A rematch, or an end after the result, would spare that
- [ ] backlog: the client needs a render scenario of the same battle as the host's hosting (run:join passes coop_players); the join could carry which battle the host serves, so a client cannot be started with the wrong one
- [ ] decision: the controls card is drawn from the bindings as read (controls::bound) and its content must show every bound action, in a bitmap font of our own in content (font.json) as a placeholder until the look picks a typeface
- [ ] process: in the rehearsal the coder waited on the client with `waitfor --pid $(pgrep -f …)`, which the waiting rule forbids (pgrep -f matches its own command line); it ended right, but the rule was broken once
- [ ] learning: friction (our design, and ssh): `ssh host 'cd dir && nohup cmd > log 2>&1 < /dev/null &'` still holds the session to the end, because the & puts the whole && list in a background subshell that keeps the channel; `cd dir; nohup cmd ... &` does not (adds to L-N4NZT6QUMRC4V7JR)

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 run:host and run:join host and join the co-op battle, optimised; the host prints the command that joins it
- 2026-12-20 the controls card shows at join and on F1, read from the bindings the input uses, in a placeholder bitmap font of our own
- 2026-12-20 rehearsed: host on deb19, client on gpc21 over the LAN, its own seat, the battle decided at 122 s, 0 late ticks; the owner's steps are in Next
- 2026-12-20 review fixes: the card shows at join only in play or with --card; one mouse button limit; the loopback host says how others join

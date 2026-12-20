---
phase: finalize
parent: U-YJ6CNRIV5QN6V5WU
owner:
  - BR
  - claude
created: 2026-12-20
success_criteria:
  - From the fall, the screen says which key watches from the free camera and how long until a soldier is taken, and while flying which key takes a soldier; the text comes from the bindings and content
  - The owner, who was not offered the choice, finds it on a real display
  - check and smoke pass
---

# task/t-fall-prompt

## Purpose
A fallen player sees that they can choose between a soldier and the free camera, and when a soldier will be taken

## Scope
In: a line on screen from the fall: the free camera key and the seconds to the take-over; while flying, the key that takes a soldier; text from the bindings (D-4EWODMYIKPHJUIB3) and content
Out: changing the take-over rule or its 4 s; which soldier is taken

## Context & constraints
Owner on drive-calls/2026-12-20k-spectate: 'i'm not getting the option - i'm automatically put into control of another actor'. Tab (free_camera) is honoured only once client.avatar.fallen; nothing says so, and take_over_s 4 runs from the fall. The owner asked earlier: 'when dead, we should allow to choose: control next char or just free camera movement'.


## Next

## Evidence
- The prompt (client/prompt.pmr, content/render/prompt.json) draws one line at the bottom centre from the fall: the free camera key and the seconds to the take-over; while flying, the key that takes a soldier, in `s` seconds and then "at once". Keys come from the bindings the input reads, named as the card names them (`card::named`); words, size, colour and place are prompt.json, checked at load (each line says `{key}` once, the timed ones `{seconds}` once, every character is in font.json). The take-over rule and `take_over_s` are untouched; the client reads `take_over_s` from the battle content it already holds.
- Shots on gpc21 (`xvfb-run`, 1920x1080, scenario `render_gate_spectate`) in /scratch/agent2/horse-and-sword/U-RHTVIPFWZJPYBELA/out/: 1-after-fall (Tab, "or a soldier is taken in 3 s"), 2b-flying-counting ("take a soldier again, who comes in 1 s"), 2-flying-at-once ("..., at once"), 3-after-take-over (no prompt). Looked at each.
- Countdown against the host's clock: the client counts from the frame it first hears the avatar down, which is the host's fall plus the snapshot's trip; the soldier's arrival is later by the same trip, so the count reaches 0 when the soldier shows. Measured on loopback in a run with no Tab pressed (temporary log, removed): down heard at 3.73 s, count ran out 4.01 s and 4.03 s after (frame 42 and 49 ms in the bench), soldier shown at 7.8 s by the existing log; the second fall, heard at 9.97 s and 9.97 s, brought its soldier at 14.0 s. Agreement is within a frame and the 0.1 s the log prints; over a real link the jitter of the snapshot trip adds to it.
- The lead's smoke failure `SoldierNotReleased(agent = 26)`: the host's tick clock is wall time, so under load the soldier taken at 11 s could die before the give-up at 12 s, and the host gives nothing back for a dead soldier. After review the gate judges each give-up: the host's word (alive flag) when the give-up is asked decides; a soldier already down fails with `SoldierFellFirst`, a living one that goes down after the ask before the release is excused, and a living one never given back fails `SoldierNotReleased`. The scenario now takes the soldier at 7.0 s (delayed to ~7.8 s by the take-over time) and gives it up at 8.5 s, well before the melee kills it (about 10 s); under 6 busy loops it was handed back in 4 of 4 runs (agent 26 at 7.8 s, agent 0 at 8.6-8.7 s).
- Prompt scale is fitted once from the widest line, so it does not jump between lines; the load errors name their own field and the font check covers every digit.
- `mise run check`, `mise run smoke` (unloaded, and under 6 busy loops), `mise run net:hash`, `mise run save:resume` pass.
- Merged as 8ad398f after an Opus review (one medium: smoke could pass without a living hand-back), one fix round (447140c) and a verification that found every finding fixed. check, smoke, net:hash and save:resume pass on the merged main; smoke's soldier taken at 7.7 s and handed back at 8.6 s. Shots 1920x1080 on gpc21: the line after the fall, while flying counting and 'at once', none after a take-over. Low leftovers in B-VW67NDPE27JI535J and the verification's in B-… below.
- Owner on drive-calls/2026-12-20l-fall-prompt: the prompt is fine as it is; the default after a fall becomes the free camera, with F4 to take a soldier (new task under s-spectate).

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->
- [x] learning: friction, our design: the pomar lint `root stays mut` fires on a loader that reads fields and then checks them, so the checks go into a function that takes the reader read-only.
- [x] backlog: the slice's evidence text names a soldier taken at 11 s and given up at 12 s; the scenario is now 7.0 s and 8.5 s.
- [x] backlog: a short note after a take-over ("a soldier was taken; Tab watches instead") was left out as beyond the task; the owner may want it if the prompt alone is missed.

## Log
- 2026-12-20 initialized
- 2026-12-20 phase initialize → execute
- 2026-12-20 prompt line from the fall, from the bindings and prompt.json; card draws anchored; shots and gates
- 2026-12-20 phase execute → finalize

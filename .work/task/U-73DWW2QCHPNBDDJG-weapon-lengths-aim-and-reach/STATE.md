---
phase: execute
parent: U-YSXROH2DZUKYP4PQ
owner:
  - BR; agy lead
created: 2026-12-28
success_criteria:
  - Aim all straight melee blows inward toward the man straight ahead (crosshair centerline) in content/render/poses.json (sword and bare_sword chop/thrust, spear overarm/underarm, lance overarm/underarm, with bearer_sword/bearer_lance inheriting via like) while keeping pose_test jump bounds and all render/pose/contact checks green
  - Slide the rabble ash_spear +0.17 m forward along its shaft in content/render/bodies.json (rabble_spear and rabble_captain across LODs and strip) and update content/render/corpses.json (rabble_speared) so ash_spear reaches consistently across spearman and rabble bodies
  - Implement a reusable drawn-reach measurement and validation helper built on core/battle/forms.pmr and core/battle/contact.pmr (zero duplicated geometry) that checks trunk/head overlap within +/-1 tick of landing against a standing foot man, rejects >=0.2 m mismatch or over-head miss by unit/body/blow/distance, and reports exact measured drawn reaches for all 5 weapons while keeping content/battle/items.json reaches unchanged (zero battle verdict change)
  - Cross-OS pomar check (linux/macos/windows --deny-warnings), ./toolchain/check-line-starts.sh, reuse lint, mise run check, check:traps, net:hash (1t/4t agree and match main), save:resume, and smoke all pass
---

# task/weapon-lengths-aim-and-reach

## Purpose
Aim straight melee blows toward the crosshair centerline, align the rabble's ash spear length with the spearman's, and build the drawn-reach measurement/validation helper on `core/battle/forms.pmr` and `contact.pmr` — without changing gameplay reaches yet — so `slice/s-body-turns` fits turned bodies once against the final aimed poses and `slice/s-weapon-lengths` can enforce drawn reaches cleanly.

## Scope
In:
- `content/render/poses.json`: turn the striking arm's `yaw_deg` inward on straight blows (`sword` and `bare_sword` `chop`/`thrust`, `spear` `overarm`/`underarm`, `lance` `overarm`/`underarm`; `bearer_sword`/`bearer_lance` inherit via `like`) so the peak striking point meets a man standing squarely straight ahead (crosshair centerline), keeping `client/pose_test.pmr` jump bounds and all render/pose/contact tests green.
- `content/render/bodies.json` and `content/render/corpses.json`: slide the rabble's `ash_spear` +0.17 m forward along its shaft on `rabble_spear` and `rabble_captain` (all LOD forms + cloth strip) and update matching `rabble_speared` corpse strip joint so `ash_spear` reaches consistently (~2.50 m) across both spearman and rabble bodies.
- `core/battle/contact.pmr` (or sibling `core/battle/reach.pmr`) + tests: pure drawn-reach measurement and validation helper built directly on `core/battle/forms.pmr` and `contact::meets` (zero duplicated geometry) measuring farthest trunk/head overlap within ±1 tick of landing against a standing foot man, validating configured reaches (`meets` at `reach`, misses at `reach + 0.2 m`, failing by unit/body/blow/measured-distance/configured-reach), and reporting exact measured drawn reaches for all 5 weapons across every shipped unit/body/blow.
Out:
- Changing `content/battle/items.json` reaches, `content/battle/tuning.json` values (`room_m`, `beset_m`, `look_every_ms`, `slow_within_ms`), `brains.json` (`melee_fallback_s`), balance values (`arming_sword.damage`, `long_mail.armour`), or mounted standard bearer sword/lean (all follow in subsequent `s-weapon-lengths` tasks).

## Context & constraints
- `slice/s-weapon-lengths/DESIGN.md` Step 2 ("Reach as drawn") and owner decisions on `drive-calls/2026-12-25j-weapon-lengths` (2026-12-26): *"the attack (peak striking point) should go where the cross hair is"* and *"yes"* to sliding the rabble's spear +17 cm forward.
- `slice/s-contact-shapes` (`U-TZCXE3DR6OJFWGIB`) already landed `core/battle/forms.pmr` and `core/battle/contact.pmr` on `main`, so reach checking MUST reuse `forms::Forms` + `contact::meets` rather than duplicating FK/solid math in `client/` or `core/shapes/poses.pmr`.
- Landing aimed blows and the rabble spear shift BEFORE `slice/s-body-turns` Steps 4–7 prevents fitting turned arm poses twice.
- `D-ENMXGY6ZVKDLQPSP` hashes `poses.json`/`bodies.json` into `Content.digest`, while battle simulation rules (`net:hash`) stay unchanged because `items.json` reaches are NOT edited in this task.

## Next
Create worktree `gpc21:/scratch/agent1/horse-and-sword/weapon-lengths-aim-and-reach` off pushed `main` and dispatch Slot 2 (`coder` / `neon-xhigh`) to implement aimed blows, rabble spear +0.17 m shift, and drawn-reach measurement/validator + tests.

## Evidence
<!-- Proof against success_criteria: test runs, commits, measurements. -->

## Harvest
<!-- Candidates found along the way. Finalize promotes or drops every unchecked item:
     - [ ] decision: …   → record decision
     - [ ] learning: …   → record learning
     - [ ] backlog: …    → record backlog
     - [ ] process: …    → retrospective (change the process, or drop it)
-->

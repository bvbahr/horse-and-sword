# Plan

## Steps
Owner set M3's opening scope on drive-calls/2026-12-27a-archers (`what-is-m3=ranged-first`, `when=design-now`, `first-cut=bows`, `unless-contact=arrows-touch`, `player-bows=in-cut`, `quiver=limited`, `friendly-fire=hits-anyone-careful`, `ordered-into-melee=order-overrides`, `mounted-archers=later`, plus long bow + steppe recurve bow and archery/throwing skills). Slices are created as they start.

| # | Slice | Purpose | Needs |
|---|---|---|---|
| 1 | s-ranged-design | Ballistic flight, contact hit geometry (shared or missile-only shapes), tick placement, wire state, player lag rule, two-weapon carry, bow/missile content (long bow, steppe recurve bow), archery/throwing skills integration, and deb19 volley+melee probe | — |
| 0 | s-two-weapons | Multi-weapon carry and weapon-in-hand across sim, wire, rewind, and save (bumped save version; old saves refused) | M2 sim slices merged |
| 2 | s-arrows-fly | Ballistic missiles in the sim (fixture-only bare shooter), swept contact hits including shields at rest, summed armour (D-SPIGKMVSQSTISJ23), content-hashed missile kinds, saved arrows in flight, 1t == 4t, sim gate | 0, 1, 26b-contact answered, re-probe on M2 merged |
| 3 | s-arrows-seen | In-flight missiles as snapshot state, bounded landed-missile display proven against unreachable clients, render visuals and gore-gated stuck arrows, 3 Mbit/s and frame gate | 2 |
| 4 | s-archer-troops | Foot archers (long bow, steppe recurve bow, limited quiver, sidearm), weapon-driven shooting + `brains.json` ranged section under `SkillMod` + `archery` skill, friendly-fire hold-off, draw telegraph poses, wire/frame gates rechecked | 3 |
| 5 | s-archers-commanded | Shoot-at-formation (overrides friendly-fire hold-off), hold fire, shoot at will, and AI commander archer placement/assessment | 4 |
| 6 | s-avatar-bow | Player draw, pitch aim, hold, loose, host rewind to release tick then host-time flight, first-person bow, interruption/empty-quiver/takeover handling | 0, 4 |
| 7 | s-archer-gates | All M0/M1/M2 gates verified with archers | 5, 6 |
| 8 | s-archer-playtest | Owner playtest of archers, bow feel, look, and dodge feel | 7 |
| 9+ | Follow-on M3 slices | Javelins + `throwing` skill on the same ballistic & two-weapon foundation; charge (B-3G3MYWJ3FFC35SHS); orders menu by category (B-IHOIMSWUL2YMJO5P); guard countermeasures (B-MZWO5AMUL756IGVU); M3 playtest | 8 (or ordered with owner after archer playtest) |

## Children
- `U-34N6SVUZGX2S3BCQ` `slice/s-ranged-design` (active)

## Verification
Criterion 1 by slices 0–7; criterion 2 by follow-on M3 slices; criterion 3 by slice 7 and final M3 gates; criterion 4 by slice 8 and M3 playtest.

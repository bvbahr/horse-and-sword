---
created: 2026-12-20
---

# B-4IFO4I2FYWNAX6N3 Blow pose follow-ups: snaps, idle-limb trig, a known-turn test, stub limb checks

## Why
TODO: the need or problem, and who has it.

## Done-when
<!-- Optional. Write one observable outcome per line, starting each with "- ". -->

## Notes
From s-blow-poses (U-TSAMOQVSIYUO7KNC) and its reviews:
- limbs snap on a guard change and on a new blow during recovery; the margin shrinks with s-chop-thrust's 300 ms wind-up;
- spin_of works out the sines for limbs a blow leaves idle while the blow runs;
- no test checks a known turn's placement (only that a still limb places as at rest);
- stub (army) scenarios load no poses, so their limb names are never checked;
- Poses.still holds strike_share and recover_s in code, unused while it has no rigs.
From the review of s-elbows (U-UW7AQ2UYUXITPZHB):
- a rig that hangs both arms on one trunk limb counts them as one arm (client/poses.pmr#arm_of), so a guard stills both and the weapon jumps on the move again; no rig does so today, and s-four-aims meets it if it turns the trunk;
- a fallen spearman's right forearm lies 5.6 cm deeper in the upper arm than it should (content/render/corpses.json, the forearm's joint);
- the sleeves' creases gather in the middle of each block, not at the elbow (client/shaders.pmr, the limb cloth).

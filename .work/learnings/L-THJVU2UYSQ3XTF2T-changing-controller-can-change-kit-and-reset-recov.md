---
date: 2026-12-24
read_if:
  - you test weapon proficiency, attack cadence or recovery across soldier takeover
refs:
  - core/battle/world.pmr#hand_over
---

# L-THJVU2UYSQ3XTF2T Changing controller can change kit and reset recovery in a skill comparison

## Observation
Carbon High’s actor skills review (shelf a9d5f54) identified two confounds at d23217a. hand_over clears transient combat state on both bodies and arm picks a captain entry for the steered soldier. The troop’s kit can therefore change with control. In core/net/fight.pmr, ready gates a new attack while the swing interval through landing restricts guard. Shortening attack cooldown alone does not shorten a separate post-landing guard delay.

## Why it matters
Compare otherwise identical ready fighters and identical equipment entries before attributing a difference to proficiency. Measure time to guard separately from time to attack. Test actual takeover separately; this does not establish that the current captain rule is a bug.

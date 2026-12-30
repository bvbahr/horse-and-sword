---
date: 2026-12-30
read_if:
  - computing mounted Stand transforms, seen_by, seen_horse_by, or Span.far_m / Form outer bounds at wide-field coordinates
refs:
  - core/battle/contact.pmr#Stand
  - core/battle/contact.pmr#seen_by
  - core/battle/forms.pmr#Form
---

# L-S6J4ZZFS5XLTAQFI Keep Stand seat offsets separate from agent origins so wide-field contact frames subtract origins first

## Observation
Adding a small mounted seat offset onto absolute f32 world coordinates before subtracting striker and struck origins loses sub-centimetre precision at +/-100,000 m (7.8 mm ULP), and outer Form bounds must fold directly from Span.far_m.

## Why it matters
Keeping Stand.seat_x/seat_y separate from Stand.x/y and subtracting (struck.x - striker.x) before applying (struck.seat - striker.seat) preserves exact local precision across wide fields without inflating broadphase bounds.

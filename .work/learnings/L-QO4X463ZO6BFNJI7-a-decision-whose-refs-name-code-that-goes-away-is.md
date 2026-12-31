---
date: 2026-12-31
read_if:
  - you remove or rename code that a decision's refs name
  - dp check says that a ref names nothing
refs:
  - core/campaign_world/growth.pmr#weapon_rank
---

# L-QO4X463ZO6BFNJI7 A decision whose refs name code that goes away is replaced in the commit that removes the code

## Observation
The records' check wants every ref to name something that is there, and one record that is in force for each question. So a commit that removes the code alone is refused for the old decision's ref, and one that replaces the decision alone is refused for the new decision's refs, if they name code that is still to come. Familiarity with weapons met both.

## Why it matters
Whoever plans the decision as a commit of its own, before the code or after it, finds out at the hook. Write `dp record decision --supersedes` into the commit that takes the old code out.

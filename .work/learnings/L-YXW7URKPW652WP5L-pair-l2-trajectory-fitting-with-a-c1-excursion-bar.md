---
date: 2026-12-28
read_if:
  - tuning arm-fitting LM residuals, multi-start acceptance, or trajectory drift bounds in dev/fit_arms/fitter.pmr
refs:
  - dev/fit_arms/fitter.pmr#strike_excursion_barrier
---

# L-YXW7URKPW652WP5L Pair L2 trajectory fitting with a C1 excursion barrier to enforce Linf strike drift bounds

## Observation
Under pure $L_2$ trajectory fitting with strong pose regularization (such as shoulder-shift caps dominating total cost), the global $L_2$ optimum can satisfy landing and average trajectory accuracy while leaving a single isolated strike-endpoint mark above the $L_\infty$ drift acceptance bound (on aimed `sword.chop`, pure $L_2$ left strike-start `mark1` at 2.604 cm despite a 0.351 cm pure kinematic floor). Adding `dev/fit_arms/fitter.pmr#strike_excursion_barrier`—a smooth $C^1$ quadratic-to-linear barrier with zero deadzone below the target margin, linear tail beyond the ramp, and turn-magnitude scaling `alpha`—reduced worst strike drift across all four shipped rigs to 1.836 cm without disturbing zero-turn identity or finite-difference Jacobians.

## Why it matters
When tuning `dev/fit_arms` objectives or adding rigs whose acceptance criteria bound maximum strike-window excursion ($L_\infty$) alongside regularization, enforce the worst-sample bound directly with a $C^1$ barrier rather than raising uniform $L_2$ weights or loosening tolerances, and let converged multi-start candidates beat unconverged incumbents at equal or lower cost. This stops applying if the fitter switches to a constrained minimax optimizer.

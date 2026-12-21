---
status: accepted
importance: structural
date: 2026-12-21
read_if:
  - you are tuning, extending, or adding warhorse idle motion, seated-rider saddle coupling, cavalry post-halt settling, or travelling wind/rustling on foliage, banners, standards, and camp cloth
refs:
  - content/render/idle.json
  - client/idle.pmr
  - client/pose.pmr
  - client/shaders.pmr
  - content/render/bodies.json
---

# D-ORGCN2ZFPWKCNTHR Warhorse, seated-rider, and environmental wind idle motion extend Hybrid Sparse + Simplex at 1.0x with event-only rearing

## Context
Round 1 (D-FWWZRFA3A4RE5KW7) brought standing infantry and banners to life with Hybrid Sparse + Simplex idle motion, while warhorses, mounted riders, trees, and camp cloth remained static. Task U-XJH3WKHB5TKANVJD extended the content-driven idle engine to equine bodies with saddle-coupled riders and to a shared travelling 2D+t wind field across foliage, banners, standards, and camp drapes, evaluated on dert review sheet idle-motion-r2/idle-motion-r2.ask.json with 30 fps looping clips and 3-repeat interleaved 5,000-agent benchmarks on gpc21.

## Decision
Use the calm warhorse and saddle-locked seated-rider vocabulary at 1.0x restraint and Tier-1 LOD reach (max_tier 1 <= 200 m, animating only the combined neck+head block at Tier 1) in content/render/idle.json: barrel breathing, neck/head nods and low sniffs, independent radar ear flicks, asymmetric fly-swat tail swishes, grounded foreleg pawing/stomping, hind-leg resting weight shifts, and rigid saddle-carry coupling that moves seated riders with the barrel without gait-bob discontinuities. Disable passive standing rearing by setting warhorse rear_prob to 0.0 while keeping the hind-hoof-anchored rearing kinematics and rider counter-balance code intact for future event-triggered rearing. Give cavalry post-halt settling dedicated deceleration thresholds (horse_settle halt_speed_mps 1.08, move_speed_mps 1.30, duration_s 1.22, delay_max_s 0.30, wave_weight 0.42) routed through step_track_horse and saddle gait carry so horse haunch-checks and rider rein-braces engage ~150 ms earlier during trot braking at amplitudes softened ~15% from the initial study, without altering foot soldier settle timing. Drive environmental rustling at 1.0x moderate travelling gusts from the shared 2D+t wind field across GPU foliage, cloth banners, and standards (synchronized SHADOW_VERT and BLOCK_VERT uniforms) plus CPU camp tent/pavilion/awning drapes.

## Why
Calm equine micro-beats and rigid saddle coupling make stationary cavalry squadrons feel weighty and alive without reading noisy at 1.0x, whereas passive random rearing broke military discipline and belongs on explicit events such as a player emote or a charge halted by braced spears. Cavalry decels from ~2.6-3.0 m/s rather than infantry's ~1.2 m/s, so sharing infantry's 0.50 m/s halt threshold made horse haunch-checks lag behind the stop; dedicated horse_settle deceleration timing catches momentum right as hooves plant while ~15% softer amplitudes keep the check disciplined. Moving wind direction normalization and gust shaping onto CPU uniforms keeps GPU wind overhead at ~0.00 ms on gfx_bench_5k, and the full Round 1 + Round 2 default stack runs at 394 / 216 fps p50/p99 on 5,000-agent gfx_bench_5k (226 fps p99 on render_bench, 101 fps p99 at --detail full).

## Consequences
All equine, seated-rider, and wind/rustling parameters stay content-driven in content/render/idle.json with strict profile-family validation and zero silent fallbacks (D-IXVTAKKSGLMVXCRF). Event-triggered rearing (player emote and braced-spear charge halt) can directly drive the tested rearing kinematics in client/idle.pmr without rebuilding skeletal chains, and future tension/morale modulation (B-LHNBDRHDDZGRAXUA) applies uniformly across foot and cavalry profiles.

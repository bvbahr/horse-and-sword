---
status: accepted
importance: structural
date: 2026-12-20
read_if:
  - you are adding or revising horse bodies, cavalry barding, equine coat palettes or coat groups, or procedural horse, scale, or lamellar armor shaders
refs:
  - content/render/render.json
  - content/render/bodies.json
  - client/look.pmr
  - client/bodies.pmr
  - client/pose.pmr
  - client/shaders.pmr
---

# D-72I46HZRUHYPB4CC Eight-block equine coat groups, procedural markings, chunky-under-jaw neck clearance, and prominent heraldic warhorse barding

## Context
Two owner review rounds on branch horse-variety (horse-variety and horse-variety-r2 on the dert shelf) explored how eight-block horses in gritty_lowfi (D-2LJ2I6WHLDORPTKO, D-ZH3RZGOSY5JDPI3L, D-IXVTAKKSGLMVXCRF) should read as individual animals and across medieval barding traditions (Sarmatian bronze scale, Cataphract steel lamellar and mail, and English/Western heraldic caparisons) without hurting faction readability or 5,000-soldier frame times.

## Decision
Drive all equine coat, mane, point, muzzle, marking, and hoof colours from content/render/render.json with named coat groups resolved per horse body in bodies.json and packed into Instance.meta byte 2 for Surface.Horse. Restrict heavy warhorses to the five darker warhorse coats (bay, chestnut, seal brown, raven black, and dapple grey), saving lighter coats (flaxen, buckskin, and roan) for the eight-coat common and three-coat light pools on future scouts, palfreys, pack cobs, and village mounts.

Render procedural lateral equine eyes with sky catchlight, velvety muzzles and nostrils, four facial blaze families, local-leg socks and stockings, and matched dark or amber hooves in Surface.Horse. Keep equine neck width chunky right underneath the head jaw width (1.0 to 1.6 cm narrower than the head, with crinets tucked at least 0.5 cm inside head width and dorsal crest depth expanded backward rather than forward) so necks retain muscular warhorse mass without overriding the cheeks or occluding lateral eyes. Use prominent full-withers split heraldic wool caparisons over mail stride-gussets, flank mail, leather and brass breaststraps, hooded crinets, and flanged steel chamfrons on shared M2 heavy cavalry, while keeping distance-gated procedural scale and lamellar armor shaders live in Surface.Metal and holding the extra mount-tier and Cataphract/Sarmatian bodies on the dert shelf until simulation unit tiers and cultural rosters land.

## Why
Darker warhorse coats ground heavy cavalry lines and contrast cleanly against faction heraldry, while saving lighter coats for scouts and civilian mounts makes mount role readable at a glance. Holding neck width just inside cheek width preserves a chunky arched warhorse silhouette without hiding the cute lateral eyes and blazes that give each mount personality. Keeping bodies.json lean until simulation unit tiers and cultural rosters land avoids dead content in the main roster while preserving ready-to-use Cataphract lamellar, Sarmatian scale, and civilian/scout mount definitions on the shelf, with 5,000-soldier render_bench unregressed at 0.97 / 1.78 ms p50/p99 on RTX 3080 Ti.

## Consequences
The caparisons and chamfrons of the shared heavy cavalry are superseded by D-3VOD47REEAKK7P5Z: riders of around 830 have a saddle cloth and a bare horse, as the owner confirmed on drive-calls/2026-12-22h-period-kit. The coats, markings and neck rules stand.

Every body with a Surface.Horse block must declare explicit coat_groups validated against render.json, and tier-0 horse necks and crinets are checked in scenario_test.pmr to sit chunky just inside head width. Future unit-tier and cultural-roster slices can pull the archived eight-part mounts and six-part riders from horse-variety/study-bodies.json on the dert shelf directly onto the live coat_groups and scale/lamellar shaders.

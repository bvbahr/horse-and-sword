---
created: 2026-12-21
---

# B-OX2MOXNFG4DNOILB Weather and time-of-day Round 2: seasons and weather precipitation

## Why
Owner approved Round 1 (D-QWB453AEFXYCXAID, weather-tod-r1/weather-tod-r1.ask.json) and selected land-r1-start-r2 to explore Seasons (Spring, Summer, Autumn, Winter) and Weather/Precipitation (Clear, Mist, Light/Heavy Rain with wet ground and puddles, Light/Heavy Snow, and distant storm lightning) building on Round 1's orthogonal 5-stage FrameAtmosphere seam.

## Done-when
- Content-driven Season presets (spring, summer, autumn, winter) and Weather presets (clear, mist, light_rain, heavy_rain, light_snow, heavy_snow, storm) live in content/render/atmosphere.json and preserve clear dry summer/midday gritty_lowfi when unset (D-IXVTAKKSGLMVXCRF, D-V7NZ7OSX5GAO4YUZ).
- Ground, foliage, and rigid-block materials respond cleanly to seasons (spring fresh greens, summer baseline, autumn warm ochre/russet foliage and drier grass, winter snow-dusted ground/roofs/shoulders and muted frost palette) and weather (mist/fog bands, rain wetness/specular sheen/puddles/darkened cloth, snow accumulation, distant storm lightning pulses).
- Precipitation rendering (falling rain streaks and drifting snowflakes, wind-angled from the shared wind field, fading smoothly with distance) reads clearly at 30 fps and stays well inside the 5,000-agent 60 fps gpc21 budget.
- Both plan+design and implementation are reviewed via agent-herder using 6.3-astra at medium effort, with all valid findings addressed.
- mise run check passes, 5,000-agent benchmarks stay well inside the 60 fps gpc21 budget, and an audited dert review sheet with stills and 30 fps clips is published.

## Notes
TODO

---
status: accepted
date: 2026-12-19
read_if:
  - adding a render scenario, camera path or unit look
refs:
  - content/render/scenarios/render_gate_crush.json
  - content/render/units.json
---

# D-FDFGV2IO4IVSSSZE Render scenarios name their feed, and sides, camera paths and unit dress are render content

## Context
The client first drew only a scripted army; the render gate needed it to draw a battle its own host serves, with the same look and camera choices.

## Decision
A render scenario names its feed (a scripted army or a served battle); sides, camera paths and how units are drawn are render content.

## Why
Code is logic and content is moddable: a modder changes how a battle looks and where the camera flies without code.

## Consequences
A new view of a battle is a content file, not a client change; the client's code knows only the two feeds.

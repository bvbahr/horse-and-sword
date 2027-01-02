---
phase: execute
parent: U-YYHEYD4N4Z4PVPFX
owner:
  - BR; agent1's lead
created: 2027-01-02
success_criteria:
  - By reckoning, at every speed at which men on foot go in battle, forwards, backwards and sideways, a foot that stands on the ground slides no more than 5 cm in a step, a fifth of a boot
  - A man who steps back is seen to step back, and one who turns on the spot is seen to step
  - Placing 5,000 soldiers takes no more than 0.2 ms longer at the median on rob1, and a body has no more blocks than now, or what the extra ones cost a weak card is said
  - The owner has seen men walk, fight and turn with it, and is content
awaiting: owner
awaiting_since: 2027-01-02
---

# task/feet-hold-the-ground

## Purpose
Men on foot walk on the ground and do not glide over it. Whoever fights among them, or watches a company from close by, sees sliding feet all the time today.

## Scope
In: the legs of men on foot in the near forms, marching, fighting, stepping back and sideways, starting, halting and turning, watched and played, the player's own man too (`client/pose.pmr`, `client/served.pmr`, `client/observer.pmr`, `content/render/bodies.json`), a test.
Out: horses, where men stand and how fast they go (`core/battle/`), which way a man faces (D-QYWGDPD263KP7BJ4), arms and trunk but for what the walk itself moves.

## Context & constraints
- A leg is one block with a boot, without a knee, and swings about the hip by a sine whose phase is the way walked and whose width shrinks with the speed below 1.4 m/s. Men fight and dress their ranks at less than that; the fastest on foot goes 1.8 m/s.
- In a fight much of the going is backwards and sideways, and the legs only ever swing fore and aft.
- D-KL6F76ZSPTU6PUUV: a blow or a guard stills the walk's swing of the arms it moves. The settle after a halt and the idle motions (`client/idle.pmr`) move the same legs.
- agent2 has open branches on `client/shaders.pmr` and `content/render/poses.json`, and the capes' branch changes `client/pose.pmr`; none of them touches the legs.
- What a designer may want to change is content. No code for one body or one id.

### Origin
Promoted from backlog: B-3O7JT6FMEA5XVGV7 Give the walk feet that hold the ground, a lifted foot and a step in the turn

### Why
Whoever looks at walking men up close sees three things. Under 0.7 m/s the feet cover less than half of the ground, since the swing shrinks with the speed and the stride does not, so men slide in a fight and sideways. Every leg only swings and no foot is lifted, so a step backwards cannot be told from one forwards. And a man who turns about does it on the spot, without a step.

### Notes
- Measured in U-P7FA2GQGFM5AUHLE (2026-12-30): forwards and backwards legs are the same in all 36 walking bodies on foot. The branch `steps-back-again` (`7aa1b010`) has legs that go backwards (`gait::walked`), of use only with a lifted foot.

## Next
Hold: The owner says on drive-calls/2027-01-02-feet, questions walk and in-step, how men on foot walk

The sheet is http://10.11.1.21:8765/_/s/nmw65kb64d . A walk whose feet hold is tried and filmed; its design, its diff on db859e2c and its tools are on the shelf, feet-hold-the-ground/. With `walk` new a coder builds it after the design's last section, and looks at three things the trial left open: weapons meet shields though the body now sinks and rises differently, a man crossing the distance where the walk changes, and boots that jump when a man whirls round. With `today` the unit is scrapped. With `in-step` together a clip of that comes first.

## Evidence
Of the trial, by its designer, on db859e2c:
- At a steady pace of 0.1 to 1.8 m/s, every way, a bearing foot slides 0 cm a step by the rule in Python, not in the client, where today it slides 7 to 105 cm. In three battles 0.3 to 1.1 % of steps slide over 5 cm.
- 12 of 12 blind strips of 0.3 s tell forwards from back; 7 of 12 stills do, which is no better than a guess.
- Placing 5,000 on rob1: 1.24 ms against 1.25 as the tiers are in play; 3.05 against 2.86 with every man near, where runs of one build spread by 0.32. No more blocks.
- Its own bound on a boot's move in a frame, 10 cm, is missed: 11.8 cm at most, 34 in a million over 10.

## Harvest

# Design

"Today" is 2005329a, and line numbers are of that commit. The tools, what they printed and the reviews (GPT 6.3 astra,
2027-01-01) are on the shelf, `companies-keep-their-foe/`.

## Problem

### What is counted

A **stretch**: a company that is alive and that nobody fights turns more than 10 degrees one way and more than 10 back,
and is never more than 5 m from where it began. A **return**: on the spot and unfought, it faces A, then B, then A
again, whatever the angle. The return is the fault this unit names.

A turn back counts as **explained** if the foe it leaves fell, if he walked at least half as far round as the company
turned, if the plan or its phase changed (only for a turn to or from a march), or if the foe it turns to came more than
6 m nearer, compared with the one it leaves, since it took that one up. This is measured from the place where the
company stood, so its own turning explains nothing. A return is explained only by the last.

Played: all 23 scenarios with a commander, each on its own seed and 29 more, 690 battles. The last row is ten further
seeds each, which no choice in this design was made by.

| | Today | With the mend |
|---|---|---|
| Returns nothing explains | 285, in 83 battles | 14, in 14 battles |
| Stretches with a turn back nothing explains | 136 (holding 107, reserve 14, marching 15) | 51 (32, 2, 17) |
| ... with more than one such turn back | 45 | 2, both marching |
| Own seeds only, returns | 9 | 0 |
| Ten seeds not seen before (230 battles), returns | 92 | 1 |

With 3 m for the 5, returns go from 84 to 4 in 230 battles, with 10 m from 89 to 5. Stretches depend on that choice:
with 3 m they go from 41 to 8, with 10 m only from 77 to 76.

### Causes

Three, and they are one mistake: something that the company's own turning changes decides whom it turns to.
`frontage_clearance`, box to box, grows by many metres as a wide company turns away. Rank goes by `threat_distance`,
which turning hardly touches, but entry and exit go by clearance.

1. **A holding company: drill and commander both choose.** The drill (`step_formation`, drill.pmr:733-771) turns it to
   the nearest threat. The commander (`decide_side`, ai.pmr:5708-5724) sends it at whoever has come within
   `hold_engage_m` by clearance, often another. Both let go by clearance (drill.pmr:738; ai.pmr:1573, 1648, 4154, 4316).
   `coop` 20261220, company 2: at 91 s the drill faces foe 12, straight ahead and coming on (threat 32.3 m, clearance
   25.4). At 95 s the commander sends it at 13 off its wing (clearance 17.2, limit 18), though 12 is nearer (27.5 m
   against 34.5). At 99 s it goes back to 12.
2. **A reserve: `compute_reinforce_order` (ai.pmr:2721-2760)** drops its foe once the clearance passes `engage_m` and
   takes another, which turns it until that one is out too. `tactical_flank` 20261223, company 6: foe 8 goes from 37.7
   to 41.4 m (limit 38) by its own turning, 11 from 37.1 to 40.3. It changes at 168, 176, 180, 182 and 184 s.
3. **A foe at arm's length.** `engage_sector_retarget_target` step 2 (ai.pmr:1565) takes him by clearance, and steps 3
   and 4 send the company back by threat. `coop` 20286220, company 18, horse: at 153 s it leaves foe 1 (threat 16.3 m)
   for 2 beside it (threat 26.6, clearance 3.7, limit 3.8). Turned 13 degrees towards him, it has him at 4.6 and goes
   back to 1, at 155 s to 2, at 157 s to 1. The drill has the same gap (`hit_override`, drill.pmr:758 and 798).

## Approach

**The drill decides whom a standing company faces. The commander decides whether it goes at him, and names another only
when the faced foe is not about to arrive.** Nothing is added to the save or the wire. Four rules carry it:

- **Taking a foe up** goes by what is near now, with every limit as today. That keeps the turn to a threat prompt.
- **Letting him go** goes by `turning_clearance`, from the company's place to him less its farthest corner, which its
  turning leaves as it is. It is never more than `frontage_clearance`.
- **Changing from one foe to another before blades meet** goes only to one nearer to the company's place
  (`anchor_corroborates_switch`). A company that holds its ground goes back only to one who is within reach of that place,
  or walks towards it and is about to arrive (`calls_back`). Whom it passed over as it stood cannot call it back unless
  he or it has walked.
- **Waiting** is for a foe whom the drill does turn it to and who will be within `hold_engage_m` in 5 s
  (`task_persist_ticks`, for as long as an order at another would bind it), if he walks on as he walks now.

"Blades have met" is read from `contact_ticks` and `no_contact_ticks`. `any_contact` is not in a save, and the commander
decides before the drill sets it again. A brawl keeps no count of contact, so there a foe at arm's length has met the
company, as today. The rules read nothing else that a save does not hold.

**How far the order holds.** The place of a company does not turn with it, but the body round it is measured anew from
the living men in turned axes, so `threat_distance` and the farthest corner are steady only as far as that measure is. The
tests turn whole companies through 18 headings and find no change back; thinned ones are only in the battles played. A
company that has lost a wing (its middle more than 2 m off its place) is measured from where its men are, by the rule of
`anchor_corroborates_switch`, and there nothing keeps it from a change back.

In code:

- `drill.pmr`: the held branch lets go by `turning_clearance`. One `turns_to` replaces both copies of the choice.
- `ai.pmr`: `within_release` in all four places that let go. Steps 2, 3 and 4 of the retarget ask `calls_back` of a
  company that does not advance, and step 2 asks the anchor unless blades have met. `foe_to_engage` replaces the choice in
  close combat, in the lane pre-resolve (5504) and in what ends a `RefusedHold` (4326). `nearest_threat_within` goes.
- `compute_reinforce_order`: the reserve keeps the foe it has gone at while he is within release. On its way it makes for
  whom its ally faces now. One who is nearer to itself by `waypoint_reissue_m` comes before him, and one whose blades are
  at it before every margin.

### What ends a wait

The commander asks again every second. Staged with 60 and 126 men and a foe standing within reach of a wing, 126 rows for
each kind of faced foe:

| The faced foe | Waits for him | What ends it |
|---|---|---|
| comes on | 35 of 126, 4.0 s at most | he is within reach, and the company goes at him |
| has ended his march, or stands (a foe in reserve was not staged) | never | |
| fights somebody else | never | |
| walks past or away | never | |

It also ends within a second when he slows, stops or turns aside, when somebody is at arm's length, or when the other
makes for the company's place too or has reached it. The last has one exception: if the faced one is nearer by
`waypoint_reissue_m`, he would call the company back at once, so it goes on waiting. A foe who keeps his pace arrives
within 5 s. One who slows step by step could be waited for longer; none did. A company that marches, or whose drill does
not wheel or brawls, waits for nobody.

### What happens when

Measured where a figure or a test is named, otherwise read from the code.

- **The faced foe dies:** the drill takes the nearest within reach in the same tick, the commander follows at his next.
- **He flees, turns away or goes out of reach:** he is dropped past the release distance, and the company keeps its
  heading. That comes later than today, by up to the way from its place to its farthest corner (12 m for the 40 men of the restaged test).
- **A nearer one comes up on the flank:** the drill turns to him by the same limits as today.
- **Two stand equally near:** the nearer middle, then the lower index, and then he is kept.
- **A player commands it:** a held company follows the same drill rule. A march, its facing and an order to attack are
  untouched, and nothing turns a player's order aside. At a handover either way the last order and the faced foe stay,
  and the commander begins with an empty plan and reads whom it faces.
- **Save, resume, threads:** `net:hash` agrees on 1 and 4 threads. `save:resume` has the same digest for 300 of 300
  ticks. A test holds the choice itself, blades met, before and after a resume.

### As soon as today?

Nearly. Staged: a foe comes up on the flank at 5 bearings, on foot and mounted, against 60, 126 and 200 men, with nobody
else, or another ahead who stands, leaves, comes on, arrives, passes or fights, 1,560 rows.

| | Later | Sooner |
|---|---|---|
| The company is sent at him | 20 | 24 |
| It faces him | 11 | 10 |
| He meets it more than 15 degrees further off its front | 4 | 3 (less far off) |

- **One row is clearly worse:** 60 men, he comes from straight behind, another passes 20 m ahead. The company goes at the
  one who passes and is struck in the back (175 degrees off its front and not 80, 11 s later).
- The other three that are met worse: 60 men at 30 degrees (3 -> 19) and 60 (19 -> 53), 126 men at 135 (33 -> 55).
- The other 19 that are sent later: in five a second foe comes on ahead, whom the company now goes at first and whom today
  it leaves and returns to. In four the order comes 1 s later. Ten have horse on the flank: in seven the order comes at
  0 m and not at 0.2 to 2.6, in one at 13 m and not at 17, in two not at all, but he is met within 0.2 s of today or
  sooner.
- The 11 that face him later all have one ahead who fights somebody else. The company lets go of that one later, as the
  rule says. In six of them it is sent at the one on the flank 1 to 7 s sooner, in one 3 s later.

**Cost**, twelve runs of each in turn at load 3 to 5, one thread, 5,120 men, medians: a whole tick 1.45 -> 1.44 ms, a
commander's tick 0.438 -> 0.436 ms, the drill's part 0.390 -> 0.388. That is no difference.

**Who wins** (information only): 18 of 690 battles end otherwise, 16 of them in `coop`, where side 0 wins 13 of 30 and
not 7.

### Tests

In `ai_test.pmr`, the sixth in `core/save/host_test.pmr`. Places and paces are worked out from content.

| Test | Today | Broken on purpose, each caught |
|---|---|---|
| `test_own_turning_sends_no_company_to_and_fro`: two foes who stand still, 108 places, 18 headings, engaging and in reserve. No pair may send it from 1 to 2 at one heading and from 2 to 1 at another, nor may one it passed over as it stood call it back | 29 places swing | `within_release` by frontage: 20. Arm's length without the anchor: 11. The reserve lets go by frontage: 7. Calling back by frontage: 4. Arm's length without `calls_back`: 2 |
| `test_own_turning_makes_no_held_company_look_to_and_fro`: the same for the drill alone | 28 | the exit by frontage: 19. Arm's length without the anchor: 9 |
| `test_standing_company_waits_only_for_a_foe_about_to_arrive`: nine foes, from one who comes on to one whose march is over | fails | no wait. By posture. Though the other makes for it. Not for one much nearer. A brawling company too |
| `test_standing_company_turns_to_a_nearer_foe_only_when_he_comes_on` | fails | `calls_back` by frontage. By the place alone |
| `test_reserve_goes_at_who_presses_its_ally_and_first_at_who_strikes_it` | fails | the margin before the blades. It keeps the foe of its plan |
| `test_a_resumed_company_turns_to_who_strikes_it` | passes, since today step 2 asks for no blades | blades read from `any_contact` |

`test_deadband_bypass_hold_hysteresis_and_detached_avatar` changes: its foe draws back to the middle of the band between
`hold_engage_m` and `hold_release_m` and then 1 m beyond it, by the clearance the rule uses. It catches a band of no
width and letting go by frontage.

The tests keep the fault away, so the counting tool does not go into the repo and stays on the shelf. 690 battles take
some 5 minutes at six processes, too long for every check.

### Commits

Each step was run on all core tests.

1. The drill: the exit, `turns_to`, and its test. Only what 2 and 3 bring fails without them.
2. The commander: `blades_met`, `within_release`, `calls_back`, the retarget, `foe_to_engage`; the first test for an
   engaging company, the third, fourth and sixth, and the restaged one. Only the two tests of the reserve fail.
3. The reserve: `compute_reinforce_order`, its half of the first test, and the fifth. All pass.

## Alternatives considered

Each was built and played. Returns and stretches are of fewer battles than above, rows are of the same 1,560.

- **Only the exits by turning clearance:** 72 of 85 returns stay. Taking a foe up is a cause of its own.
- **Only the drill:** 15 of 20 stretches stay.
- **The drill ranks all foes, not just those within reach:** 217 rows are sent at the flank later, 54 face it later.
- **Foes ahead (60 degrees) first:** removes 11 of 18 leftovers, but 25 rows face the flank later, 14 of them by 3 s or
  more.
- **The commander always goes at the faced foe:** 215 rows later. Hence he may name another.
- **Waiting by the faced foe's posture** (anything but `Hold`): he is waited for 44 s while he fights somebody else, and
  45 s after his march.
- **No wait when the other comes on too, whoever is nearer:** brings 120 returns back in `coop`.
- **Waiting whenever the faced one will arrive:** a foe on the flank is met 30 to 90 degrees further off while another
  passes, in 6 to 12 of 90 such rows.
- **Arm's length left as it is:** 20 returns stay.
- **A longer wait, a wider margin, a limit on turns:** the order still undoes itself (D-BAJ73I22QFXZ6AM7).

## Risks & open questions

- **Strictly, both claims written down beforehand failed.** They were "no standing company has an unexplained turn back
  or return" and "no staged row later than today". Later rows are above. What is left of the turning, in 690 battles:
  - **10 returns of `coop_adaptive` east-rear**, a reserve whose mission changes: from reinforcing to `ScreenFlank` to
    engaging, and with each another foe. Traced in one; the others show the same tasks at the same time. That is the
    assignment of missions, not this choice. One more, east-6 (20284229), is not traced.
  - **2 returns in `tactical_flank`** east-3: a foe gallops into reach 0.8 s after the drill has turned to another, by 3.5
    degrees.
  - **1 return in `army_asymmetric`** (20284225, company 5), which has lost a wing.
  - **30 stretches of `coop` west-3**, one in each battle. It faces two foes once: first the one whose corner is in reach,
    then a nearer one who walks up. It does not go back. To face the second at once, it would have to face the one on the
    flank later than today. Two more stretches hold, one each in `tactical_flank` and `spar_bearers`.
  - **2 stretches in reserve and 17 on the march**, two more on the march than today: the echelon of
    `army_center_breakthrough`, lone riders of `spar_bearers`, legs of a flank march.
- **Two foes who both stand near, 45 degrees apart:** in 12 of 126 staged places (today 45) the company goes at one, walks
  nearer to the other by that and turns to him, 6 s later in 4 of them and 12 to 21 s later in 8. In 3 of the 12 it goes
  back once more. At 90 degrees and more it happens in none. It has moved, so this is no turning on the spot.
- **One ahead who leaves or arrives and then holds:** the company still changes as often as today (66 of 126 and 39 of
  126). Something did change there.
- **Two foes exactly equally far** may be exchanged once. The first test leaves such pairs out of its second half.
- **For the owner (feel):** should a company turn to the first foe in reach, as today and here, or wait for the nearer
  one ahead? Recommended: leave it.
- **A foe who leaves is followed for longer.** `hold_release_m` and `wheel_threat_exit_m` can be lowered if that looks
  wrong. Nothing is proposed now.
- **Not played:** a handover between player and commander in the middle of such a stretch.
- **For the backlog:** the changing missions of a reserve above; the echelon of `army_center_breakthrough`, sent at a foe
  80 m away and back to reinforcing a few seconds later.
- **Record:** a decision that joins D-RBO3HAGVEEIUFIWW and D-BAJ73I22QFXZ6AM7: take up by what is near now, let go by
  what turning cannot change, change only to one nearer to the place, and wait only for one about to arrive. The refs of
  the second gain `ai.pmr#within_release`.

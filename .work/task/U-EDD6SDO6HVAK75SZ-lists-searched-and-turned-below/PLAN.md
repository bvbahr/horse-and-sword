# Plan

Each step leaves `mise run check` green and is one commit or a few. All product code is in `campaign_client/`; nothing in `client/`, `core/` or `content/` changes. Tests stand in `lists_test.pmr` and use its `Stage`, unless another file is named. A name with `test_` is a new test, and the words after it say what it would catch.

The check builds with `--deny-warnings`: an unused function or parameter fails, so each step brings what uses it.

## Steps

- [x] **1. The buttons below** (`panels.pmr`, `lists_test.pmr`)
  - Take the line of the pages out of `open_page` into a function of its own with `is_below`, and have `long_list` call it again after the rows when there is more than a page. `turn_button` gets `is_below = false`; give the lower set another name for `Id.indexed`, since an id may stand only once in a frame.
  - `shared_scroll`, `scroll_area`, `open_at` as in DESIGN, section 1. `BuiltFrame.build` calls `open_at` for `lists.turned`, after `end_frame`, when `box_of` holds this frame's boxes. The head of a list is its line of pages in this step, and its field from step 3 on: give it the id `search_field(section)` now. The comment on `own_scroll` is no longer true: it gives the reason for both kinds of area from now on.
  - `test_a_page_is_turned_from_below_as_from_above`: 60 towns, the list of goals of `test_a_long_list_is_built_a_page_at_a_time` pressed on the lower set, the area scrolled to its end before each press (`set_scroll` with a value far too large). Same pages and rows as from above; the lower set lies under the last row and the upper over the first, on the short last page too. The scroll is 0 after each goal that leads to another page. The third and the sixth goal press a button that is disabled: they leave page and scroll as they are. Catches a set that is wired to other goals, and a view that stays at the end.
  - `test_a_turned_page_begins_in_view_wherever_it_scrolls`: one list for each kind of area: the settlements (their own), the debts under some pins (the ledger), the goods of a town (the town's, shared), the table of the goods in the help (the help page's). Each with three pages, of which the first two are higher than the area; a land with 60 goods does for the last two. For each: the area scrolled to where the lower set is in view, and first that `scroll_of` it is not 0. Turned from below, the scroll has changed, the head lies within the area, and the lower set does not. Turned from above with the head in view, the scroll is what it was, but 0 where the area is its own. Catches an area that is named wrongly, a jump to the top of the ledger, and a view left at the end.
  - `test_a_list_of_about_a_page` also asks for the lower set: none up to 25, both at 26.

- [x] **2. A second press** (`palette.pmr`, `panels.pmr`, `main.pmr`, `lists_test.pmr`)
  - `TurnWait`, `CampaignUiState.turn_wait`, `press_held_back`, `now_s`, `let_through`. `PageTurn` gets the id of the button; `build` starts the wait for a turned page, at the pointer and at `ui_state.now_s`, and ends it when `lists.rows` of its list is 0. The rule of `let_through`, in this order:
    1. `now_s` is noted in `ui_state`. The wait is over when `now_s - since_s` is more than 0.30, or with `pointer.cancel`;
    2. on `pointer.pressed`: `press_held_back` is whether there is a wait, the place is within its 12 units, and its button is not under the pointer. If held back, `since_s` is `now_s`;
    3. if `press_held_back`: the pointer with `down` and `pressed` false, else as it is;
    4. if the button is up (`not pointer.down`): `press_held_back` is false from the next frame on. That also ends a click that went down and up within a frame.
  - Whether something of a list is under the pointer is a function of its own, since `field_at` asks the same in step 4: the box of the id holds the point, and so does the box of `scroll_area(section)`, which cuts it off.
  - 0.30 s and 12 units become constants in `palette.pmr`, and the double click on the map in `main.pmr` uses them too.
  - `main.pmr`: `let_through` where `pointer` is made, with `elapsed_s`.
  - `Stage` gets a clock that goes on by a sixtieth of a second with each `show`, which passes its pointer through `let_through` as the loop does. The tests below keep the mouse at its real place in every frame: `POINTER_NONE` between two presses would hide what they are about.
  - `test_a_second_press_does_not_pay`: 60 debts that can be paid, turned from below, and pressed and let go three times more at the same place, 0.15 s apart: no action, and still one page on. First, to show that a `Pay` lies under the mouse: with `turn_wait` set to none by the test, the same press gives the action.
  - `test_a_press_after_the_wait_counts`: the same, but the mouse lies still for 0.35 s: one `PayObligation`. The same with one single frame that comes 0.5 s late. And one at once, 20 units to the side on the same `Pay`: it counts. Catches a guard that does not end, and a time that is counted in frames.
  - `test_quick_presses_turn_page_after_page`: 100 towns, the upper `>` pressed three times without moving the mouse: page 3. Catches a guard that is too strict.
  - `test_a_press_that_is_held_back_stays_so`: down at the place, held for 0.5 s, moved with the button down onto another `Pay` and then onto the upper `>`, up there: no action, no page. The next press counts. Then the same with `cancel` in one of the frames. Catches a slide that becomes a press of its own.
  - `test_a_click_within_a_frame_is_held_back`: `pressed` and not `down` at the place: no action. One 20 units to the side right after it counts.
  - `test_the_wait_ends_with_its_list`: turned, then in the next frame another panel, or `cancel`: `turn_wait` is none, and a press at the same place gets through.

- [x] **3. The search in every list** (`search.pmr`, `search_test.pmr`, `palette.pmr`, `panels.pmr`, `main.pmr`, `lists_test.pmr`, `picture_test.pmr`)
  - `search.pmr` as in DESIGN, section 4. `palette.pmr` imports it, so it must not import `palette.pmr`.
  - `CampaignUiState.searches`, `typing_in`, `begin_list`, `meet`. `begin_list` sets page 0 and no text, and makes `typing_in` and `turn_wait` none where they name that list. `come_to` calls it for `OF_THE_TOWN`, `SetHelpTopic` in `main.pmr` for the lines and the table, `meet` for a new `OF_A_FIGHT`: `FightOurs`, `FightTheirs`, `FightCasualties`, `FightSpoils`.
  - `meet` takes over `last_encounter_id` and `fixture_exported` from `main.pmr`, which calls it beside `come_to` with the id of the active encounter, else `aftermath.encounter_id` while `aftermath.active`, else -1.
  - `Lists` gets `searches`, `totals` (-1 until searched), `found`, `cleared` (the list whose `X` was pressed, if any), and `typed_in`, none at the start of each frame. A field that is built and is `ui_state.typing_in` sets `typed_in`. `build` writes `searches` and `typed_in` back as it does `pages`, and empties the text of `cleared` and opens it at page 0. `X` does not go through `turned`, so it starts no wait.
  - The field: built by `open_page`, over the line of the pages, by an ordinary function. `long_list` and `search` are written out at each of their 24 calls, so keep both short.
    - It takes no press but that on `X`: who types is settled by `typing::take` in step 4. Until then the tests set `typing_in`.
    - Text and `X` in the box with the id `search_field(section)`: width `grow_max(360)`, fixed height. The text in a box that clips sideways and has no id, or the layout keeps a scroll for it.
    - Copy the text into `scratch` before it goes to `ui.text`. The commands outlive `Lists`, and `as_str` shares its bytes.
  - Search in every caller of `long_list`, by the titles in DESIGN's table. Rows are then looked up by the thing: `things[row]`. What to mind:
    - The four lists of the reference, the three of the help and nothing else show every row: `every(count, …)`. Their ids, `SetHelpTopic` and `is_open` go by the thing, not by `row`.
    - Stripes go by `row`.
    - `if not rights.is_empty()` and `if not spoils.is_empty()` ask before the search. Asked after it, the field would vanish at the first text without a match.
    - Events: `truncate` the entries to `told` before the search, or it finds lines that the list does not show.
    - Recruits: the things are places in `recruit_pools`, and troops of the company places in `stacks`.
    - `crossing_title`, `right_title`, `account_subject`: taken out of their rows, and used by both.
    - Rights and debts are reversed before the search, so that the newest still comes first.
  - `search_test.pmr`:
    - `test_letters_are_added_whole_or_not_at_all`: up to `MOST_BYTES`, with a letter of two and one of three bytes across the end.
    - `test_the_last_letter_is_taken_away_whole`: one, two, three and four bytes, and none left.
    - `test_a_title_is_found_whatever_the_case`: start, middle, end, a space in the text, signs taken as they are, no match for `é`, and everything for no text.
  - `lists_test.pmr`:
    - `test_every_list_can_be_searched`: a table with each `Section` on a pack's scenes: how its panel is opened, a text, and how many match by a count of the test's own. For each: the rows that are built, `n of m`, and the field, which lies within the box of `scroll_area(section)`. Then a text that nothing holds: no row, `0 of m`, the field still there. The test goes through `#enum_count(Section)`, so a list that is not in the table fails. Catches a list with the wrong title or the wrong area, a wrong index after the search, and the two `is_empty` traps.
    - `test_a_search_goes_over_all_pages`: 120 towns, `Town 0` to `Town 119`, and `1` typed: 39 match, and most do not lie side by side. The test makes its own list of the numbers that hold a `1`. The first page has the first 25 of them from top to bottom, up to 105, the second the other 14; the line says `1-25 of 39` and then `26-39 of 39`. With the text cleared, all 120 are back on five pages.
    - `test_a_button_in_a_searched_list_means_its_own_row`: `Focus` in the second row of a searched reference, `Pay` in a searched ledger, a searched help topic: the action names the thing that is shown. Catches an index of the row used as a thing.
    - `test_a_search_finds_nothing_that_is_not_shown`: an account that is suspected, one of an event that was not told, one with private terms: the public act, the event and the terms find nothing; what the row says does. A 51st event is not found.
    - `test_a_field_stays_while_it_is_used`: 26 debts, a text, debts paid down to 10: the field is there. Text cleared but typed in: there. Typing ended: gone, and no buttons.
    - `test_x_clears_and_turns_nothing`: `X` on page 1 of a searched list: no text, page 0, `turn_wait` none, and a second press at the same place right away gets through.
    - `test_typing_ends_with_its_panel`: panel closed, another tab, an encounter, an aftermath, a battle: `typing_in` is none after one frame and the text is kept.
    - `test_the_lists_of_a_town_begin_anew_with_the_town` also holds the texts to what it holds the pages to. And with the same tab open before and after, the typing ends.
    - `test_the_lists_of_a_fight_begin_anew_with_the_fight`: page and text of the four lists, and typing in one of them. The same number again, and the fight's own aftermath: kept. Another number with the same panel open; an aftermath with no encounter before it; none: page 0, no text, nobody types. Catches a search for one enemy's troops that hides another's.
    - `test_a_list_of_about_a_page` also asks for the field: none up to 25 things without a text, one at 26.
    - `Stage.open` clears the texts with the pages.
  - `picture_test.pmr`:
    - `some_text` keeps a stack of clips, as `client/ui/draw.pmr` does: `ScissorEnd` brings back the one before, not the whole view. The field is the first clip within another, and without this the test would press buttons that nobody sees.
    - The dice give each list a text now and then, short enough to match something. The test draws a panel from the host's world and from what a seat was told and wants one picture, so it catches a search that goes by what the seat was not told. Want pictures of both, a searched list with rows and one without, as the test does for its other cases.

- [x] **4. The keys** (`typing.pmr`, `typing_test.pmr`, `palette.pmr`, `panels.pmr`, `main.pmr`, `lists_test.pmr`)
  - `typing.pmr`, `field_at` and `keys_steer` as in DESIGN, sections 2 and 3. `typing.pmr` imports `panels.pmr`, never the other way round.
    - The press: `peep_events` with `PEEKEVENT` over `EVENT_MOUSE_BUTTON_DOWN` alone, into a small fixed array. It leaves the events in the queue.
    - What is dropped: `flush_events(EVENT_KEY_DOWN, EVENT_TEXT_INPUT)`. What is typed: the same range, one event at a time with `GETEVENT`. The poll reads neither of the two other kinds in that range.
    - `Str.from_cstr` on `sdl3::text_text` needs no memory: the bytes are good until the next pump and `add` copies them.
    - A changed text calls `panels::open_at(…, 0)` for its list.
    - `take` and `stop` start or stop SDL's text input at their end, when it does not follow `typing_in` already.
  - In `main.pmr`, in place of `scroll::poll`: `scroll::take`; then `typing::take`, or `typing::stop` when `cnet::mirror_to_show` gives none or `panels::battle_mode_active`; then `sdl3::poll(&mut window)`. Size and scale are read before that. With `--frames` or in the smoke run neither of the two is called.
  - The block of the keys that are held asks `ui_state.keys_steer(combat_modal)`.
  - `typing_test.pmr`, in the manner of `client/scroll_test.pmr`, with events put into SDL's queue and two fields laid out by hand, each in its area. In an event, `raw[3]` holds a key's scancode and keycode in its low and high half, or a text's pointer, or a button's number in its lowest byte.
    - `test_letters_and_keys_are_taken_in_their_order`: letters, Backspace twice as a held key repeats it, letters.
    - `test_the_keys_of_a_round_with_a_press_are_nobodys`: a key and a letter before the press and after it, all in one `take_keys`. With the mouse on a field; then on the other; then elsewhere: `typing_in` is the one, the other, none; no text has changed, and the poll finds the press and no key. A letter in the next round goes to the field, and after the press elsewhere a key to the poll. A press of the right button begins and ends nothing, and letters beside it are taken. Catches a key that slips to the game beside a press, and typing that hangs on.
    - `test_a_field_that_is_cut_off_is_not_pressed`: its box partly outside its area: a press on that part begins nothing.
    - `test_no_key_is_left_for_the_game`: while typing, every key of the block in `main.pmr` but Escape, which ends the typing and has its own test. `sdl3::poll` then finds no key.
    - `test_enter_keeps_and_escape_clears`: both end the typing. A key struck after them in the same round reaches neither the field nor the poll, one in the next round the poll.
    - `test_keys_that_are_held_steer_nobody_from_the_press_on`: `keys_steer` is true; a press on the field and one `take_keys`: false, without a frame built in between. A press elsewhere: true. False also with a panel open or a fight.
    - `test_nothing_is_taken_when_nobody_types`: keys, presses of three mouse buttons away from the fields and a quit all reach the poll, and no text changes.
    - `test_what_comes_after_the_mark_waits_together`: after `take_keys` a press, a key and a quit are queued. `sdl3::poll(&mut event)`, which the window's poll is a loop of, ends without any of them. After the next `take_keys`, with the mouse on a field, one round of the poll has the press and the quit, and not the key. Catches an SDL whose mark works otherwise, and a mark that is left over.
    - `test_only_a_changed_text_opens_the_first_page`: Backspace on no text, Enter and an arrow leave the page.
  - `lists_test.pmr`, `test_the_fields_of_a_panel_are_typed_in_by_a_press`: the ledger with two long lists, presses as events with the mouse where the fields are drawn, a frame shown after each, and a letter in the round after that: on one field, on the other, and back, so that neither order of building loses it; on `X`, which clears the text and leaves the field typed in; elsewhere. Catches a field whose box is not where `field_at` looks.

- [x] **5. The bench and the pictures** (`main.pmr`, `panels.pmr`)
  - `bench_seed_ledger_fixture` seeds 40 of each kind, so that each of the four lists has more than a page.
  - Three more panels, set up on the host's world before `catch_up`, whose condition names them, as with the others:
    - `events` (`Opens.Events`, `Section.Events`): 60 lines `Bench Event 1` to `60` go to the seat with `cw::push_chronicle`. A seat is told the newest 50.
    - `encounter` (`Opens.Encounter`, `Section.FightTheirs`): `apply_showcase_scene` with `EncounterStandoff`. Tried on the big map: the encounter comes up.
    - `aftermath` (`Opens.Aftermath`, `Section.FightCasualties`): `win_a_battle` in `panels.pmr`, word for word from `origin/campaign-skills-screens`: casualties of every kind of troops and spoils of every good.
  - The last two come up by themselves, and stay up while nobody resolves or closes them, since the simulation stands still. So no first `MoveToPoint` for them, and a branch of the driver before the one that evades, which does nothing.
  - `--bench-search <text>`: the text in the list of `--bench-panel`, typed in, so that the caret is in the picture. `--bench-finds <n>`: how many things match. `--bench-bottom`: that panel scrolled to its end (`scroll_area`, a value far too large). All are refused without a panel, and `--verify` with a search without `--bench-finds`.
  - After the first frame, and without `--bench-bottom`, the bench opens the list of its panel with `open_at`, so that the parts of the ledger that lie far down are in view. A list without a field stays where it is.
  - `--verify` fails unless the panel's list has rows in every measured frame, where today one is enough: a panel that was closed on the way does not count.
  - `BuiltFrame` hands back `totals` and `found` beside `rows`. With a search, `--verify` also fails unless in every measured frame the list had more than `ROWS_A_PAGE` things, exactly `n` were found, and `typing_in` is that list.
  - The line `config:` names text and number.

- [ ] **6. Proof**: the runs under Verification, on the code as it goes to review. Then an independent review, then the owner's sheet.

## When the two branches meet
`origin/campaign-skills-screens` (at 452e128c) will conflict where both changed the same lines: the casualties, which it moves into a function of their own, the end of `own_scroll`, and the bench's panels in `main.pmr`. Its own callers of `long_list` compile as they are, and stop at the assert in `open_page` until they search. Whoever merges second does this:

- `build_skills`: number the lines (`every(people.len() * of_one, …)`), search them by the name of the skill or weapon (`cells[0]`), and take person and place from the thing, not from `row`. The line that says whose they are has to come when person or half differs from the line shown before, and at the start of a page: after a search, `place == 0` may not be among the rows. The row's id goes by the thing.
- `render_lessons`: search by what stands first in its row.
- `render_casualties`: takes the search of `FightCasualties` with it.
- `shared_scroll`: `LedgerSkills` with the rest of the ledger. `FightLessons` is in `own_scroll` there already.
- `OF_A_FIGHT` in `palette.pmr`: `FightLessons`.
- The table of `test_every_list_can_be_searched`: both sections.
- The bench: one `Opens.Aftermath`, one `win_a_battle` and one branch of the driver, for `aftermath` and its `aftermath:lessons`. Only the latter needs `learn_all_at_once`.
- Tests: skills searched so that a person's first line is left out, and the name still stands over the rest. `FightLessons` joins the lists in `test_the_lists_of_a_fight_begin_anew_with_the_fight`.
- If it is merged before the measurement below, its panels `ledger:skills` and `aftermath:lessons` are measured too.

## Children
None.

## Verification

| Criterion | How it is shown |
|---|---|
| The same buttons below; one page looks as before | Steps 1 and 2; pictures 1, 2 and 7 |
| Every long list can be searched, `n of m`, cleared | `test_every_list_can_be_searched`, `test_a_search_goes_over_all_pages`, `test_a_field_stays_while_it_is_used`; pictures 3 to 6 |
| No key moves or closes anything while typing | `typing_test.pmr`; the run by hand below |
| Nothing is found that is not shown | `test_a_search_finds_nothing_that_is_not_shown`; besides it the search in `picture_test.pmr` |
| The frame on deb19.lan | The measurement below |
| `check`, `run:campaign-smoke`, review | Their output, on the merged code |
| The owner has seen it | A dert sheet with the pictures and the three questions in DESIGN |

**The run by hand.** The tests do not reach the loop in `main.pmr`, nor a real keyboard. L-T3ZMOHZ5BIOQCF2Q tells how a script plays the client on a virtual display through XTEST with ctypes; `xwd` takes the pictures.

The pack is a copy of `content/campaign/vale` with 30 more people in `society.json`: copies of `p_osric`, each with an id and a name (`Guest 1` to `Guest 30`) of its own, no favours, and `mill` as `home_node`. The client is started with `--content <copy> --scene settlement_menu --width 1920 --height 1080`, which puts the company in the Mill with its 32 residents open. That panel leaves the map to the keys, so all of them act there. The first frame can take 20 s.

The scene holds the clock at 1x, which would hide a `3` that slips through. So each start begins with a press on `Hold 1x ON` at the top of the panel, at (502, 38), and `HOLD 1x` is gone from the bar.

1. **Without typing, each by itself.** Tried with today's client on gpc21, and all five work: `d` held for 2 s, and the plates of the towns move to the left; `3`, and the clock runs six times as fast, `>> 6x` is lit and the seat's mark says `S0+`, until `2`; Space, and the bar says paused and its clock stands; Space and `j`, and the ledger opens; `j` and the right arrow held for 3 s, and the company leaves the Mill, whose panel closes. If one does not, the rest proves nothing.
2. **The shortcuts while typing.** Started again. A press on the field of the residents, then `j c n h f z 1 2 3`, Space, F1 and Home, each struck once. The field holds `jcnhfz123 `.
3. **The keys that are held, while typing.** `w a s d q e` and the four arrows, each held for a second.
4. **A press and a key at once.** Escape; then the press on the field and `j` sent together, and `k` half a second later. The field holds `k`, or `jk` when the first two fell into two rounds.
5. Escape: no text, the panel is open. Escape: it is closed.
6. With `setxkbmap de`, the key between T and U gives `z`.

After 2, after 3 and after 4, two pictures 5 s apart are compared with two taken before the typing, by what they say, since the map lives:
- the camera: the plates of Alder, Reed and Hill at the same pixels;
- the company: the Mill's panel open, `HERE` under its plate, and the same posture in the bar;
- the clock: it ran between the two pictures, at the same rate, neither paused nor fast; `>> 6x` is not lit, and the seat's mark says `S0`;
- the panels: none but the Mill's.

*Disproved by:* any difference in one of these four, a letter that is missing in the field in 2, or no `k` in 4. In 3 the text is full after a while, since a key that is held repeats.

**The measurement.** On `agent1@deb19.lan`, a release build, under `flock /run/lock/campaign-bench-agent1.lock`, after `waitfor` has seen load1 at most 0.30, with nobody else on processor or card. The big map from `bench-campaign-world export-big-pack <vale> <out> 1000 5000`.

`--bench --verify --frames 300 --width 1920 --height 1080 --content <big pack> --bench-panel <panel> [--bench-seed-ledger] [--bench-search <text> --bench-finds <n>]`

Each of the 18 panels once without a text, those of the ledger seeded: the 15 of today, `events`, `encounter` and `aftermath`. Then, right after its run without, each list that has more than a page on the big map:

| Panel | Text | Found |
|---|---|---|
| `reference:settlements` | `0`: the dearest that still has rows | 181 of 1,000 |
| `reference:people` | `0` | 1,265 of 5,000 |
| `reference:roads` | `0` | 614 of 2,405 |
| `reference:offices` | `0` | 22 of 128 |
| `settlement:residents` | `captain 1` | 11 of 30 |
| `ledger:pins`, `ledger:rights`, `ledger:obligations` (seeded) | `aim 1`, `road 1`, `obligation 1` | 11 each |
| `ledger:accounts` (seeded) | `account` | 27: every third is suspected, and says something else |
| `events` | `event 5` | 10: 50 to 59, as the fifth line is no longer told |

The numbers of the reference are counted in the pack with `jq`, the others follow from the fixtures. A run that finds another number is looked into before anything is measured.

The other lists, those of the encounter and the aftermath among them, have no field on the big map: it has 8 goods, 5 kinds of troops, 2 bands and 9 help topics, at most 6 roads at a town, and at most one bargain in a town.

*Disproved by:* `frame_cpu_ms` over 8.0 at p99 or over 12.0 at most in any run, or a run that `--verify` refuses. The choice of no cache is disproved by `ui_build_ms` at p99 more than 0.5 ms higher with a text than without: then match only when the text or the list has changed. A run that another program disturbed is thrown away before its numbers are read, and not after. Log to the shelf `campaign-spike/evidence/`.

**Pictures for the owner**, 1920x1080, each beside the same panel at c118b658. Tried on gpc21 without the last two options:

`xvfb-run -a -s "-screen 0 1920x1080x24" <client> --bench --bench-warmup 3 --frames 2 --screenshot <file> <size, pack and panel as above> [--bench-search <text>] [--bench-bottom]`

1. `reference:people`: the field, and the buttons above.
2. `reference:people` with `--bench-bottom`: the buttons below.
3. `reference:people`, `captain 49`: 111 of 5000.
4. `reference:people`, `zz`: no match.
5. `settlement:residents`, `captain 1`: the narrow panel.
6. `ledger:accounts` with `--bench-seed-ledger`, `account`: one list of several, scrolled to its field.
7. `settlement:crossings`: a list of one page, as before.

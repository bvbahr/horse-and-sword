# Plan

Each step leaves `mise run check` green and is one commit or a few. All product code is in `campaign_client/`; nothing in `client/`, `core/` or `content/` changes. Tests stand in `lists_test.pmr` and use its `Stage`, unless another file is named. A name with `test_` is a new test, and the words after it say what it would catch.

`mise-tasks/check/tests` runs `pomar test campaign_client --deny-warnings`: an unused function or parameter fails, so each step brings what uses it.

## Steps

- [ ] **1. The buttons below** (`panels.pmr`, `lists_test.pmr`)
  - Take the line of the pages out of `open_page` into a function of its own with `is_below`, and have `long_list` call it again after the rows when there is more than a page. `turn_button` gets `is_below = false`; give the lower set another name for `Id.indexed`, since an id may stand only once in a frame.
  - `shared_scroll`, `scroll_area`, `open_at` as in DESIGN, section 1. `BuiltFrame.build` calls `open_at` for `lists.turned`, after `end_frame`, when `box_of` holds this frame's boxes. The head of a list is its line of pages in this step, and its field from step 3 on: give it the id `search_field(section)` now, so that `open_at` does not change later. Put the reason for the two kinds of area where `own_scroll` has it today, whose comment is no longer true.
  - `test_a_page_is_turned_from_below_as_from_above`: 60 towns, the list of goals of `test_a_long_list_is_built_a_page_at_a_time` pressed on the lower set, the area scrolled to its end before each press (`set_scroll` with a value far too large). Same pages and rows as from above; scroll 0 after each; the lower set lies under the last row and the upper over the first, on the short last page too. Catches a set that is wired to other goals, and a view that stays at the end.
  - `test_a_part_of_the_ledger_is_turned_from_below`: 60 debts, among the other parts. Turned from below, the head of the list is at the top of the view; turned from above with the head in view, the scroll is what it was. Catches a jump to the top of the ledger, and a view left at the end.
  - `test_every_list_has_an_area_to_scroll_in`: `scroll_area` of each `Section` is not `ID_NONE`. Catches a new list that nobody gave one.
  - `test_a_list_of_about_a_page` also asks for the lower set: none up to 25, both at 26.

- [ ] **2. A second press** (`palette.pmr`, `panels.pmr`, `main.pmr`, `lists_test.pmr`)
  - `TurnPress`, `CampaignUiState.last_turn`, `held_back`, `BuiltFrame.pointer`. `PageTurn` gets the id of the button. The rule, in this order:
    1. no `last_turn`: the pointer as it is;
    2. the pointer is more than 12 units from the place, or the wheel turns, and the button is up or went down in this very frame: forget the turn, the pointer as it is;
    3. `box_of(last_turn.button)` holds the pointer: the pointer as it is;
    4. else the pointer with `down` and `pressed` false.
  - `Ui.begin` and all that `build` hands a pointer to get the held-back one. In `main.pmr` the press on the map reads `built.pointer.pressed`; nothing else there changes.
  - `test_a_second_press_does_not_pay`: 60 debts that can be paid, turned from below, and pressed and let go twice more at the same place: no action, and still one page on. Then the mouse moves 20 units onto `Pay` and presses: one `PayObligation`. First show that the press would have paid: with `last_turn` set to none by the test, the same press gives the action. Without that, the test passes on a list where nothing lies under the mouse.
  - `test_quick_presses_turn_page_after_page`: 100 towns, the upper `>` pressed three times without moving the mouse: page 3. Catches a guard that is too strict.
  - `test_a_press_that_slides_off_does_nothing`: down at the place, moved 20 units with the button down, up on `Pay`: no action.
  - `test_the_wheel_ends_the_wait`: turned, one step of the wheel, a press on what is now under the mouse counts.

- [ ] **3. The search in every list** (`search.pmr`, `search_test.pmr`, `palette.pmr`, `panels.pmr`, `main.pmr`, `lists_test.pmr`, `picture_test.pmr`)
  - `search.pmr` as in DESIGN, section 4. `palette.pmr` imports it, so it must not import `palette.pmr`.
  - `CampaignUiState.searches`, `typing_in`, `begin_list`. `come_to` and `SetHelpTopic` in `main.pmr` call `begin_list`.
  - `Lists` gets `searches`, `totals` (-1 until searched), `was_typed_in` and `typed_in` (none at the start of each frame). `build` writes `searches` and `typed_in` back as it does `pages`.
  - The field: built by `open_page`, over the line of the pages, by an ordinary function. `long_list` and `search` are written out at each of their 24 calls, so keep both short.
    - Typed in is: when `ui.pointer.pressed`, whether the field is hovered; else whether it was before. `hovered` also counts what lies in the field, so a press on `X` begins the typing too.
    - `X` empties the text and turns to page 0 by `lists.turned`, with its own id as the button.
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
    - `test_every_list_can_be_searched`: a table with each `Section` on a pack's scenes: how its panel is opened, a text, and how many match by a count of the test's own. For each: the rows that are built, `n of m`, and the field. Then a text that nothing holds: no row, `0 of m`, the field still there. The test goes through `#enum_count(Section)`, so a list that is not in the table fails. Catches a list with the wrong title, a wrong index after the search, and the two `is_empty` traps.
    - `test_a_search_goes_over_all_pages`: 60 towns, `1` typed: the towns on both pages, in the order of the list, and all 60 after the text is cleared.
    - `test_a_button_in_a_searched_list_means_its_own_row`: `Focus` in the second row of a searched reference, `Pay` in a searched ledger, a searched help topic: the action names the thing that is shown. Catches an index of the row used as a thing.
    - `test_a_search_finds_nothing_that_is_not_shown`: an account that is suspected, one of an event that was not told, one with private terms: the public act, the event and the terms find nothing; what the row says does. A 51st event is not found.
    - `test_a_field_stays_while_it_is_used`: 26 debts, a text, debts paid down to 10: the field is there. Text cleared but typed in: there. Typing ended: gone, and no buttons.
    - `test_typing_begins_and_ends_with_the_mouse`: on the field; on `X`; elsewhere; from one field of the ledger to another, up and down the panel, so that neither order of building loses it.
    - `test_typing_ends_with_its_panel`: panel closed, another tab, another town, an encounter, an aftermath, a battle: `typing_in` is none after one frame and the text is kept, but for the town.
    - `test_the_lists_of_a_town_begin_anew_with_the_town` also holds the texts to what it holds the pages to.
    - `Stage.open` clears the texts with the pages.
  - `picture_test.pmr`: the dice give each list a text now and then, short enough to match something. This test draws the same panel from the host's world and from what a seat was told, and wants one picture. So it catches a search that goes by what the seat was not told. Count the pictures with a searched list that has rows and one that has none, and want both, as the test does for its other cases.

- [ ] **4. The keys** (`typing.pmr`, `typing_test.pmr`, `main.pmr`)
  - `typing.pmr` as in DESIGN, sections 2 and 3. `Str.from_cstr` on `sdl3::text_text` needs no memory: the bytes are good until the next pump and `add` copies them.
  - In `main.pmr`, right before `scroll::poll`: end the typing when `cnet::mirror_to_show` gives none or `panels::battle_mode_active`; then `typing::take`; for the list it names, `panels::open_at(…, 0)`.
  - The block of the keys that are held asks also for `ui_state.typing_in == none`.
  - `typing_test.pmr`, in the manner of `client/scroll_test.pmr`, with key and text events pushed into SDL's queue (a key's scancode and keycode are the low and high half of `raw[3]`, a text's pointer is `raw[3]`):
    - `test_letters_and_keys_are_taken_in_their_order`: letters, Backspace twice as a held key repeats it, letters.
    - `test_no_key_is_left_for_the_game`: while typing, every key of the block in `main.pmr` is pushed, and `sdl3::poll` then finds no key. A press of the mouse pushed among them is still there.
    - `test_a_key_after_the_take_waits_for_the_next`: a key and its letter pushed after `take_keys`: the poll ends without them, and the next `take_keys` has the letter. Catches an SDL whose mark works otherwise.
    - `test_enter_keeps_and_escape_clears`: both end the typing, and a key struck after them in the same frame is left to the poll.
    - `test_nothing_is_taken_when_nobody_types`: the same keys all reach the poll.
    - `test_only_a_changed_text_is_told`: Backspace on no text, Enter and an arrow give none.

- [ ] **5. The bench and the pictures** (`main.pmr`)
  - `--bench-search <text>`: the text in the list of `--bench-panel`, typed in, so that the caret is in the picture. `--bench-bottom`: that panel scrolled to its end (`scroll_area`, a value far too large). Both are refused without a panel, as `--bench-seed-ledger` is without `--bench`.
  - The line `config:` names the text.

- [ ] **6. Proof**: the runs under Verification, on the code as it goes to review. Then an independent review, then the owner's sheet.

## When the two branches meet
`origin/campaign-skills-screens` (at 452e128c) merges without a conflict before this work. After it, expect some where both changed the same lines: the casualties, which it moves into a function of their own, the end of `own_scroll`, and the opening of the bench's panels in `main.pmr`. Its own callers of `long_list` compile as they are, and stop at the assert in `open_page` until they search. Whoever merges second does this, in `panels.pmr`:

- `build_skills`: number the lines (`every(people.len() * of_one, …)`), search them by the name of the skill or weapon (`cells[0]`), and take person and place from the thing, not from `row`. The line that says whose they are has to come when person or half differs from the line shown before, and at the start of a page: after a search, `place == 0` may not be among the rows. The row's id goes by the thing.
- `render_lessons`: search by what stands first in its row.
- `render_casualties`: takes the search of `FightCasualties` with it.
- `shared_scroll`: `LedgerSkills` with the rest of the ledger. `FightLessons` is in `own_scroll` there already.
- The table of `test_every_list_can_be_searched`: both sections.

The tests name each of these but the line over the skills. That one wants a test of its own: skills searched so that a person's first line is left out, and the name still stands over the rest.

That branch also brings two panels for the bench, `ledger:skills` and `aftermath:lessons`. If it is merged before the measurement below, they are measured too.

## Children
None.

## Verification

| Criterion | How it is shown |
|---|---|
| The same buttons below; one page looks as before | Steps 1 and 2; pictures 1, 2 and 7 |
| Every long list can be searched, `n of m`, cleared | `test_every_list_can_be_searched`, `test_a_search_goes_over_all_pages`, `test_a_field_stays_while_it_is_used`; pictures 3 to 6 |
| No key moves or closes anything while typing | `typing_test.pmr`; the run by hand below |
| Nothing is found that is not shown | `test_a_search_finds_nothing_that_is_not_shown`; the search in `picture_test.pmr` |
| The frame on deb19.lan | The measurement below |
| `check`, `run:campaign-smoke`, review | Their output, on the merged code |
| The owner has seen it | A dert sheet with the pictures and the three questions in DESIGN |

**The run by hand.** The tests do not reach the loop in `main.pmr`, nor a real keyboard. L-T3ZMOHZ5BIOQCF2Q tells how a script plays the client on a virtual display through XTEST with ctypes; `xwd` takes the pictures. Script and pictures stay in scratch. With the big map, stood in a town with its panel open:
1. Without typing: `d` held, Space, `j`. The company marches, the clock stops, the ledger opens. If one does not, the keys do not arrive and the rest proves nothing.
2. A press on the field of a list, then `j c n h f z 1 2 3`, Space, `w a s d q e` each held for half a second, F1, Home, the arrows. The letters stand in the field; company, camera, clock and panel are as they were.
3. Escape: no text, the panel is open. Escape: it is closed.
4. With `setxkbmap de`, the key between T and U gives `z`.

*Disproved by:* any difference in the second part between the picture before and the one after, but for the field and its list.

**The measurement.** On `agent1@deb19.lan`, a release build, under `flock /run/lock/campaign-bench-agent1.lock`, after `waitfor` has seen load1 at most 0.30, with nobody else on processor or card. The big map from `bench-campaign-world export-big-pack <vale> <out> 1000 5000`. For each of the 15 panels, once without a text and once with it, one after the other:

`--bench --verify --frames 300 --width 1920 --height 1080 --content <big pack> --bench-panel <panel> [--bench-seed-ledger] [--bench-search <text>]`

| Panel | Text |
|---|---|
| `reference:settlements`, `:people`, `:roads`, `:offices` | `0`: the dearest that still has rows |
| `help:goods`, `settlement:market`, `settlement:recruit`, `ledger:treasury` | `a` |
| `ledger:accounts`, `ledger:obligations`, `ledger:pins` (seeded) | `bench` |
| `ledger:rights` (seeded), `settlement:crossings` | `road` |
| `settlement:residents` | `captain` |
| `settlement:offers` | `haul` |

*Disproved by:* `frame_cpu_ms` over 8.0 at p99 or over 12.0 at most in any run, or a run that `--verify` refuses. The choice of no cache is disproved by `ui_build_ms` at p99 more than 0.5 ms higher with a text than without: then match only when the text or the list has changed. A run that another program disturbed is thrown away before its numbers are read, and not after. Log to the shelf `campaign-spike/evidence/`.

**Pictures for the owner**, 1920x1080, each beside the same panel at c118b658. Tried at that commit on gpc21, without its last two options:

`xvfb-run -a -s "-screen 0 1920x1080x24" <client> --bench --bench-warmup 3 --frames 2 --width 1920 --height 1080 --content <big pack> --bench-panel <panel> --screenshot <file> [--bench-search <text>] [--bench-bottom]`

1. `reference:people`: the field, and the buttons above.
2. `reference:people` with `--bench-bottom`: the buttons below.
3. `reference:people`, `captain 49`: 111 of 5000.
4. `reference:people`, `zz`: no match.
5. `settlement:residents`, `captain 1`: the narrow panel.
6. `ledger:accounts` with `--bench-seed-ledger`, `report`: one list of several.
7. `settlement:crossings`: a list of one page, as before.

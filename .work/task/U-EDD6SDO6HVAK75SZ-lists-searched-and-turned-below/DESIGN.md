# Design

## Problem
A page of a long list is higher than the panel: 25 people take 1,650 pixels and the panel shows about 800 of them. Who has read to the end of a page has to scroll back up to turn it. And who looks for one of 5,000 people has 200 pages to turn.

Nothing in the campaign takes text yet. Its keys are read as keys that are down, wherever they are read, so a letter typed into a panel would also close it, stop the clock or march the company.

## Approach

### 1. The buttons below
`long_list` draws the line that it has over the rows a second time under them: the same words, the same four buttons, the same function. Both sets write the same `Lists.turned`, so a press on either turns the page alike. The sets differ in the ids of their buttons only:

```
pub fn turn_button(section: pal::Section, turn: Turn, is_below: bool = false) -> layout::Id
```

A new page begins at its top, whichever set turned it. A player who turns from below has read the page to its end and wants the first row of the next. This is one function, called for a turned page and for a changed text:

```
// Opens a list at a page, with the beginning of the list in view.
pub fn open_at(ui_state: *mut pal::CampaignUiState, layout_st: *mut layout::State, section: pal::Section, page: int)
// What a list scrolls in, alone or with others.
pub fn scroll_area(section: pal::Section) -> layout::Id
```

- A list that has its area to itself scrolls to 0, as now (`own_scroll` stays as it is).
- A list that shares its area scrolls until its field (section 4) is at the top of the view, and only if the field was out of view. So a page turned from above, with the field in view, moves nothing, as now. The parts of the ledger, five of the town's lists and the help page's lines and table are of this kind, and `own_scroll` gives them no area today; a second function, `shared_scroll`, names it. `scroll_area` is the one or the other.
- A short last page needs nothing: the layout holds the scroll within the content.

**A second press.** After a turn from below the view jumps, and another row lies under the mouse. Who wants to go three pages on presses three times quickly, and in the ledger and among the bargains the second press would land on `Pay` or `Accept`, which are as wide as the list. Neither can be taken back. So for 0.30 s after a turned page a press within 12 units of the place is for the button that turned it, or for nobody. That is what the map takes for a double click.

```
// palette.pmr: the page that was turned just now, and where
pub struct TurnWait { pub section: Section, pub button: layout::Id, pub x: f32, pub y: f32, pub left_s: f32 }
// in CampaignUiState: turn_wait: ?TurnWait, press_held_back: bool

// panels.pmr: the mouse as the panels and the map are to take it
pub fn let_through(ui_state: *mut pal::CampaignUiState, layout_st: *layout::State, pointer: layout::Pointer, dt_s: f32) -> layout::Pointer
```

`main.pmr` calls it where it makes the pointer, so everything after it takes the same one. Held back means that `down` and `pressed` are false; hovering and the wheel work on.

- It is decided once, when the press begins, and holds until the button is up. So a held-back press that slides onto a button does not press it.
- A press that is held back starts the time anew. So a row of quick presses is covered to its end.
- A press goes through when the button that turned the page still lies under the mouse and in view. So where nothing jumps, quick presses turn page after page. The layout may also move the view by itself, when a short page makes the content shorter; asking where the button is covers that too.
- The wait ends early when the window loses the focus, when the list is no longer built, and when it begins anew (section 5). A press that is being held back stays so until the button is up all the same, or the rest of it would count as a new one.
- `X` in the field turns no page and starts no wait. Nothing that can be pressed comes to lie under it.

### 2. Where the text comes from
SDL's text-input events. They hold what the player's layout, dead keys and input method make of the keys, which no table of ours could. The editing keys come from the key-down events in the same queue, so both are taken in the order they were struck.

| Key | While typing |
|---|---|
| a letter | is added at the end |
| Backspace, also held | takes the last letter away, a whole one also where it has several bytes |
| Enter, either | ends the typing and keeps the text |
| Escape | clears the text and ends the typing; the next Escape closes the panel, as ever |
| any other | nothing |

The caret stays at the end. Moving it, selecting and the clipboard are more code than a search of a few letters is worth, and SDL's text events hold none of them.

SDL makes text only while its text input is on, and that is off until a field has been pressed. So a letter that comes in with the press itself has a key-down and no text. It is taken from the key: SDL's keycode is what the player's layout has on that key, and a printable ASCII one is added as it is. That goes for this one round of the loop only.

### 3. Who has the keyboard
It is settled in the queue, before the game reads a key. Each round of the loop in `main.pmr` does this, in this order:

1. `scroll::take` asks the system for events, once, and takes the wheel's.
2. `typing::take` goes through the presses, keys and letters that are waiting, in their order, and puts SDL's own mark for the end of a poll (`EVENT_POLL_SENTINEL`) behind all that is left.
3. `sdl3::poll` takes what is left, up to the mark. With a mark waiting, SDL does not ask the system again.

```
// campaign_client/typing.pmr
// Gives the keys to the field that is typed in, and leaves the others for the poll.
pub fn take(window: *sdl3::GlWindow, ui_state: *mut pal::CampaignUiState, layout_st: *mut layout::State, width: int, height: int, scale: f32, scratch: *mut mem::Allocator)
// The same without the window, for the tests: UI units for each unit of the window, and whether SDL made text of the keys.
pub fn take_keys(ui_state: *mut pal::CampaignUiState, layout_st: *mut layout::State, units_x: f32, units_y: f32, makes_text: bool, scratch: *mut mem::Allocator)
// Nobody types: there is no panel to type in.
pub fn stop(window: *sdl3::GlWindow, ui_state: *mut pal::CampaignUiState)

// panels.pmr: the list whose field lies at a place, as the last frame drew it
pub fn field_at(layout_st: *layout::State, x: f32, y: f32) -> ?pal::Section

// palette.pmr: whether keys that are held move the company and the camera
pub fn keys_steer(self: *CampaignUiState, is_fighting: bool) -> bool
```

| In the queue | Somebody types | Nobody types |
|---|---|---|
| a press of the left button | the field at its place is typed in from here on, or none; the press stays in the queue | the same |
| a key that goes down | goes to the field | stays in the queue |
| a letter | goes to the field | dropped, as the poll does |
| a press of another button | stays in the queue | the same |
| anything else from `EVENT_KEY_DOWN` to `EVENT_MOUSE_BUTTON_DOWN` | dropped, as the poll does | the same |

So a letter struck before a press goes to the old field, one struck after it to the new one, and after a press elsewhere the keys are the game's again, all within one round. What the field takes never reaches `sdl3::pressed`. The block of the keys needs no change for J, C, N, H, F1, Space, 1, 2, 3, Z, F, Home and Escape, nor for a key that somebody adds later.

- **What stays in the queue** is taken out and put back, since SDL gives events by kind and not by place. The poll does not go by their order.
- **When the typing ends** in the middle of the queue, by Enter or Escape, the keys after it stay. So Escape twice within a round clears the text and closes the panel, as it does slowly.
- **The field that is seen** is what a press means: `field_at` asks for the boxes of the last frame, of the field and of the area that it scrolls in, which cuts it off. Nothing else can lie over a field: of the town's panel, a panel in the middle, an encounter and an aftermath only one is built at a time.
- **Keys that are held** (`sdl3::down`) do not go through the queue. They steer and pan and turn the camera in one place in `main.pmr`, which already asks whether a panel is open. It asks `keys_steer` instead, which asks for the typing as well, and its other branch stops a company that was being steered. The typing was settled earlier in the same round, so a key that is held does nothing from the press on. Alt and Shift stay as they are: they change what the map shows and move nothing.
- **Why the mark.** Without it the poll asks the system again, and drops letters: one that arrives in between would be lost to the text, and its key could stop the clock. The wheel's take would do the same if it came after the mark, and more: the state of the mouse would then be newer than its events, and a button would be down a round before it was pressed. With one question to the system in each round, state and events are of one moment, and what comes later waits whole for the next. So the mark is put also when nobody types.
- **When the mark cannot be put**, with 65,535 events in the queue or no memory left, the poll asks the system once more, as it does today. A key of those microseconds is then the game's. Nothing hangs, so there is no branch for it.

Typing begins with a press on the field and with nothing else. It ends by a press anywhere else, which does there what it always does, by Enter, by Escape, when its list begins anew (section 5), and when the field is no longer there. That last is not a rule of its own: `BuiltFrame.build` starts each frame with nobody typing, and only the field that is typed in, when it is built, says so again. So a closed panel, another tab, an encounter, an aftermath and a battle all end it.

| State | How it looks | Goes to |
|---|---|---|
| No field: at most `ROWS_A_PAGE` things and no text | as before | Idle, when there are more things |
| Idle, no text | iron border, `Search` in dim ink | Typed in, by a press on it. No field, when the things become few |
| Idle, with text | iron border, the text, `X`, `n of m` | Typed in, by a press on it; on `X` too, which also clears the text. Without its text, when the list begins anew |
| Typed in | gold border, the text with a caret, `X` and `n of m` once there is a text | Idle, by a press elsewhere, Enter or Escape. Gone with its panel |

Three cases that this does not cover by itself:
- **No panel is built**: a battle that starts while the window is minimised, or no world to show. The boxes of the last frame then tell of fields that are gone. So `main.pmr` calls `stop` instead of `take` when there is no mirror to show or `battle_mode_active`. A battle takes several rounds of the loop to get ready, so SDL's text input is off before it reads its keys.
- **The window loses the focus**: the typing goes on when it is back. SDL stops and starts its text input itself.
- **Runs without a player** (`--frames`, the smoke run) call neither, as they read no keys.

### 4. Which lists, and what is matched
**Every list has a field while it holds more than `ROWS_A_PAGE` things, has a text, or is typed in.** So a list of one page looks as before, and the search never takes the field away by making the list short.

**A row is matched on its title**: the name that stands first in it, as it is written there. The text is found anywhere in the title, whatever the case, with every sign taken as it is.

| List | Title |
|---|---|
| Settlements, roads, people, offices; goods and spoils; recruits, bands, roster, casualties; residents | the name |
| Troops in the ledger and before a fight | `troop_label` |
| Bargains, pins, obligations | the label |
| Crossings | `Road -> Town` |
| Rights | `Pass \| Road` |
| Accounts | what the row says that was done |
| Events, help lines | the line |
| Help topics; help tables | the title; the first cell |

Where a title is put together, row and search get it from one function, so that they cannot come apart: `crossing_title`, `right_title`, `account_subject`.

**Letters beyond ASCII.** `core/campaign_world/load.pmr#check_ascii` refuses a pack with a name beyond printable ASCII, and the font has no such letters. So today no name can hold one, and `contains_fold_ascii` is the right comparison. A text may hold one: it is kept whole, drawn as `?`, and matches nothing. When loader and font learn more letters, `search::Text.is_in` is the one place to change. A table of accents now would be code that nothing can reach.

**What the player is told.** The search gets the things that the list would show and the words that the row would write, and nothing else. So it cannot find what a mirror left blank, the terms of a bargain that were not told, or what was really done where the company only suspects: the row says what is suspected, and that is what is searched.

```
// campaign_client/search.pmr: knows neither SDL nor the panels
pub let MOST_BYTES = 24
pub struct Text { … }                                  // plain, NO_TEXT is empty
pub fn add(self: *mut Text, typed: Str)                // whole letters, as many as fit
pub fn erase(self: *mut Text)                          // the last letter
pub fn is_empty(self: *Text) -> bool
pub fn as_str(self: *Text) -> Str                      // shares the bytes
pub fn is_in(self: *Text, title: Str) -> bool

// panels.pmr
// Of `things`, those whose title holds what the player typed.
fn search(self: *mut Lists, section: pal::Section, things: Array[int], scratch: *mut mem::Allocator, title_of: #block(thing: int) -> Str) -> Array[int]
// The numbers below `count`: a list that leaves nothing out.
fn every(count: int, scratch: *mut mem::Allocator) -> Array[int]
```

A caller of `long_list` searches first and shows what is left:

```
let pins = mut lists.search(pal::Section.LedgerPins, which(…), mut scratch, { id => world.pins[id].label })
long_list(mut ui, mut lists, mut scratch, pal::Section.LedgerPins, pins.len(), { mut ui, row => … pins[row] … })
```

`long_list` keeps its call. It cannot take the titles itself, since a function takes one block. `search` notes how many things there were, for `n of m`, and `open_page` asserts that it did: a list that forgets the search fails in the first test that opens it, and not as a missing field that nobody notices.

### 5. One text for each list
`CampaignUiState` holds a text for each `Section` beside its page, and is written back with it:

```
pub searches:  [#enum_count(Section)]search::Text
pub typing_in: ?Section
// A list that is to tell of something else begins anew: at its first page, with nothing left out, and nobody types in it.
pub fn begin_list(self: *mut CampaignUiState, section: Section)
// The fight that is open now, before it or after it, or -1.
pub fn meet(self: *mut CampaignUiState, encounter_id: int)
```

The ledger shows five lists at once and the recruiting tab three, so one text for a panel would empty the lists that the player does not mean. A text is kept when the panel closes, like the page: `Focus` closes the panel to show a town on the map, and who comes back wants the next match. The field and `n of m` say that rows are left out.

A list begins anew when it tells of something else, since a text for the one would hide the rows of the other:

- the lists of a town, when the company comes to another (`come_to`);
- the lines and the table of the help, with another topic;
- the lists of a fight (the troops of both sides, the casualties, the spoils), when the fight is another one. `meet` takes the place of the lines in `main.pmr` that notice a new encounter. It is given the number of the active encounter, or else that of the aftermath: so a fight and its own aftermath are one, and an aftermath that comes without an encounter is a new one.

A changed text opens the list at its first page (`open_at`). When rows come and go, the page is held within what is left, as now.

### 6. What is shown
The field has a line of its own over the line of the pages. That line comes and goes with the number of matches, and the field must not move under the hand that types; and the column of the help topics, 294 units, does not hold both.

```
[ captain 49|          X ]  111 of 5000
People 1-25 of 111                                  << < > >>
…
People 1-25 of 111                                  << < > >>
```

- `n of m` counts the matches and the things. The line of the pages counts the matches, as it counts what is listed today.
- No match: `0 of 5000`, and under it `People: 0`, what an empty list says today.
- The caret is a thin bar that does not blink, so that pictures of a frame stay the same.
- The field is of fixed height, so that nothing moves when the text, the `X` or the caret appears. A text that is wider than the field is cut off at its edge.
- Colours, borders and text styles are those of `palette.pmr`. New words: `Search`, `X`, `of`.

### 7. What it costs
Every name is compared in every frame, without a cache. Measured on gpc21 under load, 5,000 names that lie apart in memory, 2,000 frames for each text (ms):

| Text | Found | p50 | p99 | max |
|---|---|---|---|---|
| `z` | 0 | 0.23 | 0.27 | 0.30 |
| `0` | 1,265 | 0.25 | 0.28 | 0.35 |
| `captain 49` | 111 | 0.13 | 0.16 | 0.25 |
| `captain` | 5,000 | 0.09 | 0.11 | 0.15 |

The dearest text is one letter that few names have. The bound was set before the run: 0.5 ms, a fifth of the 2.4 ms that the big map's frame leaves on deb19 (5.6 of 8.0 at p99). deb19 is up to 1.4 times slower than gpc21, which makes 0.4 ms. A list that is not searched pays under 0.05 ms for `every`. Titles that are put together are few: a town's roads, a company's passes and accounts, 50 events.

A cache would have to notice every change of the world that changes a list, and would save a twentieth of the frame.

## Alternatives considered
- **Letters from the keys alone.** Keycodes follow the layout, but not dead keys, the signs behind Shift and AltGr, or an input method. They serve where SDL has no text: for a letter that comes in with the press.
- **SDL's text input on as long as a field is shown.** Every letter would have its text, but an input method would also get the keys that are meant for the game.
- **The field takes the keyboard where it is built,** as a button takes a press. That is after the game has read the keys of the round, so `j` right behind the press opens the ledger. To silence the game for that round would lose the letter instead.
- **Every key asks whether the player types.** A question at each place that reads one, forgotten at the next.
- **Whether the player types as an argument of `sdl3::poll`,** or a poll of our own. The binding ships with the compiler, and the battle uses it.
- **No mark, and the game's keys silent while typing.** The poll drops the letters that arrive between the take and its own question to the system.
- **A field in `client/ui/widgets.pmr`.** Those widgets have a focus that keys move about, which the campaign's panels have not, and nothing in the battle or the menus takes text. When something there does, `search::Text` and `typing.pmr` can move.
- **The search inside `long_list`, by a second block or a function value.** The language allows one block, and a function value cannot reach what the caller holds.
- **A field on every list, always.** A list of three rows needs none, and the owner's lists of one page would look different.
- **Matching all that a row shows.** `Stead 12` would then find everybody whose home it is, which is of use, but `12` would find skills, tolls and prices too, and all of it would have to be written out for every row and not only for those on the page. See the questions.
- **A turn from below leaves the view at the end of the page,** so that the button stays under the mouse and needs no guard. Then who reads has to scroll up after each turn, which is what the owner wants to be rid of.
- **Presses held back until the mouse moves.** Who has read for a minute and presses where the mouse lies means it.
- **Only the four buttons below, without the words.** Another function, to tell less.
- **Clearing all texts when a panel closes.** Loses the search at each `Focus`.

## Risks & open questions
- **`EVENT_POLL_SENTINEL` is SDL's own.** It is public, but its use here is not written down there. Tried against SDL 3.2.10: events that are put back and a mark behind them come out of one poll, and what is queued after the mark comes out of the next. `typing_test.pmr` holds it to that, so an SDL that behaves otherwise fails a test.
- **A letter that comes in with the press is the plain one of its key.** Shift and dead keys do not count for it. The search does not go by case, and the next round has SDL's text.
- **A key that is held when the typing ends counts again as held.** Who ends the typing with W down pans. That is one frame's difference to pressing it then.
- **An input method's unfinished text is not shown in the field.** Its own window shows it. No name can hold such letters today.
- **The other branch.** `campaign-skills-screens` adds two lists. See PLAN, "When the two branches meet".
- For the owner, each with what is built unless they say otherwise:
  - Shall the search of roads, people and offices also go by the town in the row? Built: by the name only.
  - Shall a key begin the typing? Built: a press on the field only. A panel with several lists has no one field for a key to mean.
  - Shall a text stay when the panel closes? Built: it stays.

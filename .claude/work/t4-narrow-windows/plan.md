# T4 plan: Narrow windows

Status: approved 2026-11-24 (decisions 40 to 43: (a), (b), (a), (a)). Written at head c0f0e8b. The Progress list at the end says where the work stands.

## Goal

Mock-ups of the entry page, the guide page, and a board at 1100, 860, and 400 pixels wide, so the owner can choose what the app does in a narrow window. Nothing is built in `core`, `app`, or `ui`.

## The task in my words

- Decision 4 was answered (a): mock three widths. The done criteria under (b) and (c) do not apply.
- Today nothing adapts to the window's width. The sidebar is 260 pixels and the right panel is 320 pixels in Roomy (220 and 280 in Compact). A folded column is a 28-pixel rail. The right panel has a 1-pixel border outside its width, so it takes 321 pixels open and 29 as a rail (found in review, 2026-11-24; the first numbers in this plan were 1 pixel high). The window's minimum is 640 by 400 (`app/tauri.conf.json`).
- The content column today, Roomy, both columns open: 519 pixels at 1100, 279 at 860, 59 at 640. The text is 63 pixels narrower: 24 of padding each side and a 15-pixel scrollbar gutter.
- The UI review's item 27 proposed: the panel shows as its rail below 1100 pixels, the sidebar too below 860, and the saved choice is untouched and returns when the window widens.
- The owner's words on 400: "We should think about what this would look like on a phone if we're going to think about narrow displays."
- The task ends when the owner has seen the mock-ups and chosen. The choice and its reason go to `docs/design.md` section 5. Building it is a later task, which I propose and the owner adds.

## Readings I am using

Say so if one is wrong.

- "At 1100" and "at 860" mean an artboard exactly that wide, drawn in the state the proposal gives that width. So the proposal's thresholds read "1100 and narrower" and "860 and narrower".
- "A board" means the board page (`BoardView`): the canvas with its panel, on Cork, with cards, a note, a picture card, and strings. The Boards list page is not drawn.
- "The guide page" is the cover, the name, and the table of entries. Corrected 2026-11-24: the first version of this plan named a card view; the guide page has none (the card view belongs to the guides list).
- "The entry page" is drawn in Read, with the Relations tab as the panel's content. Edit is drawn once, at 400.
- Density is Roomy in every artboard. Compact only makes the columns narrower, so the same layout holds.
- Artboard heights: 800 pixels, the default window height.
- The automatic fold has a precedent: Edit already folds the panel, and the rail's button opens it for that edit only (`docs/checklist.md`, Entries).

## What is drawn

Depends on decisions 41 and 42. Under the recommended answers:

| Set | Artboards | Count |
|---|---|---|
| Today | The entry page at 1100, 860, and 640, both columns open, as the app draws it now | 3 |
| Proposal, resting | The entry page, the guide page, and a board, each at 1100, 860, and 400 | 9 |
| Proposal, opened | The entry page at 860 with the panel opened from its rail; at 400: the sidebar opened, the entry's panel opened, the board's panel opened, the entry in Edit | 5 |

17 artboards, numbered 1 to 17 on the sheet. The plan first said 18: the guide page's table at 400 is the resting guide artboard, not one more. Each has a one-line caption that says what changed against today.

The proposal, as drawn:

- 1100 and narrower: the right panel (entry page and board page) shows as its rail. Content column: 811 pixels at 1100.
- 860 and narrower: the sidebar shows as its rail too. Content column: 803 pixels at 860, 583 at 640.
- A column opened from its rail while the window is narrow lies over the content and moves nothing. It closes on Escape and on its fold button. A click outside closes it only when nothing is typed in it, the rule a dialog's backdrop follows (`docs/design.md` section 5, Recovery). The saved choice in `config.toml` is not written.
- 400 (decision 41 (b), the desktop window narrowed, as if `minWidth` dropped to 400; not a phone screen): the same rule and nothing new. Both columns are rails, so the content column is 343 pixels. Controls keep their mouse sizes. An opened column covers most of the content. Five small changes are drawn at 400 only, because the page breaks without them: Search in the top bar is an icon button; the entry header's toolbar takes two lines, with the save state between the controls; a floated picture takes the column's width; the guide page's table drops the Updated column; Edit shows the source alone, since two panes would be about 130 pixels each. Each is the agent's proposal and is named in its artboard's caption. The owner's reason: mobile support has not been discussed at length; if it is added, it comes after the app is feature complete.

## Approach

- Static HTML and CSS in `.claude/work/t4-narrow-windows/mockups/` (decision 40 (a)). Changed 2026-11-24: `index.html` is written by `build.py` (run `python -I build.py`), not by hand, because 17 artboards repeat one shell and a change to it should be one edit. The page that is opened is still static.
- `index.html` shows every artboard at its true size, grouped by width, with captions and a Light or Dark control at the top.
- `mock.css` holds the layout of the mock-ups only. Every color, size, and font comes from the app's own `ui/src/app.css`, loaded by relative path, so the tokens are the real ones and cannot drift. Exceptions with fixed colors: the pictures, the push pin, and the dark ink on a photo frame.
- Text and data: the Minecraft guide and the Stone Block entry, as in the walkthrough fixtures and in T5.
- Icons: 20 shapes copied from the UI's icon package (`@lucide/svelte` in `ui/node_modules`) into `icons.json`, drawn as inline SVG.
- Reference for likeness: the screenshots in `tools/walkthrough/run/shots-ce8a1cc/` and `shots-cce45e0/` (read as images; the app is not launched), and the scoped styles of the shell's components, copied into `mock.css` so the browser squeezes the columns as the app would.
- No script in the page beyond the scheme control. No network request. `build.py` writes the page; opening it needs no build.

## Files to touch

- `.claude/work/t4-narrow-windows/plan.md` (this file).
- `.claude/work/t4-narrow-windows/mockups/`: `index.html`, `mock.css`, `build.py`, `icons.json` (new).
- `.claude/tasks.md`: T4's status and Notes, decisions 40 to 43, Inbox lines.
- After the owner chooses: `docs/design.md` section 5 (the rule and its reason).
- Nothing in `core/`, `app/`, `ui/`, or `tools/`.

## Done criteria

From T4 in `.claude/tasks.md`, under (a):

1. Mock-ups exist at 1100, 860, and 400 pixels wide of the entry page, the guide page, and a board.
2. The owner has chosen what to build.
3. Nothing is built.

Added by this plan:

4. `docs/design.md` section 5 records the choice and its reason.
5. A follow-up build task is proposed to the owner, not added by the agent.

## Gates

No code changes, so the test gates have nothing new to check. I run them once at wrap-up to confirm the tree is unchanged. The `reviewer` reads the mock-ups against this plan and against `docs/design.md` section 5 before I report the mock-ups as ready.

## Risks

- A mock-up is a drawing. It shows layout, not behavior: no resize, no keyboard, no drag.
- A hand-written copy of the shell can differ from the app in small ways. The screenshots are the check.
- The 400 drawing says nothing about a phone. It shows a mouse-driven window (decision 41 (b)).
- `light-dark()` needs a browser from 2024 or later. Edge on this machine is.

## Guesses

- The mock-up files are committed with the plan, as the other files under `.claude/work/` are.
- I check my own drawings with screenshots from headless Edge. That opens no app window and drives nothing.
- The scheme drawn first is Light. Dark comes from the control at the top of the page.
- A column opened over the content has a shadow (`--e2`) and no backdrop.
- At 400 the rails stay. They take 56 of the 400 pixels.
- The sheet has a System choice beside Light and Dark.
- A drawn title bar sits on each window, inside the 800 pixels.
- The "today" artboards are drawn from the app's styles, not captured. The app was never opened at those widths.
- The board in the drawings is scaled by the app's Fit rule (`fitView` in `ui/src/lib/board.ts`): 97 percent at 1100, 96 at 860, 33 at 400.
- The picture card's caption is drawn dark on its frame in Dark. The app draws it pale today (an Inbox defect); the drawing does not repeat the defect.

## Open questions

Decisions 40 to 43 in `.claude/tasks.md`.

## Progress

- [x] 2026-11-24: read the task, the UI review's item 27, the shell's sizes; plan written.
- [x] 2026-11-24: decisions 40 to 43 answered: (a), (b), (a), (a).
- [x] 2026-11-24: mock-ups drawn, 17 artboards. Checked by the agent in headless Edge screenshots: 1, 3, 6, 10 to 17 in Light or Dark, and the top of the sheet.
- [x] 2026-11-24: `reviewer` read the mock-ups: not approved, three major findings, all fixed the same day. (1) The drawings cut the content off where the app scrolls and keeps a 15-pixel scrollbar gutter; the drawings now use the app's own overflow rules, so pages scroll and the "today" artboards at 860 and 640 show the sideways scrollbar. (2) The breadcrumbs kept the page's name whole; the app shortens every name alike, and the drawings now do. (3) Captions 14 to 16 forgot the other rail: 111, 51, and 51 pixels stay in view, not 140, 80, and 80. Minor findings fixed: widths 1 pixel high (the panel's border); a body table forced to scroll at 400 (removed; it wraps as in the app); Search not named in caption 13; a text "Add" in the picker (the app has a plus); the pictured card on index-card paper (the app uses the photo frame); the Fit scale; "Grey"; the click-outside rule.
- [x] 2026-11-24: `reviewer` re-check: approved with findings. Every earlier finding is closed except one left open by choice: captions 14 to 17 do not repeat the 400-only changes; the heading of the 400 set states them. After the fixes the agent saw artboards 1 to 4, 7, 9, and 11 to 17 in screenshots; 5 and 8 were seen before the fixes only; 6 and 10 were seen before the fixes, and 9 shows the same board after them.
- Not judged by the agent: whether the "today" artboards (1 to 3) match the real window at 1100, 860, and 640. They are computed from the app's styles. The owner can check by resizing the real window.
- [x] 2026-12-02: the owner chose decision 44 (a): the rails at 1100 and 860 as drawn in artboards 4 to 10; the minimum stays 640; the five 400-only changes are not built. `docs/design.md` section 5 has the rule and its reason, marked not built.
- [x] 2026-12-02: wrap-up. Gates: 31 unit, 188 behavior, 184 UI tests, clippy clean, format clean, svelte-check clean. `reviewer` read the wrap-up diff: approved with findings, one major (the proposal named only the rail's button as an opener) and twelve minor; all are fixed in the design bullet or listed as open questions above, except three questions it asks the owner (decisions 45 to 47 in `.claude/tasks.md`).

## Proposed follow-up task

Proposed to the owner on 2026-12-02. The agent does not add it to `.claude/tasks.md`; an Inbox line points here.

**Narrow windows: build the rails.** UI only; nothing in `core` or `app`.

- Goal: the app follows the "Narrow windows" rule of `docs/design.md` section 5.
- Inputs: that rule; the mock-ups (artboards 4 to 10); T4's Notes in `.claude/tasks.md` (the panel takes 321 pixels open and 29 as a rail; the content column keeps a 15-pixel scrollbar gutter); `App.svelte`, `SidebarFrame.svelte`, `EntryPanel.svelte`, `BoardPanel.svelte`; two Inbox defects that the rule makes a common state: the breadcrumbs start 56 pixels right of the content column with the sidebar folded, and the entry header's controls move when the panel folds.
- Done when:
  - At 1100 pixels wide or narrower the right panel of the entry page and of the board page shows as its rail, whatever the saved choice is. At 860 or narrower the sidebar inside a guide does too.
  - The automatic fold writes nothing to `config.toml`. Widening the window brings both columns back as they were saved.
  - A rail's button in a narrow window opens its column over the content. Nothing moves. Escape or the fold button closes it; a click outside closes it only when nothing is typed in it.
  - The rule that decides the state from the window's width and the saved choices is a pure function with Vitest tests, both thresholds included.
  - Edit's own fold of the panel, and "open for this edit only", still work in a wide and in a narrow window.
  - The notice still stops short of the right panel or its rail.
  - `docs/checklist.md` has lines for all of it; `docs/design.md` no longer says "not built yet".
- Open questions for that task (the second review, 2026-12-02, found the ones marked R):
  - Whether the thresholds are the same in Compact, where the columns are 220 and 280 pixels.
  - Whether a dragged sidebar or a dragged panel (R) moves its threshold.
  - Where keyboard focus goes when an opened column closes.
  - R: what the other openers do in a narrow window. Today each writes the saved choice: Control+F and Add entries on a board, Control+R, and the palette's show or hide commands (`BoardView.svelte`, `App.svelte`). The rule says the saved choice is not written.
  - R: whether the rule covers the sidebar on the guides list and in Settings, which were not drawn.
  - The owner answered decisions 46 and 47 (a) on 2026-12-02: the two questions above are decided in the build task.
  - Whether 1100 is the right threshold for the panel. The owner often runs the app on a 1920 by 1080 monitor in portrait (said 2026-12-02), where every window is 1080 pixels wide or narrower, so the rule always shows the panel as its rail there: content column 791 pixels in Roomy, 499 with the panel open beside it. That monitor runs at 100% display scaling (read from Windows on 2026-12-02), so a maximized window there is 1080 of the app's pixels wide; scaling above 100% would narrow it further. Decision 48, answered (a) on 2026-12-02: 1100 stays for the build, and the owner judges it in the real window on that monitor.
  - R: which wins in a narrow window, the rule or the "keep the panel open while editing" setting.
  - R: where a notice and its Undo sit while a column lies over the content.
  - R: a selected string's controls are in the board panel, which is a rail at 1100 and narrower.
- Out of scope: any change below 640 pixels; the five changes drawn at 400; a phone layout.

"""Writes index.html, the T4 mock-up sheet: 17 drawings of the app in narrow windows.

Run from any folder:  python -I build.py
With --check DIR it also writes each artboard alone into DIR, for screenshots.

The output is static HTML. Colors, sizes, and fonts come from ui/src/app.css; the layout of the
drawings is mock.css. Nothing here is part of the build or the gates.
"""

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ICONS = json.loads((HERE / "icons.json").read_text(encoding="utf-8"))

SIDEBAR = 260  # the grid column; the sidebar's border is inside it
SIDEBAR_RAIL = 28
PANEL = 321  # 320 plus its 1-pixel border, as EntryPanel and BoardPanel size themselves
PANEL_RAIL = 29
PAGE_PAD = 48  # .page: 24 pixels each side
GUTTER = 15  # the scrollbar gutter the content column always reserves
WIN_H = 800
CHROME_H = 32 + 42 + 48  # title bar, top bar, board header


def icon(name, cls=""):
    parts = "".join(
        "<%s %s/>" % (tag, " ".join(f'{k}="{v}"' for k, v in attrs.items()))
        for tag, attrs in ICONS[name]
    )
    return (
        f'<svg class="lucide {cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
        f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{parts}</svg>'
    )


# ---- The shell ----


def topbar(crumbs, side_col, small_search):
    parts = []
    for i, text in enumerate(crumbs):
        if i:
            parts.append('<span class="sep muted">/</span>')
        last = i == len(crumbs) - 1
        parts.append(f'<span class="here">{text}</span>' if last else f"<a>{text}</a>")
    if small_search:
        search = f'<button class="chrome icon-button" title="Search (Ctrl+K)">{icon("search")}</button>'
    else:
        search = (
            f'<button class="search">{icon("search")}<span class="search-label">Search</span>'
            "<kbd>Ctrl+K</kbd></button>"
        )
    return f"""
<header class="topbar" style="--sidebar-col:{side_col}px">
  <nav class="history">
    <button class="chrome icon-button" title="Back">{icon("arrow-left")}</button>
    <button class="chrome icon-button" title="Forward">{icon("arrow-right")}</button>
  </nav>
  <div class="bar">
    <nav class="crumbs">{"".join(parts)}</nav>
    <nav class="tools">{search}<button class="chrome icon-button" title="Settings">{icon("settings")}</button></nav>
  </div>
</header>"""


def line(name, count="", *, chev="", cls="", dot="", chip="", lead=""):
    chev_html = icon(chev, "icon-sm") if chev else lead
    dot_html = f'<span class="tag-dot" style="--dot:var(--tag-{dot})"></span>' if dot else ""
    chip_html = f'<span class="chip status">{chip}</span>' if chip else ""
    count_html = f'<span class="tree-count muted">{count}</span>' if count != "" else ""
    return (
        f'<div class="tree-line {cls}"><span class="tree-chev">{chev_html}</span>{dot_html}'
        f'<span class="tree-name">{name}</span>{chip_html}{count_html}</div>'
    )


ENTRIES = [
    ("Cobblestone Block", "", ["Blocks/Natural"], "2026-11-20 19:02"),
    ("Furnace", "stub", ["Blocks/Crafted"], "2026-11-18 21:40"),
    ("Oak Log", "", ["Blocks/Natural"], "2026-11-21 20:15"),
    ("Oak Planks", "stub", [], "2026-11-18 21:44"),
    ("Overworld", "", [], "2026-11-17 18:30"),
    ("Pickaxe", "", ["Tools"], "2026-11-22 20:51"),
    ("Stone Block", "", ["Blocks/Natural"], "2026-11-23 21:24"),
    ("Stone Bricks", "stub", ["Blocks/Crafted"], "2026-11-18 21:47"),
]


def sidebar(state, page):
    """state: open, rail, or over (opened from its rail, over the content)."""
    rail = (
        '<aside class="sidebar collapsed"><button class="link icon-button" title="Show sidebar">'
        f'{icon("panel-left-open")}</button></aside>'
    )
    if state == "rail":
        return rail
    on_board = page == "board"
    all_cls = "scoped" if on_board else "selected"
    tree = [
        line("All entries", 8, cls=all_cls),
        line("Blocks", 5, chev="chevron-down", dot="green"),
        line("Natural", 3, cls="nested"),
        line("Crafted", 2, cls="nested"),
        line("Tools", 1, dot="blue"),
        line("Untagged", 2),
        line("Boards", 1, chev="chevron-down" if on_board else "chevron-right"),
    ]
    if on_board:
        tree.append(line("Clues", cls="nested selected"))
    tree.append(line("Trash", 0))
    rows = "".join(
        line(title, cls="selected" if page == "entry" and title == "Stone Block" else "", chip=stub)
        for title, stub, _, _ in ENTRIES
    )
    cls = "sidebar over" if state == "over" else "sidebar"
    full = f"""
<aside class="{cls}">
  <div class="head"><input type="search" placeholder="Search this guide">
    <button class="link icon-button" title="Hide sidebar">{icon("panel-left-close")}</button></div>
  <label class="stubs row"><input type="checkbox"> Stubs only</label>
  <div class="regions">
    <div class="region tree"><h2 class="region-head"><span class="label">{icon("chevron-down", "icon-sm")} Tags</span></h2>{"".join(tree)}</div>
    <div class="splitter"></div>
    <div class="region entries"><h2 class="region-head"><span class="label">{icon("chevron-down", "icon-sm")} All entries</span><span class="tree-count">8</span></h2>{rows}</div>
  </div>
  <div class="foot">{line("Tag editor", lead=icon("tags"))}{line("Vocabulary", lead=icon("book-a"))}</div>
</aside>"""
    return rail + full if state == "over" else full


# ---- The entry page ----

STONE = """
<svg class="stone" viewBox="0 0 280 170" role="img" aria-label="A stone block">
  <rect width="280" height="170" fill="#8a8d91"/>
  <g fill="#7a7d81"><rect x="0" y="0" width="70" height="34"/><rect x="140" y="34" width="70" height="34"/>
  <rect x="70" y="68" width="70" height="34"/><rect x="210" y="102" width="70" height="34"/>
  <rect x="0" y="136" width="70" height="34"/></g>
  <g fill="#9a9da1"><rect x="70" y="0" width="35" height="34"/><rect x="210" y="34" width="35" height="34"/>
  <rect x="0" y="68" width="35" height="34"/><rect x="105" y="102" width="70" height="34"/>
  <rect x="175" y="136" width="35" height="34"/></g>
  <g fill="#6c6f73"><rect x="35" y="34" width="35" height="34"/><rect x="175" y="68" width="35" height="34"/>
  <rect x="35" y="102" width="35" height="34"/><rect x="105" y="136" width="35" height="34"/></g>
</svg>"""

TABLE = """<table><thead><tr><th>Tool</th><th>Speed</th><th>Drops</th></tr></thead><tbody>
<tr><td>Hand</td><td>7.5 s</td><td>Nothing</td></tr>
<tr><td>Wooden pickaxe</td><td>1.15 s</td><td>Cobblestone Block</td></tr>
<tr><td>Diamond pickaxe</td><td>0.3 s</td><td>Cobblestone Block</td></tr>
</tbody></table>"""


def entry_body(narrow):
    table = TABLE
    return f"""
<div class="preview {"narrow" if narrow else ""}">
  <figure class="figure">{STONE}<figcaption>Stone on a mountain side.</figcaption></figure>
  <p>Gray stone, the most common block in the <a>Overworld</a>. Mined with a <a>Pickaxe</a> it drops
  a <a>Cobblestone Block</a>; mined by hand it drops nothing.</p>
  <p>Stone makes up most of the ground below the top layers of dirt. It is the base of most early
  builds, and smelting cobblestone in a <a>Furnace</a> turns it back into stone.</p>
  <h2>Obtaining</h2>
  <p>The tool decides the speed and what drops.</p>
  {table}
  <h2>Usage</h2>
  <ul><li>Four stone make four <a>Stone Bricks</a>.</li><li>Stone is needed for a stonecutter.</li>
  <li>A smooth floor that does not burn.</li></ul>
</div>"""


SOURCE = """![Stone on a mountain side.](media/3f2a...9c.webp)

Gray stone, the most common block in the <span class="link">[[Overworld]]</span>. Mined with a <span class="link">[[Pickaxe]]</span> it drops a <span class="link">[[Cobblestone Block]]</span>; mined by hand it drops nothing.

Stone makes up most of the ground below the top layers of dirt. It is the base of most early builds, and smelting cobblestone in a <span class="link">[[Furnace]]</span> turns it back into stone.

<b>## Obtaining</b>

The tool decides the speed and what drops.

| Tool | Speed | Drops |
|---|---:|---|
| Hand | 7.5 s | Nothing |"""


def entry_panel(state):
    rail = (
        '<aside class="panel"><button class="link icon-button rail-button" title="Show panel">'
        f'{icon("panel-right-open")}</button></aside>'
    )
    if state == "rail":
        return rail
    cls = "panel open over" if state == "over" else "panel open"
    full = f"""
<aside class="{cls}">
  <div class="head"><div class="tabs"><button>Contents</button><button aria-selected="true">Relations</button></div>
    <button class="link icon-button" title="Hide panel">{icon("panel-right-close")}</button></div>
  <div class="body">
    <p class="overline">Add relation</p>
    <input class="relation-line" type="text" placeholder="verb, e.g. DROPS">
    <p class="relation-hint"><b>verb</b> <span class="muted">&rsaquo; target &rsaquo; qualifiers</span></p>
    <p class="verb">DROPS</p>
    <p class="relation-row"><a>Cobblestone Block</a> &middot; mined with <a>Pickaxe</a></p>
    <p class="verb">FOUND IN</p>
    <p class="relation-row"><a>Overworld</a></p>
    <p class="verb">USED IN</p>
    <p class="relation-row"><a>Furnace</a></p>
    <p class="relation-row"><a>Stone Bricks</a></p>
    <div class="actions row"><button disabled>Edit qualifiers</button><button class="danger" disabled>Delete</button></div>
    <p class="small muted">Select a line to act on it.</p>
    <label class="row small"><input type="checkbox"> Show external</label>
  </div>
</aside>"""
    return rail + full if state == "over" else full


def entry_main(panel, narrow, mode):
    read = mode == "read"
    saved = "" if read else "Saved"
    head = f"""
<div class="entry-head">
  <h1 class="entry-title">Stone Block</h1>
  <div class="toolbar {"stack" if narrow else ""}">
    <div class="meta row"><span class="chip">Blocks/Natural <button title="Remove">{icon("x", "icon-sm")}</button></span>
      <button class="chip add">{icon("plus", "icon-sm")} Add tag</button></div>
    <div class="controls"><div class="segmented"><button aria-pressed="{str(read).lower()}">Read</button><button aria-pressed="{str(not read).lower()}">Edit</button></div>
      <span class="save-slot muted">{saved}</span>
      <button class="icon-button" title="Images">{icon("images")}</button>
      <button class="icon-button" title="More">{icon("ellipsis")}</button></div>
  </div>
</div>"""
    body = entry_body(narrow) if read else f'<pre class="source">{SOURCE}</pre>'
    return (
        f'<main class="split"><div class="entry"><div class="entry-content"><div class="page">{head}{body}</div></div>'
        f"{entry_panel(panel)}</div></main>"
    )


# ---- The guide page ----

COVER = """
<svg viewBox="0 0 96 144" role="img" aria-label="Cover">
  <rect width="96" height="144" fill="#7cc4f2"/><rect y="84" width="96" height="60" fill="#5d9c3f"/>
  <rect y="100" width="96" height="44" fill="#8a5a33"/><rect x="58" y="40" width="14" height="46" fill="#6b4423"/>
  <rect x="44" y="20" width="42" height="34" fill="#3f7d2c"/>
</svg>"""


def guide_main(narrow):
    rows = []
    for title, stub, tags, updated in ENTRIES:
        chip = f' <span class="chip status">{stub}</span>' if stub else ""
        chips = "".join(f'<span class="chip">{t}</span>' for t in tags)
        date = "" if narrow else f'<td class="date">{updated}</td>'
        rows.append(
            f'<tr><td><a class="title-link">{title}</a>{chip}</td>'
            f'<td><span class="tags">{chips}</span></td>{date}</tr>'
        )
    date_head = "" if narrow else "<th>Updated</th>"
    return f"""
<main><div class="page">
  <div class="page-header guide-head">
    <div class="cover">{COVER}</div>
    <div class="page-titles"><h1>Minecraft</h1><p class="page-subtitle">Survival notes</p></div>
    <div class="page-toolbar"><button class="primary icon-button" title="New entry">{icon("plus")}</button>
      <button class="icon-button" title="More">{icon("ellipsis")}</button></div>
  </div>
  <p class="summary">8 entries</p>
  <table class="entries"><thead><tr><th>Title</th><th>Tags</th>{date_head}</tr></thead><tbody>{"".join(rows)}</tbody></table>
  <p class="hint muted">Up and Down select a row. Enter opens the entry.</p>
</div></main>"""


# ---- The board page ----


def world(scale, selected):
    sel = " selected" if selected else ""
    return f"""
<div class="world" style="transform:translate(-50%,-50%) scale({scale:.3f})">
  <svg class="lines" width="780" height="540">
    <defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto">
      <path d="M0 0 10 5 0 10z" style="fill:var(--edge);stroke:none"/></marker></defs>
    <path d="M675 94V148" style="stroke:var(--edge);stroke-width:1.5" marker-end="url(#arrow)"/>
    <path d="M95 372Q340 300 590 52" style="stroke:var(--string-red)"/>
    <path d="M365 160 485 370" style="stroke:var(--string-green)"/>
    <path d="M102 170 290 370" style="stroke:var(--string-blue)"/>
  </svg>
  <div class="photo" style="left:40px;top:40px;width:124px;height:130px">
    <svg viewBox="0 0 108 84"><rect width="108" height="84" fill="#ffffff"/><ellipse cx="54" cy="42" rx="36" ry="26" fill="#8b4513"/></svg>
    <div class="caption"><b>Oak Log</b></div></div>
  <div class="photo" style="left:300px;top:10px;width:130px;height:150px">
    <svg viewBox="0 0 114 104"><rect width="114" height="104" fill="#ffffff"/><ellipse cx="57" cy="52" rx="40" ry="28" fill="#008b8b"/></svg>
    <div class="caption">Overworld map</div></div>
  <div class="card" style="left:590px;top:30px;width:170px;height:64px"><span class="name">Stone Block</span></div>
  <div class="card" style="left:590px;top:150px;width:170px;height:64px"><span class="name">Cobblestone Block</span></div>
  <div class="note{sel}" style="left:20px;top:370px;width:150px;height:150px;background:var(--note-yellow)"><span class="pin"></span>
    <h3>Yellow</h3>Mine the stone. Find a pickaxe. See Stone Block.</div>
  <div class="note" style="left:215px;top:370px;width:150px;height:150px;background:var(--note-pink)"><h3>Pink</h3>Text and a link to Oak Log.</div>
  <div class="note" style="left:410px;top:370px;width:150px;height:150px;background:var(--note-blue)"><h3>Blue</h3>Text and a link to Oak Log.</div>
  <div class="note" style="left:605px;top:370px;width:150px;height:150px;background:var(--note-green)"><h3>Green</h3>Text and a link to Oak Log.</div>
  <span class="pill" style="left:675px;top:121px">DROPS</span>
  <span class="pill" style="left:341px;top:256px">seen here</span>
  <span class="pill" style="left:196px;top:270px">burns</span>
</div>"""


def board_panel(state):
    rail = (
        '<aside class="panel board"><button class="link icon-button rail-button" title="Show panel">'
        f'{icon("panel-right-open")}</button></aside>'
    )
    if state == "rail":
        return rail
    on_board = {"Cobblestone Block", "Oak Log", "Stone Block"}
    rows = []
    for title, stub, _, _ in ENTRIES:
        chip = f'<span class="chip status">{stub}</span>' if stub else ""
        if title in on_board:
            tail = (
                f'<span class="muted">{icon("check", "icon-sm")}</span>'
                f'<button class="link icon-button" title="Remove">{icon("x", "icon-row")}</button>'
            )
            name = f'<a class="name">{title}</a>'
        else:
            tail = f'<button class="link icon-button" title="Add to the board">{icon("plus", "icon-row")}</button>'
            name = f'<span class="name">{title}</span>'
        rows.append(f'<div class="tree-line">{name}{chip}{tail}</div>')
    swatches = "".join(
        f'<button class="swatch" aria-pressed="{str(c == "yellow").lower()}" style="background:var(--note-{c})" title="{c}"></button>'
        for c in ("yellow", "pink", "blue", "green", "white")
    )
    cls = "panel board open over" if state == "over" else "panel board open"
    full = f"""
<aside class="{cls}">
  <div class="selected">
    <div class="head"><h2 class="region-head">Selected</h2>
      <button class="link icon-button" title="Hide panel">{icon("panel-right-close")}</button></div>
    <p class="item-name">Note: Yellow</p>
    <div class="swatches">{swatches}</div>
    <div class="actions row"><button>Edit note</button><button>Tie a string</button></div>
    <div class="actions row"><button class="danger">Delete note</button></div>
  </div>
  <div class="picker">
    <h2 class="region-head">Add entries</h2>
    <div class="fields"><input type="search" placeholder="Search this guide">
      <label class="stubs row"><input type="checkbox"> Stubs only</label></div>
    <div class="summary row"><span>8 entries, 3 on this board</span><span class="spacer"></span><button class="link">Add all (5)</button></div>
    <div class="results">{"".join(rows)}</div>
  </div>
</aside>"""
    return rail + full if state == "over" else full


def board_main(panel, stage_w):
    stage_h = WIN_H - CHROME_H
    # fitView in ui/src/lib/board.ts: 48 pixels around the things, which span 740 by 510.
    scale = min(1.0, (stage_w - 96) / 740, (stage_h - 96) / 510)
    return f"""
<main class="split"><div class="board-page"><div class="board-content">
  <div class="row header"><h1>Clues</h1><span class="count muted">3 cards, 4 notes, 1 image</span><span class="spacer"></span>
    <button class="primary icon-button" title="New note">{icon("plus")}</button>
    <button class="icon-button" title="View">{icon("layers")}</button>
    <button class="icon-button" title="More">{icon("ellipsis")}</button></div>
  <div class="stage">{world(scale, panel == "over")}
    <div class="zoom-cluster"><button class="icon-button" title="Zoom out">{icon("minus")}</button>
      <span class="zoom">{round(scale * 100)}%</span>
      <button class="icon-button" title="Zoom in">{icon("plus")}</button>
      <button class="icon-button" title="Fit">{icon("maximize")}</button></div>
  </div>
</div>{board_panel(panel)}</div></main>"""


# ---- An artboard ----

CRUMBS = {
    "entry": ["Guides", "Minecraft", "Stone Block"],
    "guide": ["Guides", "Minecraft"],
    "board": ["Guides", "Minecraft", "Boards", "Clues"],
}
PAGE_NAME = {"entry": "Entry page", "guide": "Guide page", "board": "Board"}


def side_width(state):
    return SIDEBAR if state == "open" else SIDEBAR_RAIL


def panel_width(state):
    return PANEL if state == "open" else PANEL_RAIL


def content_width(w, page, side, panel):
    """The room between the columns. An opened column lies over it and takes none."""
    right = 0 if page == "guide" else panel_width(panel)
    return w - side_width(side) - right


def window(a):
    w, page, side, panel = a["w"], a["page"], a["side"], a.get("panel", "none")
    narrow = a.get("narrow", False)
    side_col = side_width(side)
    if page == "entry":
        main = entry_main(panel, narrow, a.get("mode", "read"))
    elif page == "guide":
        main = guide_main(narrow)
    else:
        main = board_main(panel, content_width(w, page, side, panel))
    return f"""
<div class="win" style="width:{w}px">
  <div class="titlebar"><span>Field Guide</span><span class="glyphs"><span>&ndash;</span><span>&#9633;</span><span>&times;</span></span></div>
  {topbar(CRUMBS[page], side_col, narrow)}
  <div class="columns" style="--sidebar-col:{side_col}px">{sidebar(side, page)}<div class="app-content">{main}</div></div>
</div>"""


def figure(a, alone=False):
    cls = "art alone" if alone else "art"
    return (
        f'<figure class="{cls}" id="a{a["n"]}" style="width:{a["w"]}px;--caption-h:{"8em" if a["w"] <= 400 else "4.8em"}"><figcaption><b>{a["n"]}. {a["title"]}</b>'
        f'{a["note"]}</figcaption>{window(a)}</figure>'
    )


def today(w, more=""):
    c = content_width(w, "entry", "open", "open")
    return dict(
        w=w, page="entry", side="open", panel="open", set="today",
        title=f"Entry page, {w} wide, today",
        note=f"Both columns open. Content column: {c} pixels. Text: {max(0, c - PAGE_PAD - GUTTER)} pixels. {more}",
    )


def proposal(w, page, note, **more):
    side = "open" if w > 860 else "rail"
    panel = "rail"
    a = dict(w=w, page=page, side=side, panel=panel, set=str(w), narrow=w <= 400)
    a.update(more)
    c = content_width(w, page, a["side"], a["panel"])
    was = content_width(w, page, "open", "open")
    then = f"today {was}" if w >= 640 else "today's minimum window is 640"
    a.setdefault("title", f"{PAGE_NAME[page]}, {w} wide, proposal")
    a["note"] = f"{note} Content column: {c} pixels ({then})."
    return a


ARTS = [
    today(1100, "The tag chip runs under the Read and Edit control."),
    today(860, "The header's controls are wider than the column, so the page scrolls sideways."),
    today(640, "No room is left for text. The page scrolls sideways."),
    proposal(1100, "entry", "The right panel shows as its rail."),
    proposal(1100, "guide", "No change: the guide page has no right panel, and the sidebar stays."),
    proposal(1100, "board", "The right panel shows as its rail. The canvas gets the room."),
    proposal(860, "entry", "The sidebar shows as its rail too."),
    proposal(860, "guide", "The sidebar shows as its rail."),
    proposal(860, "board", "Both columns show as rails."),
    proposal(
        860, "entry", "The rail's button opens the panel over the content. Nothing moves. "
        "Escape or the fold button closes it. A click outside closes it only when nothing is typed in it.",
        panel="over", title="Entry page, 860 wide, the panel opened",
    ),
    proposal(
        400, "entry", "Both rails. Search is a button. The header's toolbar takes two lines. "
        "The picture takes the column's width.",
    ),
    proposal(400, "guide", "Sidebar rail. Search is a button. The table drops the Updated column."),
    proposal(400, "board", "Both rails. Search is a button. The counts in the header give way first, as they do today."),
    proposal(
        400, "entry", f"The sidebar lies over the content. {400 - SIDEBAR - PANEL_RAIL} pixels of the page stay in view.",
        side="over", title="Entry page, 400 wide, the sidebar opened",
    ),
    proposal(
        400, "entry", f"The panel lies over the content. {400 - SIDEBAR_RAIL - PANEL} pixels of the page stay in view.",
        panel="over", title="Entry page, 400 wide, the panel opened",
    ),
    proposal(
        400, "board", f"The panel covers the canvas except {400 - SIDEBAR_RAIL - PANEL} pixels while it is open. "
        "A selected note's colors and buttons are in the panel.",
        panel="over", title="Board, 400 wide, the panel opened",
    ),
    proposal(
        400, "entry", "Edit shows the source alone. Two panes would be about 130 pixels each. "
        "Read is the preview.",
        mode="edit", title="Entry page, 400 wide, Edit",
    ),
]
for number, art in enumerate(ARTS, 1):
    art["n"] = number

SETS = [
    ("today", "Today", "The entry page as the app lays it out now, with both columns open. Nothing adapts to the window's width. Drawn from the app's styles: the app was not opened at these widths."),
    ("1100", "1100 pixels wide", "The window is 1100 pixels wide or narrower: the right panel shows as its rail."),
    ("860", "860 pixels wide", "The window is 860 pixels wide or narrower: the sidebar shows as its rail too."),
    ("400", "400 pixels wide", "The desktop window as if its minimum width dropped from 640 to 400. Mouse-sized controls. Not a phone screen. Every artboard here has Search as a button and the entry header's toolbar on two lines."),
]

SCRIPT = """
<script>
  // The scheme control: the one script on this page.
  const buttons = document.querySelectorAll("[data-scheme]");
  for (const button of buttons) {
    button.addEventListener("click", () => {
      const value = button.dataset.scheme;
      if (value) document.documentElement.dataset.theme = value;
      else delete document.documentElement.dataset.theme;
      for (const other of buttons) other.setAttribute("aria-pressed", String(other === button));
    });
  }
</script>"""


def head(css_base):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>T4 mock-ups: narrow windows</title>
<link rel="stylesheet" href="{css_base}ui/src/app.css">
<link rel="stylesheet" href="{css_base}.claude/work/t4-narrow-windows/mockups/mock.css">
</head>
<body>"""


def facts():
    rows = []
    for w in (1100, 860, 640, 400):
        was = content_width(w, "entry", "open", "open") if w >= 640 else "not possible"
        side = "open" if w > 860 else "rail"
        now = content_width(w, "entry", side, "rail")
        rows.append(f'<tr><td class="num">{w}</td><td class="num">{was}</td><td class="num">{now}</td></tr>')
    return (
        '<table class="facts"><thead><tr><th>Window width</th><th>Content column today</th>'
        f'<th>With the proposal</th></tr></thead><tbody>{"".join(rows)}</tbody></table>'
    )


def sheet():
    nav = "".join(f'<a href="#set-{key}">{name}</a>' for key, name, _ in SETS)
    out = [head("../../../../")]
    out.append(f"""
<div class="sheet-bar"><strong>T4 mock-ups: narrow windows</strong>
  <div class="segmented"><button data-scheme="" aria-pressed="true">System</button><button data-scheme="light" aria-pressed="false">Light</button><button data-scheme="dark" aria-pressed="false">Dark</button></div>
  <nav>{nav}</nav></div>
<div class="sheet">
<p class="lead">17 drawings of the entry page, the guide page, and a board in a narrow window. These are drawings, not screenshots. A page inside a drawing scrolls; nothing else responds except the scheme control above. Colors, sizes, and fonts are the app's own tokens; the pictures and the push pin have fixed colors. Density is Roomy.</p>
<h2>The proposal</h2>
<ul class="plain">
  <li>1100 pixels and narrower: the right panel shows as its rail.</li>
  <li>860 pixels and narrower: the sidebar shows as its rail too.</li>
  <li>The saved choice is not written. Widen the window and the columns come back as they were.</li>
  <li>A rail's button opens its column over the content. Nothing moves. Escape or the fold button closes it. A click outside closes it only when nothing is typed in it, the rule a dialog's backdrop follows.</li>
  <li>Only if the minimum width drops to 400: Search becomes a button, the entry header's toolbar takes two lines, a floated picture takes the column's width, the guide page's table drops Updated, and Edit shows the source alone.</li>
</ul>
<p>Width of the entry page's content column, in pixels, with both columns set to open. The text is 63 pixels narrower: the page keeps 24 pixels of padding on each side and 15 for the scrollbar.</p>
{facts()}""")
    for key, name, text in SETS:
        figures = "".join(figure(a) for a in ARTS if a["set"] == key)
        out.append(f'<section class="set" id="set-{key}"><h2>{name}</h2><p>{text}</p><div class="arts">{figures}</div></section>')
    out.append(f"</div>{SCRIPT}</body></html>\n")
    return "".join(out)


def main():
    (HERE / "index.html").write_text(sheet(), encoding="utf-8", newline="\n")
    print(f"index.html: {len(ARTS)} artboards")
    if "--check" in sys.argv:
        out = Path(sys.argv[sys.argv.index("--check") + 1])
        out.mkdir(parents=True, exist_ok=True)
        base = HERE.parents[3].as_uri() + "/"
        for a in ARTS:
            for scheme in ("light", "dark"):
                page = head(base).replace('<html lang="en">', f'<html lang="en" data-theme="{scheme}">')
                (out / f"a{a['n']:02d}-{scheme}.html").write_text(
                    page + figure(a, alone=True) + "</body></html>\n", encoding="utf-8", newline="\n"
                )
        print(f"check pages in {out}")


main()

#!/usr/bin/env python3
"""Shared constants and the reusable layout helpers for guvercin.email.

Every helper returns a plain HTML string. Paths are written relative to the
site root ("assets/…"); build_pages.py rewrites them for pages in /tr/.

The visual vocabulary (see tools/DESIGN_HANDOFF.md for the full list):

    band()      a full-width section with one of the paper tones
    intro()     the "letterhead" that opens every inner page
    folio()     the small numbered label that sits in the margin column
    sheet()     margin column + text column, the default page grid
    stage()     the interactive desktop window with the screenshot tabs
    window()    a static desktop window around one screenshot
    contents()  a numbered, ruled index (used instead of card grids)
    ledger()    the download table, one row per package
    envelope()  an addressed row on the contact page
    postmark() / stamp() / airmail   the stationery details
"""
import os

OUT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://guvercin.email"

REPO = "https://github.com/guvercin-email/guvercin-desktop"
RELEASES = REPO + "/releases"
ISSUES = REPO + "/issues"
DISCUSSIONS = REPO + "/discussions"
LICENSE_FILE = REPO + "/blob/main/LICENSE"
README = REPO + "#readme"
LOCALES = REPO + "/tree/main/frontend/src/locales"
CONTRIB = REPO + "/blob/main/README.md"
TRY = "https://try.guvercin.email"

# Keep release metadata and installer names in one place for both languages.
VERSION = "0.9.0"
RELEASE_YEAR = "2026"
LATEST_RELEASE = RELEASES + "/latest"
ASSET_BASE = f"{RELEASES}/download/v{VERSION}"
DMG = f"guvercin_{VERSION}_universal.dmg"
EXE = f"guvercin_{VERSION}_x64-setup.exe"
DEB = f"guvercin_{VERSION}_amd64.deb"
RPM = f"guvercin-{VERSION}-1.x86_64.rpm"
APPIMAGE = f"guvercin_{VERSION}_amd64.AppImage"
SHA256SUMS = "SHA256SUMS.txt"


# ------------------------------------------------------------------ links --
def ext(href, label, cls=""):
    """An external link. Always opens in a new tab, never leaks the referrer."""
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{href}" target="_blank" rel="noopener">{label}</a>'


def btn(href, label, kind="primary", size="", external=False, attrs=""):
    """A button-styled link.

    kind: "primary" (yellow, letterpress shadow) · "ink" (outlined) ·
          "quiet" (text + arrow, no box)
    size: "" · "sm" · "lg"
    """
    cls = f"btn btn--{kind}" + (f" btn--{size}" if size else "")
    tgt = ' target="_blank" rel="noopener"' if external else ""
    a = f" {attrs}" if attrs else ""
    return f'<a class="{cls}" href="{href}"{tgt}{a}>{label}</a>'


def actions(*buttons, note=""):
    """A row of buttons, with an optional quiet line underneath."""
    n = f'\n  <p class="actions__note">{note}</p>' if note else ""
    return f'<div class="actions">\n  {"".join(buttons)}{n}\n</div>'


# ----------------------------------------------------------------- layout --
def band(inner, tone="", id="", cls="", label=""):
    """A full-width section. tone: "" (paper) · "deep" (deeper paper) ·
    "cream" (brand cream) · "desk" (charcoal in both themes)."""
    classes = "band" + (f" band--{tone}" if tone else "") + (f" {cls}" if cls else "")
    i = f' id="{id}"' if id else ""
    a = f' aria-label="{label}"' if label else ""
    return f'<section class="{classes}"{i}{a}>\n<div class="wrap">\n{inner}\n</div>\n</section>\n'


def folio(n, label):
    """The numbered margin label: '01 — mail'. n may be '' for a plain label."""
    num = f'<span class="folio__n">{n}</span>' if n != "" else ""
    return f'<p class="folio">{num}<span class="folio__t">{label}</span></p>'


def sheet(margin, body, cls=""):
    """The default page grid: a narrow margin column and a text column.
    Collapses to a single column below 860px."""
    c = f" {cls}" if cls else ""
    return (f'<div class="sheet{c}">\n  <div class="sheet__margin">{margin}</div>\n'
            f'  <div class="sheet__body">\n{body}\n  </div>\n</div>')


def intro(kicker, title, lede, extra="", aside=""):
    """The letterhead that opens every inner page: kicker in the margin,
    a large lowercase h1, a lede and anything extra (buttons) underneath.
    `aside` (e.g. a postmark) floats to the right on wide screens."""
    a = f'\n    <div class="intro__aside" aria-hidden="true">{aside}</div>' if aside else ""
    return f"""<header class="intro">
  <div class="wrap">
    <div class="sheet">
      <div class="sheet__margin">{folio("", kicker)}</div>
      <div class="sheet__body">
        <h1 class="intro__title">{title}</h1>
        <p class="lede">{lede}</p>
        {extra}
      </div>
    </div>{a}
  </div>
</header>
"""


def hl(text):
    """A yellow highlighter swipe behind a word. Text colour is unchanged, so
    contrast is the same as the surrounding heading."""
    return f'<span class="hl">{text}</span>'


def ps(label, body):
    """A 'p.s.' line, written like the postscript of a letter."""
    return f'<p class="ps"><span class="ps__mark">{label}</span> {body}</p>'


# ------------------------------------------------------------ screenshots --
def shot(name, alt, eager=False, cls="shots"):
    """A screenshot of the running app, in both themes.

    shot("mail", …) emits shot-mail-light.webp and shot-mail-dark.webp; CSS
    shows whichever matches the page theme. A display:none image is never
    fetched and leaves the accessibility tree, so the shared alt is read once.
    Only the light variant can be eager (it is what shows before the theme
    script runs).
    """
    def one(theme):
        first = eager and theme == "light"
        load = "eager" if first else "lazy"
        fetch = ' fetchpriority="high"' if first else ""
        return (
            f'<img class="shot shot--{theme}" src="assets/img/shot-{name}-{theme}.webp" '
            f'width="1600" height="1000" alt="{alt}" loading="{load}" '
            f'decoding="async"{fetch}>'
        )

    return f'<div class="{cls}">{one("light")}{one("dark")}</div>'


LIGHTS = ('<span class="window__lights" aria-hidden="true">'
          '<i></i><i></i><i></i></span>')


def window(name, alt, title="guvercin", eager=False, cls=""):
    """A static desktop window around one screenshot."""
    c = f" {cls}" if cls else ""
    return f"""<div class="window{c}">
  <div class="window__bar">{LIGHTS}<span class="window__title">{title}</span></div>
  <div class="window__view">{shot(name, alt, eager=eager)}</div>
</div>"""


def stage(tabs, tablist_label, fig_label="fig.", uid="stage"):
    """The interactive desktop window on the home page.

    tabs: [(key, tab_label, alt, caption), …] — key is the screenshot stem.
    The first tab is selected and eager; the rest are `hidden` and lazy, so
    they cost nothing until a visitor flips to them.

    Hooks for assets/js/main.js:
      [data-shot-stage]                the figure
      [data-shot-tabs]                 the role=tablist
      [data-shot-tab="mail"]           each role=tab button
      [data-shot-panel="mail"]         each role=tabpanel (holds the shots)
      [data-shot-caption="mail"]       each caption line under the window
    Without JS (no .js class on <html>) the tab bar is hidden and the first
    screen simply shows.
    """
    btns, panels, caps = [], [], []
    for i, (key, label, alt, caption) in enumerate(tabs):
        first = i == 0
        btns.append(
            f'<button class="stage__tab" type="button" role="tab" id="{uid}-tab-{key}" '
            f'aria-controls="{uid}-panel-{key}" aria-selected="{"true" if first else "false"}" '
            f'tabindex="{"0" if first else "-1"}" data-shot-tab="{key}"><span class="stage__label">{label}</span></button>'
        )
        hid = "" if first else " hidden"
        panels.append(
            f'<div class="stage__panel" role="tabpanel" id="{uid}-panel-{key}" '
            f'aria-labelledby="{uid}-tab-{key}" data-shot-panel="{key}"{hid}>'
            f'{shot(key, alt, eager=first)}</div>'
        )
        caps.append(
            f'<p class="stage__caption" data-shot-caption="{key}"{hid}>'
            f'<span class="stage__fig">{fig_label} {i + 1}</span> {caption}</p>'
        )
    nl = "\n      "
    return f"""<figure class="stage" data-shot-stage>
  <div class="window window--stage">
    <div class="window__bar">
      {LIGHTS}
      <div class="stage__tabs" role="tablist" aria-label="{tablist_label}" data-shot-tabs>
      {nl.join(btns)}
      </div>
    </div>
    <div class="window__view stage__view">
      {nl.join(panels)}
    </div>
  </div>
  <figcaption class="stage__captions">
      {nl.join(caps)}
  </figcaption>
</figure>"""


# -------------------------------------------------------------- components --
def contents(items, cls=""):
    """A numbered, ruled index — the house alternative to a card grid.
    items: [(title, text) or (title, text, href)]."""
    rows = []
    for i, it in enumerate(items, 1):
        title, text = it[0], it[1]
        href = it[2] if len(it) > 2 else None
        t = f'<a href="{href}">{title}</a>' if href else title
        rows.append(
            f'  <li class="contents__row reveal"><span class="contents__n">{i:02d}</span>'
            f'<h3 class="contents__title">{t}</h3><p class="contents__text">{text}</p></li>'
        )
    c = f" {cls}" if cls else ""
    return f'<ol class="contents{c}">\n' + "\n".join(rows) + "\n</ol>"


def ruled(items, cls=""):
    """A plain list with hairline rules between items."""
    c = f" {cls}" if cls else ""
    return f'<ul class="ruled{c}">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def steps(items):
    """An ordered list with hand-set numbers."""
    return '<ol class="steps">' + "".join(f"<li>{x}</li>" for x in items) + "</ol>"


def defs(rows, cls=""):
    """A definition ledger: [(term, description), …]."""
    c = f" {cls}" if cls else ""
    body = "".join(f"<div><dt>{t}</dt><dd>{d}</dd></div>" for t, d in rows)
    return f'<dl class="defs{c}">{body}</dl>'


def faq(items, open_first=False):
    """An accordion of <details>. items: [(question, [paragraph, …]), …]."""
    out = []
    for i, (q, answers) in enumerate(items):
        ps_ = "".join(f"<p>{a}</p>" for a in answers)
        o = " open" if (open_first and i == 0) else ""
        out.append(f'<details class="qa"{o}><summary>{q}</summary>'
                   f'<div class="qa__a">{ps_}</div></details>')
    return '<div class="qa-list">' + "".join(out) + "</div>"


def keycaps(rows):
    """[(action, [key, key]), …] → a ruled list of keycaps."""
    lis = "".join(
        f'<li><span class="keys__action">{name}</span><span class="keys__combo">'
        + "".join(f"<kbd>{k}</kbd>" for k in keys) + "</span></li>"
        for name, keys in rows
    )
    return f'<ul class="keys">{lis}</ul>'


def ledger(head, rows, note_attr=True):
    """The download table.

    head: (system, requirement, package, action) column labels.
    rows: [(os_key, system, requirement, file_label, href, action_label), …]
    os_key is "macos" | "windows" | "linux"; main.js marks every row with the
    visitor's OS via [data-os-row] and writes into its [data-os-note] slot.
    On narrow screens each row becomes a stacked slip (data-label drives the
    little column names).
    """
    th = "".join(f'<th scope="col">{h}</th>' for h in head)
    trs = []
    for os_key, system, req, file_label, href, action in rows:
        trs.append(
            f'<tr data-os-row="{os_key}">'
            f'<th scope="row" data-label="{head[0]}"><span class="ledger__os">{system}</span>'
            f'<span class="ledger__here" data-os-note></span></th>'
            f'<td data-label="{head[1]}">{req}</td>'
            f'<td data-label="{head[2]}"><code class="ledger__file">{file_label}</code></td>'
            f'<td class="ledger__get">{btn(href, action, "ink", "sm", external=True, attrs="data-release-link")}</td>'
            f"</tr>"
        )
    return (f'<div class="ledger-wrap"><table class="ledger"><thead><tr>{th}</tr></thead>'
            f'<tbody>{"".join(trs)}</tbody></table></div>')


def envelope(to_label, address, re_label, subject, body, extra=""):
    """One addressed row on the contact page: to / re / a short note."""
    href = address if address.startswith("http") else f"mailto:{address}"
    shown = address.replace("https://", "")
    link = ext(href, shown) if href.startswith("http") else f'<a href="{href}">{shown}</a>'
    x = f'<p class="envelope__extra">{extra}</p>' if extra else ""
    return f"""<article class="envelope reveal">
  <div class="envelope__head">
    <p><span class="envelope__k">{to_label}</span> {link}</p>
    <p><span class="envelope__k">{re_label}</span> {subject}</p>
  </div>
  <div class="envelope__body"><p>{body}</p>{x}</div>
</article>"""


def status_list(rows):
    """Roadmap list: [(name, state_label, state_key), …];
    state_key is "shipped" | "doing" | "planned"."""
    lis = "".join(
        f'<li class="status status--{key}"><span class="status__state">{state}</span>'
        f'<span class="status__name">{name}</span></li>'
        for name, state, key in rows
    )
    return f'<ul class="statuses">{lis}</ul>'


def code_block(code, label_id, copy_label):
    """A copyable code block. The copy button stays hidden until main.js wires it."""
    return (f'<div class="code"><button class="copy-btn" type="button" hidden>{copy_label}</button>'
            f'<pre tabindex="0" role="region" aria-labelledby="{label_id}"><code>{code}</code></pre></div>')


# -------------------------------------------------------------- stationery --
def postmark(top, mid, bottom):
    """A round cancellation postmark with wavy lines. Decorative only — the
    information in it must also appear in real text on the page."""
    waves = (
        '<svg class="postmark__waves" viewBox="0 0 120 60" aria-hidden="true" focusable="false">'
        + "".join(
            f'<path d="M0 {y} q 10 -6 20 0 t 20 0 t 20 0 t 20 0 t 20 0 t 20 0"/>'
            for y in (12, 24, 36, 48)
        )
        + "</svg>"
    )
    return (f'<div class="postmark" aria-hidden="true"><div class="postmark__ring">'
            f'<span class="postmark__top">{top}</span><span class="postmark__mid">{mid}</span>'
            f'<span class="postmark__bottom">{bottom}</span></div>{waves}</div>')


def stamp(caption="guvercin", size=""):
    """A perforated postage stamp carrying the dove mark. Decorative."""
    s = f" stamp--{size}" if size else ""
    return (f'<div class="stamp{s}" aria-hidden="true"><div class="stamp__face">'
            f'<img class="mark-light" src="assets/img/logo-mark-light.svg" width="74" height="68" alt="">'
            f'<img class="mark-dark" src="assets/img/logo-mark-dark.svg" width="74" height="68" alt="">'
            f'<span class="stamp__cap">{caption}</span></div></div>')


# --------------------------------------------------------------- languages --
# The 64 interface languages the desktop app ships with, as endonyms.
# The website itself exists in the two marked WEB_LANGS below; the rest are
# listed so a visitor can see the real count, and are shown as app-only.
LANGUAGES = [
    ("ar", "العربية"), ("ar-BH", "العربية (البحرين)"), ("ar-PS", "العربية (فلسطين)"),
    ("az", "Azərbaycanca"), ("bg", "Български"), ("bn", "বাংলা"), ("bs", "Bosanski"),
    ("ca", "Català"), ("cs", "Čeština"), ("da", "Dansk"), ("de", "Deutsch"),
    ("el", "Ελληνικά"), ("en", "English"), ("es", "Español"), ("et", "Eesti"),
    ("fa", "فارسی"), ("fi", "Suomi"), ("fil", "Filipino"), ("fr", "Français"),
    ("hi", "हिन्दी"), ("hr", "Hrvatski"), ("hu", "Magyar"), ("hy", "Հայերեն"),
    ("id", "Bahasa Indonesia"), ("is", "Íslenska"), ("it", "Italiano"), ("ja", "日本語"),
    ("ka", "ქართული"), ("kk", "Қазақша"), ("ko", "한국어"), ("ky", "Кыргызча"),
    ("lo", "ລາວ"), ("lt", "Lietuvių"), ("lv", "Latviešu"), ("mk", "Македонски"),
    ("mn", "Монгол"), ("ms", "Bahasa Melayu"), ("my", "မြန်မာ"), ("ne", "नेपाली"),
    ("nl", "Nederlands"), ("no", "Norsk"), ("pa", "ਪੰਜਾਬੀ"), ("pl", "Polski"),
    ("ps", "پښتو"), ("pt", "Português"), ("ro", "Română"), ("ru", "Русский"),
    ("si", "සිංහල"), ("sk", "Slovenčina"), ("sl", "Slovenščina"), ("so", "Soomaali"),
    ("sq", "Shqip"), ("sq-XK", "Shqip (Kosovë)"), ("sr", "Српски"), ("sv", "Svenska"),
    ("sw", "Kiswahili"), ("th", "ไทย"), ("tk", "Türkmençe"), ("tr", "Türkçe"),
    ("uk", "Українська"), ("ur", "اردو"), ("uz", "Oʻzbekcha"), ("vi", "Tiếng Việt"),
    ("zh", "中文"),
]

# Languages the website itself is translated into: code -> directory prefix.
WEB_LANGS = {"en": "", "tr": "tr/"}

assert len(LANGUAGES) == 64, len(LANGUAGES)

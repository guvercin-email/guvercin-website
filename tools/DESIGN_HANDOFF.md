# guvercin.email — design handoff (stage 1 → stage 2 & 3)

Concept: **stationery on a desktop.** The site reads like a well-made letter: warm
writing paper (light) or a deep warm charcoal desk (dark), a margin column with
numbered folios, ruled lists instead of card grids, and three small postal details
(postmark, perforated stamp, airmail stripe). It has one show-piece: a real desktop
window on the home page that flips between six v0.9.0 screens.

Build: `python3 tools/build_pages.py` (needs Python ≥ 3.12, because nested f-strings
reuse quotes). Zero external requests apart from consent-gated GA4.

---

## 1. hard rules (please keep)

1. The name is **always lowercase `guvercin`**: never `Güvercin`, never `Guvercin`,
   not even in Turkish suffixes (`guvercin'i`, `guvercin’den`). The bird in prose is
   `kuş` / `pigeon`. Check with `grep -rnE "Güvercin|Guvercin" *.html tr/*.html tools/*.py assets/js/main.js`.
2. **Headings, nav, buttons and folios are lowercase.** Proper nouns keep their case
   (macOS, Windows, Linux, Google, GitHub, IMAP, Rust…).
3. **No yellow text on paper.** Yellow `#FECD01` is a *fill* only (buttons, highlighter,
   stamp, stripes). Text accents on light use gold `#7D5700` (`--accent-text`); links are
   ink with a gold underline. In dark mode `--accent-text` becomes yellow, which is fine there.
4. No pills or badges, no gradients, no glass, no icon-in-circle card grids. If you want
   a list of things, use `contents()` (numbered and ruled), `defs()`, `ruled()` or `.cols`.
5. Every screenshot is a real v0.9.0 capture via `shot()` / `window()` / `stage()`.
   Never hand-write `<img>` for app shots.

## 2. tokens (assets/css/style.css → `:root` / `[data-theme="dark"]`)

| token | light | dark | use |
| --- | --- | --- | --- |
| `--paper` | #FBF7EA | #1D1B18 | page |
| `--paper-deep` | #F3ECD6 | #252320 | `band--deep`, colophon |
| `--paper-card` | #FFFDF5 | #2A2824 | raised sheets (release, envelope, letter) |
| `--cream` | #FEF5C8 | (#2B2716 band) | `band--cream`, `.summary`, stamp face |
| `--ink` | #2B2C2C | #FBF3D6 | headings, strong |
| `--text` | #4A4B4B | #E6DDC4 | body |
| `--muted` | #625D52 | #B5AC93 | meta, captions |
| `--accent-text` | #7D5700 | #FECD01 | folio numbers, `p.s.`, ledger note |
| `--hl` / `--hl-soft` | yellow at .55 / .22 | yellow at .30 / .14 | highlighter / hover wash |

Measured contrast (worst case per token, all backgrounds above): ink ≥ 11.9, text ≥ 7.4,
muted ≥ 5.5, gold ≥ 5.5, dark muted ≥ 6.5. Ink on yellow buttons 9.3. Ink on the highlighter
10.7 (light) / 7.1 (dark). Muted/gold on the detected download row 5.5+. axe reports 0
violations (its "incomplete" contrast results come from the paper-grain background image).
**If you add a colour, add it as a token in both themes and check it is ≥ 4.5:1.**

Type: Hanken Grotesk (self-hosted, variable 100–900), light display weights (330–360),
tight negative tracking. Mono (system `ui-monospace`) is only for folio numbers, file
names, the postmark and `meta`.

## 3. layout primitives

| class | what |
| --- | --- |
| `.wrap` | 1180px max + fluid gutter |
| `.band` + `--deep` · `--cream` · `--desk` · `--tight` · `--closing` | full-width sections. Two plain bands in a row collapse the gap between them |
| `.sheet` > `.sheet__margin` + `.sheet__body` | **the house grid**: a 12.5rem margin column (folios, toc, chapter index) plus a text column. Single column under 860px. `.sheet--sticky` makes the margin sticky |
| `.folio` (`.folio__n`, `.folio__t`) | "01 — mail" margin label |
| `.intro` | inner-page letterhead (`intro()`); `.intro__aside` holds a postmark ≥ 1080px |
| `.split` / `.split--flip` | text + media, 5:7 |
| `.cols` | auto-fit text columns, each topped by a 2px ink rule (installing) |
| `.prose`, `.legal`, `.lede`, `.small`, `.note`, `.meta`, `.pull`, `.hl` | type helpers |
| `.mt-s/m/l`, `.mt-0`, `.mb-0`, `.center` | spacing utilities |

## 4. components & python helpers (tools/common.py)

All helpers return HTML strings and write root-relative `assets/…` paths;
`build_pages.py` rewrites them for `/tr/` (and makes every path absolute on 404).

| helper | output / classes |
| --- | --- |
| `band(inner, tone, id, cls, label)` | `<section class="band band--tone">` |
| `sheet(margin, body, cls)` | `.sheet` grid |
| `folio(n, label)` | `.folio` |
| `intro(kicker, title, lede, extra, aside)` | `.intro` letterhead with the h1 |
| `hl(text)` | `.hl` highlighter swipe (one per page, on the key word of the h1) |
| `btn(href, label, kind, size, external, attrs)` | `.btn--primary` (yellow, letterpress shadow) · `--ink` (outlined) · `--quiet` (text + arrow); `--sm`, `--lg` |
| `actions(*btns, note=)` | `.actions` row + `.actions__note` |
| `ext(href, label)` | external link, `target=_blank rel=noopener` |
| `shot(name, alt, eager)` | light + dark `<img class="shot shot--light/dark">` pair |
| `window(name, alt, title, eager)` | static desktop window `.window > .window__bar + .window__view` |
| `stage(tabs, tablist_label, fig_label)` | the interactive window (see §5) |
| `contents([(title, text, href?)])` | `.contents` numbered ruled index, our replacement for card grids |
| `ruled(items)`, `steps(items)`, `defs(rows)` | `.ruled`, `.steps` (circled numbers), `.defs` |
| `faq([(q, [p…])])` | `.qa-list > details.qa` accordion (+/− in gold) |
| `keycaps(rows)` | `.keys` list of `kbd` |
| `ledger(head, rows)` | download table `.ledger` (see §5); rows stack into slips under 760px |
| `envelope(to, address, re, subject, body, extra)` | `.envelope`: addressed row with an airmail edge (contact, faq) |
| `status_list(rows)` | `.statuses`: roadmap with ● shipped / ◐ doing / ○ planned |
| `code_block(code, label_id, copy_label)` | `.code` + hidden `.copy-btn` |
| `postmark(top, mid, bottom)` | `.postmark`, decorative (`aria-hidden`); its info must also appear in real text |
| `stamp(caption, size)` | `.stamp` perforated via CSS mask; `--lg` on 404. Decorative |
| `ps(label, body)` | `.ps` postscript line ("p.s." / "not:") |

Other classes: `.release` (dated letter for what's new), `.repo-label`, `.callout`
(yellow left rule), `.summary` (cream box, always light ink), `.toc`, `.index`
(features chapter index), `.chapter` (+ `__head`, `__text`), `.letter.airmail` (closing CTA),
`.lost` (404), `.colophon` (footer), `.lang-toggle`, `.consent`, `.airmail` / `.airmail-rule`.

## 5. interactive hooks (assets/js/main.js)

Stage 1 wired the minimum so everything works. **Stage 3 owns polish.**

| hook | contract |
| --- | --- |
| `[data-shot-stage]` | the stage `<figure>` |
| `[data-shot-tabs]` | `role=tablist` inside `.window__bar` |
| `[data-shot-tab="mail"]` | `role=tab` buttons; `aria-selected`, roving `tabindex`, `aria-controls` → panel. ←/→/Home/End move focus. |
| `[data-shot-panel="mail"]` | `role=tabpanel`; non-selected panels carry `hidden`. Lazy images load when a panel is first shown |
| `[data-shot-caption="mail"]` | caption line under the window, toggled with the panel |
| `html:not(.js)` | tab bar hidden, first screen shows |
| `[data-os-button]` | text replaced with "download for macOS / Windows / Linux" |
| `[data-os-row="macos|windows|linux"]` | ledger rows; JS adds `.is-detected` to every matching row, and fills the first row's `[data-os-note]` with "for this computer" |
| `[data-lang-link="en|tr"]` | masthead en / tr toggle; click stores `guvercin-lang` so the head redirect stops guessing |
| `#lang-select` | footer language picker (unchanged) |
| `.theme-toggle` | flips `data-theme`, stores `guvercin-theme` |
| `.nav-toggle` / `#mobile-menu` | mobile panel (≤ 900px) |
| `.reveal` → `.is-visible` | fade-up on scroll; nothing hides without JS or with reduced motion |
| `.copy-btn`, `[data-consent-reset]`, `[data-release-link]` | unchanged |
| `[data-feature-index]` | features chapter index: **not wired yet**. Suggest a scroll-spy that sets `aria-current="true"` on the link (the style already exists) |

Ideas for stage 3: preload the neighbouring stage panel's image on tab hover or focus, or at idle;
optional swipe on the stage at ≤ 720px; scroll-spy for `[data-feature-index]`. **Please no
autoplay** on the stage. The consent banner strings in main.js are still in sentence case
(button labels are already lowercase); lowercase them if you like.

## 6. notes for stage 2 (copy)

- Content lives in `tools/content_en.py` / `content_tr.py`, with the same structure in both.
  Shared chrome strings are in `S`. The `PAGES` tuple is `(file, title, desc, active, body, extra_head, with_closing_letter)`.
- The stage captions and tab labels are in `STAGE_TABS`; feature chapters are in `CHAPTERS`.
- Keep descriptions 140–160 characters. The build flags the rest; EN `404.html` is currently 165.
- Legal body copy on privacy/license is sentence case inside the paragraphs but lowercase
  in its headings. The copyright line was lowercased to `Hidayet Erdem / guvercin / Herdem`
  under the brand rule; confirm that with the owner if it matters legally.
- Highlighter: one `hl()` per page, on the h1's key word.

## 7. verified at stage 1

Playwright at 375 / 768 / 1440 in light and dark: no horizontal overflow, no JS errors, no
external requests (GA stays off until consent), and axe wcag2a/aa reports 0 violations on
the home, download and faq pages. Tabs, keyboard, captions and the en/tr toggle were
exercised on `/tr/`.

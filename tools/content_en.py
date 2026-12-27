#!/usr/bin/env python3
"""English content for guvercin.email.

Page bodies are composed from the helpers in common.py; build_pages.py wraps
them in the shared masthead, the closing airmail letter and the colophon, and
writes them to the site root.

House rules: the name is always lowercase "guvercin"; headings and navigation
are lowercase; the tone is calm, plain and honest.
"""
from common import *  # noqa: F401,F403

LANG = "en"
DIR = ""          # English is the site root
LOCALE = "en"

# Strings that appear in the shared chrome.
S = {
    "skip": "skip to content",
    "home_label": "guvercin home",
    "nav_label": "main",
    "nav": [("features.html", "features"), ("download.html", "download"),
            ("open-source.html", "source"), ("faq.html", "faq"),
            ("contact.html", "contact")],
    "github_label": "guvercin on GitHub",
    "theme_label": "switch between light and dark",
    "menu_label": "menu",
    "download": "download",
    "try_nav": "try it online",
    "cta_h2": "ready to take your inbox back?",
    "cta_p": "free, source-available, and the app never phones home.",
    "cta_primary": "download guvercin",
    "cta_secondary": "read the source",
    "cta_try": "you can try it in your browser first.",
    "cta_small": f"macOS · Windows · Linux — version {VERSION}",
    "ps": "p.s.",
    "f_product": "product", "f_project": "project", "f_support": "support",
    "f_features": "features", "f_download": "download", "f_beta": "what’s new",
    "f_changelog": "changelog", "f_try": "try it online",
    "f_github": "github", "f_contribute": "contribute", "f_roadmap": "roadmap",
    "f_license": "license", "f_faq": "faq", "f_contact": "contact",
    "f_bug": "report a bug", "f_privacy": "privacy",
    "f_tagline": "source-available email, on your own machine.",
    "f_copyright": "© 2026 guvercin — source-available, made with care.",
    "lang_label": "language",
    "lang_site": "this website",
    "lang_app": "the app speaks these too",
    "lang_note": "the website is in English and Turkish; the app itself ships 64 languages.",
}

# ============================================================== index.html ==
JSONLD = """<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "guvercin",
  "applicationCategory": "EmailApplication",
  "operatingSystem": "macOS, Windows, Linux",
  "softwareVersion": "__VERSION__",
  "description": "a free, source-available desktop email client with a calendar, contacts and tasks, storing everything in a local database on your own computer",
  "url": "https://guvercin.email/",
  "downloadUrl": "https://github.com/guvercin-email/guvercin-desktop/releases",
  "license": "https://github.com/guvercin-email/guvercin-desktop/blob/main/LICENSE",
  "sameAs": "https://github.com/guvercin-email/guvercin-desktop",
  "offers": { "@type": "Offer", "price": "0", "priceCurrency": "USD" }
}
</script>
""".replace("__VERSION__", VERSION)

STAGE_TABS = [
    ("mail", "mail",
     "the guvercin mail view: a folder tree on the left, a message list in the middle and the open message on the right",
     "the V6 mail view — classic ribbon, unified inbox, three list densities and the reading pane side by side."),
    ("calendar", "calendar",
     "a month view of the built-in calendar with several coloured events",
     "the calendar sits beside your mail, not in another tab — with CalDAV, Google Calendar sync and natural-language quick-add."),
    ("contacts", "contacts",
     "the contacts view with a searchable list and a contact detail panel",
     "an address book on your disk, with contact timelines, vCard import and Google Contacts sync."),
    ("tasks", "tasks",
     "three task lists shown side by side with checkboxes, some items completed",
     "task lists next to the email that created them, with natural-language quick-add and Google Tasks sync."),
    ("composer", "composer",
     "a popped-out compose window with a formatting ribbon, address fields and two attached files",
     "a rich-text composer that pops out into its own window, with schedule send, insert free slots and encrypted draft recovery."),
    ("offline", "offline",
     "the network panel reporting the internet as offline, with the message list still readable behind it",
     "no connection? mail, attachments and local search keep working, with a sync &amp; health doctor when you reconnect."),
]

INDEX = f"""<main id="main">

<section class="hero">
  <div class="wrap">
    <div class="hero__top">
      <div>
        <div class="hero__kicker">{folio("v" + VERSION, "a desktop email client")}</div>
        <h1>your inbox, on your {hl("desktop")}</h1>
        <p class="lede">guvercin is a free, source-available email client for macOS, Windows and
          Linux — with a calendar, contacts and tasks built in. your mail lives on your machine,
          not on ours.</p>
        {actions(
            btn("download.html", "download free", "primary", "lg", attrs='data-os-button="long"'),
            btn(TRY, "try it in your browser", "ink", "lg", external=True))}
        <ul class="hero__facts">
          <li>no account</li><li>no tracking</li><li>no subscription</li>
          <li>{ext(REPO, "read the source")}</li>
        </ul>
      </div>
      <div class="hero__aside">{postmark("guvercin.email", "v" + VERSION, RELEASE_YEAR)}</div>
    </div>
    <div class="hero__stage">
      {stage(STAGE_TABS, "screens from guvercin " + VERSION)}
    </div>
  </div>
</section>

{band(sheet(folio("01", "what’s inside"), f'''
    <h2 class="band__head">one window for the things email touches</h2>
    {contents([
        ("all your accounts, one place",
         "a redesigned unified inbox across as many IMAP and SMTP accounts as you like — switch with "
         "Ctrl/Cmd+1–9, sign in to Google or Microsoft with one click, or bring old mail over with "
         "the migration wizard.", "features.html#mail"),
        ("more than mail",
         "a calendar, an address book with contact timelines, and task lists — with "
         "natural-language quick-add and insert free slots while you write.",
         "features.html#calendar"),
        ("private by design",
         "SQLCipher-encrypted local storage and draft recovery, offline tracker blocking and link "
         "cleaning, S/MIME and OpenPGP, and encrypted .guvercin-backup exports. nothing is ever "
         "uploaded to us.", "features.html#privacy"),
        ("yours to keep",
         "source-available and free for good, in 64 languages. no subscription, no paid tier, "
         "nothing to upgrade to.",
         "license.html"),
    ])}'''))}

{band(f'''<div class="split">
  <div>
    {folio("02", "offline")}
    <h2 class="mt-s">email that behaves like a desktop app</h2>
    <p>a V6 interface with 51 redrawn icons, the classic ribbon menu, three list densities,
      conversation threading across folders, IMAP IDLE push, schedule send, and live mail rules
      with a dry-run preview.</p>
    <p>search runs against the local database, so it works on a train with no signal too — next
      to a sync &amp; health doctor, S/MIME and OpenPGP, full encrypted backups and optional,
      localhost-only AI through Ollama.</p>
    <p>{btn("features.html", "see everything it does", "quiet")}</p>
  </div>
  <div class="reveal">{window("offline", "the network panel open over the mail view, reporting the internet as offline while the message list stays readable from the local copy", "guvercin — offline")}</div>
</div>''', tone="deep")}

{band(sheet(folio("03", "privacy"), f'''
    <p class="pull">we cannot read your mail, and neither can anyone else.</p>
    <div class="prose mt-m">
      <p>there is no guvercin cloud. the app connects from your computer straight to your own
        provider, and everything it keeps — messages, drafts, attachments, events, contacts, tasks —
        stays in a SQLCipher-encrypted database on your disk. tracker pixels are blocked offline,
        tracking parameters are stripped from links, and there is no telemetry, no crash reporting,
        no advertising and no account to create.</p>
      <p>we have nothing to sell, because we never receive anything.</p>
      <p>{btn("privacy.html", "read the privacy policy", "quiet")}</p>
    </div>'''), tone="cream")}

{band(sheet(folio("04", "first questions"), f'''
    <h2 class="band__head">questions people ask first</h2>
    {faq([
        ("is guvercin really free?",
         ["yes. it is free and source-available, with no subscription, no paid tier and nothing to "
          "upgrade to. the one thing you may not do is sell it."]),
        ("which email providers work?",
         ["any provider that speaks IMAP and SMTP — Gmail, Outlook and Hotmail, Yandex, iCloud, "
          "Fastmail, your university, your own server. Google and Microsoft accounts can sign in "
          "with one click."]),
        ("where is my mail stored?",
         ["in an encrypted local database on your own computer. nothing reaches our servers, "
          "because there are no servers."]),
    ])}
    <p class="mt-m">{btn("faq.html", "all questions", "quiet")}</p>'''))}

</main>
"""

# =========================================================== download.html ==
LEDGER_HEAD = ("system", "needs", "package", "")
LEDGER_ROWS = [
    ("macos", "macOS", "macOS 11 or later · Apple Silicon &amp; Intel", DMG,
     f"{ASSET_BASE}/{DMG}", "download .dmg"),
    ("windows", "Windows", "Windows 10 or 11 · 64-bit", EXE,
     f"{ASSET_BASE}/{EXE}", "download .exe"),
    ("linux", "Linux · Debian / Ubuntu", "WebKitGTK 4.1 · libsecret", DEB,
     f"{ASSET_BASE}/{DEB}", "download .deb"),
    ("linux", "Linux · Fedora / RHEL", "WebKitGTK 4.1 · libsecret", RPM,
     f"{ASSET_BASE}/{RPM}", "download .rpm"),
    ("linux", "Linux · any distribution", "make it executable, then open it", APPIMAGE,
     f"{ASSET_BASE}/{APPIMAGE}", "download AppImage"),
]

DOWNLOAD = f"""<main id="main">

{intro("download", f"download {hl('guvercin')}",
       "free and source-available. no account, no tracking, no strings.",
       actions(
           btn(LATEST_RELEASE, "download guvercin", "primary", "lg", external=True,
               attrs='data-release-link data-os-button="long"'),
           btn("#packages", "every package", "quiet"),
           note=f"version {VERSION} · not ready to install? {ext(TRY, 'try guvercin online')}."),
       aside=postmark("v" + VERSION, "free", RELEASE_YEAR))}

{band(sheet(folio("01", "packages"), f'''
    <h2 class="band__head">every package for {VERSION}</h2>
    {ledger(LEDGER_HEAD, LEDGER_ROWS)}
    <p class="small mt-s">every file comes from the public GitHub release. check it against
      {ext(f"{ASSET_BASE}/{SHA256SUMS}", SHA256SUMS)}. Windows may show a SmartScreen warning because
      the installer is not code-signed yet — choose more info → run anyway.</p>'''), id="packages")}

{band(sheet(folio("02", "what’s new"), f'''
    <article class="release">
      <p class="meta release__date">v{VERSION} · {RELEASE_YEAR}</p>
      <h2>what’s new in {VERSION}</h2>
      <p>a refreshed V6 interface with 51 redrawn icons and the classic ribbon menu back, alongside
        a redesigned <strong>unified inbox</strong>, <strong>three list densities</strong>,
        <strong>schedule send</strong>, <strong>insert free slots</strong> while composing,
        <strong>contact timelines</strong>, natural-language quick-add for calendar and tasks, a
        guided <strong>mail migration wizard</strong> (Thunderbird, Apple Mail, Gmail Takeout,
        Outlook / Proton) and a <strong>sync &amp; health doctor</strong>.</p>
      <p>under the hood: duplicate-send protection, offline tracker-pixel blocking and tracking-link
        cleaning, SQLCipher encrypted cache and draft recovery, S/MIME and OpenPGP support,
        least-privilege permissions per window, faster startup with smaller bundles, improved local
        AI with Ollama (8K context, cancellation, local hybrid search), Turkish-Q and international
        keyboard shortcuts, and full translation parity across 64 languages.</p>
      <p>already using guvercin? update from settings → updates, or install the new package over
        the old one.</p>
      <p>{ext(LATEST_RELEASE, "release notes")} · {ext(f"{ASSET_BASE}/{SHA256SUMS}", SHA256SUMS)}</p>
    </article>'''), tone="deep", id="whats-new")}

{band(sheet(folio("03", "installing"), f'''
    <h2 class="band__head">installing</h2>
    <div class="cols">
      <div>
        <h3>macOS</h3>
        {steps(["open the .dmg", "drag guvercin into Applications",
                "if macOS blocks the first launch, follow "
                + ext("https://support.apple.com/en-us/102445", "Apple’s instructions")
                + " for System Settings → Privacy &amp; Security → Open Anyway."])}
      </div>
      <div>
        <h3>Windows</h3>
        {steps(["run the .exe installer", "if SmartScreen appears, choose more info → run anyway",
                "open guvercin from the Start menu."])}
      </div>
      <div>
        <h3>Linux</h3>
        {steps([f"install with <code>sudo apt install ./{DEB}</code> or <code>sudo dnf install ./{RPM}</code> — or make the AppImage executable and open it.",
                "make sure Secret Service is running and your keyring is unlocked."])}
      </div>
    </div>
    <h3 class="mt-l">what your computer needs</h3>
    {defs([("macOS", "macOS 11 Big Sur or later; Apple Silicon or Intel."),
           ("Windows", "Windows 10 or 11, 64-bit."),
           ("Linux", "a modern 64-bit distribution with WebKitGTK 4.1 and libsecret."),
           ("everywhere", "about 200 MB of disk plus room for your synced mail; 4 GB RAM; a connection for the first sync.")])}'''))}

{band(f'''<div class="split split--flip">
  <div class="reveal">{window("signin", "the add-an-account dialog with a continue with Google button and detected IMAP and SMTP server settings", "guvercin — add account")}</div>
  <div>
    {folio("04", "first run")}
    <h2 class="mt-s">add your account in three steps</h2>
    {steps(["choose “continue with Google” or Microsoft, or type your email address",
            "confirm in your browser, or fill in your IMAP and SMTP details — guvercin tries to detect them for you",
            "wait for the first sync — or run the migration wizard to import from Thunderbird, Apple Mail, Gmail Takeout, Outlook or Proton."])}
    <p>add as many accounts as you like; each keeps its own encrypted local database, and all of them meet in the unified inbox.</p>
  </div>
</div>''', tone="deep")}

{band(sheet(folio("05", "from source"), f'''
    <h2 id="build-commands">build it yourself</h2>
    <p class="lede">the source is public, and the app you download is the app you can compile.</p>
    {code_block(f"git clone {REPO}.git" + chr(10) + "cd guvercin-desktop" + chr(10) + "npm install" + chr(10) + "npm run app:build", "build-commands", "copy")}
    <p class="small">you will need Rust and the Tauri prerequisites for your platform — the
      {ext(README, "repository README")} lists them. {ext(RELEASES, "full changelog")}.</p>
    <p>having trouble? write to <a href="mailto:support@guvercin.email">support@guvercin.email</a> — we read everything.</p>''', cls="prose-sheet"))}

</main>
"""

# =========================================================== features.html ==
def chapter(n, anchor, label, title, shot_name, alt, paragraphs, bullets=None, extra=""):
    ps_ = "".join(f"<p>{p}</p>" for p in paragraphs)
    bl = ruled(bullets) if bullets else ""
    return f"""<article class="chapter" id="{anchor}">
  <div class="chapter__head">
    <div>{folio(f"{n:02d}", label)}<h2 class="mt-s">{title}</h2></div>
    <div class="chapter__text">{ps_}</div>
  </div>
  <div class="reveal">{window(shot_name, alt, "guvercin — " + label)}</div>
  {bl}{extra}
</article>
"""


CHAPTERS = [
    ("mail", "mail", "an inbox that behaves", "mail",
     "the mail view with the folder tree, message list and reading pane side by side",
     ["a V6 interface with 51 redrawn icons, the classic ribbon menu, a redesigned unified inbox "
      "and three list densities. keep as many IMAP and SMTP accounts as you like side by side, each "
      "with its own local database, notifications for all of them, and Ctrl/Cmd+1–9 to switch.",
      "full IMAP folder management, conversation view with automatic quote folding, an adjustable "
      "reading pane, and a theme and font size per account. search — including structured advanced "
      "search — keeps working offline."],
     ["live mail rules with a dry-run preview, plus local spam and sender blocking",
      "guided migration wizard for Thunderbird, Apple Mail, Gmail Takeout, Outlook and Proton",
      "open .eml and MBOX files directly; export messages as .eml or raw RFC822",
      "attachments hub, “waiting for” follow-ups and message printing"]),
    ("sign-in", "sign-in", "one click for Google and Microsoft, plain IMAP for everyone else", "signin",
     "the add-an-account dialog offering Google sign-in above a manual email and password form",
     ["a guided setup walks you through your first account. Google and Microsoft / Outlook sign-in "
      "run an OAuth2 (XOAUTH2) PKCE flow in your system browser, so your password is never typed "
      "into guvercin.",
      "for everything else, guvercin probes your provider’s servers from your address and lets you "
      "override host, port and encryption by hand: Gmail, Outlook and Hotmail, Yandex, iCloud, "
      "Fastmail, or your own server."], None),
    ("composer", "composer", "write properly", "composer",
     "a popped-out compose window with a formatting ribbon, address fields and two attached files",
     ["reply in place with inline quick reply, or open the rich-text editor with a formatting "
      "ribbon, drag-and-drop attachments and a pop-out window. use schedule send to pick when a "
      "message leaves, or insert free slots straight from your calendar while you write.",
      "drafts save locally with encrypted draft recovery, duplicate-send protection guards against "
      "double clicks, and queued sends wait in the outbox. right-click any file and choose “send "
      "with guvercin” on Windows and Linux, or drag it onto the window on macOS."], None),
    ("calendar", "calendar", "your week, in the same window", "calendar",
     "a month view of the built-in calendar with several coloured events",
     ["several calendars per account, CalDAV sync against your own server, Google Calendar sync, "
      "and .ics import and export. add events in plain words with natural-language quick-add, and "
      "drop open times straight into an email with insert free slots.",
      "it sits beside your mail rather than in another tab, which is the whole point."], None),
    ("contacts", "contacts", "an address book that is actually yours", "contacts",
     "the contacts view with a searchable list and a contact detail panel",
     ["contact lists and groups, contact timelines showing your message history with each person, "
      "vCard import and export, and Google Contacts sync.",
      "sender avatars resolve as a message opens, and addresses autocomplete while you write."], None),
    ("tasks", "tasks", "todos next to your mail", "tasks",
     "three task lists shown side by side with checkboxes, some items completed",
     ["several task lists, natural-language quick-add, one-tap clearing of finished items, and "
      "Google Tasks sync — so the thing you meant to do about that email lives beside the email."], None),
    ("offline", "offline", "a plane-friendly mail client", "offline",
     "the network panel reporting the internet as offline, with the message list still readable behind it",
     ["mailboxes sync into a local database, so mail, attachments, inline images and local hybrid "
      "search all work without a connection. outgoing mail waits safely in the outbox and replays "
      "when you are back.",
      "a built-in sync &amp; health doctor helps inspect and repair sync issues, and optional local "
      "AI runs strictly against localhost Ollama (8K context, cancellable) — never a cloud API."], None),
    ("appearance", "appearance", "make it yours", "appearance",
     "the appearance settings with light, dark and follow-system theme cards above a font picker",
     ["V6 styling with 51 redrawn icons, the classic ribbon menu, three list densities, light or "
      "dark themes, follow-system mode and custom themes imported from a file. 64 interface "
      "languages ship with full translation parity.",
      "guvercin ships with Hanken Grotesk and lets you change the reading font and size per account."],
     None),
    ("keyboard", "keyboard", "every shortcut is yours to change", "keyboard",
     "the shortcuts settings listing mail and navigation shortcuts with keycaps and toggles",
     ["single-key actions (J/K to move, E to archive, S to star), go-to chords (G then I/S/D/T for "
      "inbox, sent, drafts and trash), Ctrl/Cmd+1–9 to switch accounts, and proper support for "
      "Turkish-Q and international keyboard layouts.",
      "shortcuts are grouped into mail, navigation and tabs, view and layout, compose and "
      "application — and every one can be rebound or switched off."], None),
    ("privacy", "privacy", "designed so we never see anything", "privacy",
     "the encryption setting, with stored data encrypted using AES-256 through SQLCipher and XChaCha20, switched on",
     ["every database is SQLCipher-encrypted and cached files and recovered drafts are sealed with "
      "XChaCha20-Poly1305. that cannot be switched off, and the operating system’s credential store "
      "holds the key. S/MIME and OpenPGP signing and encryption are built in, alongside encrypted "
      ".guvercin-backup profile exports.",
      "remote images stay unloaded until you ask, tracker pixels are blocked offline and tracking "
      "parameters are cleaned from links. windows run with least-privilege permissions, and there "
      "is no telemetry, no crash reporting and no advertising anywhere in the app."], None),
]

KEYCAPS = [
    ("next / previous", ["J", "K"]), ("archive", ["E"]), ("star", ["S"]),
    ("go to inbox / sent", ["G", "I / S"]), ("go to drafts / trash", ["G", "D / T"]),
    ("switch account", ["Ctrl/Cmd", "1–9"]), ("new message", ["Ctrl", "N"]),
    ("reply", ["Ctrl", "R"]), ("search", ["Ctrl", "F"]), ("sync", ["F5"]),
    ("send", ["Ctrl", "Enter"]), ("settings", ["Ctrl", ","]),
]

LANG_SAMPLE = ('<p class="langs mt-m">English · Türkçe · Deutsch · Français · Español · Português · '
               'Русский · Українська · Polski · Nederlands · Svenska · Norsk · العربية · فارسی · '
               'हिन्दी · বাংলা · ไทย · 日本語 · 한국어 · 中文 · …and 44 more</p>')

FEATURES_INDEX = ('<nav aria-label="chapters on this page"><ol class="index" data-feature-index>'
                  + "".join(f'<li><a href="#{c[0]}"><span>{c[1]}</span></a></li>' for c in CHAPTERS)
                  + "</ol></nav>")

FEATURES_BODY = "".join(
    chapter(i, c[0], c[1], c[2], c[3], c[4], c[5], c[6],
            extra=LANG_SAMPLE if c[0] == "appearance" else "")
    for i, c in enumerate(CHAPTERS, 1)
)

FEATURES = f"""<main id="main">

{intro("features", f"everything {hl('guvercin')} does",
       "a mail client, a calendar, an address book and a task list — in one native window, on your own machine. every picture below is the real " + VERSION + " app.")}

{band(sheet(FEATURES_INDEX, FEATURES_BODY, cls="sheet--sticky"))}

{band(sheet(folio("", "the defaults"), f'''
    <h2 class="band__head">the shortcuts, if you never change a thing</h2>
    {keycaps(KEYCAPS)}'''), tone="deep")}

</main>
"""

# ======================================================== open-source.html ==
ROADMAP = [
    ("unified inbox &amp; cross-account search", "shipped", "shipped"),
    ("OpenPGP (WKD, key manager, GPG) &amp; S/MIME", "shipped", "shipped"),
    ("Microsoft / Outlook OAuth2", "shipped", "shipped"),
    ("signed Tauri auto-updater", "shipped", "shipped"),
    ("signed and notarized builds", "in progress", "doing"),
    ("a mobile companion", "planned", "planned"),
]

OPEN_SOURCE = f"""<main id="main">

{intro("source", f"{hl('source-available')}, because it is your mail",
       "email is the most personal archive most people own — password resets, contracts, the thread where you agreed the price, letters from people who are gone. software that reads an archive like that should be readable itself.")}

{band(f'''<div class="repo-label">
  <div>
    <p class="repo-label__name">guvercin-email/guvercin-desktop</p>
    <p class="mb-0">a desktop email client built with Tauri, Rust and React. mail, calendar, contacts
      and tasks, stored locally in SQLite. every line is public, so anyone can check that it does
      what this website says — and nothing else.</p>
  </div>
  {actions(btn(REPO, "open the repository", "primary", external=True),
           btn(ISSUES, "browse the issues", "ink", external=True))}
</div>''', cls="band--tight")}

{band(sheet(folio("01", "the stack"), f'''
    <h2 class="band__head">four parts, all of them boring on purpose</h2>
    {defs([("Tauri", "the native shell. one small window instead of a browser bundled per app."),
           ("Rust", "the mail engine — IMAP, SMTP and sync. memory safety matters when you parse other people’s messages."),
           ("React", "the interface. a familiar layer, so a fix does not need a new UI toolkit first."),
           ("SQLite", "SQLCipher-encrypted local storage. your mail ends up in a file you own, on a disk you own.")])}'''),
  tone="deep")}

{band(sheet(folio("02", "contribute"), f'''
    <h2 class="band__head">how to help</h2>
    <p class="lede">we are a small independent project, so each of these genuinely matters.</p>
    {contents([
        ("write code", "build from source with the snippet on the download page, pick a good first "
         "issue and open a pull request. " + ext(CONTRIB, "contributing notes") + "."),
        ("translate", "the app ships 64 languages, all contributed through the repository. a new "
         "language is one JSON file in " + ext(LOCALES, "the locales folder") + "."),
        ("report and test", "open an issue with your operating system, app version and the steps to "
         "reproduce. " + ext(ISSUES, "open an issue") + "."),
    ])}'''), id="contribute")}

{band(sheet(folio("03", "roadmap"), f'''
    <h2 class="band__head">roadmap</h2>
    <p class="small">indicative, not a promise — what we would like to do next, in no strict order.</p>
    {status_list(ROADMAP)}
    <p>want something else? {ext(ISSUES, "open an issue")} — the roadmap follows what people ask for.</p>'''),
  tone="deep", id="roadmap")}

{band(sheet(folio("04", "security"), f'''
    <div class="callout">
      <h2>security disclosure</h2>
      <p>found a vulnerability? write to <a href="mailto:support@guvercin.email">support@guvercin.email</a>
        with the details and how to reproduce it, and please give us a chance to ship a fix before
        opening a public issue.</p>
      <p>there is no bounty programme — we are a small project — but you will be credited in the
        release notes if you want to be.</p>
    </div>
    <div class="summary mt-m">
      <h3>the license, in three lines</h3>
      <p>use it for free, at home or at work, for as long as you like.</p>
      <p>read it, modify it, fork it, and share your changes under the same terms.</p>
      <p>do not sell it, or build a paid product or service whose value comes substantially from it.</p>
      <p><a href="license.html">read the full license</a></p>
    </div>'''))}

</main>
"""

# ================================================================ faq.html ==
FAQ_GROUPS = [
    ("the basics", [
        ("is guvercin really free?",
         ["yes. it is free and source-available, with no subscription, no paid tier and nothing to "
          "upgrade to. you cannot resell it, but you can use it as much as you like."]),
        ("which email providers work?",
         ["any provider that speaks IMAP and SMTP — Gmail, Outlook and Hotmail, Yandex, iCloud, "
          "Fastmail, your university, your own server. Google and Microsoft accounts can sign in "
          "with a single click."]),
        ("does guvercin give me an email address?",
         ["no. it is a client for the mailboxes you already have, not a mail provider."]),
        ("what does “guvercin” mean?",
         ["it is Turkish for pigeon — the bird that used to carry your mail."]),
        ("how finished is it?",
         [f"version {VERSION} is an early release. the people who make it use it every day, but "
          "expect rough edges, and please report them."]),
    ]),
    ("privacy &amp; security", [
        ("where is my mail stored?",
         ["in a SQLCipher-encrypted local database on your own computer. nothing reaches our "
          "servers, because there are no servers."]),
        ("do you collect analytics?",
         ["the desktop app collects no usage or crash telemetry. this website uses Google Analytics "
          "4 to count page views, and only if you allow it in the consent banner."]),
        ("is my password safe?",
         ["credentials and OAuth tokens live in the SQLCipher-encrypted local database, never in "
          "plain text, and the operating system’s credential store holds the key. with Google or "
          "Microsoft sign-in, the app never sees your password at all."]),
        ("can senders tell that I opened their email?",
         ["no — remote images stay unloaded until you ask, tracker pixels are blocked offline, and "
          "tracking parameters are stripped from links before you open them."]),
        ("does the local AI send my mail to the cloud?",
         ["no. AI features are optional and talk only to a local Ollama instance on your own "
          "machine. if you never turn it on, nothing runs."]),
        ("what happens to my data if I uninstall?",
         ["settings offers a proper uninstall that asks whether your local data should be erased "
          "or kept for a future reinstall."]),
    ]),
    ("installing &amp; using", [
        ("does it work offline?",
         ["yes. synced mail, attachments and search work with no connection, and anything you do "
          "is replayed when you reconnect."]),
        ("can I move my mail from another app?",
         ["yes. the built-in migration wizard guides you through importing from Thunderbird, Apple "
          "Mail, Gmail Takeout, Outlook and Proton, or you can import MBOX and .eml files directly."]),
        ("macOS says the developer cannot be verified.",
         ["after the first launch attempt, use System Settings → Privacy &amp; Security → Open "
          "Anyway."]),
        ("Windows shows a SmartScreen warning.",
         ["choose more info, then run anyway. the installer is not code-signed yet."]),
        ("can I use it on Linux?",
         ["yes, with the .deb, .rpm or AppImage package. you will need WebKitGTK and libsecret, "
          "which most desktops already have."]),
        ("how do I upgrade from an earlier version?",
         ["quit guvercin and install the new package over the old one (or replace the AppImage). "
          "you can export an encrypted .guvercin-backup profile first if you like."]),
        ("can I use guvercin at work?",
         ["yes, for internal use. the only thing you may not do is sell it or build a paid service "
          "out of it."]),
        ("how do I make guvercin my default mail app?",
         ["it offers this on first launch, and you can change it later in settings — after that, "
          "mailto: links open a compose window."]),
        ("can I change the keyboard shortcuts?",
         ["all of them, one by one, in settings."]),
        ("is there a mobile app?",
         ["not today. a companion app is on the roadmap, nothing more."]),
        ("how do I report a bug or ask for a feature?",
         [f'open an issue on {ext(ISSUES, "GitHub")}, or write to '
          '<a href="mailto:support@guvercin.email">support@guvercin.email</a> with your operating '
          'system, the app version and what you did before it broke.']),
    ]),
]

FAQ_BODY = "".join(
    f'<div class="qa-group">{sheet(folio(f"{i:02d}", t), faq(items))}</div>'
    for i, (t, items) in enumerate(FAQ_GROUPS, 1)
)

FAQ = f"""<main id="main">

{intro("faq", f"questions &amp; {hl('answers')}",
       "the things people ask before and after they install it. if yours is not here, write to us — a person reads that address.")}

{band(FAQ_BODY)}

{band(sheet(folio("", "still stuck"), f'''
    <h2 class="band__head">still need a hand?</h2>
    <div class="envelopes">
      {envelope("to", "support@guvercin.email", "re", "help with guvercin",
                "write with your operating system and app version. we read everything.")}
      {envelope("to", ISSUES, "re", "a bug",
                "open an issue with the steps to reproduce it, and it goes straight to the people who can fix it.")}
    </div>'''), tone="deep")}

</main>
"""

# ============================================================ contact.html ==
CONTACT = f"""<main id="main">

{intro("contact", f"get in {hl('touch')}",
       "a small independent project, reachable by actual email. expect a reply within a few days rather than a few minutes.")}

{band(sheet(folio("01", "addresses"), f'''
    <h2 class="visually-hidden">ways to reach us</h2>
    <div class="envelopes">
      {envelope("to", "hello@guvercin.email", "re", "general &amp; partnerships",
                "questions about the project, press, collaborations.")}
      {envelope("to", "support@guvercin.email", "re", "support &amp; bug reports",
                "trouble installing, an account that will not connect, something that crashed. your operating system and app version get you a faster answer.",
                "security issues go here too — please hold off on a public issue until there is a fix.")}
      {envelope("to", ISSUES, "re", "developers",
                "feature requests, patches, and anything best discussed in public.",
                ext(DISCUSSIONS, "GitHub Discussions") + " are open as well.")}
    </div>'''), cls="band--tight")}

{band(sheet(folio("02", "before you write"), f'''
    <div class="prose">
      {ruled([
          'check the <a href="faq.html">faq</a> — most installation questions are answered there.',
          "check the " + ext(ISSUES, "open issues") + " in case someone has already reported it.",
          "include your operating system and your guvercin version, from settings → about.",
      ])}
      <p class="small">there is no contact form on this page, because there is no backend to receive
        one. nothing you send goes anywhere except an inbox.</p>
    </div>'''), tone="deep")}

</main>
"""

# ============================================================ privacy.html ==
PRIVACY_TOC = [
    ("app", "the app"), ("third-parties", "third parties"),
    ("analytics", "analytics and telemetry"), ("website", "the website"),
    ("email", "email"), ("children", "children"), ("rights", "your rights"),
    ("changes", "changes"),
]

PRIVACY = f"""<main id="main">

{intro("privacy", f"{hl('privacy')} policy",
       "the short version: guvercin has no servers, so there is nothing for us to collect. this page explains that in more detail.",
       '<p class="meta">last updated 11 December 2026</p>')}

{band(sheet(
    '<nav aria-label="on this page"><ul class="toc">'
    + "".join(f'<li><a href="#{a}">{l}</a></li>' for a, l in PRIVACY_TOC) + "</ul></nav>",
    '''<div class="prose legal">
    <p>guvercin is a source-available desktop email application. this policy covers both the
      guvercin.email website and the desktop app.</p>

    <h2 id="app">the app</h2>
    <p>guvercin runs entirely on your own computer. your messages, drafts, attachments, calendar
      events, contacts and tasks are stored in a SQLCipher-encrypted local database on your device,
      with cached files and recovered drafts sealed using XChaCha20-Poly1305. your account
      credentials and OAuth tokens are stored inside that encrypted database, never in plain text,
      and the operating system’s credential store holds the database key. we operate no servers,
      no accounts and no cloud storage — your data is never uploaded to us, because there is
      nowhere for it to go.</p>

    <h2 id="third-parties">third parties</h2>
    <p>when you add an account, the app connects directly from your computer to your own email,
      calendar or contacts provider (for example Gmail, Outlook, Yandex, or your own IMAP/SMTP or
      CalDAV server). those connections are governed by that provider’s privacy policy. remote
      images inside messages are not loaded until you choose to load them, tracker pixels are
      blocked offline and tracking parameters are stripped from links locally. optional AI features
      connect only to a local Ollama instance on your own machine. sender avatars may be requested
      from third-party services and can be turned off in settings. opening a link in an email opens
      it in your own browser.</p>

    <h2 id="analytics">analytics and telemetry</h2>
    <p>the app collects no analytics, no usage statistics and no crash telemetry, and it contains
      no advertising or tracking code. once a day it asks GitHub for a small file listing the newest
      release, so it can offer updates; that request carries nothing about you or your mail, and you
      can switch it off in settings → general.</p>

    <h2 id="website">the website</h2>
    <p>guvercin.email is a static site. if, and only if, you choose “allow” in the consent banner,
      Google Analytics 4 measures page views and estimates unique visitors, with IP anonymisation
      turned on. Google may then process usage and device data under its own privacy terms. if you
      choose “no thanks” or ignore the banner, nothing is loaded from Google. your choice is stored
      in your browser; <button type="button" class="btn btn--ghost" data-consent-reset>change your
      analytics choice</button>. your theme and language preference are stored in your browser
      too. our hosting provider may keep standard server logs (IP address, browser type, requested
      page) for security and reliability. downloads are served from GitHub, whose own privacy
      policy applies when you download a release.</p>

    <h2 id="email">email</h2>
    <p>if you write to <a href="mailto:hello@guvercin.email">hello@guvercin.email</a> or
      <a href="mailto:support@guvercin.email">support@guvercin.email</a>, we keep your message and
      address only as long as it takes to answer you and keep a record of the issue, and we never
      use them for marketing.</p>

    <h2 id="children">children</h2>
    <p>guvercin is not directed at children under 13.</p>

    <h2 id="rights">your rights</h2>
    <p>because we hold no personal data about you, there is nothing for us to export or delete —
      your data is already in your own hands, on your own disk. if you have written to us and want
      that correspondence deleted, ask and we will delete it.</p>

    <h2 id="changes">changes</h2>
    <p>if this policy changes, the date above will be updated and the change will be visible in the
      website’s public repository history.</p>

    <p>questions: <a href="mailto:hello@guvercin.email">hello@guvercin.email</a></p>
    </div>''', cls="sheet--sticky"))}

</main>
"""

# ============================================================ license.html ==
LICENSE = f"""<main id="main">

{intro("license", hl("license"),
       "free to use, free to read, free to modify — not for resale.")}

{band(sheet(folio("", "in short"), f'''<div class="prose legal">
    <div class="summary">
      <p><strong>guvercin is licensed under the Apache License 2.0 with the Commons Clause
        condition.</strong></p>
      <p><strong>you may:</strong> use it for free at home or at work; read, study and modify the
        source; fork it and share your changes; redistribute it under these same terms.</p>
      <p><strong>you may not:</strong> sell the software, resell it, charge a subscription for it,
        or offer a paid product or service whose value comes substantially from it.</p>
    </div>

    <h2>an honest note about the words</h2>
    <p>the Commons Clause is an extra condition on top of Apache 2.0. because of it, guvercin is
      source-available rather than OSI-approved open source. that is why this site says
      source-available: the source is public and you can build it yourself, but it is not open
      source in the OSI sense.</p>

    <h2>copyright</h2>
    <p>copyright (c) 2026 Hidayet Erdem / guvercin / Herdem.</p>

    <h2>third-party notices</h2>
    <p>the app ships the Hanken Grotesk typeface under the SIL Open Font License. the remaining
      dependency licenses are listed in the repository.</p>

    {actions(btn(LICENSE_FILE, "read the full license text", "ink", external=True))}
    </div>'''))}

</main>
"""

# ================================================================ 404.html ==
NOTFOUND = f"""<main id="main">
<section class="lost">
  <div class="wrap">
    <div class="lost__grid">
      {stamp("return to sender", "lg")}
      <div>
        {folio("404", "address unknown")}
        <h1 class="mt-s">this page {hl("flew off")}</h1>
        <p class="lede">the pigeon could not find that address. it happens.</p>
        {actions(btn("index.html", "go home", "primary", "lg"),
                 btn("download.html", "download guvercin", "ink", "lg"))}
      </div>
    </div>
  </div>
</section>
</main>
"""


PAGES = [
    ("index.html",
     "guvercin — free &amp; source-available desktop email client for macOS, Windows and Linux",
     "a free, source-available email client for macOS, Windows and Linux. keep your mail, calendar, contacts and tasks in one app, on your own computer.",
     "index.html", INDEX, JSONLD, True),
    ("download.html",
     "download guvercin — macOS, Windows and Linux",
     "download guvercin free for macOS, Windows or Linux. .dmg, .exe, .deb and .rpm builds, install "
     "steps, system requirements and the source to build it yourself.",
     "download.html", DOWNLOAD, "", True),
    ("features.html",
     "features — guvercin",
     "mail, calendar, contacts, tasks, offline sync, 64 languages and rebindable shortcuts, in one "
     "native window. see what guvercin does, then download it free.",
     "features.html", FEATURES, "", True),
    ("open-source.html",
     "source available — guvercin",
     "guvercin is public source you can read, build and contribute to: Tauri, Rust, React and "
     "SQLite. see the repository, the roadmap and how to help.",
     "open-source.html", OPEN_SOURCE, "", True),
    ("faq.html",
     "faq &amp; support — guvercin",
     "answers about guvercin: what it costs, which providers work, where your mail is stored, "
     "installing on macOS, Windows and Linux, and how to get help.",
     "faq.html", FAQ, "", True),
    ("contact.html",
     "contact — guvercin",
     "get in touch with the guvercin project by email: general questions, support and bug reports, "
     "or GitHub for anything best discussed in public.",
     "contact.html", CONTACT, "", True),
    ("privacy.html",
     "privacy policy — guvercin",
     "guvercin has no servers, no accounts and no telemetry, so there is nothing for us to collect. "
     "read how the desktop app and this website handle your data.",
     "privacy.html", PRIVACY, "", False),
    ("license.html",
     "license — guvercin",
     "guvercin is licensed under the Apache License 2.0 with the Commons Clause: free to use, read "
     "and modify at home or at work, but not to sell or resell.",
     "license.html", LICENSE, "", False),
    ("404.html",
     "page not found — guvercin",
     "that page does not exist on guvercin.email. head back home, or download the free, "
     "source-available guvercin email client for macOS, Windows and Linux.",
     "404.html", NOTFOUND, '<meta name="robots" content="noindex">\n', False),
]

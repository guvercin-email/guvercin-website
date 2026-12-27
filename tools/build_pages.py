#!/usr/bin/env python3
"""Generate the static guvercin.email site.

The masthead, the closing airmail letter and the colophon live here once, which is why
they are identical markup on every page. Page bodies come from content_en.py
and content_tr.py. English is written to the site root, Turkish to /tr/.

    python3 tools/build_pages.py

The output is plain static HTML; the deployed site has no build step.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from common import (  # noqa: E402
    OUT, SITE, REPO, RELEASES, ISSUES, TRY, VERSION, RELEASE_YEAR, LANGUAGES, WEB_LANGS,
    actions, btn, ext, postmark, ps, stamp,
)
import content_en  # noqa: E402
import content_tr  # noqa: E402

CONTENT = [content_en, content_tr]


# --------------------------------------------------------------------- head --
def head(mod, page, title, desc, extra=""):
    """<head> for one page. `up` walks back out of a language directory."""
    up = "../" if mod.DIR else ""
    slug = "" if page == "index.html" else page
    canonical = SITE + "/" + mod.DIR + slug
    alts = "\n".join(
        '<link rel="alternate" hreflang="%s" href="%s/%s%s">'
        % (code, SITE, WEB_LANGS[code], slug)
        for code in ("en", "tr")
    )
    return f"""<!doctype html>
<html lang="{mod.LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canonical}">
{alts}
<link rel="alternate" hreflang="x-default" href="{SITE}/{slug}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="guvercin">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canonical}">
<meta property="og:locale" content="{mod.LOCALE}">
<meta property="og:image" content="{SITE}/assets/img/og-card.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="the guvercin dove mark and the wordmark on a charcoal background">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{SITE}/assets/img/og-card.png">
<meta name="theme-color" content="#FBF7EA" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#1D1B18" media="(prefers-color-scheme: dark)">
<link rel="icon" href="{up}assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="{up}assets/img/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="{up}assets/img/apple-touch-icon.png">
<link rel="manifest" href="{up}site.webmanifest">
<link rel="preload" href="{up}assets/fonts/HankenGrotesk-latin.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{up}assets/css/style.css">
<!-- Google Analytics 4 loads only after the visitor accepts it in the consent banner
     (assets/js/main.js). Without a stored "granted" choice nothing is requested from Google. -->
<script>
  window.GA_MEASUREMENT_ID = "G-8LWJP0L3E1";
  window.guvercinLoadAnalytics = function () {{
    if (window.guvercinAnalyticsLoaded || !/^G-[A-Z0-9]+$/.test(window.GA_MEASUREMENT_ID)) return;
    window.guvercinAnalyticsLoaded = true;
    var gaScript = document.createElement("script");
    gaScript.async = true;
    gaScript.src = "https://www.googletagmanager.com/gtag/js?id=" + window.GA_MEASUREMENT_ID;
    document.head.appendChild(gaScript);
    window.dataLayer = window.dataLayer || [];
    window.gtag = function () {{ window.dataLayer.push(arguments); }};
    window.gtag("js", new Date());
    window.gtag("config", window.GA_MEASUREMENT_ID, {{ anonymize_ip: true }});
  }};
  try {{
    if (localStorage.getItem("guvercin-analytics") === "granted") window.guvercinLoadAnalytics();
  }} catch (e) {{}}
</script>
<script>
/* Only the English home page (x-default) follows a saved choice or the browser
   language. Every other URL, including /tr/, opens exactly as linked. */
(function(){{document.documentElement.classList.add("js");try{{var t=localStorage.getItem("guvercin-theme");if(!t){{t=window.matchMedia&&window.matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light";}}document.documentElement.setAttribute("data-theme",t);}}catch(e){{}}
try{{var here="{mod.LANG}",saved=null;try{{saved=localStorage.getItem("guvercin-lang");}}catch(e2){{}}
var want=saved||((navigator.language||"en").toLowerCase().indexOf("tr")===0?"tr":"en");
if(here==="en"&&"{slug}"===""&&want==="tr"&&location.protocol.indexOf("http")===0){{location.replace("/tr/"+location.search+location.hash);}}}}catch(e3){{}}}})();
</script>
{extra}</head>
<body>
"""


# ------------------------------------------------------------------ header --
GITHUB_ICON = (
    '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
    '<path d="M9 19c-5 1.5-5-2.5-7-3m14 6v-3.87a3.37 3.37 0 0 0-.94-2.61c3.14-.35 6.44-1.54 '
    '6.44-7A5.44 5.44 0 0 0 20 4.77 5.07 5.07 0 0 0 19.91 1S18.73.65 16 2.48a13.38 13.38 0 0 0-7 0'
    'C6.27.65 5.09 1 5.09 1A5.07 5.07 0 0 0 5 4.77a5.44 5.44 0 0 0-1.5 3.78c0 5.42 3.3 6.61 6.44 7'
    'A3.37 3.37 0 0 0 9 18.13V22"/></svg>'
)
SUN_ICON = (
    '<svg class="icon-sun" width="20" height="20" viewBox="0 0 24 24" fill="none" '
    'stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true">'
    '<circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M4.2 4.2l1.6 1.6'
    'M18.2 18.2l1.6 1.6M2.5 12h2.2M19.3 12h2.2M4.2 19.8l1.6-1.6M18.2 5.8l1.6-1.6"/></svg>'
)
MOON_ICON = (
    '<svg class="icon-moon" width="20" height="20" viewBox="0 0 24 24" fill="none" '
    'stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round" '
    'aria-hidden="true"><path d="M20.5 14.3A8.5 8.5 0 0 1 9.7 3.5a8.5 8.5 0 1 0 10.8 10.8Z"/></svg>'
)
MENU_ICON = (
    '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" '
    'stroke-width="1.7" stroke-linecap="round" aria-hidden="true">'
    '<path d="M4 8h16M4 16h16"/></svg>'
)


def mark(up, w=30, h=28):
    return (
        f'<img class="mark-light" src="{up}assets/img/logo-mark-light.svg" width="{w}" height="{h}" alt="">'
        f'<img class="mark-dark" src="{up}assets/img/logo-mark-dark.svg" width="{w}" height="{h}" alt="">'
    )


def lang_toggle(mod, page):
    """Inline en / tr switch. Each link records the choice (main.js reads
    [data-lang-link]) so the head redirect stops guessing afterwards."""
    slug = "" if page == "index.html" else page
    out = []
    for code in WEB_LANGS:
        href = "/" + WEB_LANGS[code] + slug
        cur = ' aria-current="true"' if code == mod.LANG else ""
        out.append(
            f'<a href="{href}" hreflang="{code}" lang="{code}" data-lang-link="{code}"{cur}>{code}</a>'
        )
    return (f'<div class="lang-toggle" role="group" aria-label="{mod.S["lang_label"]}">'
            + '<span aria-hidden="true">/</span>'.join(out) + "</div>")


def header(mod, active, page):
    S = mod.S
    up = "../" if mod.DIR else ""
    items, mobile = [], []
    for href, label in S["nav"]:
        cur = ' aria-current="page"' if href == active else ""
        items.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
        mobile.append(f'<li><a href="{href}"{cur}>{label}</a></li>')
    mobile.append(f'<li><a href="{TRY}" target="_blank" rel="noopener">{S["try_nav"]}</a></li>')
    mobile.append(f'<li><a href="{REPO}" target="_blank" rel="noopener">github</a></li>')
    return f"""<a class="skip-link" href="#main">{S["skip"]}</a>
<header class="masthead">
  <div class="wrap masthead__inner">
    <a class="brand" href="index.html" aria-label="{S["home_label"]}">{mark(up)}<span class="brand__word">guvercin</span></a>
    <nav class="nav" aria-label="{S["nav_label"]}">
      <ul>{''.join(items)}</ul>
    </nav>
    <div class="masthead__tools">
      {lang_toggle(mod, page)}
      <button class="tool theme-toggle" type="button" aria-label="{S["theme_label"]}">{SUN_ICON}{MOON_ICON}</button>
      <a class="tool tool--gh" href="{REPO}" target="_blank" rel="noopener" aria-label="{S["github_label"]}">{GITHUB_ICON}</a>
      <a class="btn btn--primary btn--sm masthead__cta" href="download.html">{S["download"]}</a>
      <button class="tool nav-toggle" type="button" aria-label="{S["menu_label"]}" aria-expanded="false" aria-controls="mobile-menu">{MENU_ICON}</button>
    </div>
  </div>
</header>
<div class="mobile-panel" id="mobile-menu" hidden>
  <ul>{''.join(mobile)}</ul>
</div>
"""


# ------------------------------------------------------------ closing note --
def cta(mod):
    """The closing 'airmail letter' that ends most pages."""
    S = mod.S
    return f"""<section class="band band--closing" aria-labelledby="closing-title">
  <div class="wrap">
    <div class="letter airmail">
      <div class="letter__body">
        <h2 id="closing-title">{S["cta_h2"]}</h2>
        <p class="lede">{S["cta_p"]}</p>
        {actions(
            btn("download.html", S["cta_primary"], "primary", "lg", attrs='data-os-button="long"'),
            btn(REPO, S["cta_secondary"], "ink", "lg", external=True),
            note=S["cta_small"])}
        {ps(S["ps"], ext(TRY, S["cta_try"]))}
      </div>
      <div class="letter__corner">
        {stamp()}
        {postmark("guvercin.email", "v" + VERSION, RELEASE_YEAR)}
      </div>
    </div>
  </div>
</section>
"""


# ----------------------------------------------------------- language picker --
def lang_picker(mod, page):
    """The footer list of every language. English and Turkish are real pages
    and navigate; the other 62 ship in the desktop app and are shown, honestly,
    as app-only."""
    S = mod.S
    slug = "" if page == "index.html" else page
    site_opts, app_opts = [], []
    for code, name in LANGUAGES:
        if code in WEB_LANGS:
            target = "/" + WEB_LANGS[code] + slug
            sel = " selected" if code == mod.LANG else ""
            site_opts.append(f'<option value="{target}" data-lang="{code}"{sel}>{name}</option>')
        else:
            app_opts.append(f'<option value="" disabled>{name}</option>')
    nl = chr(10)
    return f"""      <div class="lang-picker">
        <label for="lang-select">{S["lang_label"]}</label>
        <select id="lang-select" class="lang-select">
          <optgroup label="{S["lang_site"]}">
{nl.join('            ' + o for o in site_opts)}
          </optgroup>
          <optgroup label="{S["lang_app"]} ({len(LANGUAGES)})">
{nl.join('            ' + o for o in app_opts)}
          </optgroup>
        </select>
        <p class="small">{S["lang_note"]}</p>
      </div>
"""


def footer(mod, page):
    S = mod.S
    up = "../" if mod.DIR else ""

    def col(title, links):
        lis = "".join(
            f'<li><a href="{h}" target="_blank" rel="noopener">{l}</a></li>' if h.startswith("http")
            else f'<li><a href="{h}">{l}</a></li>'
            for h, l in links
        )
        return f'<div class="colophon__col"><h2>{title}</h2><ul>{lis}</ul></div>'

    cols = "".join([
        col(S["f_product"], [("features.html", S["f_features"]), ("download.html", S["f_download"]),
                             (TRY, S["f_try"]), ("download.html#whats-new", S["f_beta"]),
                             (RELEASES, S["f_changelog"])]),
        col(S["f_project"], [(REPO, S["f_github"]), ("open-source.html#contribute", S["f_contribute"]),
                             ("open-source.html#roadmap", S["f_roadmap"]), ("license.html", S["f_license"])]),
        col(S["f_support"], [("faq.html", S["f_faq"]), ("contact.html", S["f_contact"]),
                             (ISSUES, S["f_bug"]), ("privacy.html", S["f_privacy"])]),
    ])
    return f"""<footer class="colophon">
  <div class="wrap">
    <div class="colophon__grid">
      <div class="colophon__sign">
        <p class="colophon__word">{mark(up, 34, 32)}<span>guvercin</span></p>
        <p class="colophon__tag">{S["f_tagline"]}</p>
{lang_picker(mod, page)}      </div>
      {cols}
    </div>
    <div class="colophon__base">
      <p>{S["f_copyright"]}</p>
      <p class="colophon__ver">v{VERSION} · macOS · windows · linux</p>
    </div>
  </div>
</footer>
<script src="{up}assets/js/main.js" defer></script>
</body>
</html>
"""


# ------------------------------------------------------------------- build --
def build(mod, page, title, desc, active, body, extra_head="", with_cta=True):
    up = "../" if mod.DIR else ""
    if with_cta:
        body += cta(mod)
    if up:
        # helpers write root-relative "assets/…"; walk back out of /tr/
        body = body.replace('="assets/', '="' + up + "assets/")
    html = head(mod, page, title, desc, extra_head) + header(mod, active, page) + body
    html += footer(mod, page)
    if page == "404.html":
        # the host serves this file for any missing URL at any depth, so every
        # local path on it must be absolute
        html = re.sub(r'(href|src)="(?:\.\./)?assets/', r'\1="/assets/', html)
        html = re.sub(r'href="(?:\.\./)?site\.webmanifest"', 'href="/site.webmanifest"', html)
        html = re.sub(r'href="([a-z0-9-]+\.html(?:#[^"]*)?)"', r'href="/' + mod.DIR + r'\1"', html)
    directory = os.path.join(OUT, mod.DIR) if mod.DIR else OUT
    os.makedirs(directory, exist_ok=True)
    with open(os.path.join(directory, page), "w", encoding="utf-8") as f:
        f.write(html)
    n = len(desc)
    flag = "" if 140 <= n <= 160 else "  <-- CHECK"
    print(f"  {mod.DIR}{page:20} desc={n}{flag}")


if __name__ == "__main__":
    for mod in CONTENT:
        print(f"[{mod.LANG}]")
        for page, title, desc, active, body, extra, with_cta in mod.PAGES:
            build(mod, page, title, desc, active, body, extra, with_cta)

    manifest = """{
  "name": "guvercin",
  "short_name": "guvercin",
  "description": "source-available email, on your own machine",
  "start_url": "/",
  "display": "browser",
  "background_color": "#FBF7EA",
  "theme_color": "#4A4B4B",
  "icons": [
    { "src": "assets/img/icon-192.png", "sizes": "192x192", "type": "image/png" },
    { "src": "assets/img/icon-512.png", "sizes": "512x512", "type": "image/png" },
    { "src": "assets/img/favicon.svg", "sizes": "any", "type": "image/svg+xml" }
  ]
}
"""
    open(os.path.join(OUT, "site.webmanifest"), "w").write(manifest)

    slugs = ["", "download.html", "features.html", "open-source.html", "faq.html",
             "contact.html", "privacy.html", "license.html"]
    prio = {"": "1.0", "download.html": "0.9", "features.html": "0.8"}
    entries = []
    for slug in slugs:
        for code in ("en", "tr"):
            loc = f"{SITE}/{WEB_LANGS[code]}{slug}"
            links = "\n".join(
                '    <xhtml:link rel="alternate" hreflang="%s" href="%s/%s%s"/>'
                % (c, SITE, WEB_LANGS[c], slug) for c in ("en", "tr")
            )
            entries.append(
                f"  <url>\n    <loc>{loc}</loc>\n{links}\n"
                f"    <lastmod>2026-12-27</lastmod>\n"
                f"    <priority>{prio.get(slug, '0.6')}</priority>\n  </url>"
            )
    open(os.path.join(OUT, "sitemap.xml"), "w").write(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n'
        '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + "\n".join(entries) + "\n</urlset>\n"
    )

    open(os.path.join(OUT, "robots.txt"), "w").write(
        "User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n" % SITE
    )
    print("wrote site.webmanifest, sitemap.xml, robots.txt")

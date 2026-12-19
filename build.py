"""Build the Glean website: data/faces.json + templates/ -> static pages.

    python build.py

Standard library only. Every value from faces.json is escaped before it
reaches a template; the templates hold the only raw HTML. The same input
gives byte-identical pages. The pages are committed and GitHub Pages
serves them as they are.

The site has three sections, faces, apps and games, a tab each under the
header: a grid of cards (the faces' is the home page, the others are at
/apps/ and /games/) and a page per item at /<section>/<slug>/. faces.json
may leave apps and games out; a section with nothing in it says its first
are on the way, and names nothing. An app or game also carries its kind
("Data field") and its own watches; a face carries its own watches only
when it runs on fewer than the help page lists. A face category with at
least CATEGORY_MIN faces has its own page, /faces/<category>/, linked from
the home page and from its faces. The home page also filters by price:
All, Paid (/faces/paid/) and Free trial (/faces/trial/), from each face's
"paid" and "trial" flags; a filter that would list no face, or every face,
has no page.

Each language of i18n.py beyond English has the same pages under /<code>/
(/de/, /de/faces/gren/), for the items data/tr/<code>.json translates:
their listing's title and full description in that language, the site's
own words from i18n.py. Every page names its other languages (hreflang)
and links them in the footer. Help, privacy, the sales pages and the 404
are English only.

When faces.json carries an "unlock" block (the export writes it once a
trial edition sells through Paddle), the site also gets /unlock/, where a
code for a face's trial edition is bought, and the terms and refund pages
Paddle's review asks for, linked from every page's footer.

Every list page beyond the tabs (a category's, a theme's, a price
filter's) ends, under its grid, with a few paragraphs of its own: what
someone searching for those faces wants to know, in each language's own
words, from words/<code>.py (see guide()).
"""
import html
import importlib.util
import json
import re
import shutil
import sys
from pathlib import Path
from string import Template

sys.path.insert(0, str(Path(__file__).resolve().parent))
import i18n  # noqa: E402

BASE = "https://glean-watch.github.io/"
HERE = Path(__file__).resolve().parent
EAGER = 3  # the cards above the fold load at once, the rest lazily
# The item pages' gallery: its own file, nothing inline.
GALLERY_JS = '<script src="/assets/gallery.js" defer></script>'
# The language menu closes on a click elsewhere: on every page that has it.
MENU_JS = '<script src="/assets/menu.js" defer></script>'
# The unlock page's scripts: Paddle's checkout, then the page's own.
PADDLE_JS = "https://cdn.paddle.com/paddle/v2/paddle.js"
UNLOCK_JS = ('<script src="%s" defer></script>\n<script src="/assets/unlock.js?v=2" defer></script>'
             % PADDLE_JS)
ENVS = ("live", "sandbox")
SECTIONS = ("faces", "apps", "games")
TAB = {"faces": "", "apps": "apps/", "games": "games/"}  # each tab's page; the faces' is home
SLUG = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
# A face category gets its own page from this many faces: fewer would be
# a thin page that only repeats the faces' own.
CATEGORY_MIN = 3
# The search engines' site-ownership tags, each written on the home page once
# its value is filled in (Search Console, Bing Webmaster Tools). The values
# are public by design: each only proves who may read the site's reports.
VERIFY = {"google-site-verification": "4PEZzT9MYKGHM9pmV8waqmkdYDirJownE4EssRq56Mc", "msvalidate.01": ""}
# IndexNow (Bing, Yandex, Seznam, Naver): the key is public by design, served
# as /<key>.txt holding itself, which proves the site is ours when a ping
# names a changed page.
INDEXNOW = "59d1a24d1982fd245712b913e5b60469"
# Glean elsewhere, for the structured data's sameAs.
SAME_AS = ("https://www.facebook.com/gleanwatchfaces", "https://www.instagram.com/gleanwatchfaces/",
           "https://ko-fi.com/glean")
RELATED = 3  # the "more" cards under an item, one row of the grid
# The price filters beside All, by folder under /faces/: the face's flag of
# the same name. Their folders are taken: no face or category may use them.
FILTERS = ("paid", "trial")
# Themes: faces from any style that people look for together ("christmas
# garmin watch face", "garmin instinct watch faces"). A face is in one when
# its English name and subtitle match the words, or it lists the watch line
# among its own watches. A theme's page is /faces/<slug>/, as a category's,
# when it has at least CATEGORY_MIN faces; its words are i18n's theme_<slug>,
# theme_<slug>_title and theme_<slug>_line.
THEMES = (
    ("christmas", re.compile(r"\b(christmas|xmas)\b", re.I), None),
    ("big-numbers", re.compile(r"\b(big|large|huge)\b|\beasy read\b", re.I), None),
    ("data", re.compile(r"\bdata\b", re.I), None),
    ("instinct", None, "Instinct"),
    ("halloween", re.compile(r"\bhalloween\b|\bjack-o'-lantern\b", re.I), None),
)
DESCRIPTION_MAX = 160  # a translated page's description, cut at a word
# A list page's guide: words/<code>.py's PAGES, {page slug: text}. The text
# is blocks split by blank lines: "## " opens a heading, anything else is a
# paragraph. [[target]] or [[target|words]] is a link: a face's slug (its
# name the default words), another list page's slug, help or help#anchor,
# unlock. {n} is the page's count of faces. Everything else is escaped.
LINK = re.compile(r"\[\[([a-z0-9#-]+)(?:\|([^\]]+))?\]\]")
# A guide's cards, a block of its own: [[cards:kol,gitter,flyg]].
CARDS = re.compile(r"\[\[cards:([a-z0-9-]+(?:,[a-z0-9-]+)*)\]\]")
GUIDE_KEYS = {"slug", "date", "title", "h1", "description", "text"}


def esc(s):
    return html.escape(str(s), quote=True)


def load(site):
    """faces.json, with "tr": {code: {slug: words}} from data/tr/."""
    site = Path(site)
    data = json.loads((site / "data" / "faces.json").read_text(encoding="utf-8"))
    tr_dir = site / "data" / "tr"
    data["tr"] = ({f.stem: json.loads(f.read_text(encoding="utf-8"))
                   for f in sorted(tr_dir.glob("*.json"))} if tr_dir.exists() else {})
    data["words"] = {}
    for f in sorted((site / "words").glob("*.py")):
        spec = importlib.util.spec_from_file_location("words_" + f.stem.replace("-", "_"), f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        data["words"][f.stem] = mod.PAGES
    data["guides"] = {}
    for f in sorted((site / "guides").glob("*.py")):
        spec = importlib.util.spec_from_file_location("guides_" + f.stem.replace("-", "_"), f)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        data["guides"][f.stem] = list(mod.GUIDES)
    return data


def template(site, name):
    return Template((Path(site) / "templates" / (name + ".html")).read_text(encoding="utf-8"))


def pre(lang):
    """A language's folder under the site: '' for English, 'de/'."""
    return "" if lang == "en" else lang + "/"


# Regions that read a language's page though its own code names another:
# zh-cn alone is mainland China, where Garmin sells no paid app.
REGIONS = {"zh-cn": ("zh-sg", "zh-my"), "zh-tw": ("zh-hk", "zh-mo")}


def alternate_links(alternates):
    """hreflang links to every language of a page, English the default."""
    if not alternates or len(alternates) < 2:
        return ""
    links = ['<link rel="alternate" hreflang="%s" href="%s">' % (r, esc(BASE + alternates[c]))
             for c in i18n.CODES if c in alternates for r in (c,) + REGIONS.get(c, ())]
    links.append('<link rel="alternate" hreflang="x-default" href="%s">' % esc(BASE + alternates["en"]))
    return "\n" + "\n".join(links)


def language_line(lang, alternates):
    """The footer's links to the page in its other languages."""
    if not alternates or len(alternates) < 2:
        return ""
    links = " · ".join(
        '<a href="/%s" hreflang="%s" lang="%s"%s>%s</a>'
        % (esc(alternates[c]), c, c, ' aria-current="page"' if c == lang else "", esc(i18n.NAME[c]))
        for c in i18n.A_TO_Z if c in alternates)
    return '\n  <nav class="langs" aria-label="%s">%s</nav>' % (esc(i18n.t(lang, "language")), links)


# The header's language menu: a globe, then the language's code.
GLOBE = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><circle cx="12" cy="12" r="9"/>'
         '<path d="M3 12h18M12 3c2.5 2.6 3.8 5.6 3.8 9s-1.3 6.4-3.8 9c-2.5-2.6-3.8-5.6-3.8-9S9.5 5.6 12 3z"/></svg>')


def homes(data):
    """The languages with a home page: English, and each with a face in it."""
    if data is None:
        return ("en",)
    return tuple(c for c in i18n.A_TO_Z if c == "en" or items(data, "faces", c))


def language_menu(lang, alternates, data):
    """The header's menu of languages: each opens this page in it, or that
    language's home page where this page is English only. No script: a
    <details> opens and closes it."""
    links = []
    for c in homes(data):
        href = (alternates or {}).get(c, pre(c))
        links.append('<li><a href="/%s" hreflang="%s" lang="%s"%s>%s</a></li>'
                     % (esc(href), c, c, ' aria-current="true"' if c == lang else "",
                        esc(i18n.NAME[c])))
    if len(links) < 2:
        return ""
    return ('<details class="lang">\n  <summary aria-label="%s: %s">%s<span>%s</span></summary>\n'
            '  <ul role="list">\n  %s\n  </ul>\n</details>'
            % (esc(i18n.t(lang, "language")), esc(i18n.NAME[lang]), GLOBE, lang.upper(),
               "\n  ".join(links)))


def page(site, current, title, description, path, og_image, main, scripts="", legal="", head="",
         lang="en", alternates=None, tabs=None, data=None):
    """A whole page around `main`; `path` and `og_image` are relative to BASE.
    `current` is what to mark: a section's tab, "help", "privacy" or None.
    `legal` is the footer's line of sales pages, empty while nothing sells.
    `head` is more of the head: structured data, a robots or ownership tag.
    `alternates` is {code: path} of the page in every language it has;
    `tabs` the sections' hrefs, tab_hrefs(), English's when not given;
    `data` names the languages the header's menu offers."""
    nav = {("tab_" if k in SECTIONS else "nav_") + k:
           (' aria-current="page"' if k == current else "") for k in SECTIONS + ("help", "privacy", "guides")}
    words = {"t_" + k: esc(i18n.t(lang, k)) for k in
             ("faces", "apps", "games", "help", "privacy", "coffee", "kofi", "on_facebook",
              "on_instagram", "trademark")}
    hrefs = {"href_" + s: (tabs or {}).get(s, "/" + TAB[s]) for s in SECTIONS}
    # The header's Guides link, once there are guides.
    guides_link = ""
    if data is not None and guides_of(data, "en"):
        guides_link = '<a href="%s"%s>%s</a>\n    ' % (guides_href(data, lang), nav["nav_guides"],
                                                       esc(i18n.t(lang, "guides")))
    # The unlock page's tab, beside the sections, once the site sells codes.
    unlock_tab = ""
    if data is not None and "unlock" in data:
        unlock_tab = chr(10) + '  <a href="%s"%s>%s</a>' % (
            unlock_href(data, lang), ' aria-current="page"' if current == "unlock" else "",
            esc(i18n.t(lang, "unlock_tab")))
    menu = language_menu(lang, alternates, data)
    if menu:  # its script, which closes it on a click elsewhere, with it
        scripts = MENU_JS + ("\n" + scripts if scripts else "")
    return template(site, "base").substitute(
        unlock_tab=unlock_tab,
        lang=lang, title=esc(title), description=esc(description), canonical=esc(BASE + path),
        og_image=esc(BASE + og_image), main=main, scripts=scripts, legal=legal,
        head=head + alternate_links(alternates), languages=language_line(lang, alternates),
        menu=menu, guides_link=guides_link, **nav, **words, **hrefs)


def tab_hrefs(data, lang):
    """Each section's tab in `lang`, or in English where `lang` has none of it."""
    return {s: "/" + (pre(lang) if items(data, s, lang) else "") + TAB[s] for s in SECTIONS}


def jsonld(graph):
    """Structured data for search engines: data, not code, so the one inline
    <script> the site allows. Every <, > and & is written as its \\u escape,
    so no value can close the tag."""
    text = json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False, separators=(",", ":"), sort_keys=True)
    for c in "<>&":
        text = text.replace(c, "\\u%04x" % ord(c))
    return '<script type="application/ld+json">%s</script>' % text


ORG = {"@type": "Organization", "@id": BASE + "#org", "name": "Glean", "url": BASE}


def lines_named(data, k=5):
    """'fēnix, epix, Forerunner, Venu, vívoactive': the help's first product lines."""
    return ", ".join(w["line"] for w in data["watches"][:k])


def noun(lang, section, item):
    """What the item is, as people search for it: 'Garmin watch face',
    'Garmin-Widget', 'gra na zegarek Garmin'."""
    if section == "faces":
        return i18n.NOUN[lang]["face"]
    if section == "games":
        return i18n.NOUN[lang]["game"]
    return i18n.NOUN[lang].get(item["kind"].lower(), i18n.NOUN[lang]["app"])


def legal_line(data):
    """The footer's links to the sales pages, once the site sells codes."""
    if "unlock" not in data:
        return ""
    return ('\n  <p class="fine"><a href="/unlock/">Unlock a trial</a> · <a href="/terms/">Terms</a>'
            ' · <a href="/refunds/">Refunds</a> · <a href="/privacy/">Privacy</a></p>')


def usd(amount, lang="en"):
    """A price before tax: Paddle adds the buyer's VAT or sales tax at checkout."""
    return i18n.UNLOCK[lang]["tax"].format(price="US$%s" % amount)


def unlock_langs(data):
    """The languages the unlock page is in: every language with a home page
    while trial editions sell, English alone while none is on the store yet."""
    u = data.get("unlock")
    if u is None:
        return ()
    if not u["faces"]:
        return ("en",)
    return tuple(c for c in homes(data) if c in i18n.UNLOCK)


def unlock_href(data, lang):
    """The unlock page in `lang`, or in English where it has none."""
    return "/%sunlock/" % (pre(lang) if lang in unlock_langs(data) else "")


def unlock_page(site, data, lang="en"):
    """The checkout in `lang`, or, while no trial edition is on the store
    yet, the English page saying the first are coming (the terms and refunds
    stay up beside it, in English)."""
    u = data["unlock"]
    if not u["faces"]:
        main = template(site, "unlock_soon").substitute(days=int(u["days"]))
        return page(site, "unlock", "Unlock a trial · Glean",
                    "Glean's faces are getting free trial editions; their unlock codes will be sold here.",
                    "unlock/", data["faces"][0]["hero"]["file"], main, "", legal_line(data), data=data)
    # No face is chosen for the buyer: the menu once started on its first,
    # and a Siffra buyer paid for Glob. Each face carries its picture and
    # subtitle for the preview beside the menu (assets/unlock.js).
    w = i18n.UNLOCK[lang]
    here = unlock_href(data, lang)
    listed = {f["slug"]: f for f in data["faces"]}
    tr = data["tr"].get(lang, {})
    sub = lambda slug: (tr.get(slug) or {}).get("subtitle") or listed[slug].get("subtitle") or ""
    options = '<option value="" selected disabled>%s</option>\n' % esc(w["choose"]) + "\n".join(
        '<option value="%s" data-price="%s" data-img="/%s" data-sub="%s">%s · %s</option>'
        % (esc(f["slug"]), esc(f["price"]), esc(small(listed[f["slug"]]["icon"])),
           esc(sub(f["slug"])), esc(f["name"]), esc(usd(f["usd"], lang)))
        for f in u["faces"])
    # Each price is its face's tile: its icon, name and price, a link that
    # chooses that face in the form. The page shows US$ until Paddle gives
    # the visitor's own currency (assets/unlock.js, by data-price).
    prices = "\n".join(
        '<li><a href="%s?face=%s#unlock">%s<span class="pn">%s</span><span class="pp" data-price="%s">%s</span></a></li>'
        % (here, esc(f["slug"]), img(listed[f["slug"]]["icon"], "", True), esc(f["name"]),
           esc(f["price"]), esc(usd(f["usd"], lang)))
        for f in u["faces"])
    # The page's words; a _html one holds a link and is written as it is.
    n = i18n.days(lang, u["days"])
    words = {"u_" + k: (v if k.endswith("_html") else esc(v.format(days=n) if "{days}" in v else v))
             for k, v in w.items() if not k.startswith("m_")}
    # assets/unlock.js's messages, in the language, as the form's data-m-*.
    messages = "".join(' data-m-%s="%s"' % (k[2:], esc(v)) for k, v in w.items() if k.startswith("m_"))
    messages += ' data-tax="%s"' % esc(w["tax"])
    main = template(site, "unlock").substitute(
        env=esc(u["env"]), token=esc(u["token"]), server=esc(u["server"]),
        options=options, prices=prices, messages=messages, **words)
    langs = unlock_langs(data)
    return page(site, "unlock", w["title"], w["desc"], here.lstrip("/"),
                data["faces"][0]["hero"]["file"], main, UNLOCK_JS, legal_line(data), lang=lang,
                alternates={c: pre(c) + "unlock/" for c in langs}, tabs=tab_hrefs(data, lang),
                data=data)


def legal_page(site, data, name, title, description):
    main = template(site, name).substitute(seller=esc(data["unlock"]["seller"]),
                                           days=int(data["unlock"]["days"]))
    return page(site, None, "%s · Glean" % title, description, name + "/",
                data["faces"][0]["hero"]["file"], main, "", legal_line(data), data=data)


# How wide each picture is drawn, for srcset to pick its WebP copy: a card
# is a third of the 1100 px column, half below 900 px, all of it below 480;
# the gallery is 560 px, about 470 px beside the words from 60rem, the whole
# width below 40rem; thumbnails and icons are their own squares.
SIZES = {
    "card": "(max-width: 480px) calc(100vw - 32px), (max-width: 900px) calc(50vw - 28px), 344px",
    "slide": "(max-width: 640px) calc(100vw - 32px), (max-width: 960px) 560px, 470px",
    "thumb": "72px",
    "icon": "96px",
}


def small(pic):
    """The smallest copy of a picture: its first WebP, else its JPEG."""
    return (pic.get("srcset") or [pic])[0]["file"]


def img(pic, alt, lazy, cls=None, sizes="icon"):
    """The JPEG as src, for anything that cannot take WebP; the WebP copies
    site_export writes beside it as srcset, which every browser that can
    reads first."""
    srcset = ""
    if pic.get("srcset"):
        srcset = ' srcset="%s" sizes="%s"' % (
            ", ".join("/%s %dw" % (esc(s["file"]), int(s["w"])) for s in pic["srcset"]),
            SIZES[sizes])
    return ('<img%s src="/%s"%s width="%d" height="%d" alt="%s"%s>'
            % (' class="%s"' % cls if cls else "", esc(pic["file"]), srcset, int(pic["w"]),
               int(pic["h"]), esc(alt), ' loading="lazy"' if lazy else ""))


def items(data, section, lang="en"):
    """A section's records, newest first, in `lang`: an English record with
    its name, subtitle and description in that language, and only those the
    language has; faces.json may leave apps and games out."""
    records = data.get(section, [])
    if lang == "en":
        return records
    words = data["tr"].get(lang, {})
    return [dict(r, name=words[r["slug"]]["name"], subtitle=words[r["slug"]]["subtitle"],
                 full=words[r["slug"]]["full"]) for r in records if r["slug"] in words]


def label(section, item, lang="en"):
    """The line by an item's name: a face's category; an app's or game's
    kind and category, "Data field · Outdoor"."""
    if section == "faces":
        return i18n.word(lang, item["category"])
    return "%s · %s" % (i18n.word(lang, item["kind"]), i18n.word(lang, item["category"]))


def card(section, item, lazy, lang="en"):
    shot = item["images"][0]
    if lang == "en":
        alt, pitch = shot["alt"], item["pitch"]
    else:  # the ad copy's line is English; the listing's subtitle is translated
        alt, pitch = "%s – %s" % (item["name"], noun(lang, section, item)), item["subtitle"]
    return ('<li class="card"><a href="/%s%s/%s/">%s<span class="cat">%s</span>'
            '<span class="name">%s</span><span class="pitch">%s</span></a></li>'
            % (pre(lang), section, esc(item["slug"]), img(shot, alt, lazy, sizes="card"),
               esc(label(section, item, lang)), esc(item["name"]), esc(pitch)))


def grid(section, records, eager=EAGER, lang="en"):
    """The cards of `records`, the first `eager` of them loading at once."""
    return ('<ul class="grid" role="list">\n%s\n</ul>'
            % "\n".join(card(section, r, i >= eager, lang) for i, r in enumerate(records)))


def soon(section):
    """What a section with nothing in it says. It names nothing."""
    return "The first Glean %s are on their way." % section


def categories(data):
    """[(slug, English name)] of the face categories with a page of their
    own, the most faces first."""
    count = {}
    for f in data["faces"]:
        count[f["category"]] = count.get(f["category"], 0) + 1
    names = sorted((c for c, n in count.items() if n >= CATEGORY_MIN and cat_slug(c)),
                   key=lambda c: (-count[c], c))
    return [(cat_slug(c), c) for c in names]


def cat_slug(name):
    """'Analog' -> 'analog'; None for a name that makes no safe folder."""
    s = re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")
    return s if SLUG.fullmatch(s) else None


def cat_path(lang, slug):
    return "%sfaces/%s/" % (pre(lang), slug)


def cat_nav(data, lang, current=None):
    """The links to every category page, by style."""
    cats = [(s, c) for s, c in categories(data) if cat_records(data, c, lang)]
    if not cats:
        return ""
    links = "\n".join('  <a href="/%s"%s>%s</a>'
                      % (cat_path(lang, s), ' aria-current="page"' if s == current else "",
                         esc(i18n.word(lang, c))) for s, c in cats)
    return '<nav class="cats" aria-label="%s">\n%s\n</nav>' % (esc(i18n.t(lang, "by_style")), links)


def cat_records(data, name, lang):
    return [f for f in items(data, "faces", lang) if f["category"] == name]


def filter_records(data, key, lang="en"):
    """The faces a price filter lists: those whose `key` flag is true."""
    return [f for f in items(data, "faces", lang) if f.get(key)]


def filters(data, lang="en"):
    """The price filters with a page in `lang`: each lists some faces, and
    fewer than all (every face paid needs no Paid page)."""
    every = len(items(data, "faces", lang))
    return [k for k in FILTERS if 0 < len(filter_records(data, k, lang)) < every]


def filter_path(lang, key):
    return "%sfaces/%s/" % (pre(lang), key)


def filter_nav(data, lang, current=None):
    """All, Paid, Free trial: the home page and each filter's page, the one
    showing marked. Nothing while no filter has a page."""
    keys = filters(data, lang)
    if not keys:
        return ""
    hrefs = [(None, pre(lang), "filter_all")] + [(k, filter_path(lang, k), "filter_" + k) for k in keys]
    links = "\n".join('  <a href="/%s"%s>%s</a>'
                      % (href, ' aria-current="page"' if k == current else "", esc(i18n.t(lang, word)))
                      for k, href, word in hrefs)
    # Its own line above the styles; without it, nothing, not even a blank line.
    return ('<nav class="cats filters" aria-label="%s">\n%s\n</nav>\n'
            % (esc(i18n.t(lang, "filter_by")), links))


def filter_langs(data, key):
    return {lang: filter_path(lang, key) for lang in i18n.CODES if key in filters(data, lang)}


def filter_page(site, data, key, lang="en"):
    """The faces one price filter lists, with All and the other filter a
    click away, and the styles below."""
    records = filter_records(data, key, lang)
    words = {"n": len(records), "lines": lines_named(data)}
    heading, line = i18n.t(lang, key + "_h1"), i18n.t(lang, key + "_line", **words)
    title = i18n.t(lang, key + "_title")
    path = filter_path(lang, key)
    crumbs = jsonld([{"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": i18n.t(lang, "faces"), "item": BASE + pre(lang)},
        {"@type": "ListItem", "position": 2, "name": i18n.t(lang, "filter_" + key), "item": BASE + path}]}])
    main = template(site, "section").substitute(
        heading=esc(heading), line="<p>%s</p>" % esc(line), filters=filter_nav(data, lang, key),
        cats=navs(cat_nav(data, lang), theme_nav(data, lang)), grid=grid("faces", records, lang=lang),
        guide=guide(data, key, lang, len(records)))
    return page(site, "faces", title, line, path, records[0]["hero"]["file"], main,
                legal=legal_line(data), head=crumbs, lang=lang, alternates=filter_langs(data, key),
                tabs=tab_hrefs(data, lang), data=data)


def theme_slugs(data, words, line):
    """The faces in a theme, by slug: those whose English name and subtitle
    match its words, or that list its watch line among their own watches."""
    out = set()
    for f in data["faces"]:
        if words is not None and words.search("%s %s" % (f["name"], f["subtitle"])):
            out.add(f["slug"])
        elif line is not None and any(w["line"] == line for w in f.get("watches") or []):
            out.add(f["slug"])
    return out


def themes(data):
    """[(slug, {face slugs})] of the themes with a page: at least
    CATEGORY_MIN faces, and fewer than all of them."""
    every = len(data["faces"])
    out = []
    for slug, words, line in THEMES:
        members = theme_slugs(data, words, line)
        if CATEGORY_MIN <= len(members) < every:
            out.append((slug, members))
    return out


def theme_records(data, members, lang):
    return [f for f in items(data, "faces", lang) if f["slug"] in members]


def theme_nav(data, lang, current=None):
    """The links to every theme page with faces in `lang`."""
    found = [s for s, m in themes(data) if theme_records(data, m, lang)]
    if not found:
        return ""
    links = "\n".join('  <a href="/%s"%s>%s</a>'
                      % (cat_path(lang, s), ' aria-current="page"' if s == current else "",
                         esc(i18n.t(lang, "theme_" + s))) for s in found)
    return '<nav class="cats themes" aria-label="%s">\n%s\n</nav>' % (esc(i18n.t(lang, "by_theme")), links)


def navs(*parts):
    return "\n".join(p for p in parts if p)


def theme_langs(data, slug, members):
    return {lang: cat_path(lang, slug) for lang in i18n.CODES if theme_records(data, members, lang)}


def theme_page(site, data, slug, members, lang="en"):
    """A theme's faces, from every style: Christmas, big numbers, Instinct."""
    records = theme_records(data, members, lang)
    name = i18n.t(lang, "theme_" + slug)
    words = {"n": len(records), "lines": lines_named(data)}
    heading = i18n.t(lang, "cat_h1", cat=name, lcat=name.lower(), **words)
    line = i18n.t(lang, "theme_%s_line" % slug, **words)
    path = cat_path(lang, slug)
    crumbs = jsonld([{"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": i18n.t(lang, "faces"), "item": BASE + pre(lang)},
        {"@type": "ListItem", "position": 2, "name": name, "item": BASE + path}]}])
    main = template(site, "section").substitute(
        heading=esc(heading), line="<p>%s</p>" % esc(line), filters="",
        cats=navs(theme_nav(data, lang, slug), cat_nav(data, lang)),
        grid=grid("faces", records, lang=lang), guide=guide(data, slug, lang, len(records)))
    return page(site, "faces", i18n.t(lang, "theme_%s_title" % slug), line, path,
                records[0]["hero"]["file"], main, legal=legal_line(data), head=crumbs, lang=lang,
                alternates=theme_langs(data, slug, members), tabs=tab_hrefs(data, lang), data=data)


def section_langs(data, section):
    """{code: path} of a section's tab in every language that has it."""
    out = {"en": TAB[section]}
    for lang in i18n.CODES[1:]:
        if items(data, section, lang):
            out[lang] = pre(lang) + TAB[section]
    return out


def section_page(site, data, section, lang="en"):
    """A section's tab: every card in it, or the page saying its first are
    on the way. The faces' tab is the home page."""
    records = items(data, section, lang)
    words = {"n": len(records), "lines": lines_named(data)}
    key = "home" if section == "faces" else section
    heading = i18n.t(lang, key + "_h1")
    line = i18n.t(lang, "home_line", **words) if section == "faces" else ""
    title = i18n.t(lang, key + "_title")
    description = i18n.t(lang, key + "_desc", **words)
    head = ""
    if section == "faces" and lang == "en":
        head = "\n".join(['<meta name="%s" content="%s">' % (esc(k), esc(v))
                          for k, v in sorted(VERIFY.items()) if v]
                         + [jsonld([dict(ORG, logo=BASE + "apple-touch-icon.png", sameAs=list(SAME_AS)),
                                    {"@type": "WebSite", "@id": BASE + "#website", "name": "Glean",
                                     "url": BASE, "publisher": {"@id": BASE + "#org"}}])])
    if records:
        main = template(site, "section").substitute(
            heading=esc(heading), line=("<p>%s</p>" % esc(line)) if line else "",
            filters=filter_nav(data, lang) if section == "faces" else "",
            cats=navs(cat_nav(data, lang), theme_nav(data, lang)) if section == "faces" else "",
            grid=grid(section, records, lang=lang), guide="")
    else:
        description = "Glean's first %s for Garmin watches are on their way." % section
        main = template(site, "soon").substitute(heading=esc(heading), soon=soon(section))
    return page(site, section, title, description, pre(lang) + TAB[section],
                data["faces"][0]["hero"]["file"], main, legal=legal_line(data), head=head,
                lang=lang, alternates=section_langs(data, section), tabs=tab_hrefs(data, lang),
                data=data)


def cat_langs(data, slug, name):
    return {lang: cat_path(lang, slug) for lang in i18n.CODES if cat_records(data, name, lang)}


def category_page(site, data, slug, name, lang="en"):
    """A category's faces: the grid of one style, with the others a click away."""
    records = cat_records(data, name, lang)
    cat = i18n.word(lang, name)
    words = {"n": len(records), "lines": lines_named(data), "cat": cat, "lcat": cat.lower()}
    heading, line = i18n.t(lang, "cat_h1", **words), i18n.t(lang, "cat_line", **words)
    title = i18n.t(lang, "cat_title", **words)
    description = line if lang == "en" else "%s: %s. %s" % (i18n.t(lang, "faces"), cat, line)
    path = cat_path(lang, slug)
    crumbs = jsonld([{"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": i18n.t(lang, "faces"), "item": BASE + pre(lang)},
        {"@type": "ListItem", "position": 2, "name": cat, "item": BASE + path}]}])
    main = template(site, "section").substitute(
        heading=esc(heading), line="<p>%s</p>" % esc(line), filters="",
        cats=navs(cat_nav(data, lang, slug), theme_nav(data, lang)),
        grid=grid("faces", records, lang=lang), guide=guide(data, slug, lang, len(records)))
    return page(site, "faces", title, description, path, records[0]["hero"]["file"], main,
                legal=legal_line(data), head=crumbs, lang=lang, alternates=cat_langs(data, slug, name),
                tabs=tab_hrefs(data, lang), data=data)


def list_pages(data, lang):
    """The slugs of the list pages `lang` has: categories, themes, filters."""
    out = [s for s, c in categories(data) if cat_records(data, c, lang)]
    out += [s for s, m in themes(data) if theme_records(data, m, lang)]
    return out + list(filters(data, lang))


def blocks(data, lang, text, n=0, where=""):
    """`text` as HTML blocks: "## " a heading, lines all "- " a list, lines
    all "1. " a numbered one, a block that is only [[cards:a,b]] those
    faces', apps' or games' cards, anything else a paragraph. A link is
    [[target]] or [[target|words]]: a face, app or game by slug (its name
    the default words), a list page, a guide, help or help#anchor, unlock.
    {n} is `n`. Everything else is escaped; a link the language does not
    have stops the build, naming `where`."""
    every = {}
    for section in SECTIONS:
        for r in items(data, section, lang):
            every[r["slug"]] = (section, r)
    pages = set(list_pages(data, lang))
    guides = {g["slug"] for g in data.get("guides", {}).get(lang, [])}

    def stop(target, why):
        raise SystemExit("build: %s links %r, %s" % (where, target, why))

    def link(target, words):
        if target in every:
            section, r = every[target]
            href, words = "%s%s/%s/" % (pre(lang), section, target), words or r["name"]
        elif target in pages and words:
            href = cat_path(lang, target)
        elif target in guides and words:
            href = "%sguides/%s/" % (pre(lang), target)
        elif (target == "help" or target.startswith("help#")) and words:
            href = target.replace("help", "help/", 1)
        elif target == "unlock" and words and "unlock" in data:
            href = "unlock/"
        else:
            stop(target, "which /%s does not have%s" % (pre(lang), "" if words else " (or gives no words)"))
        return '<a href="/%s">%s</a>' % (esc(href), esc(words))

    def inline(s):
        # LINK.split gives text, target, words, text, ...: the text escaped,
        # each link built from its own escaped parts.
        parts = LINK.split(" ".join(s.split()).replace("{n}", str(n)))
        return "".join(esc(parts[i]) if i % 3 == 0 else link(parts[i], parts[i + 1]) if i % 3 == 1 else ""
                       for i in range(len(parts)))

    out = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = [x.strip() for x in block.strip().splitlines()]
        cards = CARDS.fullmatch(" ".join(lines))
        if cards:
            chosen = []
            for s in cards.group(1).split(","):
                if s not in every:
                    stop(s, "a card /%s does not have" % pre(lang))
                chosen.append(every[s])
            out.append('<ul class="grid" role="list">\n%s\n</ul>'
                       % "\n".join(card(sec, r, True, lang) for sec, r in chosen))
        elif all(x.startswith("- ") for x in lines):
            out.append("<ul>%s</ul>" % "".join("<li>%s</li>" % inline(x[2:]) for x in lines))
        elif all(re.match(r"\d+\. ", x) for x in lines):
            out.append("<ol>%s</ol>" % "".join("<li>%s</li>" % inline(x.split(" ", 1)[1]) for x in lines))
        elif lines[0].startswith("## "):
            out.append("<h2>%s</h2>" % inline(" ".join(lines)[3:]))
        else:
            out.append("<p>%s</p>" % inline(" ".join(lines)))
    return out


def guide(data, slug, lang, n):
    """A list page's own words under its grid, or nothing while it has none.
    A link to a face or page the language does not have stops the build."""
    text = data.get("words", {}).get(lang, {}).get(slug)
    if not text:
        return ""
    out = blocks(data, lang, text, n, "words/%s.py's %s" % (lang, slug))
    return '\n<section class="prose guide">\n%s\n</section>' % "\n".join(out)


def guides_of(data, lang):
    """The guides `lang` has, in the order its guides/<code>.py lists them."""
    return data.get("guides", {}).get(lang, [])


def guide_langs(data, slug):
    """{code: path} of a guide in every language that has it."""
    return {lang: "%sguides/%s/" % (pre(lang), slug) for lang in i18n.CODES
            if any(g["slug"] == slug for g in guides_of(data, lang))}


def guides_href(data, lang):
    """The header's Guides link: the guides in `lang`, else in English."""
    return "/%sguides/" % (pre(lang) if guides_of(data, lang) else "")


def guide_image(data, g, lang):
    """A guide's picture for og:image and its Article: the first card's
    first picture, else the newest face's hero."""
    every = {r["slug"]: r for s in SECTIONS for r in items(data, s, lang)}
    m = CARDS.search(g["text"])
    if m and m.group(1).split(",")[0] in every:
        return every[m.group(1).split(",")[0]]["images"][0]["file"]
    return data["faces"][0]["hero"]["file"]


GUIDES_PER_ITEM = 4  # the guides an item page links, those that show its card first


def item_guides(data, slug, lang):
    """The guides in `lang` that name the item `slug`, those that show its
    card first: an item page links them, so a guide is reached from the
    pages a search already finds, not only from the guides' own list."""
    carded, named = [], []
    for g in guides_of(data, lang):
        if any(slug in m.split(",") for m in CARDS.findall(g["text"])):
            carded.append(g)
        elif any(target == slug for target, _ in LINK.findall(g["text"])):
            named.append(g)
    return (carded + named)[:GUIDES_PER_ITEM]


def item_guides_html(data, slug, lang):
    found = item_guides(data, slug, lang)
    if not found:
        return ""
    return ('<section class="more-guides">\n<h2>%s</h2>\n<ul>\n%s\n</ul>\n</section>'
            % (esc(i18n.t(lang, "guides")),
               "\n".join('<li><a href="/%sguides/%s/">%s</a></li>' % (pre(lang), esc(g["slug"]), esc(g["h1"]))
                         for g in found)))


def guide_page(site, data, g, lang="en"):
    """A guide: a question people ask a search engine, answered, with the
    faces that answer it as cards between the words."""
    path = "%sguides/%s/" % (pre(lang), g["slug"])
    image = guide_image(data, g, lang)
    body = blocks(data, lang, g["text"], where="guides/%s.py's %s" % (lang, g["slug"]))
    others = [o for o in guides_of(data, lang) if o["slug"] != g["slug"]]
    more = ""
    if others:
        more = ('<section class="more-guides">\n<h2>%s</h2>\n<ul>\n%s\n</ul>\n</section>'
                % (esc(i18n.t(lang, "more_guides")),
                   "\n".join('<li><a href="/%sguides/%s/">%s</a></li>' % (pre(lang), esc(o["slug"]), esc(o["h1"]))
                             for o in others)))
    main = ('<a class="back" href="/%sguides/"><svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">'
            '<path d="M15 5l-7 7 7 7"/></svg>%s</a>\n<article class="prose article">\n<h1>%s</h1>\n'
            '<p class="lead">%s</p>\n%s\n</article>\n%s'
            % (pre(lang), esc(i18n.t(lang, "guides")), esc(g["h1"]), esc(g["description"]),
               "\n".join(body), more))
    head = jsonld([
        {"@type": "Article", "headline": g["h1"], "description": g["description"],
         "inLanguage": lang, "image": BASE + image, "datePublished": g["date"],
         "dateModified": g.get("updated", g["date"]), "mainEntityOfPage": BASE + path,
         "author": {"@id": BASE + "#org"}, "publisher": {"@id": BASE + "#org"}},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": i18n.t(lang, "guides"),
             "item": BASE + pre(lang) + "guides/"},
            {"@type": "ListItem", "position": 2, "name": g["h1"], "item": BASE + path}]}])
    return page(site, "guides", g["title"], g["description"], path, image, main,
                legal=legal_line(data), head=head, lang=lang, alternates=guide_langs(data, g["slug"]),
                tabs=tab_hrefs(data, lang), data=data)


def guides_index(site, data, lang="en"):
    """Every guide in `lang`, its question and its answer in a line."""
    listed = "\n".join(
        '<li><a href="/%sguides/%s/"><span class="name">%s</span><span class="pitch">%s</span></a></li>'
        % (pre(lang), esc(g["slug"]), esc(g["h1"]), esc(g["description"])) for g in guides_of(data, lang))
    main = ('<section class="intro">\n  <h1>%s</h1>\n  <p>%s</p>\n</section>\n'
            '<ul class="guide-list" role="list">\n%s\n</ul>'
            % (esc(i18n.t(lang, "guides")), esc(i18n.t(lang, "guides_desc")), listed))
    alternates = {code: "%sguides/" % pre(code) for code in i18n.CODES if guides_of(data, code)}
    return page(site, "guides", i18n.t(lang, "guides_title"), i18n.t(lang, "guides_desc"),
                pre(lang) + "guides/", data["faces"][0]["hero"]["file"], main, legal=legal_line(data),
                lang=lang, alternates=alternates, tabs=tab_hrefs(data, lang), data=data)


def watch_count(lines):
    return sum(len(line["names"]) for line in lines)


def works_on(n, lang="en"):
    return i18n.t(lang, "works_on_1") if n == 1 else i18n.t(lang, "works_on", n=n)


def full_title(item):
    return item["name"] + (" – " + item["subtitle"] if item["subtitle"] else "")


def caption(shot):
    """'Lykt: the five pumpkins' -> 'The five pumpkins': the listing's caption,
    which the export put after the name in the alt text."""
    text = shot["alt"].partition(": ")[2] or shot["alt"]
    return text[:1].upper() + text[1:]


def settings_html(item):
    """The settings table, or nothing for an item without settings. It opens
    from one line: the description's features already name what matters,
    and the full list is there for whoever wants every option."""
    if not item["settings"]:
        return ""
    rows = "\n".join('<tr><th scope="row">%s</th><td>%s</td></tr>'
                     % (esc(r["name"]), esc(r["values"])) for r in item["settings"])
    n = len(item["settings"])
    return ('  <h2>Settings</h2>\n  <details class="all-settings"><summary>%s</summary>\n'
            '  <table class="settings">\n%s\n  </table></details>'
            % ("See all %d settings" % n if n > 1 else "See the setting", rows))


def works(section, item, data, lang="en"):
    """Where an item runs. A face runs on every watch in the help's list
    unless it carries its own, as an app or game always does: those are
    listed in place."""
    if "watches" not in item:
        return ('<p class="works"><a href="/help/#watches">%s</a></p>'
                % esc(works_on(watch_count(data["watches"]), lang)))
    # Its own h2, so the product lines' h3s sit under it, not under Settings.
    return ('<h2>%s</h2>\n  <details class="works"><summary>%s</summary>\n'
            '<div class="watches">\n%s\n</div></details>'
            % (esc(i18n.t(lang, "watches")), esc(works_on(watch_count(item["watches"]), lang)),
               watches_html(item["watches"])))


def related(data, section, item, k=RELATED, lang="en"):
    """Up to `k` other items of the section, its own category first, then
    the newest: the links on from an item page, so every page is reached
    from more than its list."""
    others = [r for r in items(data, section, lang) if r["slug"] != item["slug"]]
    same = [r for r in others if r["category"] == item["category"]]
    return (same + [r for r in others if r not in same])[:k]


def item_head(section, item, path, lang="en", description=None):
    """An item's structured data: what it is, and where it sits in the site."""
    url = BASE + path
    app = {"@type": "SoftwareApplication", "@id": url + "#app", "name": item["name"],
           "description": description or item["short"], "url": url,
           "image": [BASE + s["file"] for s in item["images"]],
           "applicationCategory": "GameApplication" if section == "games" else "LifestyleApplication",
           "applicationSubCategory": label(section, item, lang),
           "operatingSystem": "Garmin Connect IQ", "installUrl": item["store_url"], "publisher": ORG}
    if lang != "en":
        app["inLanguage"] = lang
    if item["subtitle"]:
        app["alternateName"] = full_title(item)
    section_name = section.capitalize() if lang == "en" else i18n.t(lang, section)
    crumbs = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": section_name,
         "item": BASE + pre(lang) + TAB[section]},
        {"@type": "ListItem", "position": 2, "name": item["name"], "item": url}]}
    return jsonld([app, crumbs])


def more_html(data, section, item, lang="en"):
    """The cards of a few other items, or nothing when the section has one."""
    others = related(data, section, item, lang=lang)
    if not others:
        return ""
    return ('<section class="more">\n<h2>%s</h2>\n%s\n</section>'
            % (esc(i18n.t(lang, "more_" + section)), grid(section, others, eager=0, lang=lang)))


def item_langs(data, section, item):
    return {lang: "%s%s/%s/" % (pre(lang), section, item["slug"]) for lang in i18n.CODES
            if lang == "en" or item["slug"] in data["tr"].get(lang, {})}


def cut(text, n=DESCRIPTION_MAX):
    """`text` at most `n` characters, cut at a word with an ellipsis."""
    if len(text) <= n:
        return text
    return text[:n - 1].rsplit(" ", 1)[0].rstrip(",;:–-") + "…"


def unlock_button(data, section, item, lang="en"):
    """Beside the store's button, a face whose trial edition sells its
    unlock code through Paddle links the unlock page, that face chosen."""
    sold = [f["slug"] for f in (data.get("unlock") or {}).get("faces") or []]
    if section != "faces" or item["slug"] not in sold:
        return ""
    return ('\n    <a class="store alt" href="%s?face=%s">%s</a>'
            % (unlock_href(data, lang), esc(item["slug"]), esc(i18n.t(lang, "unlock"))))


BULLET = "•"
# A listing's section title: a short line in capitals ("THE DIAL", "AUF DEM
# ZIFFERBLATT"). It is shown as written, never re-cased: German nouns keep
# their capitals only that way.
TITLE_MAX = 40


def prose(paras):
    """A listing's description as the page reads it. The store's text is
    plain lines: paragraphs, titles in capitals, and points that start with
    a bullet. Paragraphs stay paragraphs; a run of points is a list; each
    title opens a feature, its points and words with it, and the features
    sit together in one block."""
    blocks = []  # ("p", text) | ("h", text) | ("ul", [points])
    for para in paras:
        if para.startswith(BULLET):
            point = para[len(BULLET):].strip()
            if blocks and blocks[-1][0] == "ul":
                blocks[-1][1].append(point)
            else:
                blocks.append(("ul", [point]))
        elif para.isupper() and len(para) <= TITLE_MAX:
            blocks.append(("h", para))
        elif (para.startswith("【") and para.endswith("】")
              and len(para) <= TITLE_MAX):  # Chinese, which has no capitals: 【表盘】
            blocks.append(("h", para[1:-1].strip()))
        else:
            blocks.append(("p", para))

    def html_of(kind, body):
        if kind == "ul":
            return '<ul class="points">%s</ul>' % "".join("<li>%s</li>" % esc(x) for x in body)
        return "<p>%s</p>" % esc(body)

    # A paragraph after a feature's points closes the features: it is a word
    # to the whole page (a credit, a thank-you), read after them.
    out, features, current, tail = [], [], None, []
    for kind, body in blocks:
        if kind == "h":
            current = ['<h3>%s</h3>' % esc(body)]
            features.append(current)
        elif current is not None and kind == "p" and current[-1].startswith("<ul"):
            current = None
            tail.append(html_of(kind, body))
        elif current is not None:
            current.append(html_of(kind, body))
        elif features:
            tail.append(html_of(kind, body))
        else:
            out.append(html_of(kind, body))
    if features:
        out.append('<div class="features">\n%s\n</div>' % "\n".join(
            '<section class="feature">%s</section>' % "".join(f) for f in features))
    return "\n".join(out + tail)


def item_page(site, data, section, item, lang="en"):
    shots, n = item["images"], len(item["images"])
    what = noun(lang, section, item)
    cats = dict((c, s) for s, c in categories(data))
    if lang == "en":
        def cap(i, s):
            return caption(s)

        def alt(i, s):
            """'Gren watch face: the three themes', for image search as much
            as for a screen reader."""
            c = caption(s)
            return "%s %s: %s" % (item["name"], what.replace("Garmin ", "", 1), c[:1].lower() + c[1:])
        short, full = item["short"], item["full"]
    else:  # the captions are English only: a picture is named by its number
        def cap(i, s):
            return i18n.t(lang, "picture", i=i + 1)

        def alt(i, s):
            return "%s – %s (%d/%d)" % (item["name"], what, i + 1, n)
        short, full = item["full"][0], item["full"][1:]
    # Each slide opens its picture full size; each thumbnail is a link to its
    # slide, so the gallery still works where gallery.js does not run. One
    # picture has nothing to move between, so no thumbnails.
    slides = "\n".join(
        '<li class="slide" id="shot-%d" aria-roledescription="slide" aria-label="%d%s%d" '
        'data-caption="%s"><a href="/%s">%s</a></li>'
        % (i + 1, i + 1, " of " if lang == "en" else " / ", n, esc(cap(i, s)), esc(s["file"]),
           img(s, alt(i, s), i > 0, sizes="slide"))
        for i, s in enumerate(shots))
    thumbs = "\n".join(
        '<li><a class="thumb" href="#shot-%d" aria-label="%s">%s</a></li>'
        % (i + 1, esc("%s: %s" % (i18n.t(lang, "picture", i=i + 1), cap(i, s)) if lang == "en"
                      else cap(i, s)), img(s, "", False, sizes="thumb")) for i, s in enumerate(shots))
    lab = esc(label(section, item, lang))
    if section == "faces" and item["category"] in cats and cat_records(data, item["category"], lang):
        lab = '<a href="/%s">%s</a>' % (cat_path(lang, cats[item["category"]]), lab)
    if section == "faces":  # and the themes it is in: "Fun · Christmas"
        lab = " · ".join([lab] + ['<a href="/%s">%s</a>' % (cat_path(lang, s), esc(i18n.t(lang, "theme_" + s)))
                                  for s, m in themes(data) if item["slug"] in m])
    main = template(site, "item").substitute(
        section_href="/" + pre(lang) + TAB[section], all=esc(i18n.t(lang, "all_" + section)),
        name=esc(item["name"]), label=lab,
        subtitle=('<p class="sub">%s</p>' % esc(item["subtitle"])) if item["subtitle"] else "",
        store=esc(i18n.t(lang, "store")),
        store_url=esc(item["store_url"]), unlock=unlock_button(data, section, item, lang),
        icon=img(item["icon"], "", False, "icon"),
        pictures_of=esc(i18n.t(lang, "pictures_of", name=item["name"])),
        prev=esc(i18n.t(lang, "prev")), next=esc(i18n.t(lang, "next")),
        slides=slides, count=n, caption=esc(cap(0, shots[0])),
        thumbs=('  <ol class="thumbs" role="list">\n%s\n  </ol>' % thumbs) if n > 1 else "",
        short=esc(short), full=prose(full),
        # The settings' names and values are English only, so a translated
        # page leaves them to its description, which names them in its words.
        settings=settings_html(item) if lang == "en" else "",
        works=works(section, item, data, lang),
        more=navs(item_guides_html(data, item["slug"], lang), more_html(data, section, item, lang)))
    path = "%s%s/%s/" % (pre(lang), section, item["slug"])
    description = item["short"] if lang == "en" else cut(short)
    # "Gren – Fractal Tree, Ember Light · Garmin watch face · Glean": the
    # words a search matches come before the brand, which matches nothing.
    return page(site, section, "%s · %s · Glean" % (full_title(item), what), description,
                path, item["hero"]["file"], main, GALLERY_JS, legal_line(data),
                item_head(section, item, path, lang, description), lang=lang,
                alternates=item_langs(data, section, item), tabs=tab_hrefs(data, lang), data=data)


def watches_html(lines):
    return "\n".join("<section><h3>%s</h3><ul>%s</ul></section>"
                     % (esc(line["line"]), "".join("<li>%s</li>" % esc(n) for n in line["names"]))
                     for line in lines)


def help_page(site, data):
    main = template(site, "help").substitute(watches=watches_html(data["watches"]),
                                             watch_count=watch_count(data["watches"]))
    return page(site, "help", "Help · Glean",
                "Installing a Glean watch face, changing its settings, and the watches it runs on.",
                "help/", data["faces"][0]["hero"]["file"], main, legal=legal_line(data), data=data)


def privacy_page(site, data):
    return page(site, "privacy", "Privacy · Glean",
                "What Glean's faces, apps and this site do with your data: nothing leaves your watch but a rounded place for the stargazing forecast, and a trial edition's watch ID.",
                "privacy/", data["faces"][0]["hero"]["file"], template(site, "privacy").substitute(), "",
                legal_line(data), data=data)


# The 404 page's script while the site sells codes: a trial's locked dial
# shows a QR code for /U/<FACE>/<WATCH ID>, which no page answers, and
# assets/u.js sends it on to the unlock page with both filled in.
# ?v= moves whenever the script changes: a copy cached before would not
# read the page it now meets (the unlock page's translated messages).
U_JS = '<script src="/assets/u.js?v=2"></script>'


def unlock_meta(data):
    """The languages of the unlock page, for assets/u.js to send a trial's
    QR code to the one the phone reads."""
    return '\n<meta name="glean-unlock-langs" content="%s">' % " ".join(unlock_langs(data))


def not_found(site, data):
    return page(site, None, "Not found · Glean", "This page does not exist.", "404.html",
                data["faces"][0]["hero"]["file"], template(site, "404").substitute(),
                U_JS if "unlock" in data else "", legal_line(data),
                '<meta name="robots" content="noindex">' + (unlock_meta(data) if "unlock" in data else ""),
                data=data)


def short_page(site, data):
    """/u/, the short link a trial's locked dial writes under its QR code:
    straight on to the unlock page. Not in the sitemap."""
    main = ('<section class="intro">\n  <p><a href="/unlock/">Unlock a trial</a></p>\n'
            '</section>\n')
    return page(site, None, "Unlock a trial · Glean", "Glean's unlock page.", "u/",
                data["faces"][0]["hero"]["file"], main, U_JS, legal_line(data),
                '<meta http-equiv="refresh" content="0; url=/unlock/">\n'
                '<meta name="robots" content="noindex">' + unlock_meta(data), data=data)


def sitemap(paths, images=None):
    """Every page, and under an item's page its pictures, so image search
    finds them by the page they belong to."""
    images = images or {}
    urls = "".join(
        "  <url><loc>%s</loc>%s</url>\n"
        % (esc(BASE + p), "".join("<image:image><image:loc>%s</image:loc></image:image>"
                                  % esc(BASE + f) for f in images.get(p, ())))
        for p in paths)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n%s</urlset>\n' % urls)


def sitemap_index(names):
    """The index of the per-language sitemaps. Search Console kept saying
    it could not fetch sitemap.xml, valid and served 200 (Nov 2026), so each
    language also has its own, smaller one under a name it had not seen."""
    entries = "".join("  <sitemap><loc>%s</loc></sitemap>\n" % esc(BASE + n) for n in names)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n%s</sitemapindex>\n'
            % entries)


def lang_of(path):
    """The language a page's path is in: its first folder when that is a
    language's code, else English."""
    first = path.split("/", 1)[0]
    return first if first in i18n.CODES[1:] else "en"


ROBOTS = ("User-agent: *\nAllow: /\nSitemap: %ssitemap-index.xml\nSitemap: %ssitemap.xml\n"
          % (BASE, BASE))


def check(site, data):
    """Refuse data the pages cannot honestly be built from: no face; a slug
    that is unsafe, or used twice (each names a folder under img/ as well as
    its page), or a category's; a translation in a language the site has no
    words for, or of an item it does not list; a live app or game the
    privacy page says nothing about, since an app can do what no face does."""
    if not data["faces"]:
        raise SystemExit("build: faces.json lists no face")
    u = data.get("unlock")
    if u is not None:
        if u.get("env") not in ENVS:
            raise SystemExit("build: unlock.env must be one of %s" % ", ".join(ENVS))
        if not str(u.get("seller", "")).strip():
            raise SystemExit("build: unlock.seller, the legal name Paddle knows, is empty")
        if not str(u.get("server", "")).startswith("https://"):
            raise SystemExit("build: unlock.server is not an https address")
        if not isinstance(u.get("faces"), list):
            raise SystemExit("build: unlock.faces is not a list")
        live = {r["slug"] for r in data["faces"]}
        for f in u["faces"]:
            if f["slug"] not in live:
                raise SystemExit("build: unlock sells %s, which the site does not list" % f["slug"])
            if not re.fullmatch(r"pri_[a-z0-9]+", str(f["price"])):
                raise SystemExit("build: %s's price id %r is not Paddle's" % (f["slug"], f["price"]))
            if not re.fullmatch(r"\d+\.\d\d", str(f["usd"])):
                raise SystemExit("build: %s's usd %r is not N.NN" % (f["slug"], f["usd"]))
    seen = set()
    for section in SECTIONS:
        for r in items(data, section):
            if not SLUG.fullmatch(str(r["slug"])):
                raise SystemExit("build: unsafe slug %r" % r["slug"])
            if r["slug"] in seen:
                raise SystemExit("build: the slug %r is used twice" % r["slug"])
            seen.add(r["slug"])
    for slug, name in categories(data):
        if slug in seen:
            raise SystemExit("build: the category %s and a face share the folder %r" % (name, slug))
        if slug in FILTERS:
            raise SystemExit("build: the category %s would take the %s filter's folder" % (name, slug))
    cat_names = {s for s, _ in categories(data)}
    for slug, _ in themes(data):
        if slug in seen or slug in cat_names or slug in FILTERS:
            raise SystemExit("build: the theme %r would take a face's, category's or filter's folder" % slug)
    for key in FILTERS:
        if key in seen:
            raise SystemExit("build: a slug %r would take the %s filter's folder" % (key, key))
    for lang, words in data["tr"].items():
        if lang not in i18n.CODES[1:]:
            raise SystemExit("build: data/tr/%s.json is in a language i18n.py has no words for" % lang)
        for slug, w in words.items():
            if slug not in seen:
                raise SystemExit("build: data/tr/%s.json translates %r, which the site does not list"
                                 % (lang, slug))
            if not w["full"]:
                raise SystemExit("build: data/tr/%s.json has no description for %s" % (lang, slug))
    for lang, pages in data.get("words", {}).items():
        if lang not in i18n.CODES:
            raise SystemExit("build: words/%s.py is in a language i18n.py has no words for" % lang)
        have = set(list_pages(data, lang))
        for slug in pages:
            if slug not in have:
                raise SystemExit("build: words/%s.py has words for %r, a page /%s does not have"
                                 % (lang, slug, pre(lang)))
    english = {g.get("slug") for g in guides_of(data, "en")}
    for lang, guides in data.get("guides", {}).items():
        if lang not in i18n.CODES:
            raise SystemExit("build: guides/%s.py is in a language i18n.py has no words for" % lang)
        slugs = [g.get("slug") for g in guides]
        for g in guides:
            if set(g) - {"updated"} != GUIDE_KEYS:
                raise SystemExit("build: guides/%s.py: a guide has %s, expected %s"
                                 % (lang, sorted(g), sorted(GUIDE_KEYS)))
            if not SLUG.fullmatch(str(g["slug"])) or slugs.count(g["slug"]) > 1:
                raise SystemExit("build: guides/%s.py: the slug %r is unsafe or used twice" % (lang, g["slug"]))
            if g["slug"] not in english:
                raise SystemExit("build: guides/%s.py has %r, which English does not" % (lang, g["slug"]))
            for k in ("date", "updated"):
                if k in g and not re.fullmatch(r"\d{4}-\d\d-\d\d", str(g[k])):
                    raise SystemExit("build: guides/%s.py: %s's %s is not YYYY-MM-DD" % (lang, g["slug"], k))
    # A section commented out, a draft, is no section.
    privacy = re.sub(r"<!--.*?-->", "", (Path(site) / "templates" / "privacy.html")
                     .read_text(encoding="utf-8"), flags=re.S)
    for section in ("apps", "games"):
        for r in items(data, section):
            if not re.search(r'(?<![\w-])id="%s"' % re.escape(r["slug"]), privacy):
                raise SystemExit('build: the privacy page has no section for %s (id="%s")'
                                 % (r["name"], r["slug"]))


def _write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode("utf-8"))


def _prune(folder, keep):
    """Delete the item folders under `folder` whose item is gone. The
    section's own index.html is a file, and stays."""
    if folder.exists():
        for d in folder.iterdir():
            if d.is_dir() and d.name not in keep:
                shutil.rmtree(d)


def build(site=HERE):
    """Write every page under `site` from its data and templates. Returns the
    pages' paths relative to BASE."""
    site = Path(site)
    data = load(site)
    check(site, data)
    paths, images = [], {}
    cats = categories(data)
    for lang in i18n.CODES:
        if lang != "en" and (site / lang).exists():
            shutil.rmtree(site / lang)  # a language's folder is the build's alone
        for section in SECTIONS:
            records = items(data, section, lang)
            if lang == "en":
                keep = {r["slug"] for r in records} | ({s for s, _ in cats} | set(filters(data))
                                                       | {s for s, _ in themes(data)}
                                                       if section == "faces" else set())
                _prune(site / section, keep)
            elif not records:
                continue
            _write(site / pre(lang) / TAB[section] / "index.html", section_page(site, data, section, lang))
            paths.append(pre(lang) + TAB[section])
            for r in records:
                p = "%s%s/%s/" % (pre(lang), section, r["slug"])
                _write(site / p / "index.html", item_page(site, data, section, r, lang))
                paths.append(p)
                if lang == "en":
                    images[p] = [s["file"] for s in r["images"]]
        for key in filters(data, lang):
            p = filter_path(lang, key)
            _write(site / p / "index.html", filter_page(site, data, key, lang))
            paths.append(p)
        for slug, name in cats:
            if cat_records(data, name, lang):
                p = cat_path(lang, slug)
                _write(site / p / "index.html", category_page(site, data, slug, name, lang))
                paths.append(p)
        for slug, members in themes(data):
            if theme_records(data, members, lang):
                p = cat_path(lang, slug)
                _write(site / p / "index.html", theme_page(site, data, slug, members, lang))
                paths.append(p)
        if lang != "en" and lang in unlock_langs(data):
            _write(site / pre(lang) / "unlock" / "index.html", unlock_page(site, data, lang))
            paths.append(pre(lang) + "unlock/")
        if guides_of(data, lang):
            _write(site / pre(lang) / "guides" / "index.html", guides_index(site, data, lang))
            paths.append(pre(lang) + "guides/")
            for g in guides_of(data, lang):
                p = "%sguides/%s/" % (pre(lang), g["slug"])
                _write(site / p / "index.html", guide_page(site, data, g, lang))
                paths.append(p)
    _prune(site / "guides", {g["slug"] for g in guides_of(data, "en")})
    _write(site / "help" / "index.html", help_page(site, data))
    _write(site / "privacy" / "index.html", privacy_page(site, data))
    _write(site / "404.html", not_found(site, data))
    paths += ["help/", "privacy/"]
    sales = (("unlock", None, None),
             ("terms", "Terms of sale", "The terms on which Glean sells unlock codes for its faces' trial editions."),
             ("refunds", "Refunds", "Glean's refund policy for unlock codes."))
    for name, title, description in sales:
        if "unlock" in data:
            text = (unlock_page(site, data) if name == "unlock"
                    else legal_page(site, data, name, title, description))
            _write(site / name / "index.html", text)
            paths.append(name + "/")
        elif (site / name).exists():
            shutil.rmtree(site / name)
    if "unlock" in data:
        _write(site / "u" / "index.html", short_page(site, data))
    elif (site / "u").exists():
        shutil.rmtree(site / "u")
    _write(site / "sitemap.xml", sitemap(paths, images))
    for old in site.glob("sitemap-*.xml"):
        old.unlink()
    names = []
    for lang in i18n.CODES:
        mine = [p for p in paths if lang_of(p) == lang]
        if mine:
            names.append("sitemap-%s.xml" % lang)
            _write(site / names[-1], sitemap(mine, images))
    _write(site / "sitemap-index.xml", sitemap_index(names))
    _write(site / "robots.txt", ROBOTS)
    _write(site / (INDEXNOW + ".txt"), INDEXNOW)
    return paths


if __name__ == "__main__":
    for p in build():
        print("built /" + p)

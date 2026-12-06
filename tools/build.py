#!/usr/bin/env python3
"""Bygger webbplatsen: läser src/*.html (med front matter), lägger på mall,
SEO-metataggar, JSON-LD och skriver färdiga sidor till repots rot,
samt sitemap.xml och robots.txt.

Kör:  python3 tools/build.py
"""
import html
import json
import re
import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
BASE = "https://marcuzo-hue.github.io/handpan/"
SITE = "Allt om handpan"
TODAY = datetime.date.today().isoformat()

NAV = [
    ("aegean-kurs", "Kurs"),
    ("ova", "Öva"),
    ("ackord", "Ackord"),
    ("vad-ar-en-handpan", "Instrumentet"),
    ("historia", "Historia"),
    ("skalor", "Skalor"),
    ("lar-dig-spela", "Lär dig spela"),
    ("kurser", "Kurser"),
    ("youtube", "YouTube"),
    ("artister", "Artister"),
    ("tillverkare", "Tillverkare"),
    ("kopguide", "Köpguide"),
    ("skotsel", "Skötsel"),
    ("ordlista", "Ordlista"),
]
FOOTER = [
    ("Lär dig", [("lar-dig-spela", "Grundkurs i 10 lektioner"), ("ovningar", "Övningar & grooves"), ("kurser", "Onlinekurser"), ("youtube", "YouTube-kanaler"), ("skalor", "Skalor & spela i webbläsaren"), ("aegean-kurs", "Kurs: D Aegean 20"), ("d-aegean-20", "Guide: D Aegean 20"), ("ova", "Övningsläge: D Aegean 20"), ("ackord", "Alla ackord och toner")]),
    ("Fördjupning", [("vad-ar-en-handpan", "Så fungerar en handpan"), ("historia", "Historia: från Hang till handpan"), ("artister", "Artister"), ("ordlista", "Ordlista A–Ö")]),
    ("Köpa & äga", [("kopguide", "Köpguide"), ("tillverkare", "Tillverkare"), ("skotsel", "Skötsel & rostskydd"), ("gemenskap", "Gemenskap, appar & festivaler"), ("inspelning", "Spela in & uppträda"), ("fragor-och-svar", "Vanliga frågor")]),
]

LOGO = ('<svg viewBox="0 0 40 40" aria-hidden="true"><defs><radialGradient id="lg" cx="40%" cy="35%" r="70%">'
        '<stop offset="0" stop-color="#c98a4b"/><stop offset="1" stop-color="#5a3517"/></radialGradient></defs>'
        '<circle cx="20" cy="20" r="19" fill="url(#lg)"/><circle cx="20" cy="20" r="5.5" fill="#3a220d" opacity=".55"/>'
        + "".join(
            f'<ellipse cx="{20 + 12.5 * __import__("math").cos(a)}" cy="{20 + 12.5 * __import__("math").sin(a)}" rx="3" ry="3.8" fill="#3a220d" opacity=".45"/>'
            for a in [i * 0.785398 for i in range(8)])
        + '</svg>')


def url_for(slug):
    return BASE if slug == "index" else f"{BASE}{slug}.html"


def href(slug):
    return "./" if slug == "index" else f"{slug}.html"


def parse(path):
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    meta, body = {}, text
    if m:
        for line in m.group(1).splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                meta[k.strip()] = v.strip()
        body = m.group(2)
    meta.setdefault("slug", path.stem)
    return meta, body


def strip_tags(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s)).strip()


def jsonld(meta, body):
    slug = meta["slug"]
    url = url_for(slug)
    graph = []
    publisher = {"@type": "Organization", "name": SITE, "url": BASE,
                 "logo": {"@type": "ImageObject", "url": BASE + "assets/img/icon-512.png"}}
    if slug == "index":
        graph.append({"@type": "WebSite", "@id": BASE + "#website", "name": SITE, "url": BASE,
                      "inLanguage": "sv-SE", "description": meta.get("description", ""),
                      "publisher": publisher})
    crumbs = [{"@type": "ListItem", "position": 1, "name": "Start", "item": BASE}]
    if slug != "index":
        crumbs.append({"@type": "ListItem", "position": 2, "name": meta.get("crumb", meta.get("h1", meta["title"])), "item": url})
    graph.append({"@type": "BreadcrumbList", "itemListElement": crumbs})
    if slug != "index":
        graph.append({"@type": "Article", "headline": meta.get("h1", meta["title"]), "description": meta.get("description", ""),
                      "inLanguage": "sv-SE", "mainEntityOfPage": url, "datePublished": "2026-11-29", "dateModified": TODAY,
                      "image": BASE + "assets/img/og.png", "author": publisher, "publisher": publisher,
                      "about": {"@type": "Thing", "name": "Handpan", "sameAs": "https://en.wikipedia.org/wiki/Handpan"}})
    # FAQ-sidor: <details><summary>Fråga</summary>Svar</details>
    if meta.get("schema") == "faq":
        qa = re.findall(r"<details[^>]*>\s*<summary>(.*?)</summary>(.*?)</details>", body, re.S)
        graph.append({"@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": strip_tags(q), "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}} for q, a in qa]})
    if meta.get("schema") == "course":
        graph.append({"@type": "Course", "name": meta.get("h1", meta["title"]), "description": meta.get("description", ""),
                      "inLanguage": "sv-SE", "isAccessibleForFree": True, "provider": publisher,
                      "educationalLevel": "Nybörjare",
                      "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "online", "courseWorkload": "PT10H"},
                      "offers": {"@type": "Offer", "price": 0, "priceCurrency": "SEK", "category": "Free"}})
    if meta.get("schema") == "glossary":
        terms = re.findall(r'<dt id="([^"]+)">(.*?)</dt>\s*<dd>(.*?)</dd>', body, re.S)
        graph.append({"@type": "DefinedTermSet", "name": "Handpan-ordlista", "url": url, "hasDefinedTerm": [
            {"@type": "DefinedTerm", "name": strip_tags(t), "description": strip_tags(d), "url": f"{url}#{i}"} for i, t, d in terms]})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)


def render(meta, body):
    slug = meta["slug"]
    title = meta["title"]
    full_title = title if slug == "index" else f"{title} | {SITE}"
    desc = meta.get("description", "")
    nav = "\n".join(
        f'<li><a href="{href(s)}"{" aria-current=\"page\"" if s == slug else ""}>{label}</a></li>' for s, label in NAV)
    footer_cols = "\n".join(
        f'<div><h2>{h}</h2><ul>' + "".join(f'<li><a href="{href(s)}">{l}</a></li>' for s, l in items) + "</ul></div>"
        for h, items in FOOTER)
    crumb = "" if slug == "index" else (
        f'<nav class="breadcrumb" aria-label="Brödsmulor"><a href="./">Start</a> › {meta.get("crumb", meta.get("h1", title))}</nav>')
    extra_js = "".join(f'\n<script src="{s.strip()}" defer></script>' for s in meta.get("scripts", "").split(",") if s.strip())

    if meta.get("layout") == "raw":
        main = body
    else:
        toc = ('<aside class="toc" aria-label="Innehåll på sidan"><strong>På den här sidan</strong><ol></ol></aside>'
               if meta.get("toc", "yes") == "yes" else "")
        intro = f'<p class="lead">{meta["lead"]}</p>' if meta.get("lead") else ""
        grid_cls = "page-grid" if toc else ""
        main = (f'<div class="wrap page">{crumb}<div class="{grid_cls}"><article class="content prose">'
                f'<h1>{meta.get("h1", title)}</h1>{intro}{body}'
                f'<p class="updated">Senast uppdaterad: <time datetime="{TODAY}">{TODAY}</time></p></article>{toc}</div></div>')

    return f"""<!doctype html>
<html lang="sv">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(desc)}">
<meta name="keywords" content="{html.escape(meta.get('keywords', ''))}">
{'<base href="/handpan/">' if slug == '404' else ''}
<meta name="robots" content="{'noindex' if slug == '404' else 'index, follow, max-image-preview:large'}">
<meta name="author" content="{SITE}">
<link rel="canonical" href="{url_for(slug)}">
<link rel="alternate" hreflang="sv" href="{url_for(slug)}">
<meta name="theme-color" content="#a2622a">
<meta property="og:type" content="{'website' if slug == 'index' else 'article'}">
<meta property="og:locale" content="sv_SE">
<meta property="og:site_name" content="{SITE}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url_for(slug)}">
<meta property="og:image" content="{BASE}assets/img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{BASE}assets/img/og.png">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="icon" href="assets/img/icon-192.png" sizes="192x192" type="image/png">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
<link rel="manifest" href="manifest.webmanifest">
<link rel="stylesheet" href="assets/css/style.css">
<script>try{{var t=localStorage.getItem('hp-theme');if(t)document.documentElement.setAttribute('data-theme',t)}}catch(e){{}}</script>
<script type="application/ld+json">
{jsonld(meta, body)}
</script>
</head>
<body>
<a class="skip" href="#main">Hoppa till innehållet</a>
<header class="site-header">
 <div class="header-inner">
  <a class="brand" href="./">{LOGO}<span>Allt om handpan</span></a>
  <button class="icon-btn menu-btn" id="menu-btn" aria-controls="nav" aria-expanded="false" aria-label="Meny">
   <svg width="22" height="22" viewBox="0 0 24 24" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
  </button>
  <nav class="nav" id="nav" aria-label="Huvudmeny"><ul>
{nav}
  </ul></nav>
  <a class="icon-btn" href="sok.html" aria-label="Sök på sidan" title="Sök">
   <svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><circle cx="11" cy="11" r="7" fill="none" stroke="currentColor" stroke-width="2"/><path d="M20 20l-4-4" stroke="currentColor" stroke-width="2" stroke-linecap="round"/></svg>
  </a>
  <button class="icon-btn" id="theme-btn" aria-label="Växla mörkt/ljust läge" title="Mörkt/ljust läge">
   <svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z" fill="currentColor"/></svg>
  </button>
 </div>
</header>
<main id="main">
{main}
</main>
<footer class="site-footer">
 <div class="wrap">
  <div class="footer-grid">
   <div><h2>Allt om handpan</h2><p>En svensk kunskapsbank om handpan: historia, skalor, teknik, kurser, tillverkare och artister. Fri att använda och dela.</p></div>
{footer_cols}
  </div>
  <p class="footer-note">Sidan är oberoende och har inga affiliate-länkar. Priser och uppgifter om tillverkare ändras ofta, kontrollera alltid hos källan. "Hang" är ett registrerat varumärke som tillhör PANArt Hangbau AG.</p>
 </div>
</footer>
<script src="assets/js/main.js" defer></script>{extra_js}
</body>
</html>
"""


def main():
    pages = []
    search = []
    for p in sorted(SRC.glob("*.html")):
        meta, body = parse(p)
        out = ROOT / f"{meta['slug']}.html"
        out.write_text(render(meta, body), encoding="utf-8")
        pages.append(meta)
        if meta["slug"] not in ("404", "sok"):
            parts = re.split(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', body)
            search.append({"t": meta.get("h1", meta["title"]), "u": href(meta["slug"]), "x": strip_tags(parts[0])[:4000]})
            for i in range(1, len(parts), 3):
                search.append({"t": meta.get("h1", meta["title"]) + " › " + strip_tags(parts[i + 1]),
                               "u": href(meta["slug"]) + "#" + parts[i], "x": strip_tags(parts[i + 2])[:4000]})
        print("byggde", out.name)
    # sitemap
    prio = {"index": "1.0"}
    entries = "\n".join(
        f"  <url><loc>{url_for(m['slug'])}</loc><lastmod>{TODAY}</lastmod><changefreq>monthly</changefreq>"
        f"<priority>{prio.get(m['slug'], '0.8')}</priority></url>"
        for m in pages if m["slug"] != "404")
    (ROOT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{entries}\n</urlset>\n',
        encoding="utf-8")
    (ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n", encoding="utf-8")
    for e in search:
        e["x"] = re.sub(r"\s+", " ", e["x"]).strip()
    (ROOT / "assets" / "search-index.json").write_text(json.dumps(search, ensure_ascii=False), encoding="utf-8")
    print("sitemap.xml, robots.txt och sökindex klara")


if __name__ == "__main__":
    main()

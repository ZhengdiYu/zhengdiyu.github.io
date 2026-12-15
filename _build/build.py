#!/usr/bin/env python3
"""Generate index.html, publications/index.html and projects/index.html from content.py.

Usage (from the repo root):  python _build/build.py
Pure standard library. All links are relative so the site also works opened from disk.
"""
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from content import (SITE, BIO, INTERESTS, AFFILIATIONS, NEWS, NEWS_VISIBLE, PUBS, THESIS,  # noqa: E402
                     PROJECTS, SHOWREEL, PLATFORMS, EXPERIENCE)

EXTRA = json.load(open(os.path.join(HERE, "abstracts.json"), encoding="utf-8"))
esc = html.escape

# ----------------------------------------------------------------------------- icons
_S = 'fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"'
ICONS = {
    "github": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 .5C5.73.5.67 5.56.67 11.83c0 5 3.24 9.25 7.75 10.75.57.1.78-.25.78-.55v-1.93c-3.15.69-3.82-1.52-3.82-1.52-.52-1.31-1.26-1.66-1.26-1.66-1.03-.7.08-.69.08-.69 1.14.08 1.74 1.17 1.74 1.17 1.01 1.74 2.66 1.24 3.31.95.1-.74.4-1.24.72-1.52-2.52-.29-5.17-1.26-5.17-5.6 0-1.24.44-2.25 1.17-3.04-.12-.29-.51-1.44.11-3 0 0 .95-.31 3.12 1.16a10.8 10.8 0 0 1 5.68 0c2.17-1.47 3.12-1.16 3.12-1.16.62 1.56.23 2.71.11 3 .73.79 1.17 1.8 1.17 3.04 0 4.35-2.66 5.31-5.19 5.59.41.35.77 1.04.77 2.1v3.11c0 .3.21.66.79.55a11.34 11.34 0 0 0 7.74-10.75C23.33 5.56 18.27.5 12 .5Z"/></svg>',
    "linkedin": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M20.45 20.45h-3.56v-5.57c0-1.33-.02-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28ZM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13ZM7.12 20.45H3.56V9h3.56v11.45ZM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0Z"/></svg>',
    "x": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M18.24 2.25h3.31l-7.23 8.26 8.5 11.24h-6.65l-5.21-6.82-5.97 6.82H1.68l7.73-8.84L1.25 2.25h6.83l4.71 6.23 5.45-6.23Zm-1.16 17.52h1.83L7.08 4.13H5.12l11.96 15.64Z"/></svg>',
    "bluesky": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 10.8c-1.09-2.11-4.05-6.05-6.8-8C2.57.94 1.56 1.27.9 1.57.14 1.91 0 3.08 0 3.77c0 .69.38 5.65.62 6.48.82 2.74 3.71 3.66 6.38 3.36l.42-.05c-3.91.58-7.39 2-2.83 7.08 5.01 5.19 6.87-1.11 7.82-4.31.95 3.2 2.05 9.27 7.73 4.31 4.27-4.31 1.17-6.5-2.74-7.08l-.41-.05c2.67.3 5.57-.63 6.38-3.36.25-.83.63-5.79.63-6.48 0-.69-.14-1.86-.9-2.2-.66-.3-1.67-.63-4.3 1.24-2.76 1.94-5.71 5.88-6.8 7.99Z"/></svg>',
    "scholar": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M5.24 13.77 0 9.5 12 0l12 9.5-5.24 4.27A7.47 7.47 0 0 0 12 9.5a7.47 7.47 0 0 0-6.76 4.27ZM12 10a7 7 0 1 0 0 14 7 7 0 0 0 0-14Z"/></svg>',
    "researchgate": '<svg viewBox="0 0 24 24" aria-hidden="true"><text x="12" y="17" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-weight="700" font-size="14" letter-spacing="-0.5" fill="currentColor">RG</text></svg>',
    "dblp": '<svg viewBox="0 0 24 24" ' + _S + ' aria-hidden="true"><path d="M4 6h10l6 6-6 6H4z"/></svg>',
    "mail": '<svg viewBox="0 0 24 24" ' + _S + ' aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2.5"/><path d="m3.5 7 8.5 6 8.5-6"/></svg>',
    "pin": '<svg viewBox="0 0 24 24" ' + _S + ' aria-hidden="true"><path d="M12 21s-7-6.2-7-11.5A7 7 0 0 1 19 9.5C19 14.8 12 21 12 21Z"/><circle cx="12" cy="9.5" r="2.5"/></svg>',
    "paper": '<svg viewBox="0 0 24 24" ' + _S + ' aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></svg>',
    "code": '<svg viewBox="0 0 24 24" ' + _S + ' aria-hidden="true"><path d="m16 18 6-6-6-6M8 6l-6 6 6 6"/></svg>',
    "globe": '<svg viewBox="0 0 24 24" ' + _S + ' aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a14 14 0 0 1 0 18M12 3a14 14 0 0 0 0 18"/></svg>',
    "play": '<svg viewBox="0 0 24 24" ' + _S + ' aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="m10 8.5 5.5 3.5-5.5 3.5z" fill="currentColor"/></svg>',
    "data": '<svg viewBox="0 0 24 24" ' + _S + ' aria-hidden="true"><ellipse cx="12" cy="5.5" rx="8" ry="3"/><path d="M4 5.5v13c0 1.66 3.58 3 8 3s8-1.34 8-3v-13M4 12c0 1.66 3.58 3 8 3s8-1.34 8-3"/></svg>',
    "link": '<svg viewBox="0 0 24 24" ' + _S + ' aria-hidden="true"><path d="M10 14a5 5 0 0 0 7.07 0l3-3a5 5 0 0 0-7.07-7.07l-1.5 1.5"/><path d="M14 10a5 5 0 0 0-7.07 0l-3 3a5 5 0 0 0 7.07 7.07l1.5-1.5"/></svg>',
    "text": '<svg viewBox="0 0 24 24" ' + _S + ' aria-hidden="true"><path d="M4 6h16M4 10h16M4 14h10M4 18h7"/></svg>',
    "quote": '<svg viewBox="0 0 24 24" ' + _S + ' aria-hidden="true"><path d="M7 7h4v4c0 3-2 5-4 6M15 7h4v4c0 3-2 5-4 6"/></svg>',
    "arrow": '<svg viewBox="0 0 24 24" ' + _S + ' aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
    "star": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="m12 2.5 2.9 6.1 6.6.8-4.9 4.6 1.3 6.6L12 17.3l-5.9 3.3 1.3-6.6-4.9-4.6 6.6-.8z"/></svg>',
    "sun": '<svg class="sun" viewBox="0 0 24 24" ' + _S + ' aria-hidden="true"><circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/></svg>',
    "moon": '<svg class="moon" viewBox="0 0 24 24" ' + _S + ' aria-hidden="true"><path d="M20.5 14.5A8.5 8.5 0 0 1 9.5 3.5a8.5 8.5 0 1 0 11 11Z"/></svg>',
    "menu": '<svg viewBox="0 0 24 24" ' + _S + ' aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    "cap": '<svg viewBox="0 0 24 24" ' + _S + ' aria-hidden="true"><path d="m2 9 10-5 10 5-10 5z"/><path d="M6 11v5c0 1.5 2.7 3 6 3s6-1.5 6-3v-5M22 9v6"/></svg>',
}

def _pixel_svg(rows, cls="px-icon"):
    """Turn ASCII art ('#' = filled pixel) into a crisp SVG sprite."""
    w = max(len(r) for r in rows)
    d = "".join(f"M{x} {y}h1v1h-1z" for y, r in enumerate(rows) for x, c in enumerate(r) if c == "#")
    return (f'<svg class="{cls}" viewBox="0 0 {w} {len(rows)}" shape-rendering="crispEdges" aria-hidden="true">'
            f'<path fill="currentColor" d="{d}"/></svg>')


PX = {
    "star": _pixel_svg(["...##...", "...##...", "..####..", "########", ".######.", "..####..", ".##..##.", "##....##"]),
    "page": _pixel_svg(["#####...", "#...##..", "#....##.", "#.###.#.", "#.....#.", "#.###.#.", "#.....#.", "#######."]),
    "flag": _pixel_svg(["##......", "#####...", "#######.", "######..", "####....", "#.......", "#.......", "#......."]),
    "cap":  _pixel_svg(["...##...", ".######.", "########", ".######.", "..####.#", "..####.#", ".......#", "........"]),
    "case": _pixel_svg(["..####..", "..#..#..", "########", "#......#", "########", "#......#", "#......#", "########"]),
    "heart": _pixel_svg([".##.##..", "#######.", "#######.", ".#####..", "..###...", "...#...."]),
    "arrow": _pixel_svg(["#.....", "##....", "###...", "####..", "###...", "##....", "#....."]),
}

LINK_ICON = {"Project": "globe", "Paper": "paper", "Code": "code", "Dataset": "data", "Video": "play",
             "DOI": "link", "Supp.": "paper", "Thesis": "paper", "Demo": "play", "Demo 1": "play", "Demo 2": "play"}

SOCIALS = [("Google Scholar", "scholar", SITE["scholar"]), ("GitHub", "github", SITE["github"]),
           ("LinkedIn", "linkedin", SITE["linkedin"]), ("X", "x", SITE["x"]),
           ("ResearchGate", "researchgate", SITE["researchgate"])]


def ext(url):
    return ' target="_blank" rel="noopener"' if url.startswith("http") else ""


def fix_href(fragment, prefix):
    """Prefix relative src/href in HTML fragments (content is written root-relative)."""
    if not prefix:
        return fragment
    return re.sub(r'(src|href)="(?!https?:|//|#|mailto:|\.\./)([^"]+)"', lambda m: f'{m[1]}="{prefix}{m[2]}"', fragment)


# ----------------------------------------------------------------------------- style preview
PREVIEW_STYLES = False         # set False once a style is chosen
DEFAULT_STYLE = "voxel-thin"
STYLES = [("classic", "Classic"), ("classic-thin", "Classic Thin"), ("voxel", "Voxel"), ("voxel-thin", "Voxel Thin")]
SWITCHER = ('<div class="style-switcher" role="group" aria-label="Preview design style"><span>Style</span>'
            + "".join(f'<button type="button" data-style-pick="{k}">{n}</button>' for k, n in STYLES)
            + '</div>')

# ----------------------------------------------------------------------------- layout
def head(title, desc, prefix, canonical):
    return f"""<!doctype html>
<html lang="en" class="no-js">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="Zhengdi Yu">
<meta name="google-site-verification" content="L2t4WUlr-d1jKWcdTLvESXmytW2TiXxjTxztz1dfgkk">
<link rel="canonical" href="{canonical}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}">
<meta property="og:image" content="{SITE['url']}assets/media/portrait.jpg">
<meta name="twitter:card" content="summary">
<meta name="twitter:site" content="@Zhengdi_Yu">
<meta name="theme-color" content="#ffffff" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0e0e12" media="(prefers-color-scheme: dark)">
<link id="favicon" rel="icon" href="{prefix}assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Geist:wght@400;500;600;700&family=Geist+Mono:wght@400;500&family=Jersey+10&family=Silkscreen&display=swap">
<link rel="stylesheet" href="{prefix}assets/css/site.css">
<link id="voxel-css" rel="stylesheet" href="{prefix}assets/css/voxel.css">
<script>(function(){{var r=document.documentElement;var s=null;try{{s=new URLSearchParams(location.search).get("style")||localStorage.getItem("style")}}catch(e){{}}if(!/^(classic|voxel)(-thin)?$/.test(s||""))s="{DEFAULT_STYLE}";r.setAttribute("data-style",s);document.getElementById("voxel-css").disabled=s.indexOf("voxel")!==0;if(s.indexOf("voxel")===0){{var f=document.getElementById("favicon");f.href=f.href.replace("favicon.svg","favicon-voxel.svg")}}try{{localStorage.setItem("style",s)}}catch(e){{}}}})();</script>
<script>(function(){{try{{var t=localStorage.getItem("theme");if(!t)t=matchMedia("(prefers-color-scheme: dark)").matches?"dark":"light";document.documentElement.setAttribute("data-theme",t)}}catch(e){{}}}})();</script>
"""


def nav(prefix, page):
    home = f"{prefix}index.html" if prefix else ""
    items = [("About", f"{home}#about", "home"), ("News", f"{home}#news", "home"),
             ("Publications", f"{prefix}publications/index.html", "pubs"), ("Experience", f"{home}#experience", "home"),
             ("Projects", f"{prefix}projects/index.html", "projects"), ("Contact", f"{home}#contact", "home")]
    lis = "".join(
        f'<li><a href="{h}"{" class=\"active\"" if p == page and p != "home" else ""}>{t}</a></li>'
        for t, h, p in items)
    return f"""<header class="nav">
  <div class="container nav-inner">
    <a class="brand" href="{prefix}index.html">Zhengdi Yu</a>
    <nav aria-label="Main"><ul class="nav-links">{lis}</ul></nav>
    <div class="nav-actions">
      <button class="icon-btn style-toggle" type="button" aria-label="Switch to classic style" title="Switch to classic style"><span class="to-classic">Classic</span><span class="to-voxel">Voxel</span></button>
      <button class="icon-btn theme-toggle" type="button" aria-label="Toggle dark mode">{ICONS['moon']}{ICONS['sun']}</button>
      <button class="icon-btn menu-toggle" type="button" aria-label="Open menu" aria-expanded="false">{ICONS['menu']}</button>
    </div>
  </div>
</header>
"""


def footer(prefix):
    soc = "".join(f'<a href="{u}" target="_blank" rel="noopener" aria-label="{n}" title="{n}">{ICONS[i]}</a>'
                  for n, i, u in SOCIALS)
    return f"""<footer class="footer">
  <div class="container footer-inner">
    <div>&copy; {SITE['year']} Zhengdi Yu &middot; Last updated {SITE['updated']}</div>
    <div class="socials-sm">{soc}</div>
  </div>
</footer>
{SWITCHER if PREVIEW_STYLES else ""}
<script src="{prefix}assets/js/site.js"></script>
</body>
</html>
"""


# ----------------------------------------------------------------------------- components
def media(m, prefix, cls="pub-media", href=None, alt="", venue=None):
    kind, src, poster = m
    src = src if src.startswith("http") else prefix + src
    if kind == "video":
        inner = (f'<video data-autoplay data-src="{src}" poster="{prefix}{poster}" muted loop playsinline '
                 f'preload="none" aria-label="{esc(alt)}"></video>')
    else:
        inner = f'<img src="{src}" alt="{esc(alt)}" loading="lazy" decoding="async">'
    if venue:
        inner += f'<span class="venue-float">{esc(venue)}</span>'
    if href:
        return f'<a class="{cls}" href="{href}"{ext(href)} tabindex="-1">{inner}</a>'
    return f'<div class="{cls}">{inner}</div>'


def link_pills(links):
    return "".join(f'<a class="pill" href="{u}"{ext(u)}>{ICONS[LINK_ICON.get(t, "link")]}{esc(t)}</a>'
                   for t, u in links)


def authors_html(p):
    a = ", ".join(p["authors"])
    notes = []
    if p.get("note"):
        notes.append(p["note"])
    if "&dagger;" in a:
        notes.append("&dagger; corresponding author")
    if notes:
        a += f' <span class="note">({"; ".join(notes)})</span>'
    return a


def badge(p):
    if not p.get("badge"):
        return ""
    return f'<span class="badge">{ICONS["star"]}{esc(p["badge"])}</span>'


def pub_row(p, prefix):
    pid = p["id"]
    main = p["links"][0][1]
    ex = EXTRA.get(pid, {})
    tags = ["all"] + (["first"] if p.get("first") else []) + (["award"] if p.get("badge") else [])
    toggles, extras = "", ""
    if ex.get("abstract"):
        toggles += (f'<button class="pill" type="button" data-toggle="abs-{pid}" aria-expanded="false" '
                    f'aria-controls="abs-{pid}">{ICONS["text"]}Abstract</button>')
        extras += f'<div class="pub-extra" id="abs-{pid}"><p class="abstract">{esc(ex["abstract"])}</p></div>'
    if ex.get("bibtex"):
        toggles += (f'<button class="pill" type="button" data-toggle="bib-{pid}" aria-expanded="false" '
                    f'aria-controls="bib-{pid}">{ICONS["quote"]}BibTeX</button>')
        extras += (f'<div class="pub-extra bib" id="bib-{pid}"><button class="copy-btn" type="button">Copy</button>'
                   f'<pre>{esc(ex["bibtex"])}</pre></div>')
    return f"""<article class="pub reveal" data-tags="{' '.join(tags)}" id="{pid}">
  {media(p['media'], prefix, href=main, alt=p['title'])}
  <div class="pub-body">
    <div class="pub-meta"><span class="venue">{esc(p['venue'])}</span>{badge(p)}</div>
    <h3><a href="{main}"{ext(main)}>{esc(p['title'])}</a></h3>
    <p class="authors">{authors_html(p)}</p>
    <p class="tldr">{esc(p['tldr'])}</p>
    <div class="pub-links">{link_pills(p['links'])}{toggles}</div>
    {extras}
  </div>
</article>"""


def pub_card(p, prefix):
    main = p["links"][0][1]
    return f"""<article class="pub-card reveal">
  {media(p['media'], prefix, href=main, alt=p['title'])}
  <div class="pub-body">
    <div class="pub-meta"><span class="venue">{esc(p['venue'])}</span>{badge(p)}</div>
    <h3><a href="{main}"{ext(main)}>{esc(p['title'])}</a></h3>
    <p class="authors">{authors_html(p)}</p>
    <div class="pub-links">{link_pills(p['links'][:3])}</div>
  </div>
</article>"""


# ----------------------------------------------------------------------------- pages
def page_home():
    pre = ""
    socials = (f'<a href="#contact">'
               f'{ICONS["mail"]}<span>Email</span></a>')
    socials += "".join(f'<a href="{u}" target="_blank" rel="noopener">{ICONS[i]}<span>{n}</span></a>'
                       for n, i, u in SOCIALS)
    chips = "".join(f'<li>{esc(c)}</li>' for c in INTERESTS)
    bio = "".join(f"<p>{b}</p>" for b in BIO)
    MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
    kind_label = {"paper": "Paper", "award": "Award", "career": "Career", "edu": "Degree"}
    news_px = {"paper": "page", "award": "star", "career": "case", "edu": "cap"}
    news_icon = {
        "paper": '<svg viewBox="0 0 24 24" ' + _S + '><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></svg>',
        "award": ICONS["star"],
        "career": '<svg viewBox="0 0 24 24" ' + _S + '><rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V5a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2M3 13h18"/></svg>',
        "edu": ICONS["cap"],
    }
    news = "".join(
        f'<li data-kind="{k}"{" class=\"is-hidden\"" if i >= NEWS_VISIBLE else ""}>'
        f'<time datetime="{d[3:]}-{d[:2]}">{MONTHS[int(d[:2]) - 1]} {d[3:]}</time><span class="node" aria-hidden="true"></span><span class="ico" aria-hidden="true">{news_icon[k]}{PX[news_px[k]]}</span>'
        f'<div class="text"><span class="tag">{kind_label[k]}</span>{t}</div></li>'
        for i, (d, k, t) in enumerate(NEWS))
    more = (f'<button class="btn news-more" type="button"><span>Show all news</span></button>'
            if len(NEWS) > NEWS_VISIBLE else "")
    selected = "".join(pub_card(p, pre) for p in PUBS if p.get("selected"))

    def exp_item(e):
        logos = e["logo"] if isinstance(e["logo"], list) else [e["logo"]]
        imgs = "".join(f'<img src="{l if l.startswith("http") else pre + l}" alt="" loading="lazy">' for l in logos)
        return (f'<li><a class="exp" href="{e["url"]}" target="_blank" rel="noopener">'
                f'<span class="exp-logo{" multi" if len(logos) > 1 else ""}">{imgs}</span>'
                f'<span class="exp-body"><span class="exp-top"><span class="exp-role">{"<br>".join(esc(r) for r in (e["role"] if isinstance(e["role"], list) else [e["role"]]))}</span>'
                f'<span class="exp-when">{esc(e["when"])}</span></span>'
                f'<span class="exp-org">{esc(e["org"])}</span></span></a></li>')
    exps = "".join(
        f'<div class="exp-group"><h3 class="exp-kind">{label}</h3><ul class="exp-list">'
        + "".join(exp_item(e) for e in EXPERIENCE if e["kind"] == kind) + '</ul></div>'
        for kind, label in (("industry", "Industry"), ("academia", "Academia")))
    emails = "".join(
        f'<li><a data-u="{u}" data-d="{d}" href="#">{esc(u)} [at] {esc(d)}</a>{f"<small>{n}</small>" if n else ""}</li>'
        for u, d, n in SITE["emails"])
    addr = "<br>".join(esc(a) for a in SITE["address"])
    jsonld = json.dumps({
        "@context": "https://schema.org", "@type": "Person", "name": "Zhengdi Yu", "url": SITE["url"],
        "image": SITE["url"] + "assets/media/portrait.jpg", "jobTitle": "PhD Student",
        "worksFor": {"@type": "Organization", "name": "Imperial College London", "url": "https://www.imperial.ac.uk/"},
        "alumniOf": {"@type": "Organization", "name": "Durham University", "url": "https://www.dur.ac.uk/"},
        "knowsAbout": ["Computer Vision", "3D Human Motion", "Hand Reconstruction", "Motion Priors", "Machine Learning"],
        "sameAs": [SITE[k] for k in ("scholar", "github", "linkedin", "x", "researchgate")],
    }, indent=1)
    n_pubs = len(PUBS)
    return (head("Zhengdi Yu | PhD Student, Imperial College London",
                 "Zhengdi Yu is a PhD student at Imperial College London (CIRCLE Group) working on 3D computer vision: "
                 "4D motion of hands and human bodies, geometric motion priors and 3D reconstruction.",
                 pre, SITE["url"])
            + f'<script type="application/ld+json">{jsonld}</script>\n</head>\n<body>\n'
            + nav(pre, "home")
            + f"""<main>
<section class="hero" id="about">
  <div class="container hero-grid">
    <div class="hero-text">
      <h1>Zhengdi Yu</h1>
      <p class="roles"><span><i class="status" aria-hidden="true"></i>PhD Student, <a href="https://www.imperial.ac.uk/">Imperial College London</a></span><span class="sep" aria-hidden="true"></span><span>Research Intern, <a href="https://www.epicgames.com/">Epic Games</a></span></p>
      <div class="bio">{bio}</div>
      <ul class="topics" aria-label="Research topics">{chips}</ul>
      <nav class="hero-links" aria-label="Profiles">{socials}</nav>
    </div>
    <figure class="portrait">
      <img src="assets/media/portrait.jpg" alt="Portrait of Zhengdi Yu" width="900" height="1079" fetchpriority="high">
    </figure>
  </div>
</section>

<section class="section" id="news">
  <div class="container">
    <div class="section-head reveal"><div><span class="kicker">Latest</span><h2>News</h2></div></div>
    <ol class="news reveal">{news}</ol>
    {more}
  </div>
</section>

<section class="section" id="research">
  <div class="container">
    <div class="section-head reveal">
      <div><span class="kicker">Research</span><h2>Selected publications</h2></div>
      <a class="link-arrow" href="publications/index.html">All {n_pubs} publications {ICONS['arrow']}</a>
    </div>
    <div class="pub-grid">{selected}</div>
  </div>
</section>

<section class="section" id="experience">
  <div class="container">
    <div class="section-head reveal"><div><h2>Experience</h2></div></div>
    <div class="exp-groups reveal">{exps}</div>
  </div>
</section>

<section class="section" id="contact">
  <div class="container">
    <div class="section-head reveal"><div><span class="kicker">Get in touch</span><h2>Contact</h2></div></div>
    <div class="contact-grid reveal">
      <div class="card"><h3>{ICONS['mail']}Email</h3><ul class="email-list">{emails}</ul></div>
      <div class="card"><h3>{ICONS['pin']}Office</h3><address>{addr}</address></div>
      <div class="card globe-card"><h3>{ICONS['globe']}Visitors</h3><div class="globe"><script type="text/javascript" id="mmvst_globe" src="{SITE['globe']}" onerror="var c=this.closest('.globe-card');if(c)c.classList.add('globe-off')"></script><p class="globe-fallback">The visitor map loads on the published site.</p></div></div>
    </div>
  </div>
</section>
</main>
"""
            + footer(pre))


def page_publications():
    pre = "../"
    years = sorted({p["year"] for p in PUBS}, reverse=True)
    groups = ""
    for y in years:
        rows = "\n".join(pub_row(p, pre) for p in PUBS if p["year"] == y)
        groups += f'<div class="year-group"><div class="year-label">{y}</div><div class="pubs">{rows}</div></div>\n'
    t = THESIS
    thesis = pub_row(dict(id=t["id"], title=t["title"], authors=["<b>Zhengdi Yu</b>"], venue=t["venue"],
                          tldr="Explicit and implicit 3D representations for scene understanding and parametric hand reconstruction.",
                          media=("image", "assets/media/logos/durham.png", None), links=t["links"]), pre)
    thesis = thesis.replace('class="pub-media"', 'class="pub-media" style="background:#fff;padding:28px"', 1) \
                   .replace('<img src=', '<img style="object-fit:contain" src=', 1)
    n_first = sum(1 for p in PUBS if p.get("first"))
    n_award = sum(1 for p in PUBS if p.get("badge"))
    return (head("Publications | Zhengdi Yu", "Publications by Zhengdi Yu on 3D/4D human and hand motion, "
                 "motion priors and 3D reconstruction (CVPR, NeurIPS, ECCV, ICCV).", pre, SITE["url"] + "publications/")
            + "</head>\n<body>\n" + nav(pre, "pubs")
            + f"""<main>
<section class="page-hero">
  <div class="container">
    <span class="kicker">Research</span>
    <h1>Publications</h1>
    <p>Geometric learning for 3D and 4D articulated motion (hands, bodies and their interactions), plus earlier work on 3D scene reconstruction.</p>
    <div class="stats">
      <div class="stat"><b>{len(PUBS)}</b><span>papers</span></div>
      <div class="stat"><b>{n_first}</b><span>first / co-first author</span></div>
      <div class="stat"><b>{n_award}</b><span>highlights &amp; spotlights</span></div>
    </div>
  </div>
</section>
<div class="container">
  <div class="toolbar">
    <div class="filters" role="group" aria-label="Filter publications">
      <button class="filter active" data-filter="all" aria-pressed="true">All</button>
      <button class="filter" data-filter="first" aria-pressed="false">First author</button>
      <button class="filter" data-filter="award" aria-pressed="false">Highlights</button>
    </div>
    <div class="ext-links">
      <a class="pill" href="{SITE['scholar']}" target="_blank" rel="noopener">{ICONS['scholar']}Google Scholar</a>
      <a class="pill" href="{SITE['dblp']}" target="_blank" rel="noopener">{ICONS['dblp']}DBLP</a>
      <a class="pill" href="{SITE['researchgate']}" target="_blank" rel="noopener">{ICONS['researchgate']}ResearchGate</a>
    </div>
  </div>
  {groups}
  <div class="year-group"><div class="year-label">Thesis</div><div class="pubs">{thesis}</div></div>
</div>
</main>
"""
            + footer(pre))


def page_projects():
    pre = "../"
    projs = ""
    for p in PROJECTS:
        projs += f"""<article class="proj reveal">
  {media(p['media'], pre, cls='proj-media', alt=p['title'])}
  <div>
    <span class="kicker">{esc(p['tag'])}</span>
    <h3>{esc(p['title'])}</h3>
    <div class="meta">{esc(p['org'])} &middot; {esc(p['year'])}</div>
    <p style="margin-top:14px">{esc(p['summary'])}</p>
    <div class="pub-links">{link_pills(p['links'])}</div>
  </div>
</article>"""
    reel = "".join(f'<video data-autoplay data-src="{pre}{v}" muted loop playsinline controls preload="none"></video>'
                   for v in SHOWREEL)
    plats = "".join(f'<a href="{u}" target="_blank" rel="noopener" title="{n}"><img src="{pre}{l}" alt="{n}"></a>'
                    for n, u, l in PLATFORMS)
    return (head("Projects | Zhengdi Yu", "Engineering projects by Zhengdi Yu: real-time motion capture and 3D "
                 "interaction simulation with Blender, Unity and Unreal Engine.", pre, SITE["url"] + "projects/")
            + "</head>\n<body>\n" + nav(pre, "projects")
            + f"""<main>
<section class="page-hero">
  <div class="container">
    <span class="kicker">Engineering</span>
    <h1>Projects</h1>
    <p>Taking research into real-time systems: motion capture, simulation and rendering pipelines.</p>
  </div>
</section>
<section class="section" style="padding-top:24px">
  <div class="container">{projs}</div>
</section>
<section class="section">
  <div class="container">
    <div class="section-head reveal"><div><span class="kicker">Showreel</span><h2>Renders &amp; demos</h2></div></div>
    <div class="feature-img reveal"><img src="{pre}assets/media/scene.jpg" alt="Rendered classroom scene populated with animated 3D human bodies" loading="lazy"></div>
    <div class="reel reveal">{reel}</div>
  </div>
</section>
<section class="section">
  <div class="container">
    <div class="section-head reveal"><div><span class="kicker">Toolbox</span><h2>Platforms</h2></div></div>
    <div class="platforms reveal">{plats}</div>
  </div>
</section>
</main>
"""
            + footer(pre))


def write(rel, text):
    path = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    text = re.sub(r'<img (?![^>]*decoding=)', '<img decoding="async" ', text)  # decode off the main thread
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {rel} ({len(text) // 1024} KB)")


if __name__ == "__main__":
    write("index.html", page_home())
    write("publications/index.html", page_publications())
    write("projects/index.html", page_projects())

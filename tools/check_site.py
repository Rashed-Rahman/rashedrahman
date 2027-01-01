#!/usr/bin/env python3
"""Check every page before it is uploaded.  python3 tools/check_site.py

Errors must be fixed (the build stops with a failure). Warnings are worth a look.
Covers: titles, descriptions, canonicals, social tags, robots, headings, images, links, anchors, orphan
pages, structured data, sitemap, RSS and llms.txt. Uses only the Python standard library.
"""
import collections
import datetime as dt
import glob
import html
import json
import os
import re
import sys
import xml.etree.ElementTree as ET

import site_meta as m

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NOINDEX = {"404.html", "thank-you.html"}
# required properties per schema type
NEED = {"BlogPosting": ["headline", "description", "image", "author", "publisher", "datePublished", "dateModified", "mainEntityOfPage", "articleSection", "inLanguage", "wordCount"],
        "Person": ["@id", "name", "url", "image", "jobTitle", "sameAs"], "WebSite": ["@id", "name", "url"], "WebPage": ["@id", "url", "name", "description"],
        "Service": ["name", "description", "provider", "serviceType", "areaServed", "url"], "BreadcrumbList": ["itemListElement"], "FAQPage": ["mainEntity"],
        "Blog": ["name", "url", "blogPost"], "CollectionPage": ["@id", "url", "name"]}
un = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def run():
    err, warn = [], []
    os.chdir(ROOT)
    files = sorted(glob.glob("*.html") + glob.glob("blog/*.html"))
    page = {f: open(f, encoding="utf-8").read() for f in files}
    url_of = lambda f: m.SITE + ("/" if f == "index.html" else "/blog" if f == "blog/index.html" else "/" + f[:-5])
    by_url = {url_of(f): f for f in files}
    ids = {f: re.findall(r'\sid="([^"]+)"', s) for f, s in page.items()}
    titles, descs, linked = collections.defaultdict(list), collections.defaultdict(list), collections.Counter()

    for f, s in page.items():
        E = lambda t: err.append(f"{f}: {t}")
        W = lambda t: warn.append(f"{f}: {t}")
        head = s.split("</head>")[0]
        one = lambda r: re.findall(r, head, re.S)
        t, d = one(r"<title>(.*?)</title>"), one(r'<meta name="description" content="(.*?)"')
        if len(t) != 1 or len(d) != 1:
            E(f"{len(t)} titles and {len(d)} descriptions, expected one of each")
            continue
        t, d = html.unescape(t[0]), html.unescape(d[0])
        for need in ('<html lang="', '<meta charset="utf-8">', 'name="viewport"', 'name="robots"', 'name="theme-color"', 'rel="icon"', 'rel="apple-touch-icon"'):
            if need not in s:
                E(f"missing {need}")
        indexable = "noindex" not in "".join(one(r'name="robots" content="([^"]*)"'))
        if indexable == (f in NOINDEX):
            E("noindex is wrong for this page")
        if f not in NOINDEX:
            titles[t].append(f)
            descs[d].append(f)
            if not 45 <= len(t) <= 62:
                W(f"title is {len(t)} characters (aim for 50 to 60)")
            if "in bangladesh" in t.lower():
                E('title contains "in Bangladesh"')
            if not 135 <= len(d) <= 165:
                W(f"description is {len(d)} characters (aim for 140 to 160)")
            if one(r'rel="canonical" href="([^"]*)"') != [url_of(f)]:
                E("canonical is missing, doubled or not this page")
            for p in ("og:title", "og:description", "og:url", "og:image", "og:image:width", "og:image:height", "og:image:alt", "og:type", "twitter:card", "twitter:title", "twitter:description", "twitter:image"):
                if len(one(rf'(?:property|name)="{p}" content="([^"]+)"')) != 1:
                    E(f"{p} missing or doubled")
            img = (one(r'property="og:image" content="([^"]+)"') or [""])[0]
            if not img.startswith(m.SITE) or not os.path.exists(img.replace(m.SITE, "").lstrip("/")):
                E(f"social image file not found: {img}")
        body = s[s.find("<main"):s.find("</main>")]
        hs = [(int(a), un(b)) for a, b in re.findall(r"<h([1-6])[^>]*>(.*?)</h\1>", body, re.S)]
        if sum(a == 1 for a, _ in hs) != 1:
            E("needs exactly one H1")
        if any(not b for _, b in hs):
            E("empty heading")
        for (a, _), (b, x) in zip(hs, hs[1:]):
            if b > a + 1:
                E(f"heading jumps from H{a} to H{b}: {x[:50]}")
        dup = [x for x, n in collections.Counter(ids[f]).items() if n > 1]
        if dup:
            E(f"repeated id: {dup}")
        for i in re.findall(r"<img\b[^>]*>", s):
            src = re.search(r'src="([^"]*)"', i)[1]
            if " alt=" not in i:
                E(f"image without alt: {src}")
            if "width=" not in i or "height=" not in i:
                E(f"image without width and height: {src}")
            for u in [src] + [x.split()[0] for x in (re.search(r'srcset="([^"]*)"', i) or ["", ""])[1].split(",") if x.strip()]:
                if u.startswith("/") and not os.path.exists(u.split("?")[0].lstrip("/")):
                    E(f"image file not found: {u}")
        if re.search(r'<img[^>]*fetchpriority="high"[^>]*loading="lazy"|<img[^>]*loading="lazy"[^>]*fetchpriority="high"', s):
            E("the main image is lazy loaded")
        for attrs, label in re.findall(r"<a\b([^>]*)>(.*?)</a>", s, re.S):
            h = html.unescape((re.search(r'href="([^"]*)"', attrs) or ["", ""])[1])
            if h in ("", "#") or h.startswith("javascript:"):
                E(f"empty link: {un(label)[:40]}")
            if h.startswith("http://"):
                E(f"insecure link: {h}")
            name = un(label) or "aria-label" in attrs or " alt=" in label
            if not name:
                E(f"link without a name: {h}")
            if un(label).lower() in ("click here", "here", "read more", "learn more", "this"):
                W(f'vague link text "{un(label)}" to {h}')
            if h.startswith(m.SITE):
                E(f"use a relative link, not {h}")
            if re.match(r"(https?:|mailto:|tel:)", h):
                continue
            u, _, frag = h.partition("#")
            u = u.split("?")[0]
            if u.endswith(".html") or (len(u) > 1 and u.endswith("/")):
                E(f"link goes through a redirect: {h}")
            g = f if not u else by_url.get(m.SITE + u)
            if not g and not os.path.exists(u.lstrip("/")):
                E(f"broken link: {h}")
            elif g and frag and frag not in ids[g]:
                E(f"link to a missing section: {h}")
            if g and g != f:
                linked[g] += 1
        # structured data
        nodes = []
        for raw in re.findall(r'<script type="application/ld\+json">(.*?)</script>', s, re.S):
            try:
                nodes += json.loads(raw)["@graph"]
            except (ValueError, KeyError) as x:
                E(f"structured data does not parse: {x}")
        if f not in NOINDEX and not nodes:
            E("no structured data")
        defined, refs = collections.Counter(n.get("@id") for n in nodes if n.get("@id")), []
        later = {m.PHOTO["@id"], m.SITE + "/about#webpage", m.GHL_SERVICE_ID, m.SERVICE_ID, m.SITE + "/blog#blog"}  # described in full on another page

        def walk(x):
            if isinstance(x, dict):
                if set(x) == {"@id"}:
                    refs.append(x["@id"])
                elif "@id" in x:
                    later_ids.add(x["@id"])
                for v in x.values():
                    walk(v)
            elif isinstance(x, list):
                for v in x:
                    walk(v)
        later_ids = set()
        walk(nodes)
        for x in {r for r in refs if r not in defined and r not in later_ids and r not in later}:
            E(f"structured data points at something not on the page: {x}")
        for x, n in defined.items():
            if n > 1:
                E(f"structured data describes {x} twice")
        for n in nodes:
            for ty in (n["@type"] if isinstance(n["@type"], list) else [n["@type"]]):
                gone = [k for k in NEED.get(ty, []) if not n.get(k)]
                if gone:
                    E(f"{ty} is missing {', '.join(gone)}")
            if n["@type"] == "BlogPosting":
                if n["dateModified"] < n["datePublished"] or dt.datetime.fromisoformat(n["dateModified"]) > dt.datetime.now(dt.timezone.utc):
                    E("dateModified is before publication or in the future")
                if len(n["headline"]) > 110:
                    W("headline is over 110 characters")
            if n["@type"] == "FAQPage":
                shown = un(s)
                for q in n["mainEntity"]:
                    if un(q["name"]) not in shown or un(q["acceptedAnswer"]["text"]) not in shown:
                        E(f"FAQ in the data is not on the page: {q['name'][:50]}")

    for what, group in (("title", titles), ("description", descs)):
        for x, fs in group.items():
            if len(fs) > 1:
                err.append(f"same {what} on {', '.join(fs)}")
    for f in files:
        if f not in NOINDEX and linked[f] == 0:
            err.append(f"{f}: orphan page, nothing links to it")
    want = {url_of(f) for f in files if f not in NOINDEX}
    have = [x.text for x in ET.parse("sitemap.xml").iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")]
    if set(have) != want or len(have) != len(set(have)):
        err.append(f"sitemap.xml does not match the pages: {sorted(set(have) ^ want)}")
    for feed in ("blog/rss.xml", "feed.xml"):
        links = {x.text for x in ET.parse(feed).iter("link")}
        if links - want:
            err.append(f"{feed}: unknown pages {sorted(links - want)}")
    for t in ("llms.txt", "llms-full.txt"):
        for u in re.findall(re.escape(m.SITE) + r"[^\s)\]]*", open(t, encoding="utf-8").read()):
            u = u.split("#")[0].rstrip(".,")
            if u not in want and not os.path.exists(u.replace(m.SITE, "").lstrip("/") or "index.html"):
                err.append(f"{t}: broken link {u}")
    rob = open("robots.txt", encoding="utf-8").read()
    if re.search(r"^Disallow: /\s*$", rob, re.M) or f"Sitemap: {m.SITE}/sitemap.xml" not in rob:
        err.append("robots.txt blocks the site or has no sitemap line")

    for x in warn:
        print("  warning:", x)
    for x in err:
        print("  ERROR:", x)
    print(f"Checked {len(files)} pages: {len(err)} error(s), {len(warn)} warning(s)")
    return 1 if err else 0


if __name__ == "__main__":
    sys.exit(run())

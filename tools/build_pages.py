#!/usr/bin/env python3
"""Write the <head> tags and structured data of the main pages from tools/site_meta.py.

The pages themselves (index.html, about.html and so on) stay hand-made. This only replaces their title,
description, canonical, social tags and JSON-LD, so running it twice changes nothing. FAQ data is read
from the questions shown on the page, so the two can never disagree.

tools/build_blog.py runs this for you. On its own:  python3 tools/build_pages.py
"""
import html
import json
import os
import re

import site_meta as m

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
e = lambda s: html.escape(str(s), quote=True)
text = lambda s: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


def social(title, desc, url, image, alt, og_type, extra=""):
    img = image if image.startswith("http") else m.SITE + image
    return (f'<link rel="canonical" href="{url}">\n<meta name="author" content="Rashed Rahman">\n'
            f'<meta property="og:type" content="{og_type}">\n<meta property="og:site_name" content="Rashed Rahman">\n<meta property="og:locale" content="en_GB">\n'
            f'<meta property="og:title" content="{e(title)}">\n<meta property="og:description" content="{e(desc)}">\n<meta property="og:url" content="{url}">\n'
            f'<meta property="og:image" content="{img}">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n<meta property="og:image:alt" content="{e(alt)}">\n{extra}'
            f'<meta name="twitter:card" content="summary_large_image">\n<meta name="twitter:title" content="{e(title)}">\n<meta name="twitter:description" content="{e(desc)}">\n'
            f'<meta name="twitter:image" content="{img}">\n<meta name="twitter:image:alt" content="{e(alt)}">\n'
            f'<link rel="alternate" type="application/rss+xml" title="Rashed Rahman blog" href="{m.SITE}/blog/rss.xml">')


def faq(page, url):
    part = page.split('id="faq"', 1)[1] if 'id="faq"' in page else page
    qs = re.findall(r'<details class="qr"><summary>(.*?)</summary><p>(.*?)</p></details>', part, re.S)
    return {"@type": "FAQPage", "@id": url + "#faq", "isPartOf": {"@id": url + "#webpage"}, "mainEntity": [
        {"@type": "Question", "name": text(q), "acceptedAnswer": {"@type": "Answer", "text": text(a)}} for q, a in qs]} if qs else None


def graph(name, p, page):
    url = m.SITE + p["path"]
    wp = {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": p["title"], "description": p["description"], "inLanguage": "en",
          "isPartOf": {"@id": m.WEBSITE_ID}, "about": {"@id": m.PERSON_ID}, "dateModified": p["modified"]}
    if p.get("published"):
        wp["datePublished"] = p["published"]
    g = [m.website(), wp]
    if p.get("crumb"):
        wp["breadcrumb"] = {"@id": url + "#breadcrumb"}
        g.append(m.crumbs(url, (p["crumb"], url)))
    if name == "index.html":
        wp["primaryImageOfPage"] = {"@id": m.PHOTO["@id"]}
        g += [m.person(), m.business(), faq(page, url)]
    elif name == "about.html":
        wp["@type"] = ["AboutPage", "ProfilePage"]
        wp["dateCreated"] = "2026-12-23T15:00:00+06:00"
        wp["mainEntity"] = {"@id": m.PERSON_ID}
        wp["primaryImageOfPage"] = {"@id": m.PHOTO["@id"]}
        g.append(m.person())
    elif name == "gohighlevel-expert.html":
        wp["about"] = wp["mainEntity"] = {"@id": m.GHL_SERVICE_ID}
        g += [m.ghl_service(), m.person_ref(), faq(page, url)]
    elif name == "digital-products.html":
        wp["@type"] = "CollectionPage"
        wp["author"] = {"@id": m.PERSON_ID}
        wp["mainEntity"] = {"@type": "ItemList", "itemListElement": [
            {"@type": "ListItem", "position": i, "name": text(n), "url": u} for i, (n, u) in enumerate((("Hostinger", "https://www.hostinger.com"), ("RedotPay", "https://www.redotpay.com")), 1)]}
        g.append(m.person_ref())
    else:
        g.append(m.person_ref())
    return {"@context": "https://schema.org", "@graph": [x for x in g if x]}


OLD = re.compile(r'<title>.*?</title>\n?|<meta (?:name|property)="(?:description|author|robots|og:[^"]*|twitter:[^"]*|profile:[^"]*)"[^>]*>\n?'
                 r'|<link rel="(?:canonical|alternate)"[^>]*>\n?|<script type="application/ld\+json">.*?</script>\n?', re.S)


def build():
    for name, p in m.PAGES.items():
        path = os.path.join(ROOT, name)
        page = open(path, encoding="utf-8").read()
        head, rest = page.split("</head>", 1)
        head = OLD.sub("", head)
        url = m.SITE + p["path"]
        extra = '<meta property="profile:first_name" content="Rashed">\n<meta property="profile:last_name" content="Rahman">\n' if p["og_type"] == "profile" else ""
        tags = (f'<title>{e(p["title"])}</title>\n<meta name="description" content="{e(p["description"])}">\n'
                f'<meta name="robots" content="index, follow, max-image-preview:large">\n'
                + social(p["title"], p["description"], url, p["image"], p["alt"], p["og_type"], extra)
                + f'\n<script type="application/ld+json">{json.dumps(graph(name, p, page), ensure_ascii=False)}</script>\n')
        head, n = re.subn(r'(<meta name="viewport"[^>]*>\n)', lambda x: x[1] + tags, head, count=1)
        assert n == 1, name
        open(path, "w", encoding="utf-8").write(head + "</head>" + rest)
    for name in [*m.PAGES, "404.html", "thank-you.html", os.path.join("tools", "shell.html")]:
        path = os.path.join(ROOT, name)
        s = open(path, encoding="utf-8").read()
        open(path, "w", encoding="utf-8").write(re.sub(r"(/site\.(?:css|js)\?v=)\w+", lambda x: x[1] + m.ASSET_V, s))


if __name__ == "__main__":
    build()
    print("Main pages updated:", ", ".join(m.PAGES))

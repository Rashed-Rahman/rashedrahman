#!/usr/bin/env python3
"""Build the blog for www.rashedrahman.com.

Reads every post in _posts/*.md (YAML front matter + Markdown body) and writes:
  blog/<slug>.html   one page per post
  blog/index.html    the blog listing page
  blog/rss.xml       RSS feed
  sitemap.xml        all pages, including posts
  llms.txt           refreshes the "Latest blog posts" section
  llms-full.txt      llms.txt plus the answers and key points from every page
  feed.xml           a copy of blog/rss.xml
It also refreshes the head tags and schema of the main pages (tools/build_pages.py) and then checks
the whole site (tools/check_site.py). Add --keep-images to leave existing covers as they are.

Run from the repository root:  python3 tools/build_blog.py
Needs:  pip install markdown pyyaml
"""
import datetime as dt
import html
import json
import math
import os
import re
import sys
from email.utils import format_datetime

import markdown
import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://www.rashedrahman.com"


sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_pages  # noqa: E402
import site_meta as m  # noqa: E402
REQUIRED = ["title", "description", "slug", "date", "category", "tldr", "faq"]
CATEGORIES = ["GHL Setup", "GHL Workflows", "GHL Lead Generation", "GHL for Industries",
              "GHL Email & SMS", "GHL Reporting", "SEO & AI Search", "Paid Ads", "CRM & Automation", "Email Marketing",
              "Social Media", "Dental Marketing", "Case Studies", "Analytics"]

# The blog page shows four broad filters. Each post keeps its own category above.
GROUPS = {"Setup": ["GHL Setup", "CRM & Automation", "GHL Reporting"],
          "Automation & Leads": ["GHL Workflows", "GHL Lead Generation", "GHL Email & SMS"],
          "By Industry": ["GHL for Industries", "Dental Marketing"],
          "Marketing & Website": ["SEO & AI Search", "Email Marketing", "Paid Ads", "Social Media", "Analytics", "Case Studies"]}
GROUP_OF = {c: g for g, cs in GROUPS.items() for c in cs}

e = lambda s: html.escape(str(s), quote=True)


def load_posts():
    posts, errors = [], []
    folder = os.path.join(ROOT, "_posts")
    for name in sorted(os.listdir(folder)):
        if not name.endswith(".md"):
            continue
        raw = open(os.path.join(folder, name), encoding="utf-8").read()
        m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
        if not m:
            errors.append(f"{name}: missing front matter")
            continue
        meta = yaml.safe_load(m.group(1)) or {}
        missing = [k for k in REQUIRED if not meta.get(k)]
        if missing:
            errors.append(f"{name}: missing {', '.join(missing)}")
            continue
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", meta["slug"]):
            errors.append(f"{name}: slug must be lowercase-with-hyphens")
            continue
        d = meta["date"]
        if isinstance(d, str):
            d = dt.datetime.fromisoformat(d)
        if isinstance(d, dt.date) and not isinstance(d, dt.datetime):
            d = dt.datetime(d.year, d.month, d.day, 9, 0)
        if d.tzinfo is None:
            d = d.replace(tzinfo=dt.timezone(dt.timedelta(hours=6)))
        meta["date"] = d
        u = meta.get("updated")
        if isinstance(u, str):
            u = dt.datetime.fromisoformat(u)
        if isinstance(u, dt.date) and not isinstance(u, dt.datetime):
            u = dt.datetime(u.year, u.month, u.day, 9, 0)
        if isinstance(u, dt.datetime) and u.tzinfo is None:
            u = u.replace(tzinfo=dt.timezone(dt.timedelta(hours=6)))
        meta["updated"] = u if isinstance(u, dt.datetime) and u > d else None
        meta["body_md"] = m.group(2).strip()
        meta["file"] = name
        shown = re.sub(r"<(style|script|svg)\b.*?</\1>", " ", markdown.markdown(meta["body_md"], extensions=["tables", "fenced_code"]), flags=re.S)
        meta["words"] = len(html.unescape(re.sub(r"<[^>]+>", " ", shown)).split())
        meta["minutes"] = max(1, math.ceil(meta["words"] / 220))
        posts.append(meta)
    slugs = [p["slug"] for p in posts]
    dup = {s for s in slugs if slugs.count(s) > 1}
    if dup:
        errors.append("duplicate slugs: " + ", ".join(sorted(dup)))
    if errors:
        sys.exit("Blog build failed:\n  " + "\n  ".join(errors))
    now = dt.datetime.now(dt.timezone.utc)
    posts = [p for p in posts if p["date"] <= now]  # future-dated posts wait
    posts.sort(key=lambda p: p["date"], reverse=True)
    return posts


def small(p, sizes):
    """Phones load the 640px cover. Pictures you supply yourself are used as they are."""
    if p.get("image"):
        return ""
    s = p["img"][:-5]
    return f' srcset="{s}-640.webp 640w, {s}.webp 1200w" sizes="{sizes}"'


def small_cover(p):
    from PIL import Image
    f = os.path.join(ROOT, p["img"].lstrip("/"))
    im = Image.open(f).convert("RGB")
    im.resize((640, round(im.height * 640 / im.width)), Image.LANCZOS).save(f[:-5] + "-640.webp", quality=80, method=6)


def fmt_date(d):
    return d.strftime("%-d %B %Y")


def page(title, desc, url, body, schema, robots="index, follow, max-image-preview:large", og_type="article", og_image=SITE + "/rashed-rahman-digital-marketer-og.png",
         og_alt="Rashed Rahman, GoHighLevel Expert and Digital Marketer", extra=""):
    social = build_pages.social(title, desc, url, og_image, og_alt, og_type, extra)
    out = open(os.path.join(ROOT, "tools", "shell.html"), encoding="utf-8").read()
    for k, v in {"{{TITLE}}": e(title), "{{DESC}}": e(desc), "{{ROBOTS}}": robots,
                 "{{SOCIAL}}": social,
                 "{{SCHEMA}}": f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>',
                 "{{BODY}}": body}.items():
        out = out.replace(k, v)
    return out


# The design lives in /site.css, so posts carry no styles of their own.


def name_tables(body_html):
    """Wrap each table so it can scroll on a phone, and name it after the heading above it."""
    seen, label = {}, "Table"
    out = []
    for part in re.split(r"(<h[23][^>]*>.*?</h[23]>|<table>)", body_html, flags=re.S):
        if re.match(r"<h[23]", part):
            label = html.unescape(re.sub("<[^>]+>", "", part)).strip()
        elif part == "<table>":
            seen[label] = seen.get(label, 0) + 1
            n = f"Table: {label}" + (f" ({seen[label]})" if seen[label] > 1 else "")
            part = f'<div class="tw" tabindex="0" role="region" aria-label="{e(n)}"><table>'
        out.append(part)
    return "".join(out).replace("</table>", "</table></div>")


def with_toc(body_html):
    """Give every h2 an id and return (html, list for the side of the page)."""
    used, links = set(), []

    def fix(m):
        attrs, inner = m.group(1), m.group(2)
        label = html.unescape(re.sub("<[^>]+>", "", inner)).strip()
        have = re.search(r'id="([^"]+)"', attrs)
        slug = have.group(1) if have else (re.sub(r"[^a-z0-9]+", "-", label.lower()).strip("-")[:60] or "part")
        while slug in used:
            slug += "-2"
        used.add(slug)
        links.append(f'<a href="#{slug}">{html.escape(label, quote=False)}</a>')
        return m.group(0) if have else f'<h2{attrs} id="{slug}">{inner}</h2>'

    out = re.sub(r"<h2([^>]*)>(.*?)</h2>", fix, body_html, flags=re.S)
    return out, f'<nav class="toc" aria-label="On this page"><h2>On this page</h2>{"".join(links)}</nav>'


def card(p, featured=False):
    if featured:
        tl = "".join(f"<li>{e(t)}</li>" for t in p["tldr"][:3])
        return (f'<a class="pc feat" href="/blog/{p["slug"]}" data-cat="{e(p["category"])}" data-g="{e(GROUP_OF[p["category"]])}"><div>'
                f'<span class="cat">Latest · {e(p["category"])}</span><h3>{e(p["title"])}</h3>'
                f'<p>{e(p.get("summary") or p["description"])}</p><span class="m">{fmt_date(p["date"])} · {p["minutes"]} min read</span><span class="rd b">Read the article</span></div>'
                f'<img class="fi" src="{p["img"]}"{small(p, "(max-width:980px) 92vw, 50vw")} alt="" width="1200" height="630" loading="lazy" decoding="async"></a>')
    return (f'<a class="pc" href="/blog/{p["slug"]}" data-cat="{e(p["category"])}" data-g="{e(GROUP_OF[p["category"]])}"><img class="pi" src="{p["img"]}"{small(p, "(max-width:640px) 92vw, (max-width:980px) 46vw, 30vw")} alt="" width="1200" height="630" loading="lazy" decoding="async"><span class="cat">{e(p["category"])}</span>'
            f'<h3>{e(p["title"])}</h3><p>{e(p.get("summary") or p["description"])}</p>'
            f'<span class="m">{fmt_date(p["date"])} · {p["minutes"]} min read</span></a>')


def pick_related(posts, n=3):
    """Choose what to show under "Keep reading": closest topics first, and every post gets linked from at least two others."""
    words = {p["slug"]: set(re.findall(r"[a-z]{4,}", " ".join([p["title"], *map(str, p.get("keywords", []))]).lower())) - {"gohighlevel", "with", "your", "what", "guide", "business", "setup", "step", "checklist", "google", "that", "does", "from", "free", "expert", "marketing"} for p in posts}
    by = {p["slug"]: p for p in posts}

    def score(a, b):
        return (4 * (a["category"] == b["category"]) + 2 * (GROUP_OF[a["category"]] == GROUP_OF[b["category"]])
                + len(words[a["slug"]] & words[b["slug"]]) - 1.5 * (f"/blog/{b['slug']})" in a["body_md"]))

    picks = {p["slug"]: [x["slug"] for x in sorted((x for x in posts if x is not p), key=lambda x: (-score(p, x), x["slug"]))[:n]] for p in posts}
    count = lambda s: sum(s in v for v in picks.values())
    for p in sorted(posts, key=lambda x: x["slug"]):
        for host in sorted((x for x in posts if x is not p), key=lambda x: (-score(x, p), x["slug"])):
            if count(p["slug"]) >= 2 or len(posts) <= n:
                break
            if p["slug"] in picks[host["slug"]]:
                continue
            spare = [s for s in picks[host["slug"]] if count(s) > 2]
            if spare:
                worst = min(spare, key=lambda s: score(host, by[s]))
                picks[host["slug"]][picks[host["slug"]].index(worst)] = p["slug"]
    for p in posts:
        p["related"] = [by[s] for s in picks[p["slug"]]]


def build_post(p, posts):
    url = f"{SITE}/blog/{p['slug']}"
    body_html = markdown.markdown(p["body_md"], extensions=["tables", "sane_lists", "attr_list", "fenced_code"])
    body_html = re.sub(r'(<a [^>]*href=")https://www\.rashedrahman\.com(?:/?(?=")|(?=/))', lambda x: x[1], body_html).replace('href=""', 'href="/"')
    body_html = re.sub(r'<a href="(https?://[^"]+)"', r'<a href="\1" rel="noopener" target="_blank"', body_html)
    body_html = name_tables(body_html)
    body_html, toc = with_toc(body_html)
    faq = "".join(f"<details class=\"qr\"><summary>{e(f['q'])}</summary><p>{e(f['a'])}</p></details>" for f in p["faq"])
    tldr = "".join(f"<li>{e(t)}</li>" for t in p["tldr"])
    rel = p["related"]
    rel_html = (f'<section class="related"><div class="wr"><h2 class="h2">Keep reading</h2><div class="cards">{"".join(card(x) for x in rel)}</div></div></section>' if rel else "")
    body = f"""<main id="top">
<section class="op po"><div class="wr in3"><div><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / <a href="/blog">Blog</a> / {e(p['category'])}</nav>
<h1 class="h1 sm">{e(p['title'])}</h1>
<p class="meta"><span class="cat">{e(p['category'])}</span><span>By <a href="/about" rel="author">Rashed Rahman</a></span><time datetime="{p['date'].isoformat()}">{fmt_date(p['date'])}</time>{(f'<span>Updated <time datetime="{p["updated"].isoformat()}">{fmt_date(p["updated"])}</time></span>') if p.get("updated") else ''}<span>{p['minutes']} min read</span></p></div></div></section>
<img class="cover" src="{p['img']}"{small(p, "(max-width:1160px) 93vw, 1080px")} alt="{e(p.get('image_alt') or p['title'])}" width="1200" height="630" fetchpriority="high">
<div class="sheet" style="margin-top:calc(-1*clamp(60px,9vw,150px));padding:clamp(60px,9vw,150px) 0 clamp(60px,7vw,110px)"><div class="pg">{toc}<article class="post">
<aside class="tldr"><h2>Key takeaways</h2><ul>{tldr}</ul></aside>
<div class="prose">{body_html}</div>
<section class="faqb"><h2>Frequently asked questions</h2>{faq}</section>
<aside class="author"><img src="/rashed-rahman-avatar.webp" alt="Rashed Rahman, GoHighLevel Specialist" width="84" height="84" loading="lazy"><div><b>Rashed Rahman</b><p>GoHighLevel Specialist in Dhaka, Bangladesh. Assistant Manager, Digital Marketing at Dentallab.com, a US dental lab network. Built a 58-field GoHighLevel CRM and drove 470 Meta Ads leads at $0.70 each. M.Sc. in Applied Statistics &amp; Data Science. <a href="/about">About Rashed</a> · <a href="/gohighlevel-expert">GoHighLevel setup service</a> · <a href="https://www.linkedin.com/in/meet-rashedrahman/" rel="me noopener" target="_blank">LinkedIn</a></p></div><a class="b" href="/#contact">Work with me</a></aside>
</article></div></div>{rel_html}</main>"""
    modified = (p.get("updated") or p["date"]).isoformat()
    title = p.get("seo_title") or f"{p['title']} | Rashed Rahman"
    image = {"@type": "ImageObject", "@id": url + "#image", "url": p["og"], "width": 1200, "height": 630, "caption": p.get("image_alt") or p["title"]}
    author = {"@type": "Person", "@id": m.PERSON_ID, "name": "Rashed Rahman", "url": SITE + "/about"}
    post = {"@type": "BlogPosting", "@id": url + "#post", "headline": p["title"], "description": p["description"], "url": url,
            "mainEntityOfPage": {"@id": url + "#webpage"}, "datePublished": p["date"].isoformat(), "dateModified": modified,
            "author": author, "publisher": author, "image": image, "articleSection": p["category"],
            "keywords": ", ".join(p.get("keywords", [])), "wordCount": p["words"], "timeRequired": f"PT{p['minutes']}M", "inLanguage": "en",
            "isPartOf": {"@id": SITE + "/blog#blog"}}
    if "gohighlevel" in p["title"].lower() or p["category"].startswith("GHL"):
        post["about"] = {"@type": "SoftwareApplication", "name": "GoHighLevel", "alternateName": ["HighLevel", "GHL"], "applicationCategory": "BusinessApplication",
                         "operatingSystem": "Web", "url": "https://www.gohighlevel.com/"}
    schema = {"@context": "https://schema.org", "@graph": [
        m.website(),
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": title, "description": p["description"], "inLanguage": "en", "isPartOf": {"@id": m.WEBSITE_ID},
         "breadcrumb": {"@id": url + "#breadcrumb"}, "primaryImageOfPage": {"@id": url + "#image"}, "datePublished": p["date"].isoformat(), "dateModified": modified},
        post, m.person_ref(),
        {"@type": "FAQPage", "@id": url + "#faq", "isPartOf": {"@id": url + "#webpage"},
         "mainEntity": [{"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in p["faq"]]},
        m.crumbs(url, ("Blog", SITE + "/blog"), (p["title"], url))]}
    extra = (f'<meta property="article:published_time" content="{p["date"].isoformat()}">\n'
             f'<meta property="article:modified_time" content="{(p.get("updated") or p["date"]).isoformat()}">\n'
             f'<meta property="article:author" content="{SITE}/about">\n<meta property="article:section" content="{e(p["category"])}">\n')
    return page(title, p["description"], url, body, schema, og_image=p["og"], og_alt=p.get("image_alt") or p["title"], extra=extra)


def build_index(posts):
    url = SITE + "/blog"
    cats = [(g, sum(GROUP_OF[p["category"]] == g for p in posts)) for g in GROUPS]
    cats = [(g, n) for g, n in cats if n]
    chips = '<button type="button" data-f="all" aria-pressed="true">All <i>' + str(len(posts)) + "</i></button>" + "".join(
        f'<button type="button" data-f="{e(g)}" aria-pressed="false">{e(g)} <i>{n}</i></button>' for g, n in cats)
    cards = (card(posts[0], True) + "".join(card(p) for p in posts[1:])) if posts else '<p class="empty">The first post is on its way.</p>'
    body = f"""<main id="top">
<section class="op"><div class="wr in3"><div><nav class="crumbs" aria-label="Breadcrumb"><a href="/">Home</a> / Blog</nav><h1 class="h1 sm">GoHighLevel setup and automation guides</h1>
<p class="ld">Guides by <a href="/about" rel="author">Rashed Rahman</a> on setting up GoHighLevel, testing workflows and tracking leads from enquiry to booking.</p></div><div class="st" data-f="text" aria-hidden="true"></div></div></section>
<section class="wr"><h2 class="sr">All articles</h2>
{('<div class="flt" role="group" aria-label="Filter by topic">' + chips + '</div>') if len(cats) > 1 else ''}
<div class="cards">{cards}</div>
<p class="follow">Get new posts on LinkedIn <a class="b" href="https://www.linkedin.com/in/meet-rashedrahman/" rel="me noopener" target="_blank">Follow me</a></p></section>
</main>
<script>{{const b=document.querySelectorAll('.flt button'),c=document.querySelectorAll('.cards .pc');
b.forEach(x=>x.addEventListener('click',()=>{{b.forEach(y=>y.setAttribute('aria-pressed',y===x));const f=x.dataset.f,go=()=>c.forEach(k=>k.classList.toggle('hide',f!=='all'&&k.dataset.g!==f));if(document.startViewTransition&&!matchMedia('(prefers-reduced-motion:reduce)').matches){{const h=document.documentElement;h.style.viewTransitionName='none';c.forEach((k,i)=>k.style.viewTransitionName='post'+i);document.startViewTransition(go).finished.finally(()=>{{h.style.viewTransitionName='';c.forEach(k=>k.style.viewTransitionName='')}})}}else go()}}));}}</script>"""
    schema = {"@context": "https://schema.org", "@graph": [
        m.website(),
        {"@type": "CollectionPage", "@id": url + "#webpage", "url": url, "name": m.BLOG["title"], "description": m.BLOG["description"], "inLanguage": "en",
         "isPartOf": {"@id": m.WEBSITE_ID}, "breadcrumb": {"@id": url + "#breadcrumb"}, "mainEntity": {"@id": url + "#blog"},
         **({"dateModified": posts[0]["date"].isoformat()} if posts else {})},
        {"@type": "Blog", "@id": url + "#blog", "name": "Rashed Rahman's GoHighLevel blog", "url": url, "description": m.BLOG["description"],
         "author": {"@id": m.PERSON_ID}, "publisher": {"@id": m.PERSON_ID}, "inLanguage": "en",
         "blogPost": [{"@type": "BlogPosting", "@id": f"{SITE}/blog/{p['slug']}#post", "headline": p["title"], "url": f"{SITE}/blog/{p['slug']}",
                       "datePublished": p["date"].isoformat(), "image": p["og"], "author": {"@id": m.PERSON_ID}} for p in posts[:30]]},
        m.person_ref(), m.crumbs(url, ("Blog", url))]}
    return page(m.BLOG["title"], m.BLOG["description"], url, body, schema, og_type="website", og_image=m.BLOG["image"], og_alt=m.BLOG["alt"])


TAGS = {"GHL Setup": "#GoHighLevel #CRM #MarketingAutomation", "GHL Workflows": "#GoHighLevel #MarketingAutomation #CRM",
        "GHL Lead Generation": "#GoHighLevel #LeadGeneration #MarketingAutomation", "GHL for Industries": "#GoHighLevel #CRM #SmallBusiness",
        "GHL Email & SMS": "#GoHighLevel #EmailMarketing #SMSMarketing", "GHL Reporting": "#GoHighLevel #MarketingAnalytics #CRM",
        "SEO & AI Search": "#SEO #AISearch #LocalSEO", "Email Marketing": "#EmailMarketing #DigitalMarketing #MarketingAutomation",
        "Dental Marketing": "#DentalMarketing #GoogleReviews #LocalSEO", "CRM & Automation": "#GoHighLevel #CRM #MarketingAutomation"}


def rss_text(p, link):
    """LinkedIn caption (if the post has one) + link + hashtags. Falls back to the meta description."""
    cap = (p.get("linkedin") or "").strip()
    if not cap:
        return p["description"]
    tags = p.get("linkedin_tags") or TAGS.get(p["category"], "#GoHighLevel #DigitalMarketing")
    return f"{cap}\n\nFull guide: {link}\n\n{tags}"


def file_size(url):
    f = os.path.join(ROOT, url.replace(SITE, "").lstrip("/"))
    return os.path.getsize(f) if os.path.exists(f) else 0


def build_rss(posts):
    items = ""
    for p in posts[:30]:
        link = f"{SITE}/blog/{p['slug']}"
        items += (f"<item><title>{e(p['title'])}</title><link>{link}</link><guid isPermaLink=\"true\">{link}</guid>"
                  f"<pubDate>{format_datetime(p['date'])}</pubDate><category>{e(p['category'])}</category><dc:creator>Rashed Rahman</dc:creator>"
                  f"<description>{e(p['description'])}</description><enclosure url=\"{p['og']}\" type=\"{'image/png' if p['og'].endswith('.png') else 'image/webp'}\" length=\"{file_size(p['og'])}\"/></item>\n")
    built = format_datetime(posts[0]["date"]) if posts else format_datetime(dt.datetime.now(dt.timezone.utc))
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:dc="http://purl.org/dc/elements/1.1/"><channel>
<title>GoHighLevel Blog | Rashed Rahman</title><link>{SITE}/blog</link>
<atom:link href="{SITE}/blog/rss.xml" rel="self" type="application/rss+xml"/>
<description>{e(m.BLOG["description"])}</description>
<language>en</language><lastBuildDate>{built}</lastBuildDate>
{items}</channel></rss>
"""


def build_sitemap(posts):
    img = {"index.html": m.PHOTO["url"], "about.html": m.PHOTO["url"]}
    urls = [(SITE + p["path"], p["modified"][:10], p["freq"], p["priority"], img.get(f)) for f, p in m.PAGES.items()]
    if posts:
        urls.insert(1, (SITE + "/blog", max((p.get("updated") or p["date"]).date().isoformat() for p in posts), "daily", "0.8", None))
    urls += [(f"{SITE}/blog/{p['slug']}", (p.get("updated") or p["date"]).date().isoformat(), "monthly", "0.7", p["og"]) for p in posts]
    body = ""
    for loc, lm, cf, pr, img in urls:
        im = f"<image:image><image:loc>{img}</image:loc></image:image>" if img else ""
        body += f"  <url><loc>{loc}</loc><lastmod>{lm}</lastmod><changefreq>{cf}</changefreq><priority>{pr}</priority>{im}</url>\n"
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">\n' + body + "</urlset>\n")


def update_llms(posts):
    path = os.path.join(ROOT, "llms.txt")
    if not os.path.exists(path):
        return
    s = open(path, encoding="utf-8").read()
    s = re.sub(r"\n## Latest blog posts\n.*?(?=\n## |\Z)", "", s, flags=re.S)
    if posts:
        block = "\n## Latest blog posts\n" + "".join(
            f"- [{p['title']}]({SITE}/blog/{p['slug']}): {p['description']}\n" for p in posts)
        s = s.replace("\n## Links\n", block + "\n## Links\n", 1) if "\n## Links\n" in s else s.rstrip() + "\n" + block
    open(path, "w", encoding="utf-8").write(s)


def update_llms_full(posts):
    """llms-full.txt: llms.txt plus the answers on the main pages and the key points and answers of every guide."""
    read = lambda f: open(os.path.join(ROOT, f), encoding="utf-8").read()
    out = [read("llms.txt").strip(), "\n\n# Questions answered on the site\n"]
    for f in ("index.html", "gohighlevel-expert.html"):
        url = SITE + m.PAGES[f]["path"]
        out.append(f"\n## {url}\n")
        for q in (build_pages.faq(read(f), url) or {"mainEntity": []})["mainEntity"]:
            out.append(f"\n### {q['name']}\n{q['acceptedAnswer']['text']}\n")
    out.append("\n# Key points from each guide\n")
    for p in posts:
        day = (p.get("updated") or p["date"]).date().isoformat()
        out.append(f"\n## {p['title']}\nURL: {SITE}/blog/{p['slug']}\nAuthor: Rashed Rahman. Last updated: {day}. Topic: {p['category']}\n\n" + "".join(f"- {t}\n" for t in p["tldr"])
                   + "".join(f"\n### {f['q']}\n{f['a']}\n" for f in p["faq"]))
    open(os.path.join(ROOT, "llms-full.txt"), "w", encoding="utf-8").write("".join(out))


def main():
    fast = "--keep-images" in sys.argv  # skip redrawing covers that already exist
    posts = load_posts()
    from make_covers import make
    for p in posts:
        if p.get("image"):
            p["img"] = p["image"]
            p["og"] = p.get("og_image") or (SITE + p["image"] if p["image"].startswith("/") else p["image"])
        else:
            ready = all(os.path.exists(os.path.join(ROOT, "blog", "img", p["slug"] + x)) for x in (".png", ".webp", "-640.webp"))
            if not (fast and ready):
                make(p, ROOT)
                p["img"] = f"/blog/img/{p['slug']}.webp"
                small_cover(p)
            p["img"] = f"/blog/img/{p['slug']}.webp"
            p["og"] = f"{SITE}/blog/img/{p['slug']}.png"
    os.makedirs(os.path.join(ROOT, "blog"), exist_ok=True)
    build_pages.build()
    pick_related(posts)
    keep = {p["slug"] + ".html" for p in posts} | {"index.html", "rss.xml"}
    for f in os.listdir(os.path.join(ROOT, "blog")):
        if f.endswith(".html") and f not in keep:
            os.remove(os.path.join(ROOT, "blog", f))
    for p in posts:
        open(os.path.join(ROOT, "blog", p["slug"] + ".html"), "w", encoding="utf-8").write(build_post(p, posts))
    open(os.path.join(ROOT, "blog", "index.html"), "w", encoding="utf-8").write(build_index(posts))
    for feed in ("blog/rss.xml", "feed.xml"):  # /feed.xml is a copy for readers that look there first
        open(os.path.join(ROOT, feed), "w", encoding="utf-8").write(build_rss(posts))
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(build_sitemap(posts))
    update_llms(posts)
    update_llms_full(posts)
    print(f"Built {len(posts)} post(s): " + ", ".join(p["slug"] for p in posts))


if __name__ == "__main__":
    main()
    import check_site
    sys.exit(check_site.run())

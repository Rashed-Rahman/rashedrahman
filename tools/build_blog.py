#!/usr/bin/env python3
"""Build the blog for www.rashedrahman.com.

Reads every post in _posts/*.md (YAML front matter + Markdown body) and writes:
  blog/<slug>.html   one page per post
  blog/index.html    the blog listing page
  blog/rss.xml       RSS feed
  sitemap.xml        all pages, including posts
  llms.txt           refreshes the "Latest blog posts" section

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
AUTHOR_ID = SITE + "/#person"


def author_profile():
    return {"@id": AUTHOR_ID, "url": SITE + "/about",
            "@type": "Person",
            "name": "Rashed Rahman",
            "alternateName": "Md Rashedur Rahman",
            "jobTitle": "Assistant Manager, Digital Marketing",
            "worksFor": {"@type": "Organization", "name": "Dentallab.com", "url": "https://dentallab.com"},
            "hasOccupation": {"@type": "Occupation", "name": "GoHighLevel Expert and Digital Marketer"},
            "knowsAbout": ["GoHighLevel CRM", "CRM implementation", "Marketing automation", "Digital marketing", "Lead routing", "Sales pipelines"]}

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
SHELL = open(os.path.join(ROOT, "tools", "shell.html"), encoding="utf-8").read()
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
        words = len(re.findall(r"\w+", meta["body_md"]))
        meta["minutes"] = max(1, math.ceil(words / 220))
        meta["words"] = words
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
    social = (
        f'<meta property="og:type" content="{og_type}">\n'
        f'<meta property="og:site_name" content="Rashed Rahman">\n'
        f'<meta property="og:title" content="{e(title)}">\n'
        f'<meta property="og:description" content="{e(desc)}">\n'
        f'<meta property="og:url" content="{url}">\n'
        f'<meta property="og:image" content="{og_image}">\n'
        f'<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
        f'<meta property="og:image:alt" content="{e(og_alt)}">\n<meta property="og:locale" content="en_GB">\n{extra}'
        f'<meta name="author" content="Rashed Rahman">\n<meta name="twitter:image" content="{og_image}">\n'
        f'<meta name="twitter:title" content="{e(title)}">\n'
        f'<meta name="twitter:description" content="{e(desc)}">\n'
        f'<meta name="twitter:card" content="summary_large_image">\n'
        f'<link rel="alternate" type="application/rss+xml" title="Rashed Rahman blog" href="{SITE}/blog/rss.xml">\n'
        f'<link rel="canonical" href="{url}">'
    )
    out = SHELL
    for k, v in {"{{TITLE}}": e(title), "{{DESC}}": e(desc), "{{ROBOTS}}": robots,
                 "{{SOCIAL}}": social,
                 "{{SCHEMA}}": f'<script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>',
                 "{{BODY}}": body}.items():
        out = out.replace(k, v)
    return out


# The design lives in /site.css, so posts carry no styles of their own.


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
                f'<p>{e(p["description"])}</p><span class="m">{fmt_date(p["date"])} · {p["minutes"]} min read</span><span class="rd b">Read the article</span></div>'
                f'<img class="fi" src="{p["img"]}"{small(p, "(max-width:980px) 92vw, 50vw")} alt="" width="1200" height="630" loading="lazy" decoding="async"></a>')
    return (f'<a class="pc" href="/blog/{p["slug"]}" data-cat="{e(p["category"])}" data-g="{e(GROUP_OF[p["category"]])}"><img class="pi" src="{p["img"]}"{small(p, "(max-width:640px) 92vw, (max-width:980px) 46vw, 30vw")} alt="" width="1200" height="630" loading="lazy" decoding="async"><span class="cat">{e(p["category"])}</span>'
            f'<h3>{e(p["title"])}</h3><p>{e(p["description"])}</p>'
            f'<span class="m">{fmt_date(p["date"])} · {p["minutes"]} min read</span></a>')


def build_post(p, posts):
    url = f"{SITE}/blog/{p['slug']}"
    body_html = markdown.markdown(p["body_md"], extensions=["tables", "sane_lists", "attr_list", "fenced_code"])
    body_html = re.sub(r'<a href="(https?://(?!www\.rashedrahman\.com)[^"]+)"', r'<a href="\1" rel="noopener" target="_blank"', body_html)
    body_html = body_html.replace("<table>", '<div class="tw" tabindex="0" role="region" aria-label="Table">'+"<table>").replace("</table>", "</table></div>")
    body_html, toc = with_toc(body_html)
    faq = "".join(f"<details class=\"qr\"><summary>{e(f['q'])}</summary><p>{e(f['a'])}</p></details>" for f in p["faq"])
    tldr = "".join(f"<li>{e(t)}</li>" for t in p["tldr"])
    others = [x for x in posts if x["slug"] != p["slug"]]
    same = [x for x in others if x["category"] == p["category"]]
    rel = (same + [x for x in others if x not in same])[:3]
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
<aside class="author"><img src="/rashed-rahman-avatar.webp" alt="Rashed Rahman, GoHighLevel CRM specialist" width="84" height="84" loading="lazy"><div><b>Rashed Rahman</b><p>GoHighLevel Expert and Digital Marketer. Assistant Manager, Digital Marketing at Dentallab.com, a US dental lab network. Built a 58-field GoHighLevel CRM and drove 470 Meta Ads leads at $0.70 each. M.Sc. in Applied Statistics &amp; Data Science. <a href="/about">About me</a> · <a href="https://www.linkedin.com/in/meet-rashedrahman/" rel="me noopener" target="_blank">LinkedIn</a></p></div><a class="b" href="/#contact">Work with me</a></aside>
</article></div></div>{rel_html}</main>"""
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "@id": url + "#post", "headline": p["title"], "description": p["description"],
         "url": url, "mainEntityOfPage": url, "datePublished": p["date"].isoformat(),
         "dateModified": (p.get("updated") or p["date"]).isoformat(),
         "author": {**author_profile(),
                    "image": SITE + "/rashed-rahman-digital-marketer.jpg",
                    "sameAs": ["https://www.linkedin.com/in/meet-rashedrahman/", "https://www.facebook.com/rashedrahman.digitalmarketer",
                               "https://www.instagram.com/meet.rashedrahman", "https://www.fiverr.com/digitalbee01",
                               "https://medium.com/@rashed154324", "https://www.producthunt.com/@meet_rasherahman", "https://about.me/meet.rashedrahman", "https://www.reddit.com/user/rashedrahman23"]},
         "publisher": {"@id": AUTHOR_ID}, "image": {"@type": "ImageObject", "url": p["og"], "width": 1200, "height": 630}, "articleSection": p["category"],
         "keywords": ", ".join(p.get("keywords", [])), "wordCount": p["words"], "inLanguage": "en",
         "isPartOf": {"@id": SITE + "/blog#blog"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": f["q"],
                                             "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in p["faq"]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": SITE + "/blog"},
            {"@type": "ListItem", "position": 3, "name": p["title"], "item": url}]}]}
    title = p.get("seo_title") or f"{p['title']} | Rashed Rahman"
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
        {"@type": "Blog", "@id": url + "#blog", "name": "Rashed Rahman's GoHighLevel blog", "url": url,
         "description": "Browse GoHighLevel guides on CRM setup, lead routing, workflow tests, SMS and sales reports.",
         "author": author_profile(), "inLanguage": "en",
         "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": f"{SITE}/blog/{p['slug']}",
                       "datePublished": p["date"].isoformat()} for p in posts[:30]]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Blog", "item": url}]}]}
    return page("GoHighLevel Guides & Workflows | Rashed Rahman",
                "Browse GoHighLevel guides on CRM setup, lead routing, workflow tests, SMS and sales reports.",
                url, body, schema, og_type="website")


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


def build_rss(posts):
    items = ""
    for p in posts[:30]:
        link = f"{SITE}/blog/{p['slug']}"
        items += (f"<item><title>{e(p['title'])}</title><link>{link}</link><guid isPermaLink=\"true\">{link}</guid>"
                  f"<pubDate>{format_datetime(p['date'])}</pubDate><category>{e(p['category'])}</category>"
                  f"<description>{e(p['description'])}</description><enclosure url=\"{p['og']}\" type=\"image/png\" length=\"0\"/></item>\n")
    built = format_datetime(posts[0]["date"]) if posts else format_datetime(dt.datetime.now(dt.timezone.utc))
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"><channel>
<title>GoHighLevel Blog | Rashed Rahman</title><link>{SITE}/blog</link>
<atom:link href="{SITE}/blog/rss.xml" rel="self" type="application/rss+xml"/>
<description>Browse GoHighLevel guides on CRM setup, lead routing, workflow tests, SMS and sales reports.</description>
<language>en</language><lastBuildDate>{built}</lastBuildDate>
{items}</channel></rss>
"""


def build_sitemap(posts):
    today = dt.date.today().isoformat()
    urls = [(SITE + "/", "2027-01-01",  # change the dates here when a page really changes
            "monthly", "1.0", SITE + "/rashed-rahman-digital-marketer.jpg"),
            (SITE + "/blog", posts[0]["date"].date().isoformat() if posts else today, "daily", "0.8", None),
            (SITE + "/about", "2027-01-01", "monthly", "0.9", SITE + "/rashed-rahman-digital-marketer.jpg"),
            (SITE + "/gohighlevel-expert", "2027-01-01", "monthly", "0.8", None),
            (SITE + "/privacy-policy", "2026-12-09", "yearly", "0.3", None),
            (SITE + "/digital-products", "2027-01-01", "monthly", "0.5", None)]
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


def main():
    posts = load_posts()
    from make_covers import make
    for p in posts:
        if p.get("image"):
            p["img"] = p["image"]
            p["og"] = p.get("og_image") or (SITE + p["image"] if p["image"].startswith("/") else p["image"])
        else:
            make(p, ROOT)
            p["img"] = f"/blog/img/{p['slug']}.webp"
            p["og"] = f"{SITE}/blog/img/{p['slug']}.png"
            small_cover(p)
    os.makedirs(os.path.join(ROOT, "blog"), exist_ok=True)
    keep = {p["slug"] + ".html" for p in posts} | {"index.html", "rss.xml"}
    for f in os.listdir(os.path.join(ROOT, "blog")):
        if f.endswith(".html") and f not in keep:
            os.remove(os.path.join(ROOT, "blog", f))
    for p in posts:
        open(os.path.join(ROOT, "blog", p["slug"] + ".html"), "w", encoding="utf-8").write(build_post(p, posts))
    open(os.path.join(ROOT, "blog", "index.html"), "w", encoding="utf-8").write(build_index(posts))
    open(os.path.join(ROOT, "blog", "rss.xml"), "w", encoding="utf-8").write(build_rss(posts))
    open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8").write(build_sitemap(posts))
    update_llms(posts)
    print(f"Built {len(posts)} post(s): " + ", ".join(p["slug"] for p in posts))


if __name__ == "__main__":
    main()

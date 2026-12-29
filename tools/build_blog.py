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
            "sameAs": [
                "https://www.linkedin.com/in/meet-rashedrahman/",
                "https://www.facebook.com/rashedrahman.digitalmarketer",
                "https://www.instagram.com/meet.rashedrahman",
                "https://www.fiverr.com/digitalbee01",
                "https://medium.com/@rashed154324",
                "https://www.producthunt.com/@meet_rasherahman",
                "https://about.me/meet.rashedrahman",
                "https://www.reddit.com/user/rashedrahman23",
                "https://www.youtube.com/@meet.rashedrahman",
                "https://github.com/Rashed-Rahman",
                "https://gravatar.com/expertnoisya23857f80d",
                "https://www.quora.com/profile/Rashed-Rahman-36",
                "https://bn.quora.com/profile/Rashed-Rahman-36",
            ],
            "knowsAbout": ["GoHighLevel CRM", "CRM implementation", "Marketing automation", "Digital marketing", "Lead routing", "Sales pipelines"]}

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
SHELL = open(os.path.join(ROOT, "tools", "shell.html"), encoding="utf-8").read()
REQUIRED = ["title", "description", "slug", "date", "category", "tldr", "faq"]
CATEGORIES = ["GHL Setup", "GHL Workflows", "GHL Lead Generation", "GHL for Industries",
              "GHL Email & SMS", "GHL Reporting", "SEO & AI Search", "Paid Ads", "CRM & Automation", "Email Marketing",
              "Social Media", "Dental Marketing", "Case Studies", "Analytics"]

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


def fmt_date(d):
    return d.strftime("%-d %B %Y")


def page(title, desc, url, body, schema, robots="index, follow, max-image-preview:large", og_type="article", og_image=SITE + "/rashed-rahman-digital-marketer-og.png"):
    social = (
        f'<meta property="og:type" content="{og_type}">\n'
        f'<meta property="og:site_name" content="Rashed Rahman">\n'
        f'<meta property="og:title" content="{e(title)}">\n'
        f'<meta property="og:description" content="{e(desc)}">\n'
        f'<meta property="og:url" content="{url}">\n'
        f'<meta property="og:image" content="{og_image}">\n'
        f'<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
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


CSS = """<style>
.bl{max-width:1200px;margin:0 auto;padding:clamp(40px,6vw,88px) max(5vw,18px) clamp(56px,7vw,100px)}
.crumbs{font-size:14px;color:var(--mut)}.crumbs a{color:var(--mut);text-decoration:none}.crumbs a:hover{color:var(--gt)}
.post{max-width:740px;margin:0 auto}
.post h1{font-size:clamp(32px,4.4vw,50px);margin-top:18px}
.meta{display:flex;flex-wrap:wrap;gap:6px 16px;margin-top:16px;color:var(--mut);font-size:15px}
.meta .cat{color:var(--gt);font-weight:600}
.tldr{margin-top:30px;padding:22px 24px;border-radius:18px;background:var(--bg2);border:1px solid var(--line);border-left:4px solid var(--g)}
.tldr h2{font-size:17px;margin:0;font-stretch:100%}.tldr ul{margin:10px 0 0;padding-left:20px}.tldr li{color:var(--ink);margin-top:6px}
.prose{margin-top:34px;font-size:17.5px;line-height:1.75}
.prose h2{font-size:clamp(24px,2.8vw,30px);margin:46px 0 0}
.prose h3{font-size:20px;margin:30px 0 0;font-stretch:105%}
.prose p,.prose ul,.prose ol{margin:16px 0 0;color:color-mix(in srgb,var(--ink) 86%,var(--mut))}
.prose li{margin-top:8px}.prose strong{color:var(--ink)}
.prose a{color:var(--gt);font-weight:600}
.prose blockquote{margin:24px 0 0;padding:4px 0 4px 20px;border-left:3px solid var(--g);color:var(--ink);font-family:Newsreader,Georgia,serif;font-style:italic;font-size:20px}
.tw{overflow-x:auto;margin-top:20px;-webkit-overflow-scrolling:touch}.tw:focus-visible{outline:2px solid var(--g)}
.prose table{min-width:520px;width:100%;border-collapse:collapse;font-size:15.5px}
.prose th,.prose td{text-align:left;padding:10px 8px;border-bottom:1px solid var(--line)}.prose th{color:var(--ink)}
.prose code{font-size:.9em;padding:2px 6px;border-radius:6px;background:var(--bg2);overflow-wrap:anywhere}
.prose pre{margin:20px 0 0;padding:18px 20px;border-radius:14px;background:var(--bg2);border:1px solid var(--line);overflow-x:auto;font-size:14.5px;line-height:1.6}.prose pre code{padding:0;background:none;overflow-wrap:normal}
.faqb{margin-top:54px}.faqb h2{font-size:clamp(24px,2.8vw,30px)}
.faqb details{border-top:1px solid var(--line)}.faqb details:last-child{border-bottom:1px solid var(--line)}
.faqb summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:16px;padding:18px 0;font-weight:600;font-size:17px}
.faqb summary::-webkit-details-marker{display:none}.faqb summary::after{content:"+";font-size:24px;color:var(--gt);line-height:1}
.faqb details[open] summary::after{content:"\\2212"}.faqb details p{color:var(--mut);padding:0 0 20px}
.author{margin-top:54px;display:flex;gap:18px;align-items:center;padding:22px;border-radius:20px;background:var(--bg2);border:1px solid var(--line)}
.author img{width:72px;height:72px;border-radius:50%;object-fit:cover;object-position:top;background:var(--g);flex:none}
.author b{display:block;font-size:17px}.author p{color:var(--mut);font-size:15px;margin-top:4px}.author p a{color:var(--ink);text-decoration:underline;text-underline-offset:2px}
.author .btn{margin-left:auto;flex:none}
.related{margin-top:64px}.related h2{font-size:24px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:16px;margin-top:22px}
.pc{display:flex;flex-direction:column;gap:10px;padding:24px;border-radius:20px;background:var(--bg2);border:1px solid var(--line);text-decoration:none;color:var(--ink);transition:transform .25s,border-color .25s}
.pc:hover,.pc:focus-visible{transform:translateY(-4px);border-color:var(--g)}
.pc .cat{font-size:13px;font-weight:600;color:var(--gt)}.pc h3{font-size:19px;line-height:1.3}
.pc p{color:var(--mut);font-size:15px}.pc .m{margin-top:auto;padding-top:8px;font-size:13.5px;color:var(--mut)}
.bhead{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(24px,5vw,80px);align-items:end}
.bhead h1{font-size:clamp(38px,5vw,58px)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:34px}
.chips button{font:600 14.5px/1 Archivo,sans-serif;color:var(--mut);background:none;border:1.5px solid var(--line);border-radius:999px;min-height:42px;padding:0 16px;cursor:pointer}
.chips button[aria-pressed=true]{background:var(--g);border-color:var(--g);color:var(--on)}
.pc{cursor:pointer}
.pc h3{transition:color .2s}.pc:hover h3,.pc:focus-visible h3{color:var(--gt)}
.pc .rd{display:inline-flex;align-items:center;gap:8px;font-weight:600;font-size:14.5px;color:var(--gt);margin-top:6px}
.pc .rd span{transition:transform .2s}.pc:hover .rd span,.pc:focus-visible .rd span{transform:translateX(4px)}
.pc.feat .rd.btn{align-self:flex-start;margin-top:14px;color:var(--on)}
.pc.feat:hover .rd.btn{filter:brightness(1.08)}
.follow{margin-top:36px;display:flex;flex-wrap:wrap;align-items:center;gap:12px 16px;color:var(--mut);font-size:16px}.follow .btn{color:var(--ink)}
.pc.hide{display:none}
.feat{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:24px;align-items:center;padding:clamp(24px,4vw,44px);background:linear-gradient(150deg,color-mix(in srgb,var(--g) 16%,var(--bg2)),var(--bg2) 60%)}
.feat>div{display:flex;flex-direction:column;gap:10px}.feat h3{font-size:clamp(24px,2.8vw,32px)}.feat .tk{list-style:none;margin:0;padding:0;display:grid;gap:10px}
.feat .tk li{padding-left:22px;position:relative;color:var(--ink);font-size:15.5px}.feat .tk li::before{content:"";position:absolute;left:0;top:.55em;width:10px;height:10px;border-radius:3px;background:var(--g)}
.empty{margin-top:30px;color:var(--mut)}
.cover{display:block;width:100%;height:auto;aspect-ratio:1200/630;margin-top:30px;border-radius:20px;border:1px solid var(--line);background:#0A1A0E}
.pc{overflow:hidden}.pc .pi{display:block;width:calc(100% + 48px);max-width:none;height:auto;aspect-ratio:1200/630;margin:-24px -24px 8px;border-bottom:1px solid var(--line);background:#0A1A0E}
.feat .fi{display:block;width:100%;height:auto;aspect-ratio:1200/630;border-radius:16px;border:1px solid var(--line);background:#0A1A0E}
@media(max-width:760px){.bhead,.feat{grid-template-columns:1fr}.author{flex-wrap:wrap}.author .btn{margin-left:0}}
</style>"""


def card(p, featured=False):
    if featured:
        tl = "".join(f"<li>{e(t)}</li>" for t in p["tldr"][:3])
        return (f'<a class="pc feat" href="/blog/{p["slug"]}" data-cat="{e(p["category"])}"><div>'
                f'<span class="cat">Latest · {e(p["category"])}</span><h3>{e(p["title"])}</h3>'
                f'<p>{e(p["description"])}</p><span class="m">{fmt_date(p["date"])} · {p["minutes"]} min read</span><span class="rd btn pri">Read the article <span aria-hidden="true">→</span></span></div>'
                f'<img class="fi" src="{p["img"]}" alt="" width="1200" height="630" loading="lazy" decoding="async"></a>')
    return (f'<a class="pc" href="/blog/{p["slug"]}" data-cat="{e(p["category"])}"><img class="pi" src="{p["img"]}" alt="" width="1200" height="630" loading="lazy" decoding="async"><span class="cat">{e(p["category"])}</span>'
            f'<h3>{e(p["title"])}</h3><p>{e(p["description"])}</p>'
            f'<span class="m">{fmt_date(p["date"])} · {p["minutes"]} min read</span><span class="rd">Read article <span aria-hidden="true">→</span></span></a>')


def build_post(p, posts):
    url = f"{SITE}/blog/{p['slug']}"
    body_html = markdown.markdown(p["body_md"], extensions=["tables", "sane_lists", "attr_list", "fenced_code"])
    body_html = re.sub(r'<a href="(https?://(?!www\.rashedrahman\.com)[^"]+)"', r'<a href="\1" rel="noopener" target="_blank"', body_html)
    body_html = body_html.replace("<table>", '<div class="tw" tabindex="0" role="region" aria-label="Table">'+"<table>").replace("</table>", "</table></div>")
    faq = "".join(f"<details><summary>{e(f['q'])}</summary><p>{e(f['a'])}</p></details>" for f in p["faq"])
    tldr = "".join(f"<li>{e(t)}</li>" for t in p["tldr"])
    others = [x for x in posts if x["slug"] != p["slug"]]
    same = [x for x in others if x["category"] == p["category"]]
    rel = (same + [x for x in others if x not in same])[:3]
    rel_html = (f'<section class="related"><h2>Keep reading</h2><div class="cards">{"".join(card(x) for x in rel)}</div></section>' if rel else "")
    body = f"""{CSS}
<main class="bl"><article class="post">
<p class="crumbs"><a href="/">Home</a> / <a href="/blog">Blog</a> / {e(p['category'])}</p>
<h1>{e(p['title'])}</h1>
<p class="meta"><span class="cat">{e(p['category'])}</span><span>By <a href="/about" rel="author" style="color:inherit;text-decoration:underline">Rashed Rahman</a></span><time datetime="{p['date'].isoformat()}">{fmt_date(p['date'])}</time>{(f'<span>Updated <time datetime="{p["updated"].isoformat()}">{fmt_date(p["updated"])}</time></span>') if p.get("updated") else ''}<span>{p['minutes']} min read</span></p>
<img class="cover" src="{p['img']}" alt="{e(p.get('image_alt') or p['title'])}" width="1200" height="630" fetchpriority="high">
<aside class="tldr"><h2>Key takeaways</h2><ul>{tldr}</ul></aside>
<div class="prose">{body_html}</div>
<section class="faqb"><h2>Frequently asked questions</h2>{faq}</section>
<aside class="author"><img src="/rashed-rahman-digital-marketer.webp" alt="Rashed Rahman, GoHighLevel CRM specialist" width="72" height="72" loading="lazy"><div><b>Rashed Rahman</b><p>GoHighLevel Expert and Digital Marketer. Assistant Manager, Digital Marketing at Dentallab.com, a US dental lab network. Built a 58-field GoHighLevel CRM and drove 470 Meta Ads leads at $0.70 each. M.Sc. in Applied Statistics &amp; Data Science. <a href="/about">About me</a> · <a href="https://www.linkedin.com/in/meet-rashedrahman/" rel="me noopener" target="_blank">LinkedIn</a></p></div><a class="btn pri" href="/#contact" style="color:var(--on)">Work with me ↗</a></aside>
</article>{rel_html}</main>"""
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": "BlogPosting", "@id": url + "#post", "headline": p["title"], "description": p["description"],
         "url": url, "mainEntityOfPage": url, "datePublished": p["date"].isoformat(),
         "dateModified": (p.get("updated") or p["date"]).isoformat(),
         "author": {**author_profile(),
                    "image": SITE + "/rashed-rahman-digital-marketer.jpg"},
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
    return page(title, p["description"], url, body, schema, og_image=p["og"])


def build_index(posts):
    url = SITE + "/blog"
    cats = [c for c in CATEGORIES if any(p["category"] == c for p in posts)]
    chips = '<button type="button" data-f="all" aria-pressed="true">All</button>' + "".join(
        f'<button type="button" data-f="{e(c)}" aria-pressed="false">{e(c)}</button>' for c in cats)
    cards = (card(posts[0], True) + "".join(card(p) for p in posts[1:])) if posts else '<p class="empty">The first post is on its way.</p>'
    body = f"""{CSS}
<main class="bl">
<div class="bhead"><div><p class="crumbs"><a href="/">Home</a> / Blog</p><h1 style="margin-top:14px">GoHighLevel setup and automation guides</h1></div>
<p class="lede" style="margin:0">Guides by <a href="/about" rel="author" style="text-decoration:underline">Rashed Rahman</a> on setting up GoHighLevel, testing workflows and tracking leads from enquiry to booking.</p></div>
{('<div class="chips" role="group" aria-label="Filter by topic">' + chips + '</div>') if len(cats) > 1 else ''}
<div class="cards" style="margin-top:28px">{cards}</div>
<p class="follow">Get new posts on LinkedIn <a class="btn" href="https://www.linkedin.com/in/meet-rashedrahman/" rel="me noopener" target="_blank">Follow me ↗</a></p>
</main>
<script>{{const b=document.querySelectorAll('.chips button'),c=document.querySelectorAll('.cards .pc');
b.forEach(x=>x.addEventListener('click',()=>{{b.forEach(y=>y.setAttribute('aria-pressed',y===x));const f=x.dataset.f;c.forEach(k=>k.classList.toggle('hide',f!=='all'&&k.dataset.cat!==f))}}));}}</script>"""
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
    urls = [(SITE + "/", today, "monthly", "1.0", SITE + "/rashed-rahman-digital-marketer.jpg"),
            (SITE + "/blog", posts[0]["date"].date().isoformat() if posts else today, "daily", "0.8", None),
            (SITE + "/about", "2026-12-29", "monthly", "0.9", SITE + "/rashed-rahman-digital-marketer.jpg"),
            (SITE + "/gohighlevel-expert", "2026-12-26", "monthly", "0.8", None),
            (SITE + "/privacy-policy", "2026-12-09", "yearly", "0.3", None),
            (SITE + "/digital-products", "2026-12-17", "monthly", "0.5", None)]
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
            f"- [{p['title']}]({SITE}/blog/{p['slug']}): {p['description']}\n" for p in posts[:15])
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

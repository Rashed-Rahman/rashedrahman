# Blog guide for www.rashedrahman.com

This file is the rulebook for writing and publishing a blog post. Follow it exactly.

## How the blog works

- Each post is one Markdown file in `_posts/`, named `YYYY-MM-DD-slug.md`.
- `python3 tools/build_blog.py` turns every post into `blog/<slug>.html` and rebuilds `blog/index.html`, `blog/rss.xml`, `sitemap.xml` and the "Latest blog posts" section of `llms.txt`.
- Use the connected GitHub integration to commit changed files to `Rashed-Rahman/rashedrahman` on `main`; Vercel deploys from that branch.
- `blog/rss.xml` is generated as a website feed only. Do not connect it to any LinkedIn auto-publishing service; Buffer is the sole method for publishing blog posts to LinkedIn.
- Never edit files in `blog/` by hand. They are regenerated on every build.
- Do not change any other file in the repository (index.html, privacy-policy.html, vercel.json and so on).

## Topic focus: GoHighLevel only

Every new post is about GoHighLevel (GHL). The audience is business owners, agencies and marketing managers who use GHL or are deciding whether to. Older posts on other topics stay on the blog.

## Topic schedule (by weekday, Asia/Dhaka time)

| Day | Category (use exactly) | What it covers |
|---|---|---|
| Monday | `GHL Setup` | Account and sub-account setup, custom fields, pipelines, forms, calendars, users and permissions, integrations, migrating from other CRMs |
| Tuesday | `GHL Workflows` | Workflow triggers and actions, automation recipes, if/else logic, lead routing, follow-up sequences, troubleshooting |
| Wednesday | `GHL Lead Generation` | Funnels and landing pages, Meta and Google lead ad integrations, lead forms, conversation AI, speed to lead, attribution |
| Thursday | `GHL for Industries` | Using GHL for a specific business type: dental practices and dental labs, med spas, clinics, local services, agencies |
| Friday | Rotate: `GHL Email & SMS`, `GHL Reporting` | Email deliverability, templates, SMS and A2P 10DLC, WhatsApp; dashboards, attribution reports, pipeline reporting |

Pick the category for today's weekday. On Fridays, use whichever of the two was used least recently.

## Choosing the topic

1. List the titles already in `_posts/` and never repeat or closely overlap one.
2. Use web search to find what GHL users are actively asking right now: the HighLevel help centre and changelog (ideas.gohighlevel.com/changelog), the HighLevel community and Facebook groups, Reddit (r/gohighlevel), YouTube questions and People Also Ask. Prefer features or changes from the last 30 days when there is something useful to say.
3. Choose one specific, high-intent question that a GHL user or buyer would search, such as "How do I stop duplicate contacts in GoHighLevel?" or "GoHighLevel vs HubSpot for a dental practice". Prefer long-tail, question-style topics a small site can rank for and AI engines quote.
4. Check the top results for that query and plan to cover what they miss (the content gap).
5. Verify every menu path, feature name and setting against the official HighLevel help centre found today. GHL changes often; if a step can't be confirmed, leave it out or say it may differ in your account.

## Writing rules

- 1,200 to 1,800 words. Plain, direct British English (optimise, colour), short paragraphs, written in the first person as Rashed.
- Start with a 2–3 sentence direct answer to the title's question, so AI engines and featured snippets can quote it.
- Use H2s phrased the way people search, and H3s for steps. Include at least one table or numbered list.
- Every factual claim about platforms, prices, policies or statistics must come from a source found today. Link the source inline (official docs preferred). If a fact can't be verified, leave it out.
- Never invent results, clients, quotes, testimonials or statistics. The ONLY personal results you may mention are these, exactly as written:
  - Grew Dentallab.com's Facebook from under 500 to 14.6K followers and LinkedIn from under 300 to 2,400+ in 2026; one reel passed 2M views.
  - Built a GoHighLevel CRM from a 141-page setup guide: 58 custom fields across 14 sections, pipeline, forms, email templates, workflows; every website form and lead ad feeds it.
  - Meta Ads lead generation: 470 leads at $0.70 cost per lead.
  - Review request email: 811 delivered, 31.3% open rate, 2.5% click rate, 10+ new Google reviews.
  - Reactivation email to 3,644 inactive clients: 19.3% open rate.
  - Woodhouse Spa (3 locations, 6 profiles, 30K+ followers): Instagram follows up 1,400% Kingston, 910% St. Pete, 422% Red Bank year over year; Red Bank Instagram views up 160% to 148K and interactions up 908% to 3.6K.
  - Set up GTM, GA4, Search Console and Bing Webmaster Tools on 5 sites.
- Mention a personal result only where it genuinely supports the point. Do not force one into every post.
- No medical or legal advice in industry posts; stick to marketing and CRM.
- Where it helps, mention that Rashed sets up and fixes GHL accounts, but keep the post useful on its own, not a sales page.
- End with a short "The bottom line" section and one sentence linking to `/#contact`.
- Link to one or two earlier posts in `/blog/<slug>` where relevant.

## Front matter template

```
---
title: "Question-style or benefit-led title, under 70 characters if possible"
seo_title: "Optional, max ~60 characters, ends with | Rashed Rahman"
description: "140–155 characters. States the answer or benefit and includes the main keyword."
slug: lowercase-words-with-hyphens
date: YYYY-MM-DDTHH:MM:00+06:00
category: "One category from the schedule above"
keywords: [main keyword, 3–5 related keywords]
tldr:
  - "Three or four one-sentence key takeaways."
faq:
  - q: "A real question people search, related to the post"
    a: "A 2–3 sentence self-contained answer."
---
```

Include 4 or 5 FAQ items. They are rendered on the page and added as FAQPage structured data.

## LinkedIn post (required, delivered with every post)

Each post also gets a LinkedIn-ready post: a caption plus a 1080x1350 static image. Schedule every blog post to the connected LinkedIn profile through Buffer. Buffer is the sole LinkedIn publishing method: do not publish blog posts manually or through an RSS auto-sharing service. Keep the article link out of the caption and put it in the LinkedIn first comment. Space posts on similar topics at least a day apart.

Front matter fields:
- `linkedin: |` the caption. Line 1 is a hook that stops the scroll (an assumption-breaking statement or sharp problem, not a summary); a one-line setup; 3–4 takeaways each starting with "→ "; optionally one gotcha from the post; end with a question. 120–220 words, plain text, British English, first person, only real results. No link in the caption: the link goes in the first comment.
- `static_title:` the headline on the image, ideally under 70 characters.
- `static_points:` 3–4 short points for the image, each under 60 characters.
- Optional `linkedin_tags: "#One #Two #Three"` to override the category hashtags.

Generate with `python3 tools/make_linkedin.py <slug> <out_dir>`. It writes `<slug>.png` and `<slug>.txt` (caption, hashtags, and the first-comment text with the link). Don't upload these to the website repo; upload the PNG to Buffer as the LinkedIn post image.

## Feature images

Every post gets a feature image automatically: `tools/make_covers.py` draws a branded 1200x630 cover from the title and category and saves it to `blog/img/<slug>.png` (social sharing) and `.webp` (on the site). A trailing "(…)" in the title is left off the cover; set `cover_title:` to choose the cover text yourself. To use your own picture instead, put it in `blog/img/` and add `image: /blog/img/<file>.webp` (and optionally `image_alt:`) to the front matter.

## Publishing steps

1. `pip install --break-system-packages markdown pyyaml` if needed.
2. Write the post to `_posts/`. Set `date` to the current Asia/Dhaka time (it must not be in the future, or the post will be held back).
3. Run `python3 tools/build_blog.py`. Fix any error it prints and run it again.
4. Check that `blog/<slug>.html` exists and that the new post is listed in `blog/rss.xml` and `sitemap.xml`.
5. Commit only the changed website files to GitHub: the new `_posts/` file, everything in `blog/`, `sitemap.xml` and `llms.txt`. Preserve folder paths such as `blog/img/`.
6. Upload the generated LinkedIn PNG to Buffer and schedule the caption on the connected LinkedIn channel. Put the article URL in the first comment. Never use RSS auto-sharing or manual LinkedIn publishing as a fallback; if Buffer cannot schedule the post, report the blocker.
7. Report the title, URL (`https://www.rashedrahman.com/blog/<slug>`), category, target query, sources used, GitHub commit and Buffer schedule status.

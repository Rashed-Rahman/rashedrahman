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

Before planning a new content cycle, read the [GoHighLevel content strategy](CONTENT_STRATEGY.md). Use its audience, positioning, 90-day plan and LinkedIn briefs alongside this guide. The 80/20 split applies to LinkedIn. Integration articles still centre on a GHL use case. The briefs are candidates subject to the keyword research below.

## Topic schedule (by weekday, Asia/Dhaka time)

| Day | Category (use exactly) | What it covers |
|---|---|---|
| Monday | `GHL Setup` | Account and sub-account setup, custom fields, pipelines, forms, calendars, users and permissions, integrations, migrating from other CRMs |
| Tuesday | `GHL Workflows` | Workflow triggers and actions, automation recipes, if/else logic, lead routing, follow-up sequences, troubleshooting |
| Wednesday | `GHL Lead Generation` | Funnels and landing pages, Meta and Google lead ad integrations, lead forms, conversation AI, speed to lead, attribution |
| Thursday | `GHL for Industries` | Using GHL for a specific business type: dental practices and dental labs, med spas, clinics, local services, agencies |
| Friday | Rotate: `GHL Email & SMS`, `GHL Reporting` | Email deliverability, templates, SMS and A2P 10DLC, WhatsApp; dashboards, attribution reports, pipeline reporting |

Pick the category for today's weekday. On Fridays, use whichever of the two was used least recently.

## Keyword research and topic selection (mandatory gate before every post)

Do not choose a blog topic first and look for keywords afterwards. Research the keyword market first, then select the topic that offers the best realistic opportunity for Rashed's site.

1. **Set the market and intent.** Use United States / English as the default keyword database for GoHighLevel topics unless Rashed specifies another target market or the query is clearly local to another country. Record the market, language, device/database where available, and date checked. Never mix volume figures from different countries or providers in one comparison without labelling them.
2. **Build a candidate set.** Start with the correct weekday category, existing post titles and slugs, GoHighLevel terminology, customer questions, Search Console queries if connected, and current discussions from the HighLevel community, Reddit (r/gohighlevel), YouTube and People Also Ask. Generate at least 10 relevant candidate keywords: a mix of high-intent long-tail queries, problem queries, comparison queries and supporting terms. Exclude topics that repeat or closely overlap an existing post.
3. **Check real keyword metrics before selecting.** Use Ahrefs Keywords Explorer as the preferred source for country-specific average monthly search volume and Keyword Difficulty (KD). Compare all candidates in the same provider/database and record the provider, country, date, monthly volume, KD score and search intent. If Ahrefs is not connected or metrics cannot be retrieved, use another reputable keyword platform only if its data is genuinely accessible (for example Semrush, Moz or SE Ranking); clearly name the provider. Google Keyword Planner can support volume research but does not, by itself, provide a comparable organic KD score. Never invent, estimate or imply that a number came from a tool when it did not. If no reliable volume and difficulty data is available, stop and ask Rashed to connect a keyword tool or provide an export before committing to a topic.
4. **Choose the opportunity, not simply the biggest volume.** Prioritise a close fit with GHL services and audience, clear search intent, realistic KD relative to the site's current authority and the actual SERP competitors, meaningful volume, and a topic where the article can be distinctly more useful. Low-volume, high-intent queries can beat broad high-volume terms. Do not use a universal KD cutoff as a guarantee of ranking.
5. **Review the live SERP and competitor landscape.** Inspect the current top 10 organic results where possible, and read at least 8 genuinely relevant ranking pages in depth. For each, assess intent, title and headings, date/freshness, topical coverage, examples, original data, visuals, tools/calculators, FAQs, references and usability. Use Ahrefs competitor/site data when connected to compare ranking keywords, traffic estimates, referring domains and content gaps. Supplement with current official HighLevel documentation/changelog, community discussions, credible industry research and relevant independent sources. Do not scrape sites against their terms, copy their writing/design, or treat third-party traffic estimates as exact.
6. **Write a content-gap brief before drafting.** State what the current results answer well, what they omit or explain poorly, the unique angle, the intended reader, the primary query, supporting keyword cluster, search intent and the practical outcome the reader should achieve. The post must improve on the best results in accuracy, usefulness, evidence, clarity and presentation—not merely be longer.
7. **Verify the product.** Check every menu path, feature name, trigger, action, limit, price and setting against the official HighLevel help centre and current changelog found on the research date. Prefer primary documentation. If a detail cannot be confirmed, omit it or clearly qualify it.
8. **Record the research in the post front matter.** Add the seo_research block shown in the template below. Preserve the chosen primary keyword, provider, market, checked date, monthly volume, KD, intent, and a concise list of the candidate keywords considered. The research record is for editorial traceability; do not present provider estimates as guaranteed traffic or ranking outcomes.

### Keyword decision table

Before choosing the topic, prepare a comparison table with at least these columns: candidate keyword, monthly search volume, KD, intent, market/provider, SERP fit, and decision (target / secondary / reject). Select one primary keyword and 3–8 closely related secondary keywords. Use the same data provider and country for the comparison wherever possible. Explain briefly why the selected keyword is the best attainable business opportunity for this site.

## Writing rules

- **At least 3,000 words of substantive article body for every post** (no upper limit). The build script counts the Markdown body, excluding YAML front matter; target at least 3,200 words before final editing so the published body remains above 3,000. FAQs stored in front matter do not count. Never pad, repeat points or add generic filler to reach the minimum. Plain, direct British English (optimise, colour), short paragraphs, written in the first person as Rashed.
- Search and AI-answer format (every post):
  - Open with a **bold first sentence** that answers the title's question on its own, followed by one or two supporting sentences. Keep the bold sentence under about 40 words and avoid bold inside it.
  - If the post has no summary table in its first screen, add an `## At a glance` table straight after the intro (steps, options or benchmarks).
  - Phrase H2s as the questions people search ("How do you…?", "What is…?"), except "Resources and tools" and "The bottom line". The first sentence under each H2 answers that question and makes sense on its own: name the product or topic instead of "it" or "this". H3s are for steps.
  - Every post links to at least one related post with descriptive anchor text.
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

## Long-form quality, evidence, visuals and interactivity (mandatory)

Every article must be a genuinely useful, research-led resource—not a 3,000-word expansion of a short answer. Aim to become the clearest and most actionable result for the chosen query. Word count alone is not a quality signal.

### Research depth and source standards
- Analyse the live SERP and competitor pages as described above. Use a broad evidence base: official HighLevel documentation and changelog first; then reputable independent research, platform documentation, recognised industry reports, standards bodies and first-hand community discussions where relevant.
- Aim for at least 5 authoritative primary sources and 3 credible independent sources across the article when the subject supports them. Review at least 8 competing pages. Link sources inline at the exact claim they support; include a compact further-reading/resources section.
- Distinguish verified facts, third-party estimates, Rashed's documented experience and your own recommendations. State the source, date, market, methodology and units for statistics or datasets where relevant. Note when a figure is an estimate, survey result, sample, range or platform-specific metric.
- Include useful quantitative evidence: relevant statistics, benchmarks, feature limits, pricing, performance measures or sourced data points. Aim for at least 3 meaningful, verified data points when credible evidence exists. Never fabricate numbers, extrapolate a small sample into a universal claim, or use old statistics without a clear date/context.
- Include at least one short, relevant, verifiable quotation with the speaker/source and a link. Keep direct quotations brief (no more than 25 words from any one non-Reddit source); do not invent quotes or imply that a paraphrase is a direct quote. If no reliable quotation is available, do not manufacture one—use an attributed paraphrase and note the limitation.
- Never invent results, clients, quotes, testimonials or statistics. The ONLY personal results you may mention are these, exactly as written:
  - Grew Dentallab.com's Facebook from under 500 to 14.6K followers and LinkedIn from under 300 to 2,400+ in 2026; one reel passed 2M views.
  - Built a GoHighLevel CRM from a 141-page setup guide: 58 custom fields across 14 sections, pipeline, forms, email templates, workflows; every website form and lead ad feeds it.
  - Meta Ads lead generation: 470 leads at $0.70 cost per lead.
  - Review request email: 811 delivered, 31.3% open rate, 2.5% click rate, 10+ new Google reviews.
  - Reactivation email to 3,644 inactive clients: 19.3% open rate.
  - Woodhouse Spa (3 locations, 6 profiles, 30K+ followers): Instagram follows up 1,400% Kingston, 910% St. Pete, 422% Red Bank year over year; Red Bank Instagram views up 160% to 148K and interactions up 908% to 3.6K.
  - Set up GTM, GA4, Search Console and Bing Webmaster Tools on 5 sites.
- Do not claim the article is "the best on the web", guaranteed to rank, or based on proprietary data unless the research actually supports that claim. Demonstrate superiority through original synthesis, implementation detail, transparent evidence and better usability.

### Required article elements
- A direct answer in the opening 2–3 sentences, followed by a clear explanation of who the guide is for and what the reader will be able to do.
- A logical H2/H3 structure aligned with search intent and the keyword cluster; concise paragraphs; practical step-by-step instructions; examples; decision criteria; troubleshooting; mistakes and edge cases.
- At least one substantial comparison or decision table, plus a checklist, workflow map, implementation plan or reusable template that a reader can apply.
- **At least one chart, graph or data visual.** Use a real, cited dataset and label axes, units, dates and source. If no trustworthy quantitative dataset exists, do not fake a graph: use an honest feature-comparison matrix, process diagram or decision tree instead, and explain the evidence limitation. Prefer lightweight inline SVG or accessible HTML/CSS that works on the static site.
- **At least one useful interactive element** where it improves the reader's task: for example a setup-readiness checklist, workflow selector, decision helper, simple calculator or scenario estimator. The site is static HTML; the builder preserves raw HTML in Markdown. Use small, self-contained, progressively enhanced HTML/CSS/vanilla JavaScript with no external libraries or remote dependencies. Scope selectors/IDs to the component, avoid global variables, and do not collect or transmit personal data.
- Every visual and interactive component must be responsive, keyboard-operable, labelled for screen readers, have a useful no-JavaScript fallback, and use sufficient contrast. Test the built page on desktop and mobile. Do not include decorative charts with no explanatory value or fake controls that do nothing.
- Include practical value beyond explanation: exact configuration examples, workflow logic, field/pipeline maps, copyable templates, test cases, QA checklist, cost/effort considerations where verified, failure modes and a realistic rollout plan.
- Include a concise "Resources and tools" section linking to official documentation, relevant tools, templates and the most useful related articles. Do not link to fake downloads or unverified pages.
- Keep the reader's safety and privacy in mind. For regulated industries, discuss marketing/CRM operations only; do not give medical or legal advice or encourage storing sensitive clinical, financial or personal data in GHL unless the relevant compliance and platform capabilities are verified.

### Structure and final quality gate
- Use a strong title that matches the selected query and accurately reflects the scope. Add a short executive summary/key takeaways, a practical main guide, data/visual sections, implementation checklist, troubleshooting, resources, 5–7 useful FAQs and the bottom line.
- Before publishing, verify the body is above 3,000 words using the builder's counting method; check all factual claims and links; verify the chart's source/data; test every interactive control; inspect mobile layout and keyboard access; and remove repetition, unsupported claims and filler.
- If the topic cannot support 3,000 useful words, credible data/quote, a meaningful visual and a functional interactive element without padding or invention, choose a stronger keyword/topic instead of lowering the standard.

## Front matter template

```
---
title: "Question-style or benefit-led title, under 70 characters if possible"
seo_title: "Optional, max ~60 characters, ends with | Rashed Rahman"
description: "140–155 characters. States the answer or benefit and includes the main keyword."
slug: lowercase-words-with-hyphens
date: YYYY-MM-DDTHH:MM:00+06:00
updated: YYYY-MM-DDTHH:MM:00+06:00   # optional; set it when you revise a post. Shows "Updated" on the page and sets dateModified and the sitemap date
category: "One category from the schedule above"
keywords: [primary keyword, 3–8 related keywords]
seo_research:
  provider: "Ahrefs Keywords Explorer"
  market: "United States"
  language: "English"
  checked: YYYY-MM-DD
  primary_keyword: "chosen target query"
  monthly_search_volume: "provider-reported value"
  keyword_difficulty: "provider-reported score / scale"
  search_intent: "informational / commercial / transactional / navigational"
  candidates_reviewed: ["candidate 1", "candidate 2", "candidate 3"]
tldr:
  - "Three or four one-sentence key takeaways."
faq:
  - q: "A real question people search, related to the post"
    a: "A 2–3 sentence self-contained answer."
---
```

Include 5 to 7 FAQ items, and make the first one the title question (or its closest searched wording) with a self-contained answer. They are rendered on the page and added as FAQPage structured data.

## LinkedIn post (required, delivered with every post)

Each post also gets a LinkedIn-ready post: a caption plus a 1080x1350 static image. Schedule every blog post to the connected LinkedIn profile through Buffer. Buffer is the sole LinkedIn publishing method: do not publish blog posts manually or through an RSS auto-sharing service. Include the article URL naturally in the LinkedIn caption; a first comment is not required. Space posts on similar topics at least a day apart.

Front matter fields:
- `linkedin: |` Write a short educational note in Rashed’s voice for a colleague who wants to understand the topic. Open with the actual insight, then explain how it works and when it applies. Include a specific example, a practical step or a limitation. Make the lesson useful even if the reader never clicks the link.
- Use plain British English, short paragraphs and first person where natural. Aim for 120–220 words. Distinguish verified product behaviour, personal recommendations and illustrative examples. Only use documented personal results.
- Avoid attention-grabbing hooks, manufactured controversy, sales pitches, lead capture, requests for comments or DMs, and closing questions designed to drive engagement. Skip formulaic arrow lists. Finish with a practical takeaway and include the article URL as optional further reading in the caption.
- `static_title:` Name the concept or comparison directly in under 70 characters where possible.
- `static_points:` Give 3–4 concise explanatory points under 60 characters each. Use the image as a reference readers can understand on its own.
- Optional `linkedin_tags: "#One #Two #Three"` to override the category hashtags.

Generate with `python3 tools/make_linkedin.py <slug> <out_dir>`. It writes `<slug>.png` and `<slug>.txt` (caption with article link and hashtags). Don't upload these to the website repo; upload the PNG to Buffer as the LinkedIn post image. Include the article URL in the caption; do not configure a first comment.

## Feature images

Every post gets a feature image automatically: `tools/make_covers.py` draws a branded 1200x630 cover from the title and category and saves it to `blog/img/<slug>.png` (social sharing) and `.webp` (on the site). A trailing "(…)" in the title is left off the cover; set `cover_title:` to choose the cover text yourself. To use your own picture instead, put it in `blog/img/` and add `image: /blog/img/<file>.webp` (and optionally `image_alt:`) to the front matter.

## Publishing steps

1. `pip install --break-system-packages markdown pyyaml` if needed.
2. Complete and save the keyword comparison, content-gap brief and `seo_research` front-matter record before drafting. Do not draft or publish without real search-volume and KD data from a named provider.
3. Write the post to `_posts/`. Set `date` to the current Asia/Dhaka time (it must not be in the future, or the post will be held back). Verify the Markdown body exceeds 3,000 words using the builder's word-count method.
4. Run `python3 tools/build_blog.py`. Fix any error it prints and run it again.
5. Check that `blog/<slug>.html` exists and that the new post is listed in `blog/index.html`, `blog/rss.xml`, `sitemap.xml` and `llms.txt`. Test the chart/data visual, interactive element, source links, mobile layout, keyboard access and no-JavaScript fallback on the generated HTML page.
6. Commit only the changed website files to GitHub: the new `_posts/` file, everything in `blog/`, `sitemap.xml` and `llms.txt`. Preserve folder paths such as `blog/img/`.
7. Upload the generated LinkedIn PNG to Buffer and schedule the caption on the connected LinkedIn channel. Include the article URL in the caption; no first comment is needed. Never use RSS auto-sharing or manual LinkedIn publishing as a fallback; if Buffer cannot schedule the post, report the blocker.
8. Report the title, URL (`https://www.rashedrahman.com/blog/<slug>`), category, target query, sources used, GitHub commit and Buffer schedule status.

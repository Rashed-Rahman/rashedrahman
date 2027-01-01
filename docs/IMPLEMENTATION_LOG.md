# Implementation log

## 1 January 2027: SEO and AI search pass

Base: design version 4, `?v=20270101v4`. A full checkpoint was made first. Now `?v=20270101v5`.

New: `tools/site_meta.py`, `tools/build_pages.py`, `tools/check_site.py`, `feed.xml`, `llms-full.txt`, `og/`, `docs/`.
Changed: all pages, all 18 posts' titles and descriptions, `tools/build_blog.py`, `tools/shell.html`, `site.js`, `robots.txt`, `llms.txt`, `BLOG_GUIDE.md`.
Article text, page addresses, publication dates, analytics ID, form key and affiliate links: unchanged.

New dataLayer events: `contact_click` (email, email_copy, whatsapp), `resume_download`, `cta_click`, and `social_click` outside the footer. None carries personal details.

| URL | Issue | Priority | Fix | Status | Evidence |
|---|---|---|---|---|---|
| 3 guides | Internal links used the full domain and opened a new tab | P2 | Builder now writes relative links | Implemented, awaiting verification | Site check: 0 left |
| 24 pages | 21 titles outside 50 to 60 characters, 2 with "in Bangladesh" | P1 | New titles, all under 585 px wide | Implemented, awaiting verification | Site check |
| 24 pages | Descriptions 89 to 101 characters | P2 | Rewritten to 140 to 160 | Implemented, awaiting verification | Site check |
| All pages | Data gave the job title as "Assistant Manager, Digital Marketing" | P1 | Job title is GoHighLevel Specialist; the employed role is kept separately | Implemented, awaiting verification | tools/site_meta.py |
| / | Form said "fix the highlighted fields" but highlighted nothing | P1 | Each field shows its own message and gets focus | Implemented, awaiting verification | Form test, no message sent |
| / | Form did nothing useful without JavaScript and could put details in the address bar | P1 | Posts straight to Web3Forms as a fallback | Implemented, awaiting verification | Form test with JavaScript off |
| / | Spam trap value was fixed to "false" | P2 | Real hidden field connected | Implemented, awaiting verification | Form test |
| /privacy-policy | Said fonts load from Google; left out the visit card, ticked services and affiliate cookies | P1 | Corrected and dated 1 January 2027 | Implemented, awaiting verification | Page text |
| / | Share image was 353 KB, led with "Digital Marketer", and its alt text described another picture | P2 | New image, about 73 KB | Implemented, awaiting verification | Viewed at 1200 x 630 |
| 4 main pages | All shared one social image | P3 | Own image for About, GoHighLevel, Blog and Products | Implemented, awaiting verification | Viewed |
| 9 guides | No link to the GoHighLevel service page | P2 | Added to the author box | Implemented, awaiting verification | Page count: 18 of 18 |
| Guides | Related guides favoured the newest posts | P2 | Chosen by topic, two inbound links minimum | Implemented, awaiting verification | Build output |
| /blog/gohighlevel-onboarding, /blog/gohighlevel-funnel-builder | Crawled by Google on 29 Dec but not indexed | P2 | Linked from the homepage and service page | Implemented, awaiting verification | Search Console; recheck after upload |
| 20 pages | Footer call to action outside any landmark; repeated table names | P3 | Named section; tables named after their heading | Implemented, awaiting verification | axe: 0 faults |
| / | Six identical "Ask about this" buttons | P2 | Real links with distinct text | Implemented, awaiting verification | axe and form test |
| Guides | Word counts included web addresses and code | P3 | Counted from visible text | Implemented, awaiting verification | tools/build_blog.py |
| Site | No check before upload | P1 | tools/check_site.py runs with every build | Implemented, awaiting verification | Broke 3 things on purpose in a copy; all were caught |

# Website audit, 1 January 2027

The site has 26 pages: 24 that search engines should index, plus the 404 and thank-you pages. Live site, upload files, sitemap and navigation agree: no missing, duplicate, broken or orphan pages.

Hosting is static HTML on Vercel. The live site is read from its public URLs; the GitHub repository was not opened, by standing instruction.

## Search Console, read 1 January 2027

- 20 pages indexed, 6 not (data to 28 December 2026)
- Not indexed: 3 redirects and 1 noindex page, both intended; 2 crawled but not indexed (`/blog/gohighlevel-onboarding`, `/blog/gohighlevel-funnel-builder`)
- Sitemap: success, 24 pages. Manual actions: none. HTTPS: 20 good. Breadcrumbs: 19 valid. Profile page: 1 valid
- Core Web Vitals: not enough visitors yet for field data

## Pages

| Path | Title | Robots |
|---|---|---|
| /404 | Page Not Found | Rashed Rahman | noindex |
| /about | About Rashed Rahman, GoHighLevel Specialist &amp; CRM Expert | index |
| /digital-products | Web Hosting &amp; Payment Tools I Recommend | Rashed Rahman | index |
| /gohighlevel-expert | GoHighLevel Expert for CRM Setup and Fixes | Rashed Rahman | index |
| / | Rashed Rahman | GoHighLevel Specialist &amp; CRM Expert | index |
| /privacy-policy | Privacy Policy: How I Handle Your Data | Rashed Rahman | index |
| /thank-you | Thank You | Rashed Rahman | noindex |
| /blog/dental-practice-google-reviews | How Dentists Get More Google Reviews | Rashed Rahman | index |
| /blog/free-portfolio-hosting-vercel | Free Portfolio Hosting on Vercel: My Setup | Rashed Rahman | index |
| /blog/get-business-in-ai-search | Get Your Business Into ChatGPT Answers | Rashed Rahman | index |
| /blog/ghl-experts-in-bangladesh | 10 Bangladesh GHL Experts Compared | Rashed Rahman | index |
| /blog/gohighlevel-crm-setup-checklist | GoHighLevel CRM Setup Checklist, in Order | Rashed Rahman | index |
| /blog/gohighlevel-dashboard | Build a GoHighLevel Sales Dashboard | Rashed Rahman | index |
| /blog/gohighlevel-for-med-spas | GoHighLevel for Med Spas: Setup Guide | Rashed Rahman | index |
| /blog/gohighlevel-for-real-estate-agents | GoHighLevel for Real Estate Agents | Rashed Rahman | index |
| /blog/gohighlevel-funnel-builder | GoHighLevel Funnel Builder: Book Calls | Rashed Rahman | index |
| /blog/gohighlevel-lead-nurturing-workflow | GoHighLevel Lead Nurturing Workflows | Rashed Rahman | index |
| /blog/gohighlevel-missed-call-text-back | GoHighLevel Missed Call Text Back Setup | Rashed Rahman | index |
| /blog/gohighlevel-onboarding | GoHighLevel Client Onboarding Checklist | Rashed Rahman | index |
| /blog/gohighlevel-pricing | GoHighLevel Pricing: Real Monthly Cost | Rashed Rahman | index |
| /blog/gohighlevel-specialist | What Does a GoHighLevel Specialist Do? | Rashed Rahman | index |
| /blog/good-email-open-rate | What Is a Good Email Open Rate in 2026? | Rashed Rahman | index |
| /blog | GoHighLevel Guides: Setup &amp; Workflows | Rashed Rahman | index |
| /blog/rank-in-google-map-pack | How to Rank in the Google Map Pack | Rashed Rahman | index |
| /blog/stop-gohighlevel-workflow-when-lead-replies | Stop a GoHighLevel Workflow on Reply | Rashed Rahman | index |
| /blog/web3forms-contact-form-to-email | Web3Forms: Contact Form to Email, Free | Rashed Rahman | index |

## Scorecard

Each score is checks passed out of checks made, listed in full below. They are internal checks, not Google scores.

| Category | Before | After | Status | Note |
|---|---|---|---|---|
| Technical SEO | 6/8 | 8/8 | Implemented, awaiting upload |  |
| On-Page SEO | 4/7 | 7/7 | Implemented, awaiting upload |  |
| Semantic SEO | 2/5 | 5/5 | Implemented, awaiting upload |  |
| Entity SEO | 3/7 | 6/7 | Implemented, awaiting upload; 1 pending | Profile links needed |
| AEO | 3/6 | 6/6 | Implemented, awaiting upload |  |
| GEO | 3/5 | 5/5 | Implemented, awaiting upload | Citations by AI tools: Not Tested |
| SXO | 3/5 | 5/5 | Implemented, awaiting upload |  |
| AXO | 2/5 | 5/5 | Implemented, awaiting upload |  |
| E-E-A-T | 3/5 | 4/5 | Implemented, awaiting upload; 1 pending | Testimonial names needed |
| Structured Data | 2/5 | 5/5 | Implemented, awaiting upload |  |
| Internal Linking | 2/5 | 5/5 | Implemented, awaiting upload |  |
| Image SEO | 3/6 | 6/6 | Implemented, awaiting upload |  |
| Mobile Experience | 2/2 | 2/2 | Already passing | Emulated screens, no real phones |
| Accessibility | 1/3 | 3/3 | Implemented, awaiting upload | Screen reader: Not Tested |
| Core Web Vitals | 3/3 | 3/3 | Already passing | Lab only. Google has no field data yet |
| Personal Branding | 1/4 | 4/4 | Implemented, awaiting upload |  |
| Conversion Optimization | 2/5 | 5/5 | Implemented, awaiting upload |  |
| AI Discoverability | 3/4 | 4/4 | Implemented, awaiting upload |  |
| SEO Automation | 1/5 | 5/5 | Implemented, awaiting upload |  |

## Issues fixed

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

## Still open

| Item | Issue | Priority | Status |
|---|---|---|---|
| vercel.json | Not served publicly, so the live copy could not be read | P3 | Blocked |
| rashedrahman.vercel.app | The homepage opens there instead of redirecting; the other addresses tested do redirect. Its canonical names the main domain, so risk is low | P3 | Pending access |
| PageSpeed Insights | Daily quota was used up; local Lighthouse used instead | P3 | Blocked |
| Google Tag Manager | New click events need triggers in the container | P2 | Pending approval |
| YouTube, GitHub, Quora, Gravatar | Profile addresses not confirmed | P2 | Pending access |
| /#reviews | Testimonials show no client names | P2 | Pending approval |
| External links | Most outside sites are blocked from here | P3 | Blocked |
| GA4, Clarity, Bing | Not opened in this pass | P3 | Pending access |

## Every check behind the scores

### Technical SEO
- All 24 sitemap pages return 200: before pass, after pass
- http and non-www redirect in one or two permanent steps: before pass, after pass
- Canonicals match the page: before pass, after pass
- Sitemap matches the pages: before pass, after pass
- robots.txt allows search and keeps working files out: before pass, after pass
- Missing pages return a real 404: before pass, after pass
- Internal links use relative, final URLs: before fail, after pass
- Feed also found at /feed.xml: before fail, after pass

### On-Page SEO
- Unique titles: before pass, after pass
- Titles 50 to 60 characters (3 of 24 before): before fail, after pass
- No "in Bangladesh" in titles (2 before): before fail, after pass
- Unique descriptions: before pass, after pass
- Descriptions 140 to 160 characters (0 of 24 before): before fail, after pass
- One H1 per page: before pass, after pass
- No skipped heading levels: before pass, after pass

### Semantic SEO
- Breadcrumbs on inner pages: before pass, after pass
- Lists, figures and tables use real markup: before pass, after pass
- Each article names its subject in the data: before fail, after pass
- Tables have distinct names: before fail, after pass
- Every block sits inside a landmark: before fail, after pass

### Entity SEO
- One Person ID on every page: before pass, after pass
- Same profile links everywhere: before pass, after pass
- Job title in the data matches the GoHighLevel positioning: before fail, after pass
- Employer role kept separate from the specialism: before fail, after pass
- Data tells him apart from namesakes: before fail, after pass
- Services tied to the person: before pass, after pass
- YouTube, GitHub, Quora and Gravatar confirmed: before fail, after fail

### AEO
- Who, where, what and how to hire answered: before pass, after pass
- GoHighLevel named first in the services answer: before fail, after pass
- Process answered as a question: before fail, after pass
- Business types answered as a question: before fail, after pass
- All guides open with the answer and key points: before pass, after pass
- FAQ data matches the visible text: before pass, after pass

### GEO
- Search and AI crawlers allowed in robots.txt and served the full page: before pass, after pass
- Main content is in the HTML: before pass, after pass
- Author and dates on every guide: before pass, after pass
- llms.txt present and led by the specialism: before fail, after pass
- Full text summary for AI tools: before fail, after pass

### SXO
- Who he is and what he does above the fold: before pass, after pass
- Contact button above the fold: before pass, after pass
- Results shown with figures: before pass, after pass
- Services link to details or a guide: before fail, after pass
- Service links say what they are for: before fail, after pass

### AXO
- Labelled form fields with types and autocomplete: before pass, after pass
- Machine-readable dates: before pass, after pass
- Service calls to action are real links: before fail, after pass
- Form still works without JavaScript: before fail, after pass
- Each form error is tied to its field: before fail, after pass

### E-E-A-T
- Biography, photo and career: before pass, after pass
- Degrees and published paper: before pass, after pass
- Affiliate disclosure: before pass, after pass
- Privacy policy matches what the site does: before fail, after pass
- Testimonials carry a name: before fail, after fail

### Structured Data
- All data parses: before pass, after pass
- Required fields present: before pass, after pass
- Word counts come from visible text: before fail, after pass
- Blog listing typed as a collection: before fail, after pass
- Service page describes itself, its audience and contents: before fail, after pass

### Internal Linking
- No broken links: before pass, after pass
- No orphan pages: before pass, after pass
- Every guide links to the service page (9 of 18 before): before fail, after pass
- Every guide is suggested by at least two others: before fail, after pass
- No vague link text: before fail, after pass

### Image SEO
- Alt text and dimensions everywhere: before pass, after pass
- WebP with phone sizes: before pass, after pass
- Content images under 100 KB, covers under 150 KB: before pass, after pass
- Main share image under 150 KB (353 KB before): before fail, after pass
- Main pages have their own share image: before fail, after pass
- Share image alt text matches the picture: before fail, after pass

### Mobile Experience
- No sideways scroll at 10 widths, 320 to 1920: before pass, after pass
- Lighthouse mobile run passes: before pass, after pass

### Accessibility
- No WCAG A or AA faults in axe, phone and desktop: before pass, after pass
- No axe best-practice faults (4 of 10 pages before): before fail, after pass
- Form errors shown at the field: before fail, after pass

### Core Web Vitals
- Lab LCP under 2.5 s: before pass, after pass
- Lab CLS under 0.1: before pass, after pass
- Lab blocking time under 200 ms: before pass, after pass

### Personal Branding
- Specialist or Expert in homepage and About titles: before pass, after pass
- Share image leads with GoHighLevel: before fail, after pass
- Author box leads with GoHighLevel Specialist: before fail, after pass
- Same wording in data, llms.txt and About: before fail, after pass

### Conversion Optimization
- Loading, success and failure messages: before pass, after pass
- Form lead event: before pass, after pass
- Errors say what to fix: before fail, after pass
- Spam trap field connected: before fail, after pass
- Email, WhatsApp, resume and button clicks measurable: before fail, after pass

### AI Discoverability
- robots.txt lists current OpenAI, Anthropic and Perplexity agents: before pass, after pass
- Crawlers get a 200 and the full page: before pass, after pass
- llms.txt links all resolve: before pass, after pass
- llms.txt covers contact, portfolio and process: before fail, after pass

### SEO Automation
- Posts, sitemap and RSS generated: before pass, after pass
- Main page tags and data generated: before fail, after pass
- Facts stored once: before fail, after pass
- Related guides chosen by topic: before fail, after pass
- Whole-site check blocks a bad build: before fail, after pass

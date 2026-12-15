---
title: "How to Get Your Business Mentioned in ChatGPT, Perplexity and Google AI Overviews"
seo_title: "How to Show Up in ChatGPT and AI Overviews | Rashed Rahman"
description: "What actually gets a small business cited by ChatGPT, Perplexity and Google AI Overviews in 2026, what the platforms say, and the GEO myths to ignore."
slug: get-business-in-ai-search
date: 2026-12-13T21:40:00+06:00
category: "SEO & AI Search"
keywords: [generative engine optimisation, GEO for small business, appear in ChatGPT search, AI Overviews SEO, AI search optimisation]
linkedin: |
  There's a lot of advice about "optimising for AI search". Google's own guidance is much simpler than most of it.

  What actually helps your business show up in ChatGPT, Perplexity and Google's AI Overviews:

  → Google says there are no extra requirements for AI Overviews or AI Mode. Good SEO and genuinely useful content are what count
  → ChatGPT search needs OAI-SearchBot allowed in robots.txt; Perplexity needs PerplexityBot. Check your firewall isn't blocking them
  → Google says you don't need llms.txt files or AI-specific rewrites for its AI features
  → Answer real questions directly, show first-hand experience, and keep your business details consistent everywhere

  Have you checked whether AI tools mention your business yet?
tldr:
  - "Google says there are no extra requirements to appear in AI Overviews or AI Mode: good SEO and genuinely useful content are what count."
  - "To appear in ChatGPT search, allow OAI-SearchBot in your robots.txt. For Perplexity, allow PerplexityBot. Check your hosting or firewall isn't blocking them."
  - "Google's own guide says you don't need llms.txt files, content 'chunking' or AI-specific rewrites for its AI features."
  - "Write pages that answer real questions directly, show first-hand experience, and keep your business details consistent everywhere."
faq:
  - q: "What is generative engine optimisation (GEO)?"
    a: "GEO is the practice of making your content easy for AI search tools such as ChatGPT, Perplexity and Google AI Overviews to find, understand and cite. In practice it builds on normal SEO: crawlable pages, clear answers and trustworthy, original content."
  - q: "How do I get my website to appear in ChatGPT?"
    a: "Make sure your robots.txt doesn't block OAI-SearchBot, OpenAI's search crawler, and that your hosting or firewall allows it. Then publish clear, useful pages that answer the questions your customers ask."
  - q: "Do I need an llms.txt file?"
    a: "Not for Google. Google's AI optimisation guide says you don't need llms.txt or other special AI files to appear in its generative AI features. Having one won't hurt, but don't pay for it as a visibility tactic."
  - q: "Does blocking GPTBot stop my site appearing in ChatGPT search?"
    a: "No. OpenAI treats them separately: GPTBot relates to model training, while OAI-SearchBot is used for ChatGPT search. You can block one and allow the other."
  - q: "How can I tell if AI search is sending me visitors?"
    a: "In Google Analytics, look for referral traffic from chatgpt.com and perplexity.ai. OpenAI says ChatGPT adds utm_source=chatgpt.com to links it sends. Google counts AI Overviews and AI Mode traffic inside your normal Search Console data."
---

To get your business mentioned in ChatGPT, Perplexity and Google AI Overviews, you need three things: AI crawlers must be allowed to read your site, your pages must answer real questions clearly, and your content must be genuinely useful and trustworthy. There's no secret file or special markup. Google says outright that normal SEO best practices are what matter for its AI features.

There's a lot of noise about "GEO" right now, so here's what the platforms themselves say, and what to ignore.

## What Google says about AI Overviews and AI Mode

Google's [AI features guide](https://developers.google.com/search/docs/appearance/ai-features) is unusually direct: there are **no additional requirements** to appear in AI Overviews or AI Mode, and no special optimisations are needed. The same SEO fundamentals apply.

Its practical checklist includes:

- **Allow crawling** in robots.txt, and make sure your CDN or hosting isn't blocking Google.
- **Make content easy to find** through internal links on your site.
- **Provide a good page experience** for visitors.

Google's separate [guide to generative AI search](https://developers.google.com/search/docs/fundamentals/ai-optimization-guide) adds that creating content people find unique, compelling and useful will likely influence your presence in AI search more than anything else.

One useful detail: AI Overviews and AI Mode may run several related searches behind the scenes (Google calls this "query fan-out") to build an answer. That means a page covering a topic thoroughly, including the follow-up questions, has more chances to be pulled in.

## How to appear in ChatGPT search

OpenAI runs separate crawlers for separate jobs. According to its [crawler documentation](https://developers.openai.com/api/docs/bots):

| Crawler | What it does | What to do |
|---|---|---|
| OAI-SearchBot | Finds and shows websites in ChatGPT search answers | Allow it if you want to appear in ChatGPT search |
| GPTBot | Collects content that may be used to train OpenAI's models | Allow or block, as you prefer; it doesn't affect search |
| ChatGPT-User | Visits a page when a user asks ChatGPT to | Triggered by users, so robots.txt may not apply |

Sites that block OAI-SearchBot won't be shown in ChatGPT search answers, though they can still appear as plain navigational links. OpenAI notes that changes to robots.txt can take about 24 hours to take effect.

## How to appear in Perplexity

Perplexity works the same way. Its [crawler documentation](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) says PerplexityBot is used to surface and link websites in Perplexity's search results, not to train AI models, and recommends allowing it in robots.txt.

### A robots.txt that allows search crawlers

Here's a simple example that welcomes the main search and AI search crawlers:

```
User-agent: *
Allow: /

User-agent: OAI-SearchBot
Allow: /

User-agent: PerplexityBot
Allow: /

Sitemap: https://www.yourdomain.com/sitemap.xml
```

If you use Cloudflare or another firewall, also check its bot settings. Some security tools block AI crawlers by default, which quietly removes you from these answers however good your content is.

## What doesn't work: GEO myths to ignore

Google's AI optimisation guide now includes a section busting popular myths. According to coverage by [Search Engine Land](https://searchengineland.com/google-says-llms-txt-files-wont-harm-or-help-your-search-rankings-480264) and [Search Engine Journal](https://www.searchenginejournal.com/what-googles-new-ai-guide-actually-debunks-and-what-it-doesnt/575497/), you don't need:

- **llms.txt files or special AI markup.** Google says they won't help or hurt your visibility in its Search or AI features. (My own site has one, as a harmless summary for other tools, but it's not a ranking tactic.)
- **"Chunking" your content** into tiny pieces for AI.
- **Rewriting pages specifically for AI.** Write for people.
- **Fake or paid mentions** to look more popular.

If someone is selling you any of these as the way into AI Overviews, be sceptical.

## What does work: six things to do

### 1. Answer the question in the first paragraph

AI tools look for a clear, self-contained answer. Start each page or post with two or three sentences that answer the main question directly, then explain in detail below. This is also what earns featured snippets in normal Google results.

### 2. Use headings that match real questions

Phrase your H2s the way customers search: "How much does Invisalign cost?" rather than "Pricing". Add a short FAQ section to key pages with questions people genuinely ask.

### 3. Show first-hand experience

Generic content is everywhere now. What AI tools and Google can't find elsewhere is your experience: real numbers, real processes, real examples. When I write about setting up a [GoHighLevel CRM](/blog/gohighlevel-crm-setup-checklist), I use the actual 58-field build I completed, because that's what makes the page worth citing.

### 4. Make it clear who you are

Add an about page, author names with short bios, and contact details. Keep your business name, address, phone number and services consistent on your website, Google Business Profile, LinkedIn and directories. AI tools pull from many sources, and consistency helps them describe you accurately.

### 5. Earn genuine mentions and reviews

Reviews, local press, industry directories, podcast appearances and partner websites all build the "prominence" signals search engines use. For local businesses, Google reviews matter a lot; I've covered [how dental practices can earn more of them safely](/blog/dental-practice-google-reviews), and the same principles apply to any local business.

### 6. Keep the technical basics solid

Fast, mobile-friendly pages, a sitemap, sensible internal links and structured data that matches what's on the page. None of this is new, and that's the point: AI search is built on the same foundations.

## How to measure AI search traffic

- **Google Search Console:** Google counts visits from AI Overviews and AI Mode within your overall Search traffic.
- **Google Analytics:** look for referral traffic from chatgpt.com and perplexity.ai. OpenAI's [publisher FAQ](https://help.openai.com/en/articles/12627856-publishers-and-developers-faq) says ChatGPT adds `utm_source=chatgpt.com` to links it sends, so you can filter for it.
- **Manual checks:** once a month, ask ChatGPT, Perplexity and Google your customers' typical questions, such as "best dentist for implants in [your city]", and note whether you're mentioned and which sources are cited.

## The bottom line

There's no shortcut into AI search. Let the crawlers in, answer your customers' questions clearly, show real experience, and keep your business details consistent across the web. Google says normal SEO is what powers its AI features, and the same habits make you easier for ChatGPT and Perplexity to find and cite.

If you'd like help making your website visible in both Google and AI search, [get in touch](/#contact).

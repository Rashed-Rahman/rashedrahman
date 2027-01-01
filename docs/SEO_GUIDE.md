# SEO guide

Titles, descriptions, canonicals, social tags, schema, sitemap and feeds are generated. Edit the source, never the output.

| To change | Edit |
|---|---|
| A main page's title, description, share image or date | `PAGES` in `tools/site_meta.py` |
| The blog listing's title or description | `BLOG` in `tools/site_meta.py` |
| A post's title tag or description | `seo_title` and `description` in `_posts/` |
| The text of a main page | the HTML file itself |

Then run `python3 tools/build_blog.py --keep-images` and upload the changed files.

## Rules

- Title: 50 to 60 characters, topic first. Never "in Bangladesh" in a title.
- Description: 140 to 160 characters, main point in the first 100.
- One H1. No skipped heading levels.
- Internal links are relative and have no `.html` or trailing slash.
- Page addresses never change. If one must, add a permanent redirect in `vercel.json`.
- Main domain is `https://www.rashedrahman.com`.
- Topics and keywords are decided in BLOG_GUIDE.md, not here.

## Optional vercel.json addition

Add this to the existing `redirects` list. Do not replace the file with an older copy.

```json
{ "source": "/rss.xml", "destination": "/blog/rss.xml", "permanent": true }
```

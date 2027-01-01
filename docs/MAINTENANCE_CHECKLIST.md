# Maintenance checklist

## Each new post

- [ ] Write it by BLOG_GUIDE.md, with `seo_title`, `description` and `summary`
- [ ] Run `python3 tools/build_blog.py --keep-images` until it says 0 errors
- [ ] Upload whole folders, so paths stay intact
- [ ] Open the live post and check its share preview

## Each month

- [ ] Search Console: page indexing, sitemap, manual actions
- [ ] Open the main outside links in the newest posts
- [ ] Send yourself one real message through the form

## When facts change

- [ ] New job, result or profile: `tools/site_meta.py`, `about.html`, `index.html`, `llms.txt`, resume
- [ ] New tool that collects data: `privacy-policy.html` and its date
- [ ] Real edit to a main page: its `modified` date in `tools/site_meta.py`
- [ ] Edited `site.css` or `site.js`: raise `ASSET_V`

## Google Tag Manager, once

- [ ] Add custom event triggers for `contact_click`, `resume_download` and `cta_click`, each sending one GA4 event
- [ ] Mark `generate_lead` and `contact_click` as key events in GA4

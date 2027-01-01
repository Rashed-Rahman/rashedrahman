# Structured data guide

| Page | Types |
|---|---|
| Home | WebSite, WebPage, Person, ProfessionalService, FAQPage |
| About | WebSite, AboutPage + ProfilePage, Person, BreadcrumbList |
| GoHighLevel Expert | WebSite, WebPage, Service, Person, FAQPage, BreadcrumbList |
| Digital Products | WebSite, CollectionPage, Person, BreadcrumbList |
| Blog | WebSite, CollectionPage, Blog, Person, BreadcrumbList |
| Posts | WebSite, WebPage, BlogPosting, ImageObject, Person, FAQPage, BreadcrumbList |
| Privacy policy | WebSite, WebPage, Person, BreadcrumbList |

- Mark up only what the page shows. No ratings, prices or awards unless they are published on the page.
- No ContactPage or VideoObject: the site has neither.
- `dateModified` comes from `updated:` in the post, or `modified` in `site_meta.py`.
- The build checks that data parses, required fields exist, references resolve and FAQs match the page. After upload, try one page of each kind in Google's Rich Results Test.

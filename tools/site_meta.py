"""Facts about the site that every page shares: titles, descriptions, social images, dates and the
person behind it. build_pages.py and build_blog.py both read this file, so each fact is written once.

Change a page's title, description or date here, then run:  python3 tools/build_blog.py
Only verified facts belong here. Never add a profile, credential or result Rashed has not confirmed.
"""
SITE = "https://www.rashedrahman.com"
PERSON_ID, WEBSITE_ID, SERVICE_ID = SITE + "/#person", SITE + "/#website", SITE + "/#service"
GHL_SERVICE_ID = SITE + "/gohighlevel-expert#service"
ASSET_V = "20270101v5"  # change when site.css or site.js changes, so returning visitors get the new file
PHOTO = {"@type": "ImageObject", "@id": SITE + "/#photo", "url": SITE + "/rashed-rahman-digital-marketer.jpg",
         "contentUrl": SITE + "/rashed-rahman-digital-marketer.jpg", "width": 619, "height": 764,
         "caption": "Rashed Rahman, GoHighLevel Specialist in Dhaka, Bangladesh"}

# file: title (50-60 characters), description (140-160), social image, its alt text, last real change
PAGES = {
    "index.html": dict(
        path="/", title="Rashed Rahman | GoHighLevel Specialist & CRM Expert",
        description="Rashed Rahman is a GoHighLevel Specialist in Bangladesh. He builds CRMs, pipelines and follow-up workflows for clients worldwide. See his results and say hello.",
        image="/rashed-rahman-digital-marketer-og.png", alt="Rashed Rahman, GoHighLevel Specialist. I build GoHighLevel systems that turn enquiries into bookings.",
        modified="2027-01-01T18:00:00+06:00", freq="monthly", priority="1.0", og_type="profile"),
    "about.html": dict(
        path="/about", title="About Rashed Rahman, GoHighLevel Specialist & CRM Expert",
        description="Meet Rashed Rahman, a GoHighLevel Specialist based in Dhaka, Bangladesh. See his CRM projects, career, statistics degrees, research and verified profiles.",
        image="/og/about.png", alt="About Rashed Rahman, GoHighLevel Specialist in Dhaka, Bangladesh",
        modified="2027-01-01T18:00:00+06:00", freq="monthly", priority="0.9", og_type="profile", crumb="About"),
    "gohighlevel-expert.html": dict(
        path="/gohighlevel-expert", title="GoHighLevel Expert for CRM Setup and Fixes | Rashed Rahman",
        description="Hire a GoHighLevel Expert based in Bangladesh to set up or repair your CRM, pipelines, forms, calendars and workflows. See how a project runs and discuss yours.",
        image="/og/gohighlevel-expert.png", alt="GoHighLevel CRM setup, workflows and account fixes by Rashed Rahman",
        modified="2027-01-01T18:00:00+06:00", freq="monthly", priority="0.9", og_type="website", crumb="GoHighLevel Expert"),
    "digital-products.html": dict(
        path="/digital-products", title="Web Hosting & Payment Tools I Recommend | Rashed Rahman",
        description="See the tools I use to run a website and pay for software from Bangladesh: Hostinger for domains and hosting, and RedotPay for card payments. Affiliate links.",
        image="/og/digital-products.png", alt="Digital tools Rashed Rahman recommends: Hostinger and RedotPay",
        modified="2027-01-01T18:00:00+06:00", freq="monthly", priority="0.5", og_type="website", crumb="Digital Products"),
    "privacy-policy.html": dict(
        path="/privacy-policy", title="Privacy Policy: How I Handle Your Data | Rashed Rahman",
        description="How this site uses details you send by contact form, email or WhatsApp, what Google Analytics collects, how long I keep messages and how to get them deleted.",
        image="/rashed-rahman-digital-marketer-og.png", alt="Rashed Rahman, GoHighLevel Specialist. I build GoHighLevel systems that turn enquiries into bookings.",
        modified="2027-01-01T18:00:00+06:00", published="2026-12-09T22:30:00+06:00", freq="yearly", priority="0.3", og_type="website", crumb="Privacy Policy"),
}
BLOG = dict(title="GoHighLevel Guides: Setup & Workflows | Rashed Rahman",
            description="Step-by-step GoHighLevel guides by Rashed Rahman, a specialist in Bangladesh: CRM setup, lead routing, workflow tests, SMS, pricing and reporting. Pick a topic.",
            image="/og/blog.png", alt="GoHighLevel setup and automation guides by Rashed Rahman")

PROFILES = ["https://www.linkedin.com/in/meet-rashedrahman/", "https://www.facebook.com/rashedrahman.digitalmarketer",
            "https://www.instagram.com/meet.rashedrahman", "https://www.fiverr.com/digitalbee01",
            "https://medium.com/@rashed154324", "https://www.producthunt.com/@meet_rasherahman",
            "https://about.me/meet.rashedrahman", "https://www.reddit.com/user/rashedrahman23"]
JU = {"@type": "CollegeOrUniversity", "name": "Jahangirnagar University"}
NSTU = {"@type": "CollegeOrUniversity", "name": "Noakhali Science and Technology University"}


def person_ref():
    """Short form for posts and inner pages. Same @id everywhere, so search engines join them up."""
    return {"@type": "Person", "@id": PERSON_ID, "name": "Rashed Rahman", "url": SITE + "/about",
            "image": PHOTO["url"], "jobTitle": "GoHighLevel Specialist", "sameAs": PROFILES}


def person():
    """Full form, used on the homepage and the About page."""
    return {**person_ref(), "image": PHOTO, "alternateName": "Md Rashedur Rahman",
            "description": "Rashed Rahman is a GoHighLevel Specialist based in Dhaka, Bangladesh. He sets up GoHighLevel CRMs, pipelines and follow-up workflows, and runs Meta Ads and Google Ads lead generation, for service businesses, B2B brands and agencies worldwide.",
            "disambiguatingDescription": "GoHighLevel Specialist and digital marketer in Dhaka, Bangladesh. Full name Md Rashedur Rahman; co-author of a 2024 paper in Aerobiologia.",
            "hasOccupation": {"@type": "Occupation", "name": "GoHighLevel Specialist", "alternateName": "GoHighLevel Expert",
                              "occupationLocation": {"@type": "Country", "name": "Bangladesh"},
                              "skills": "GoHighLevel CRM setup, pipelines, workflow automation, lead routing, email and SMS follow-up, appointment calendars, Meta Ads, Google Ads"},
            "worksFor": {"@type": "EmployeeRole", "roleName": "Assistant Manager, Digital Marketing", "startDate": "2026-01",
                         "worksFor": {"@type": "Organization", "name": "Dentallab.com", "url": "https://dentallab.com"}},
            "email": "mailto:hello@rashedrahman.com", "telephone": "+8801839697854",
            "contactPoint": {"@type": "ContactPoint", "contactType": "sales", "url": SITE + "/#contact", "email": "hello@rashedrahman.com",
                             "telephone": "+8801839697854", "availableLanguage": ["en", "bn"], "areaServed": "Worldwide"},
            "address": {"@type": "PostalAddress", "addressLocality": "Dhaka", "addressCountry": "BD"},
            "nationality": {"@type": "Country", "name": "Bangladesh"}, "knowsLanguage": ["bn", "en"],
            "knowsAbout": ["GoHighLevel", "GoHighLevel CRM setup", "GoHighLevel workflows", "GoHighLevel pipelines", "GoHighLevel integrations",
                           "CRM implementation", "Marketing automation", "Lead routing", "Lead management", "Email automation", "SMS follow-up",
                           "Appointment booking", "Business process automation", "Meta Ads", "Google Ads", "Google Tag Manager", "Google Analytics 4",
                           "Search engine optimisation", "Statistics"],
            "alumniOf": [JU, NSTU],
            "hasCredential": [{"@type": "EducationalOccupationalCredential", "credentialCategory": "degree", "name": n, "recognizedBy": u}
                              for n, u in (("M.Sc. in Applied Statistics & Data Science", JU), ("B.Sc. in Statistics", NSTU))],
            "subjectOf": {"@type": "ScholarlyArticle", "headline": "Assessing the impact of climatic factors on dengue fever transmission in Bangladesh",
                          "isPartOf": {"@type": "Periodical", "name": "Aerobiologia"}, "datePublished": "2024-03-18",
                          "sameAs": "https://doi.org/10.1007/s10453-024-09814-0", "author": {"@id": PERSON_ID}},
            "mainEntityOfPage": {"@id": SITE + "/about#webpage"}}


def website():
    return {"@type": "WebSite", "@id": WEBSITE_ID, "name": "Rashed Rahman", "url": SITE + "/", "inLanguage": "en",
            "publisher": {"@id": PERSON_ID}}


def crumbs(url, *trail):
    """trail: (name, url) pairs after Home."""
    steps = (("Home", SITE + "/"),) + trail
    return {"@type": "BreadcrumbList", "@id": url + "#breadcrumb",
            "itemListElement": [{"@type": "ListItem", "position": i, "name": n, "item": u} for i, (n, u) in enumerate(steps, 1)]}


def _offers(names):
    return [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": n}} for n in names]


def business():
    cat = lambda n, items: {"@type": "OfferCatalog", "name": n, "itemListElement": items}
    return {"@type": "ProfessionalService", "@id": SERVICE_ID, "name": "Rashed Rahman – GoHighLevel CRM and Automation", "url": SITE + "/",
            "image": PHOTO["url"], "description": "GoHighLevel CRM setup, workflow automation and lead follow-up for service businesses, B2B teams and agencies, with paid lead generation on Meta and Google, tracking, and SEO.",
            "founder": {"@id": PERSON_ID}, "email": "hello@rashedrahman.com", "telephone": "+8801839697854",
            "address": {"@type": "PostalAddress", "addressLocality": "Dhaka", "addressCountry": "BD"}, "areaServed": "Worldwide", "knowsLanguage": ["en", "bn"],
            "hasOfferCatalog": cat("Services", [
                cat("GoHighLevel CRM & Automation", [{"@type": "Offer", "itemOffered": {"@type": "Service", "@id": GHL_SERVICE_ID, "name": "GoHighLevel CRM Setup and Automation", "url": SITE + "/gohighlevel-expert"}}]
                    + _offers(["Marketing Automation", "Email Marketing", "Landing Page Design"])),
                cat("Paid Lead Generation (Meta & Google)", _offers(["Meta Ads", "Google Ads", "LinkedIn Ads", "TikTok Ads", "YouTube Ads", "Conversion Rate Optimisation"])),
                cat("Data-Driven Growth & SEO", _offers(["Search Engine Optimisation", "Generative Engine Optimisation", "AI Search Optimisation", "Local SEO", "Technical SEO Audits",
                                                        "Analytics & Tracking", "Content Marketing", "Social Media", "YouTube Channel Management", "Copywriting", "Web Development"]))])}


def ghl_service():
    return {"@type": "Service", "@id": GHL_SERVICE_ID, "name": "GoHighLevel CRM Setup and Automation", "url": SITE + "/gohighlevel-expert",
            "serviceType": "GoHighLevel CRM setup and automation",
            "description": "Remote GoHighLevel CRM setup, workflow automation, lead capture integration, account cleanup and implementation support for service businesses, B2B teams and agencies.",
            "provider": {"@id": PERSON_ID}, "areaServed": "Worldwide",
            "audience": {"@type": "BusinessAudience", "audienceType": "Service businesses, B2B teams and agencies"},
            "hasOfferCatalog": {"@type": "OfferCatalog", "name": "What is included", "itemListElement": _offers([
                "CRM structure and pipelines", "Lead capture and booking calendars", "Workflows, email and SMS follow-up", "GoHighLevel account troubleshooting"])}}

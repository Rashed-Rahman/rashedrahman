---
title: How I Host My Portfolio on Vercel for Free With My Own Domain
seo_title: "Free Portfolio Hosting on Vercel: My Setup | Rashed Rahman"
cover_title: How I Host My Portfolio for $0 on Vercel
description: "Host your portfolio on Vercel for free with your own domain. I show the setup I use in Bangladesh, the Hobby plan limits and what a domain costs to renew."
summary: "Host your portfolio on Vercel for free with your own domain. Check plan limits and renewal costs."
slug: free-portfolio-hosting-vercel
date: '2026-12-20T13:38:00+06:00'
updated: 2026-12-21T13:45:00+06:00
category: Case Studies
keywords: [free portfolio hosting, Vercel custom domain, free hosting with custom domain, Vercel Hobby plan]
seo_research:
  primary_keyword: free portfolio hosting
  market: United States
  language: English
  checked: '2026-12-20'
  monthly_search_volume: null
  keyword_difficulty: null
  intent: Informational
  note: User-selected topic. OpenSEO metrics unavailable due to credit limit.
linkedin: 'I pay $0 to host www.rashedrahman.com on Vercel. The domain has its own renewal cost.


  If you’re budgeting for a personal portfolio, I’d check the renewal price before choosing a name. A $4 first year followed by two $22 renewals costs $48 over three years. A $12 first year with two $15 renewals costs $42. Those are example quotes, but the calculation is the one I’d use.


  You can also test the portfolio before buying the domain. Deploy a single page to Vercel, open its vercel.app link on your phone and check whether someone can see your work and open your CV without signing in.


  Vercel Hobby is intended for personal, non-commercial use. If the site sells services or earns referral income, check the terms before choosing a plan.


  I’ve included the setup steps and a three-year cost calculator here

  https://www.rashedrahman.com/blog/free-portfolio-hosting-vercel


  For my personal network, here’s my Hostinger referral link https://www.hostinger.com/refer?REFERRALCODE=CE2RASHEDCL7


  I may earn a reward on eligible purchases. Domain-only orders don’t earn commission.'
linkedin_tags: '#PersonalPortfolio #Vercel #WebHosting'
static_title: My portfolio hosting costs $0
static_points:
- Vercel Hobby hosts my static site.
- I renew my domain separately.
- I can test changes on a vercel.app link.
- Hobby is for personal, non-commercial use.
tldr:
- I host my personal portfolio on Vercel for $0 and renew my domain separately.
- Compare the first year and two renewals before buying a domain.
- Test the free deployment address first and check whether your project qualifies for Hobby.
faq:
- q: Can I host a portfolio on Vercel for free with my own domain?
  a: Yes, if the project is eligible for Vercel's free Hobby plan, such as a personal portfolio. Hosting costs nothing; you pay only to register and renew the domain, then point its DNS records to Vercel.
- q: Can I start without buying a domain?
  a: Yes. Share the production address ending in vercel.app with a reviewer. Once you choose a name, add it to the same project and update the link on your CV.
- q: Do I need to move my domain to Vercel?
  a: No. You can leave registration with your existing provider and configure the required records wherever your DNS is managed. Keep renewing the registration with the company that holds it.
- q: Can I use a PDF as my entire portfolio?
  a: You can link to a public PDF from a short homepage. I would put a short summary and contact link in HTML as well, so someone on a phone can decide whether to open the document.
- q: Can I keep my existing professional email?
  a: Usually, yes, if the mailbox service stays active and its DNS records remain correct. Check whether cancelling an old hosting package would also cancel the mailbox before you make the switch.
---
**You can host a personal portfolio for free with your own domain on [Vercel’s Hobby plan](https://vercel.com/docs/plans/hobby), if the project is eligible, and pay only to register and renew the domain name.** I pay $0 for hosting [www.rashedrahman.com](https://www.rashedrahman.com/) on Vercel. You can use your own domain with [Vercel’s free Hobby plan](https://vercel.com/docs/plans/hobby) for an eligible personal portfolio, while paying separately to register and renew the name.

If the thought of another monthly bill has kept you from building a portfolio, I’d start with one page. Pick a piece of work you’re proud of, explain your part in it and share a link someone can open on their phone.

A teacher can do the same with a lesson plan. An architect can do it with two versions of a floor plan. A graduate can do it with a university project. Once you have that example, you have something worth putting at your own address.

This guide walks through the first page, the cost calculation, the GitHub and Vercel setup and the checks I would run before adding the link to a CV. If someone else handles the technical work, you can use the same checks to review what they deliver.


## What exactly does free portfolio hosting cover?

Imagine you already own yourname.com. You type it into a browser and get a page advertising the company that registered it. You have bought the address. You still have to tell browsers where to find your work.

There are three separate jobs involved. A registrar manages the registration of your name. A host serves your pages and images. DNS, the Domain Name System, holds the records that direct visitors to the right service.

A fourth job often gets bundled into the same checkout. If you want an inbox at hello@yourname.com, someone has to receive and store that email. For a first portfolio I would happily link to an existing professional email address and leave the mailbox decision for later.

| What you want | What provides it | What to budget for |
|---|---|---|
| A working link for testing | A Vercel deployment | $0 on eligible Hobby usage |
| Your own web address | A domain registrar | Registration and renewals |
| A secure HTTPS connection | Vercel’s managed certificate | No separate certificate purchase for this setup |
| A page with your work | Your own files or a licensed template | Your time and any design or licence costs |
| A branded inbox | An email provider | Check its price separately |

Sources for the hosting features are Vercel’s [domain setup instructions](https://vercel.com/docs/domains/working-with-domains/add-a-domain) and [certificate guidance](https://vercel.com/docs/domains/set-up-custom-domain). For a domain, compare the exact registration term and renewal figure at checkout.

If the name matters to you, register it as soon as you are comfortable with the renewal cost. If you are still choosing between names, you can finish the website first. Vercel gives a deployment its own address ending in `vercel.app`, so you can open a working version on your phone before spending anything on a name.

<figure style="margin:28px 0"><picture><source media="(max-width: 640px)" srcset="/blog/img/inline/free-portfolio-hosting-what-you-pay-for-mobile.webp" width="800" height="866"><img src="/blog/img/inline/free-portfolio-hosting-what-you-pay-for.webp" alt="Comparison of what is free on Vercel Hobby and what a portfolio owner still pays for" title="What's free and what you pay for" width="1200" height="600" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px"></picture><figcaption style="font-size:15px;margin-top:8px">Hosting can cost $0. The domain and email are separate costs.</figcaption></figure>

## Can I use Vercel Hobby for a professional portfolio?

The distinction I would make is between your profession and the purpose of the website. A photographer could have a personal collection of street photography and a separate website that sells wedding packages. The files on both sites could be almost identical.

[Vercel’s terms, section 4](https://vercel.com/legal/terms), say, “You shall only use the Services under a Hobby plan for your personal or non-commercial use.”

My $0 hosting bill describes what I pay. It cannot tell you whether Vercel has approved a particular use. My own portfolio also describes my services, so the commercial-use question matters to me as well.

Here is how I would decide where to start. These are my recommendations for reviewing a project. Vercel makes the final decision about its terms.

| What visitors can do | Example | My recommendation |
|---|---|---|
| Read about personal work | A graduate shares a dissertation and CV | Consider Hobby |
| Browse an independent project | A designer documents a self-directed typography study | Consider Hobby |
| Request a quote for paid work | A photographer advertises packages | Choose hosting that permits commercial use |
| Buy a product or book paid sessions | A tutor sells a course | Choose a commercial plan |
| Follow links that may earn the owner rewards | A blog includes paid referrals | Confirm eligibility before publishing or use commercial hosting |

A useful test is to complete this sentence before choosing a plan. “The main reason I want someone to visit this page is to…” If the answer is to view a research project, the personal use case is clear. If the answer is to buy, subscribe or request a sales call, I would budget for commercial hosting.

There is a separate question about capacity. [Vercel’s Hobby documentation](https://vercel.com/docs/plans/hobby) explains that exceeding a limit can mean waiting for the affected feature to become available again. I would review usage before sharing a media-heavy portfolio with a large audience. A small amount of traffic does not settle the question of commercial use.

## How much will a custom domain cost over three years?

I would compare the total for the same period on both offers. A large first-year discount can make a name look inexpensive even when the renewals account for most of what you will pay.

Consider two imaginary offers for exactly the same name. One costs $4 initially and $22 for each renewal. The other costs $12 initially and $15 to renew. After three years the first comes to $48 and the second to $42. I would choose the second if the services were otherwise equal.

Those are sample figures to show the arithmetic. They are neither Hostinger prices nor my invoices. The chart below lets you replace them with quotes in a single currency. Use the total due for the first year and the annual renewal charge, including applicable taxes. If an offer requires a multi-year purchase, compare its actual upfront total separately.

<div class="calc">
<h3>Compare two domain quotes</h3>
<p>Three years in USD, assuming two identical annual renewals and $0 hosting. Edit the four amounts to compare your options.</p>
<form id="quotes">
<fieldset><legend>Offer A</legend><label>First year ($) <input type="number" min="0" step="0.01" value="4" required></label><label>Annual renewal ($) <input type="number" min="0" step="0.01" value="22" required></label></fieldset>
<fieldset><legend>Offer B</legend><label>First year ($) <input type="number" min="0" step="0.01" value="12" required></label><label>Annual renewal ($) <input type="number" min="0" step="0.01" value="15" required></label></fieldset>
<div aria-live="polite"><b id="ta">A · $48.00</b><div class="bar"><i id="a"></i></div><b id="tb">B · $42.00</b><div class="bar"><i id="b" style="width:87.5%"></i></div><strong id="diff">Offer B saves $6.00 over three years.</strong></div>
<button type="reset">Reset example</button>
</form>
<noscript>For each offer, add the first year to twice the renewal. The bars show the original example only.</noscript>
</div>

If you already own a domain, ignore the registration price in that calculation. The money you have already spent cannot change the decision today. Compare the next renewal, any remaining commitment to your current provider and the cost of moving the site.

For the hosting part, take your actual hosting renewal quote and check what else it includes. If you pay $5 per month purely for hosting, removing that line saves $60 over twelve months. If the same plan includes a mailbox you must replace for $3 a month, your saving falls to $24. Both examples assume unchanged monthly rates and no migration charge.

## What should I put on a one-page portfolio?

I would start by choosing one person who might read it. Imagine a hiring manager who has your CV open in another tab. What would they still be unsure about after reading it?

A CV might tell them you managed reporting. A portfolio can show how you spotted a confusing metric, changed the report and helped a colleague make a decision. Put the evidence close to the claim so the reader can compare them without opening six more tabs.

### Choose work someone can inspect

| Profession | A useful sample | What I would explain beside it |
|---|---|---|
| Teacher | An original worksheet and answer key | Which misunderstanding the exercise reveals |
| Accountant | A reconciliation using invented figures | How you identified the unmatched entry |
| Architect | Two annotated layouts | Which constraint forced a change |
| Writer | A paragraph before and after editing | What the reader can now understand sooner |
| Data analyst | A chart and a short interpretation | What decision the chart supports and where the data ends |
| Photographer | Six images from one personal series | Why you chose that sequence |
| HR specialist | A sample interview scorecard | How the scoring criteria relate to the role |
| Student | A final-year team assignment | Exactly which part you completed yourself |

For confidential work, I would recreate a small example using fictional information and label it clearly. Cropping a screenshot can leave names in tabs, email addresses in menus or client details in the filename. A fresh example often makes the lesson easier to follow anyway.

### Write the first project before choosing a template

Here is an illustrative example for a teacher. It makes no claim about a real classroom or measured outcome.

> **Why three quarters can look smaller than two thirds**
>
> I drew two rectangles of different sizes and shaded a fraction of each. I asked pupils to choose the larger fraction and explain what they were comparing. I then repeated the exercise with equal rectangles. The two drawings let me distinguish a difficulty with fractions from a difficulty identifying the whole.

I would put both diagrams beside that paragraph and add a short description for anyone who cannot see them. The reader can now examine the teaching decision. A line that says “excellent communication skills” gives them much less to work with.

Try this structure for your own example.

1. **The task.** What did someone need to understand, decide or produce?
2. **My part.** Which decision did I make, and what constraint shaped it?
3. **The evidence.** Which page, image, diagram or short extract can I share?
4. **The result.** What changed? If I did not measure it, what can the reader observe directly?
5. **The next question.** What would I test or improve with more time?

### Give the page a useful reading order

At the top I would put my name, the kind of work I do and a link straight to a project. Next I would show one detailed example and one shorter example that demonstrates a different skill. I would finish with a short biography, an accessible CV and a contact method I actually check.

There is a simple editing test here. Read the page with the job titles hidden. Could a colleague still tell what you contributed? If the page feels vague, replace a description of your personality with an example of a decision you made.

## How do I get a website ready if I don’t code?

Vercel needs a website to host. If all you have is a CV in a PDF, I would start with a simple HTML template that you have permission to use. Look for a folder containing a file called `index.html`, a stylesheet and an images folder. Open the HTML file in a browser to see what you are starting with.

If you would rather work with an AI assistant, give it a narrow brief. Paste in your public project descriptions after removing confidential details. Here is a prompt you can reuse.

> Build a one-page personal portfolio using plain HTML and CSS. Give me index.html and styles.css in the same folder. Use only the text I supply. Include my name, a short introduction, two projects, a CV link and an email link. Use system fonts, clear headings, visible keyboard focus and a layout that fits a phone. Put images in an images folder. Ask me for missing facts. Leave out tracking, forms, invented testimonials and build tools. Tell me where to change each link.

Read every sentence it returns. Check that the email address is yours, the CV filename matches the file on disk and the portfolio still makes sense with images turned off. If it invents a result or uses a stock project, remove it before uploading anything.

If a friend builds the page, ask for the editable files and a short demonstration of how to change the introduction and replace the CV. Make sure you control the accounts that hold the code and the domain. A free hosting plan is much less useful if every small correction requires finding the person who built the site.

<figure style="margin:28px 0"><picture><source media="(max-width: 640px)" srcset="/blog/img/inline/publish-portfolio-on-vercel-steps-mobile.webp" width="800" height="1050"><img src="/blog/img/inline/publish-portfolio-on-vercel-steps.webp" alt="Seven steps to publish a static portfolio on Vercel with a custom domain" title="Publishing a static portfolio on Vercel" width="1200" height="675" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px"></picture><figcaption style="font-size:15px;margin-top:8px">Test the free deployment address before you connect the domain.</figcaption></figure>

## How do I publish a static portfolio on Vercel?

The following walkthrough assumes a plain HTML website with no build step. My own site uses static HTML, with the source stored in GitHub. If you have chosen a framework template, follow its build instructions. If you already have a working WordPress installation, this particular upload process will not reproduce its editor, database or plugins.

### 1. Check the folder you plan to upload

For a small portfolio I would keep `index.html`, `styles.css` and `cv.pdf` together, with pictures inside `images/`. If your HTML refers to `images/portrait.jpg`, check the exact spelling, including capital letters. A path that starts with the name of a folder on your laptop will be useless to a visitor.

Open the CV separately. Search for your home address, personal identification numbers, references’ phone numbers and comments left by an editor. Make a public version if needed. Keep the original somewhere outside the website folder.

### 2. Put the files in GitHub

Create a repository in your personal GitHub account. Think of it as a folder that keeps a history of changes. In an existing repository, use **Add file**, then **Upload files**. In an empty one, use the upload link on the introductory screen. Select the contents of your website folder and keep the image directory intact.

Review the file list before committing. If you see only a folder named `portfolio-final` at the top, open it. If that is where the homepage lives, either make that folder the project root in Vercel or move the site files up one level. I prefer the second arrangement for a first project because it is easier to explain later.

Save the change with a message such as “Add portfolio homepage and public CV”. [GitHub’s upload guide](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository) covers the browser steps. Even if you keep your source repository private, treat everything you serve on the website as public.

### 3. Import the repository into Vercel

Sign in to Vercel, choose the option to create a new project and connect your GitHub account. Grant access to the portfolio repository, select it and review the import settings. Check that the selected root contains your homepage.

For these plain files, there is no compilation command to invent. Use the static project settings and check that the output location corresponds to the files you prepared. Then choose **Deploy**. See [Vercel’s Git deployment guide](https://vercel.com/docs/git) for the current import process.

Open the generated address in a private browser window while signed out. Try the CV link, each project and the email link. If something fails here, solve it before connecting your domain. This single test helps separate mistakes in the page from mistakes in the address.

### 4. Practise making one small update

Change a sentence in your introduction and commit the edit to the branch configured for production. Watch the deployment status in Vercel and confirm the updated sentence appears on the production address. [Vercel’s GitHub integration](https://vercel.com/docs/git/vercel-for-github) explains how branch deployments work.

I would do this while the project is still small. The first time you need to replace an outdated CV should feel familiar, especially if an application closes that afternoon.

## Where should I buy the domain and how should I pay?

I would first say the name aloud and ask someone to type it without looking. If I have to explain three hyphens or a string of numbers, I would try another version. Your full name, a middle initial or a short professional descriptor can all work. Consider whether you would still want that descriptor after changing jobs.

You can [check a .com domain at Hostinger](https://www.hostinger.com/tld/com-domain). Compare the standalone domain with the whole basket. Read the registration length, what you owe today, the next renewal date and the amount you will owe then. Remove hosting or email add-ons you do not need. If you already have a name registered elsewhere, you can keep it there.

For payment, start with a method shown at checkout that your bank or payment provider permits for the purchase. Check the billing currency and any conversion fees. A small difference in annual registration prices can disappear if you have to pay for a new card just to make one purchase.



Save your receipt, enable account protection and set a reminder before renewal. Use a recovery email that you can still access if this domain stops working.

## How do I connect my custom domain to Vercel?

### 1. Add both versions of your address

Open the correct project in Vercel. Go to **Settings**, choose **Domains** and select **Add Existing**. Enter your domain and make sure both `yourname.com` and `www.yourname.com` appear in the configuration. Choose which one visitors should end up on. I use the version with www.

Set the other version to redirect to your preferred address. That matters when someone types the shorter version from memory or shares a link without the www. Follow [Vercel’s current domain instructions](https://vercel.com/docs/domains/working-with-domains/add-a-domain) for the records shown for your project.

### 2. Change the website records at the active DNS provider

Find out which provider manages your nameservers. If Hostinger manages your DNS, open the domain’s **DNS / Nameservers** area using [Hostinger’s DNS guide](https://www.hostinger.com/support/1583249-how-to-manage-dns-records-at-hostinger/). If another company manages DNS, make the changes there. A perfectly entered record in an inactive DNS dashboard will have no effect.

Save a copy of the current records before editing. Here is how to read the common instructions for an externally managed domain.

| Address | Typical type | Name field | Value field |
|---|---|---|---|
| yourname.com | A | @ | The IP address shown for this project |
| www.yourname.com | CNAME | www | The target Vercel displays for www |
| Ownership check, if requested | TXT | The requested name | The exact verification text |

I deliberately leave the IP address and target out of this example. Copy them from your own project. Check for an old website record with the same name before adding a new one. If the old site is still serving visitors, schedule the change for a time when you can test it and restore the previous values if necessary.

Keep existing email records intact. In particular, avoid deleting MX entries or TXT records used to authenticate mail. If you cannot tell what a record does, ask the provider to identify it before removing it.

### 3. Test the secure address and the redirect

Return to Vercel and check the status of both names. [Vercel provisions the SSL certificate automatically](https://vercel.com/docs/domains/set-up-custom-domain) after DNS verification succeeds. Give changes time to reach different networks, then try both addresses over HTTPS.

I would test on a laptop using Wi-Fi and on a phone using mobile data. Both versions should lead to the same preferred address without a security warning. Open an individual project link directly as well. A working homepage can hide a broken link to the exact example you want someone to read.

## What if my portfolio works on Vercel but fails on my domain?

Start with the last address that worked. If the Vercel production address still shows the correct page, leave the HTML alone while you inspect the custom domain. If both versions show the same broken picture, look at the image path before changing DNS.

| Symptom | First thing I would check |
|---|---|
| The homepage returns a 404 on both addresses | Is index.html in the published folder? |
| The domain shows a parking page | Which provider controls the active DNS records? |
| Only the www address works | Is the root domain added and configured too? |
| A new CV appears only in a preview | Did the change reach the production branch? |
| A visitor sees a sign-in screen | Did I share a protected preview link? |
| The site loads but email stops arriving | Compare the saved mail records with the active ones and contact the email provider |

When asking for help, send the failing public URL, the exact error message and the time you last changed the settings. Leave passwords, private tokens and payment details out of screenshots. A support team can do more with a precise description than with a picture of an entire account dashboard.

## Is the portfolio ready to put on my CV?

Use this checklist in a signed-out browser. The ticks are for this visit only.

<div class="calc checks">
<label><input type="checkbox"> Both domain versions open the same secure page.</label>
<label><input type="checkbox"> I can read the first project on a phone without zooming.</label>
<label><input type="checkbox"> I can reach every link using the Tab key and open it with Enter.</label>
<label><input type="checkbox"> The CV opens without requesting access and contains only public details.</label>
<label><input type="checkbox"> The contact link opens the intended address.</label>
<label><input type="checkbox"> I have permission to show each sample and have identified my own contribution.</label>
<label><input type="checkbox"> I have checked hosting eligibility and recorded the domain renewal date.</label>
</div>

For a final review, send the URL to someone outside your profession. Ask them to tell you what you do, which example they remember and how they would contact you. Resist the urge to guide them through the page. If they remember the background colour but cannot describe your contribution, edit the first project before spending more time on the design.

<figure style="margin:28px 0"><picture><source media="(max-width: 640px)" srcset="/blog/img/inline/free-portfolio-hosting-key-takeaways-mobile.webp" width="800" height="732"><img src="/blog/img/inline/free-portfolio-hosting-key-takeaways.webp" alt="Three key takeaways for hosting a portfolio for free on Vercel with your own domain" title="Free portfolio hosting, in three points" width="1200" height="675" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px"></picture><figcaption style="font-size:15px;margin-top:8px">Check your project qualifies for the Hobby plan.</figcaption></figure>

## Resources and tools

I would keep [GitHub’s file instructions](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository), the [Vercel domain guide](https://vercel.com/docs/domains/set-up-custom-domain) and the [Hobby plan limits](https://vercel.com/docs/plans/hobby) handy during setup.

Once the portfolio is live, my guide to [getting a business mentioned in ChatGPT, Perplexity and Google AI Overviews](/blog/get-business-in-ai-search) covers the checks that help people and AI search tools find it.

Related guides: [the GoHighLevel CRM setup checklist](/blog/gohighlevel-crm-setup-checklist) for capturing the enquiries your portfolio brings in, and [how to rank in the Google Map Pack](/blog/rank-in-google-map-pack) if you also serve local clients.

## The bottom line

I pay $0 to host my portfolio on Vercel. The part I would copy first is the order of decisions. Pick one piece of work, make it easy to inspect and test it on a phone. Once the page is useful, choose an address you are happy to renew and a hosting plan that fits what the page actually does.

If you have a question about the way I present my own work, you can [contact me here](https://www.rashedrahman.com/#contact).

<style>
.post .calc{padding:clamp(14px,3vw,24px);margin:28px 0;background:var(--bg2);color:var(--ink);border:1px solid var(--line);border-radius:16px;overflow-wrap:anywhere}
.post .calc h3{margin-top:0}.post .calc fieldset{display:flex;gap:14px;flex-wrap:wrap;margin:14px 0;border:1px solid var(--mut);min-width:0;padding:10px}
.post .calc label{display:block;margin:8px 0}.post .calc input,.post .calc button{font:inherit;padding:8px;border-radius:6px;border:1px solid var(--mut);background:var(--bg);color:var(--ink)}
.post .calc input[type=number]{width:110px;max-width:100%}.post .calc input[type=checkbox]{width:19px;height:19px;accent-color:var(--g)}.post .calc button{margin-top:14px;display:block;cursor:pointer}
.post .calc .bar{height:16px;background:var(--line);margin:6px 0 12px}.post .calc .bar i{display:block;height:100%;background:#149670}.post #b{background:#568bde}.post .calc :focus-visible{outline:3px solid var(--gt);outline-offset:2px}
</style>

<script>

(()=>{const q=document.getElementById('quotes'),get=id=>document.getElementById(id),money=n=>'$'+(n/100).toFixed(2);function update(){let v=Array.from(q.querySelectorAll('input'),i=>Math.round(i.valueAsNumber*100));let x=v[0]+2*v[1],y=v[2]+2*v[3],ok=q.checkValidity()&&Number.isSafeInteger(x)&&Number.isSafeInteger(y);for(let [id,z] of [['a',x],['b',y]]){get(id).style.width=(ok?100*z/Math.max(x,y,1):0)+'%';get('t'+id).textContent=id.toUpperCase()+' · '+(ok?money(z):'n/a')}get('diff').textContent=!ok?'Enter four valid amounts of zero or more.':x===y?'Both offers cost the same.':'Offer '+(x<y?'A':'B')+' saves '+money(Math.abs(x-y))+' over three years.'}q.oninput=update;q.onreset=()=>setTimeout(update,0);q.onsubmit=e=>e.preventDefault();update()})()

</script>

---
title: "How I Get Contact Form Emails for Free With Web3Forms"
seo_title: "Web3Forms: Contact Form to Email, Free | Rashed Rahman"
cover_title: "How My Contact Form Reaches My Inbox"
description: "Send contact form messages to your email for free with Web3Forms. See the HTML and JavaScript I run on my own site, the free plan limits and how to test it."
summary: "Get contact form emails for free with Web3Forms. Connect a static HTML form and track enquiries."
slug: web3forms-contact-form-to-email
date: 2026-12-27T07:00:00+06:00
category: "Case Studies"
keywords: ["Web3Forms contact form", "HTML form to email", "Web3Forms free plan", "static website contact form", "Web3Forms reply to"]
seo_research:
  primary_keyword: "Web3Forms contact form"
  market: United States
  language: English
  checked: "2026-12-20"
  monthly_search_volume: null
  keyword_difficulty: null
  note: "Reader-requested case study. OpenSEO returned no metrics because credits were insufficient."
  search_intent: informational
  candidates_reviewed: [web3forms, web3forms free plan, web3forms contact form, web3forms api, html contact form, html form to email, contact form to email, static website contact form, web3forms reply to, web3forms access key]
tldr:
  - "My portfolio sends four fields to Web3Forms. The access key identifies my inbox, and the visitor’s email sets the reply address."
  - "The free plan lists 250 submissions per month. I use my own HTML and JavaScript on Vercel."
  - "I check the API response before recording a lead. A real inbox and reply test verifies the rest of the journey."
linkedin: |
  My portfolio runs on Vercel. When someone fills in the contact form, I receive their enquiry in my inbox through the free Web3Forms plan.

  Three details determine how that conversation starts.

  The access key tells Web3Forms which mailbox should receive the notification. The subject line helps me recognise a website enquiry. The field named email sets the default reply address.

  That last detail is particularly useful. I can label the field “Where should I reply?” on the page and keep its name as email in the HTML. When I press Reply, the visitor’s address is already there.

  I also record a lead event after the form service confirms the submission. The event includes whether a phone number was provided, without passing the number itself into the data layer.

  I’ve shared my four-field setup, a starter HTML example and a monthly usage calculator here
  https://www.rashedrahman.com/blog/web3forms-contact-form-to-email

linkedin_tags: "#Web3Forms #WebAnalytics #PortfolioWebsite"
static_title: "How my contact form reaches my inbox"
static_points:
  - "My website collects four fields."
  - "Web3Forms routes the enquiry to my email."
  - "I check the response before logging a lead."
  - "I test delivery and replies separately."
faq:
  - q: "Can I send an HTML form to email without running a server?"
    a: "Yes. My browser sends the form to Web3Forms, which handles the server-side work. I do not run a mail server or a custom Vercel function for this form."
  - q: "Does the visitor need to have an email app installed?"
    a: "No. My form sends the information through a web request. The visitor only needs a working email address if they want to receive my reply."
  - q: "Can I use Web3Forms on a free Vercel deployment?"
    a: "A static page can send a request to Web3Forms from the browser. Check that the purpose of your site fits Vercel’s hosting terms separately."
  - q: "Does a successful submission mean the visitor received a confirmation email?"
    a: "No. The thank-you page is a browser confirmation. My setup sends the enquiry to me and I reply separately."
  - q: "Do I need to publish my own email address in the HTML?"
    a: "Web3Forms uses an access key to identify the destination. I also give visitors the option to contact me directly."
---
I use the free version of [Web3Forms](https://web3forms.com/) to receive messages from [my portfolio contact form](https://www.rashedrahman.com/#contact) directly in my email inbox. My website runs on Vercel, and a short piece of JavaScript sends each enquiry to Web3Forms without a mail server of my own.

The first thing I want to do when a portfolio enquiry arrives is press Reply. I want the visitor’s address in the recipient box and their question in front of me. That small detail shaped how I connected my form.

On the page, a visitor sees four fields and a Send Message button. In my inbox, I get a subject I can search for and a message I can answer. The connection between those two views comes down to a handful of field names.

I’ll use one fictional enquiry to show you how the pieces fit together. You can follow along with a plain HTML file, then decide which of the JavaScript features from my portfolio would be useful on yours.

## How does a message get from my website to my email?

Imagine a visitor named Asha wants help with a portfolio. She enters her name, a working email address and a short description of the project. She leaves the phone field empty because she would prefer an email reply. I’ll use fictional details throughout this example.

When Asha presses **Send Message**, the browser checks her entries. If the required values pass the submission checks, the button changes to **Sending…** and becomes temporarily unavailable. That gives her immediate feedback and reduces the chance of a second click while the first request is in progress.

The browser sends a POST request to the [Web3Forms submission endpoint](https://docs.web3forms.com/getting-started/api-reference). Think of this as handing the message to a delivery service. My page supplies the destination key, Asha’s details and a subject line that helps me recognise the enquiry.

What happens next follows two paths. Web3Forms returns a response to the browser, which decides what Asha sees. The email notification travels to the mailbox associated with my key. The browser cannot look inside that mailbox to confirm where the message landed.

<div class="w3map" aria-label="How my form works">
<strong>One enquiry, two things to verify</strong>
<p>1. Visitor fills in my form</p>
<p>2. Browser checks the fields and sends the request</p>
<p>3. Web3Forms processes the submission</p>
<div class="w3paths"><div><strong>Visitor’s screen</strong><p>Successful response → lead event → thank-you page</p></div><div><strong>My mailbox</strong><p>Notification arrives → I check the sender’s details → I reply</p></div></div>
</div>

The distinction is especially useful on a static site. In [my guide to hosting a portfolio on Vercel](https://www.rashedrahman.com/blog/free-portfolio-hosting-vercel), I explained where the website files live. Here I’m dealing with a different task. A visitor needs to send me information even when I’m away from my computer.

If you’re making a personal website for the first time, separate those decisions. You can keep your existing host and add a form service. You can also change the design of the form without changing the email address you use for replies.

## What does the email look like when someone contacts me?

My code builds a subject using the words **New portfolio inquiry from** followed by the name the visitor submitted. I use a consistent sender label so I can recognise mail from the website when I’m scanning several conversations.

Here’s a reconstruction using Asha’s fictional message. It shows the values my code sends. The exact layout in your email app may differ.

| Part of the email | Example based on my form |
|---|---|
| Sender label | Rashed Rahman website |
| Subject | New portfolio inquiry from Asha Karim |
| Name | Asha Karim |
| Email | asha@example.com |
| Phone | Not given |
| Message | Could you review my portfolio before I apply for a design role next week? |

There are three email-related details worth getting right. The **destination** is the mailbox where I receive enquiries. The **sender label** helps me recognise the source. The **reply address** determines who appears in the recipient box when I press Reply.

The [Web3Forms reply-to documentation](https://docs.web3forms.com/getting-started/customizations/custom-reply-to) explains the default in one sentence. “By default, we take `email` as the `replyto` address.”

That small naming convention saves me a step. I send the visitor’s address under the field name `email`. When I receive the notification and press Reply, I expect Asha’s address to appear. I still glance at the recipient before sending, especially if the enquiry includes a second address in the message.

A designer could change the visible label from “Email” to “Where should I reply?” and leave the underlying field name alone. That is a useful distinction if you are translating the form into Bangla or changing the wording for a different audience.

### How I would organise enquiries in Gmail

A predictable subject makes a useful search possible. In Gmail, try typing `subject:"New portfolio inquiry from"` into the search box. Review the results to make sure you are finding your own form notifications.

If that search works for your mailbox, [Gmail’s filter instructions](https://support.google.com/mail/answer/6579?hl=en) show how to turn it into a rule. I would apply a label such as **Portfolio enquiries** and leave the conversation in the inbox until I have answered it.

For a shared mailbox, decide who owns the first reply. A label can bring a message to someone’s attention, but two people can still answer the same visitor. If you regularly have to ask a colleague whether they replied, that is a good reason to consider a shared workflow.

## What do I get on the Web3Forms free plan?

When I checked the [official pricing page](https://web3forms.com/pricing) on 20 December 2026, Web3Forms listed **250 monthly submissions** on its free plan. That is the figure I would use to decide whether the free option fits a small portfolio.

The most useful number to estimate is how often people submit the form. If a visitor sends an enquiry and then remembers to add a project link in a second submission, you have two submissions to consider even though there is one person.

Here are three planning examples. They assume a 30-day month and a constant daily rate. The figures are illustrations, separate from my website traffic and account usage.

| Average submissions per day | Submissions in 30 days | Position against 250 |
|---|---|---|
| 2 | 60 | 190 left |
| 5 | 150 | 100 left |
| 9 | 270 | 20 over |

<div class="w3map" id="w3budget">
<h3>Would your enquiries fit the free plan?</h3>
<p>Enter a monthly estimate for each group. The chart compares your total with 250 submissions.</p>
<label>Expected enquiries <input type="number" min="0" max="1000000" step="1" required value="150"></label>
<label>Tests and repeat submissions <input type="number" min="0" max="1000000" step="1" required value="10"></label>
<progress value="160" max="250" aria-label="Estimated monthly submissions out of 250"></progress>
<p role="status">160 of 250 submissions, or 64%. Remaining allowance in this example is 90.</p>
<small>Source: Web3Forms pricing, checked 20 December 2026. Add both estimates and subtract the total from 250. The bar stops at the limit. The text includes any excess.</small>
<noscript><p>The bar shows the original example. Use the formula above to check your own figures.</p></noscript>
</div>

I would use that estimate to plan for a busy month. Imagine you are a photographer sharing a graduation album and you expect 80 extra enquiries in one week. If your normal monthly total is 180, the combined estimate becomes 260. That is a more useful warning than a quiet week of testing.

Your actual account usage is the place to check what the service has counted. The estimator cannot see your dashboard or determine which requests Web3Forms filters. I would check the latest plan terms before relying on particular features such as attachments or automatic replies.

## How do you connect a basic HTML form to Web3Forms?

### 1. Choose the mailbox before writing the form

I would use an inbox I already check every working day. If you use multiple accounts on your laptop, confirm which one you are signed into before you create a key.

Start with the [Web3Forms installation guide](https://docs.web3forms.com/getting-started/installation). Follow the prompts to create a form for your receiving address and obtain its access key. Keep a record of which website and mailbox go with that key.

The key belongs in the request. The visitor’s email address belongs in a separate field. You should never paste your mailbox password into a web page. The [Web3Forms FAQ](https://docs.web3forms.com/getting-started/faq) explains why a form access key can appear in browser code and what it is used for.

### 2. Build the smallest version that can send a message

This is a starter example for your own site. Replace the placeholder with the key you obtained. I have included the same four visible fields I use so you can compare the result with my contact section.

```html
<form action="https://api.web3forms.com/submit" method="POST">
  <input type="hidden" name="access_key" value="YOUR_ACCESS_KEY">
  <input type="hidden" name="subject" value="New portfolio enquiry">
  <input type="hidden" name="from_name" value="My portfolio">
  <input type="checkbox" name="botcheck" hidden>

  <label>Name
    <input name="name" autocomplete="name" required>
  </label>
  <label>Email
    <input type="email" name="email" autocomplete="email" required>
  </label>
  <label>Phone (optional)
    <input type="tel" name="phone" autocomplete="tel">
  </label>
  <label>What do you need?
    <textarea name="message" required></textarea>
  </label>
  <button type="submit">Send message</button>
</form>
```

This version lets the browser handle submission. It uses a fixed subject, so the subject stays the same for every visitor. My live site adds the visitor’s name with JavaScript and handles the response on the page. Start with the simpler version if you are still checking whether email delivery works.

Each input has a visible label for the reader and a `name` for the browser. I use short, consistent names so the email is easy to scan. [MDN’s form guide](https://developer.mozilla.org/en-US/docs/Learn_web_development/Extensions/Forms/Sending_and_retrieving_form_data) explains how the browser sends named values.

### 3. Send one message you can trace

For your first real test, use a second email address you control as the visitor. If you receive enquiries at your work address, a personal account you own can play the visitor. Use fictional project details and a unique phrase in the message, such as “Portfolio check 27A”.

Write down the time and submit once. Open the destination inbox, find that phrase and check each field. Press Reply and inspect the recipient. Send a short reply to the second account and check that it arrives there.

Using separate mailboxes lets you experience both sides of the conversation, from the first notification to the reply that arrives in the visitor’s inbox.

### 4. Repeat on the published page

Once the basic test works, open the public page in a private window on your phone. Try the actual route a visitor would take from your profile to the form. Leave the phone number empty and use a new test phrase so you can distinguish this message from the first one.

On a small screen, I would pay particular attention to the button, the confirmation message and the transition to the next page. Each should be easy to follow with one hand.

## What does my live JavaScript do differently?

My portfolio has service cards that can prefill the message box. If someone chooses a service, the site starts a short message about that service and takes them to the contact area. If the visitor has already written something, the script leaves their text alone.

I like that detail because it removes a small piece of work. Someone who has just read a description of a service does not have to remember the exact wording or type it again. They can spend that time explaining what they need.

When the form is submitted, the script trims spaces from the beginning and end of the values. It checks that the name, email and message are present and that the email resembles an address. The phone number is optional. Here is the mapping from the current page to the request.

| What my code sends | Where it comes from | Why it matters |
|---|---|---|
| `access_key` | The key configured for my website | Identifies the receiving mailbox |
| `subject` | A fixed phrase followed by the name | Makes website enquiries easier to find |
| `from_name` | Rashed Rahman website | Identifies the source in my inbox |
| `name` and `email` | Visitor’s entries | Gives me a name and a reply address |
| `phone` | Entered number or “Not given” | Makes a blank optional field explicit |
| `message` | The text under “What do you need?” | Gives me the context for my reply |

The hidden checkbox in the example follows the [Web3Forms guidance on form protection](https://docs.web3forms.com/getting-started/customizations/spam-protection). Visitors only need to complete the visible fields.

### How I confirm a submission

The [Web3Forms JavaScript guide](https://docs.web3forms.com/how-to-guides/html-and-javascript) shows how to send form data without leaving the current page. My website uses that approach so I can control the button, confirmation text and next page.

Here is a simplified extract of the confirmation step. The variable called `payload` represents the fields in the table above. I have left out the surrounding page code so you can see the two values I check.

```javascript
const response = await fetch("https://api.web3forms.com/submit", {
  method: "POST",
  headers: {
    "Content-Type": "application/json",
    "Accept": "application/json"
  },
  body: JSON.stringify(payload)
})

const result = await response.json()
const confirmed = response.ok && result.success === true
```

The browser gives me a convenient way to read the HTTP status. [MDN explains that response.ok](https://developer.mozilla.org/en-US/docs/Web/API/Response/ok) is true for status codes from 200 through 299. The second part of the expression reads the confirmation from Web3Forms itself.

On confirmation, the page clears the form and changes the button to **Sent**. It also displays a short message, records the lead event and schedules a visit to my thank-you page after 600 milliseconds. That timing controls the transition on my site. Email delivery happens separately.

## How do I track a confirmed enquiry?

My site pushes an event named `generate_lead` to the [Google Tag Manager data layer](https://developers.google.com/tag-platform/devguides/datalayer) after the two success checks. The event includes the form name, its identifier, the location on the page and whether the visitor supplied a phone number.

For the last value, I send “yes” or “no”. I do not include the phone number, name, email address or message in that event. If I want to understand whether visitors are willing to leave a phone number, the yes-or-no answer is enough.

A data layer event is available to tags configured to listen for it. I would check the tag configuration and the analytics report separately before saying a particular event reached an analytics property.

### What the data layer looks like

Here is the event for Asha’s example. She chose to leave the phone field empty.

```javascript
window.dataLayer = window.dataLayer || []
window.dataLayer.push({
  event: "generate_lead",
  form_id: "contact_form",
  form_name: "Portfolio contact form",
  form_location: "home_contact_section",
  lead_has_phone: "no"
})
```

If you adapt this example, place the event inside your confirmation step. My website already sends it once. The snippet shows what to look for when inspecting the event on your own page.

Suppose you have a contact form at the bottom of your homepage and another one on a dedicated portfolio page. Give the two locations different names. You can then compare where people choose to start a conversation while keeping the event name consistent.

I would write down the meaning of each value before adding more forms. For instance, a location describes where the visitor submitted the enquiry. It does not tell you which article they read first or whether a colleague recommended you. Keep those questions separate when reviewing your results.

## How would I adapt the form for different kinds of work?

I would keep the name and email fields consistent and start by changing one sentence above the message box. The most useful prompt depends on what you need to know before you can send a thoughtful reply.

| Portfolio | Prompt for the message box | What I could include in my first reply |
|---|---|---|
| Photographer | Which date and location do you have in mind? | Availability and a relevant gallery |
| Designer | What are you making and who will use it? | A similar project and a question about scope |
| Writer | Where will the piece appear and who will read it? | Two suitable writing samples |
| Teacher | What would you like to learn and when can you start? | A suggested first lesson and available times |
| Marketing specialist | Which result are you working towards? | A short outline of what I would review first |

For a portfolio with several services, I would keep one contact form and let visitors start with the service they were reading about. My site already does this through the service cards. The visitor can edit the suggested opening before sending, so the message still sounds like them.

### A practical example for a photographer

Imagine a visitor chooses “Graduation portraits”. The page could start the message with “I’m interested in graduation portraits.” Above the field, a short prompt could ask for the date, campus and approximate group size.

The photographer could use a subject such as “Graduation portraits enquiry” and keep the visitor’s email in the usual field. A glance at the inbox would tell them which calendar and gallery to open before replying.

If the photographer later adds family sessions, the same form can serve both purposes. The visible introduction changes with the selected service. The receiving mailbox, reply address and confirmation process can stay exactly the same.

## What do I include in a first reply?

I would answer the question the visitor actually asked, refer to one detail they included and suggest a single next step. Asha asked about reviewing a design portfolio before an application deadline. Here is an example of what I might write.

> Hi Asha,
>
> Thanks for sharing the timing of your application. Could you send a public link to the portfolio and the title of the design role? I’d start by looking at the first project a reviewer sees and how clearly it explains your contribution.
>
> Rashed

That reply uses information already in the enquiry. It also gives Asha a clear idea of what to send next. She can continue the conversation in the same email thread.

I would leave confidential material out of the initial exchange. For a portfolio review, a public sample or a short description of the work is usually enough to begin. A simple message prompt can help visitors understand how much information to share.

## How do I check the complete email journey?

I like to give each stage a visible result. For a small portfolio, a single test across two accounts you control can show you what both people experience.

| Stage | What to look for |
|---|---|
| Visitor completes the form | The message reads naturally and the phone field can stay empty |
| Browser receives confirmation | The button changes and the thank-you page appears |
| Website records the event | The data layer includes the intended form name and location |
| Website owner opens the email | The subject, project details and visitor address match the example |
| Website owner presses Reply | The recipient is the visitor’s second account |
| Visitor opens the reply | The conversation has reached the address they supplied |

On a portfolio I would repeat this walkthrough whenever I change the destination mailbox or redesign the contact section. It takes just one short message and gives me a chance to read the form from the visitor’s point of view.

## My checklist before I share a contact page

<div class="w3map w3checks">
<label><input type="checkbox"> I used a key linked to the mailbox I check.</label>
<label><input type="checkbox"> A blank optional phone number was accepted.</label>
<label><input type="checkbox"> The email field used the name email.</label>
<label><input type="checkbox"> The subject line included the name I entered.</label>
<label><input type="checkbox"> A real test notification reached the intended inbox.</label>
<label><input type="checkbox"> My reply reached the second address I control.</label>
<label><input type="checkbox"> One confirmed test produced one intended lead event.</label>
<label><input type="checkbox"> I checked the public page on a phone.</label>
<small>Use these checkboxes as a temporary worksheet. Your answers stay on this page.</small>
</div>

## Resources and tools

For a first build, start with the [installation example](https://docs.web3forms.com/getting-started/installation). For a customised page, compare your code with the [JavaScript example](https://docs.web3forms.com/how-to-guides/html-and-javascript) and the [sender name setting](https://docs.web3forms.com/getting-started/customizations/from-name). Keep the [pricing table](https://web3forms.com/pricing) handy if you expect a change in enquiry volume.

## The bottom line

The part of my contact form I care about most is what happens when I press Reply. If the message contains enough context and the right address is already there, I can start answering the person who wrote to me.

If you build your own version, finish by sending a real test between two accounts you control. Seeing the reply arrive back in the visitor’s inbox is the clearest way to check the whole conversation.

You can [see the contact form on my portfolio](https://www.rashedrahman.com/#contact) if you want to compare the layout with yours.

<style>
.post .w3map{border:1px solid var(--line);border-radius:18px;padding:clamp(15px,4vw,28px);background:var(--bg2);margin:26px 0;color:var(--ink);overflow-wrap:anywhere}
.post .w3map h3{margin-top:0}.post .w3map p{margin:10px 0}.post .w3paths{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(215px,100%),1fr));gap:14px;margin-top:18px}
.post .w3paths div{padding:15px;background:var(--bg);border-radius:10px;border-top:3px solid var(--gt)}.post .w3map label{display:block;margin:12px 0}.post .w3map input{font:inherit;accent-color:var(--gt)}
.post .w3map input[type=number]{width:115px;max-width:100%;color:var(--ink);background:var(--bg);border:1px solid var(--mut);border-radius:8px;padding:6px 9px}.post .w3map input[type=checkbox]{width:18px;height:18px}.post .w3map input:focus-visible{outline:3px solid var(--gt);outline-offset:3px}.post .w3map progress{width:100%;height:22px;accent-color:var(--gt)}.post .w3map small{display:block;color:var(--mut);line-height:1.55}
</style>

<script>
(()=>{
const root=document.getElementById('w3budget')
const fields=[...root.querySelectorAll('input')]
const report=root.querySelector('[role=status]')
const bar=root.querySelector('progress')
root.addEventListener('input',()=>{
if(fields.some(f=>!f.validity.valid)){report.textContent='Enter two whole numbers between 0 and 1,000,000.';bar.value=0;return}
const total=fields.reduce((v,f)=>v+f.valueAsNumber,0)
bar.value=Math.min(250,total)
report.textContent=total+' of 250 submissions, or '+(total/2.5).toFixed(1)+'%. '+(total>250?(total-250)+' over the monthly limit.':(250-total)+' remaining.')
})
})()
</script>

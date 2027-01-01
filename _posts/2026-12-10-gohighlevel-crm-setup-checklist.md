---
title: "GoHighLevel CRM Setup: A Step-by-Step Checklist So No Lead Slips Through"
seo_title: "GoHighLevel CRM Setup Checklist, in Order | Rashed Rahman"
description: "Set up GoHighLevel in the right order: custom fields, pipeline stages, forms, email templates, then workflows. Follow the checklist and test your lead routing."
summary: "GoHighLevel CRM setup checklist: plan fields, forms and pipelines, then test your lead routing."
slug: gohighlevel-crm-setup-checklist
date: 2026-12-10T16:45:00+06:00
updated: 2026-12-21T13:45:00+06:00
category: "CRM & Automation"
keywords: [GoHighLevel setup, GoHighLevel CRM, GHL checklist, CRM setup for small business]
linkedin: |
  Most broken GoHighLevel workflows were never really broken. They were built before the thing they depend on existed.

  I learned this building a 58-field CRM from a 141-page setup guide. The order matters more than any single setting:

  → Custom fields first, then pipeline stages, then forms, then email templates, and only then workflows
  → Connect every lead source (website forms, Meta lead ads, Google Ads) before you launch a campaign
  → Verify each phase with screenshots before you build on top of it
  → Assume nothing is finished until you've checked it yourself

  What's the step you'd tell someone never to skip in a GHL setup?
static_title: "Most broken GoHighLevel workflows were built in the wrong order"
static_points:
  - "Custom fields, then pipeline stages"
  - "Forms and email templates next"
  - "Workflows only once everything they use exists"
  - "Verify each phase before you build on it"
tldr:
  - "Build GoHighLevel in dependency order: custom fields, then pipeline stages, then forms, then email templates, and only then workflows."
  - "Connect every lead source (website forms, Meta lead ads, Google Ads) to the CRM before you launch campaigns."
  - "Verify each phase with screenshots before building on it. Check dependencies before diagnosing a failed workflow."
faq:
  - q: What is the correct order to set up a GoHighLevel CRM?
    a: Audit the account, create custom fields, build pipeline stages, create forms, connect lead sources, write email templates and set user roles. Verify each of those, then build workflows one at a time and test a full enquiry before launch.
  - q: "How long does a GoHighLevel CRM setup take?"
    a: "Estimate the work by counting distinct forms, mappings and handovers. Time the first complete route, then plan separate tests for every remaining source and exception."
  - q: "Can GoHighLevel capture leads from Facebook and Google Ads?"
    a: "Check the integration for each form and map its fields. Test the separate step that creates the opportunity in your intended pipeline."
  - q: "Do I need a developer to set up GoHighLevel?"
    a: "No. Most of GoHighLevel is configured in its own interface. You need someone methodical who plans the data structure first and tests every step, more than you need someone who writes code."
  - q: "Why do GoHighLevel workflows break?"
    a: "One cause is a missing dependency: a workflow refers to a custom field, pipeline stage, form or email template that was never created or was named differently. Checking each phase before building workflows avoids this."
---

**Set up GoHighLevel in dependency order: custom fields, pipeline stages, forms, lead sources and email templates first, and workflows last.** Start by deciding what you need to know about a person and what you need to know about each sale. Then build the fields, pipeline, forms and messages in that order, and follow a test enquiry all the way to its owner before switching on automation.

One of my builds gives a sense of scale.

> Built a GoHighLevel CRM from a 141-page setup guide: 58 custom fields across 14 sections, pipeline, forms, email templates, workflows; every website form and lead ad feeds it.

Those are figures from my own project. A two-person business could have a perfectly good reason to start with five fields. In this guide I’ll use a small design studio so you can work out which details earn their place in your own account.

## At a glance

| Step | What you build | Why it comes here |
|---|---|---|
| 1 | Account audit | You need to know what already exists |
| 2 | Custom fields | Forms, templates and workflows all use them |
| 3 | Pipeline stages | Workflows move opportunities between stages |
| 4 | Forms | Forms write answers into custom fields |
| 5 | Lead sources | Every lead must reach the CRM before campaigns run |
| 6 | Email templates | Workflows send them |
| 7 | User roles and permissions | Ownership and notifications depend on them |
| 8 | Verification checkpoint | Confirms every dependency exists |
| 9 | Workflows | Built last, one at a time |
| 10 | Launch and monitoring | Catches mapping errors with live data |

## Why does build order matter in GoHighLevel?

Almost everything in GoHighLevel depends on something else. A workflow updates a custom field. A form writes to fields. An email template pulls in field values. A pipeline stage triggers a workflow.

Before configuring a workflow, I write down the exact field, stage and message each step needs. Here is the rule I use:

> Build what other things depend on first, and check it before moving on.

<figure style="margin:28px 0"><picture><source media="(max-width: 640px)" srcset="/blog/img/inline/gohighlevel-crm-build-order-mobile.webp" width="800" height="1338"><img src="/blog/img/inline/gohighlevel-crm-build-order.webp" alt="The ten-step GoHighLevel CRM build order, from account audit to workflows and launch" title="GoHighLevel CRM build order" width="1200" height="675" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px"></picture><figcaption style="font-size:15px;margin-top:8px">Build each part after the parts it depends on. Workflows come last.</figcaption></figure>

## How do you set up GoHighLevel step by step?

### 1. Audit the account before you touch anything

Start by checking what's already there. Note which plan the account is on, which users exist, what phone, email and messaging channels are connected, and anything a previous builder set up.

**Never assume earlier work is finished.** If someone else configured part of the account, verify it yourself. Use a test record to check what the existing setup does.

### 2. Plan and create your custom fields

Custom fields hold everything you need to know about a contact beyond name, email and phone. For a dental lab, that meant things like practice details, case preferences and account status.

- Group fields into clear sections so your team can find them.
- Use consistent, descriptive names. You'll reference them in forms, emails and workflows.
- Write the full list down before creating anything. If two documents disagree on a section's fields, resolve it with the account owner first.

### 3. Build your pipeline stages

A pipeline shows where every lead stands, from "New lead" to "Won". Keep stages few and specific, and make sure each one means a clear action happened, such as "Contacted" or "First order placed", rather than a vague status.

### 4. Create your forms

Forms are where leads enter. Build each form to write directly into the custom fields from step 2. For a B2B business you might have a new client sign-up form and a preferences form that existing clients fill in.

Test every form yourself: submit it and confirm each answer lands in the right field on the contact record.

### 5. Connect every lead source

Start with the forms that are actually live. List every place a lead can come from and connect each one:

| Lead source | How it reaches GoHighLevel |
|---|---|
| Website contact forms | Embedded GHL form or form integration |
| Meta (Facebook and Instagram) lead ads | Native Facebook lead form integration |
| Google Ads lead forms | Lead form integration or webhook |

[HighLevel’s Facebook integration guide](https://help.gohighlevel.com/support/solutions/articles/48000987779-facebook-lead-ad-integration-troubleshooting-guide) explains how to check the form mapping. I test each active form separately, even when two ads look identical to the buyer.

### 6. Write your email templates

Create the transactional emails first: auto-acknowledgements, welcome emails, case or order confirmations. Marketing drip emails can come later. Use your custom fields for personalisation, and send each template to yourself to check that the merge fields fill in correctly.

### 7. Set user roles and permissions

Decide who needs access to what, then map each team member to a role. Sales staff rarely need the same permissions as admins, and getting this right early avoids awkward fixes once the team is using the system.

### 8. Run a verification checkpoint before workflows

Before building a single workflow, stop and check everything workflows will depend on:

- Every custom field exists, with the exact name you planned.
- Every pipeline stage exists, in the right order.
- Every form submits correctly into the right fields.
- Every critical email template is finished and tested.

Take screenshots as proof of each check. It feels slow, but it's far faster than debugging a broken workflow later.

### 9. Build workflows one at a time

Now build your automations: lead follow-ups, stage changes, reminders and notifications. Build one, test it with a test contact, confirm it worked, then move to the next.

### 10. Go live and keep checking

Before launch, run a full test from a real lead source all the way through the pipeline. After launch, check new contacts daily for the first week to catch anything that isn't mapping correctly.

<figure style="margin:28px 0"><picture><source media="(max-width: 640px)" srcset="/blog/img/inline/gohighlevel-contact-vs-opportunity-fields-mobile.webp" width="800" height="920"><img src="/blog/img/inline/gohighlevel-contact-vs-opportunity-fields.webp" alt="Comparison of details stored on a GoHighLevel contact versus an opportunity" title="Contact or opportunity? Where each detail belongs" width="1200" height="600" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px"></picture><figcaption style="font-size:15px;margin-top:8px">One contact can have several opportunities. A field's object can't be switched after it's created.</figcaption></figure>

## Which details belong on the contact and which belong on the opportunity?

Imagine Sam runs a bakery. In March Sam asks your studio for packaging artwork. In June the same person comes back for a website quote. You need one reliable way to reach Sam and two separate commercial histories. This is the test I would run before importing a single row from a spreadsheet.

Start at **Settings → Custom Fields** and check which object you have selected. [HighLevel’s custom fields guide](https://help.gohighlevel.com/support/solutions/articles/155000008031-how-to-use-custom-fields) makes an important point about correcting a mistake.

> A field's object cannot be switched after creation.

If you discover the mistake after launch, create the replacement on the correct object. Check which forms, messages and reports refer to the original. Copy a small sample across, confirm the result and keep the original available until you can account for the remaining records.

Here is the field plan I would hand to the studio. The example names are deliberately specific. If someone reads the label without any training, they should still have a good idea of what to enter.

| Detail | Where I would keep it | Example | Who checks it |
| --- | --- | --- | --- |
| Preferred contact method | Contact | Email | Reception |
| Business name | Contact for this simple example | Sam’s Bakery | Reception |
| Project reference | Opportunity | WEB-026 | Project lead |
| Agreed project scope | Opportunity | Five-page website | Sales |
| Quote value | Opportunity value | $3,200 | Sales |
| Target launch month | Opportunity | September | Project lead |

The business name is a judgement call. If your studio regularly works with franchise owners who buy for several branches, putting a single branch name on Sam’s record would recreate the same problem. Sketch the relationship on paper and decide which details can safely follow the person across purchases.

### Decide what can change after a form submission

Take the question “What would you like help with?” It works well on a short form. It becomes dangerous when a later answer silently changes the description of the first project. I treat the submitted answer as an intake note until someone has checked which project it belongs to.

[HighLevel distinguishes fields available on forms from opportunity fields](https://help.gohighlevel.com/support/solutions/articles/155000008031-how-to-use-custom-fields). Do not assume that creating a deal field makes it a selectable question on a contact form. Test the actual form builder and the step that transfers a confirmed answer to the relevant deal.

For a small studio, I would start with a human check. Reception reads the request, finds the right project and confirms the scope. Once the team can describe how it distinguishes an amendment from a new job, consider automating the cases that have an unambiguous project reference.

### Make a field dictionary that someone else can use

For each proposed field, finish this sentence. “When this answer is ___, the person responsible will ___.” If nobody can finish the sentence, take the question off the first form. You can always ask for it once there is a reason.

For example, a preferred start month helps the studio decide which project lead should reply. A question about the prospect’s favourite design style might be useful during discovery, but it probably has no bearing on who should answer a new enquiry today.

Record a blank value separately from an explicit negative. “No existing website” tells the team to plan a new build. An empty answer could mean the question was optional or the integration failed to pass it through. I would never use those two states to send the same confident message about a prospect’s business.

## How should a lead move through a GoHighLevel pipeline?

I like to give every stage an entry condition and an exit condition. A stage called “Interested” creates an argument. One salesperson hears interest in a polite email. Another waits for a price request. A stage called “Brief received” can point to a specific piece of evidence.

| Stage | Evidence required | Next job | Person responsible |
| --- | --- | --- | --- |
| New enquiry | Submission received | Identify the project | Reception |
| Brief requested | Request sent | Check for a reply | Account lead |
| Brief received | Agreed scope recorded | Prepare a quote | Estimator |
| Quote sent | Dated proposal shared | Agree decision date | Account lead |
| Decision due | Agreed date reached | Record outcome or next date | Account lead |

I would use the deal status to record the final outcome. The team should agree whether a signed proposal, a deposit or another event counts as a win. If different people choose different events, the monthly report will reflect that inconsistency.

[HighLevel’s Create Opportunity action](https://help.gohighlevel.com/support/solutions/articles/155000004752-workflow-action-create-opportunity) lets you specify a pipeline and stage. After the form test, check the pipeline itself. Finding Sam in Contacts tells you that you captured the person. It says nothing about whether the estimator has a job to price.

### Here is the route I want a new job to follow

> Form received → identify the person → check for an existing project → confirm the owner → acknowledge the request → check the next action.

If there is already an active project, I pause at the third step. A correction to the bakery’s packaging dimensions belongs with the existing brief. A new website needs its own quote. I would give reception two worked examples and ask a second team member to explain how they handled each.

Now imagine Sam submits the same website form twice because the confirmation page takes a long time to load. Compare the service, time and wording before assuming the studio has two sales. A blanket rule that discards every repeat enquiry would also discard genuine return business.

## What should the first acknowledgement say?

I write a version that works even if the business name, budget and project manager are all missing. Then I add personalisation one field at a time. The team should be able to deliver every promise in the message, including any reference to a reply time.

> Thanks for sending your project enquiry. We’ll check the brief and reply by email with the next step. If you’d like to add anything, reply here and include the project name so we can keep your notes together.

Send that message to an inbox you control. Reply with a change to the project. Ask the nominated owner to find the change without your help. If the owner has to search three inboxes or ask an administrator for a screenshot, fix the routing before polishing the copy.

I also prepare the message that should go to a colleague when a request is ambiguous. “Please check whether today’s website request belongs to the packaging job. Assign a separate project reference if the scopes differ.” That gives the person a decision to make and enough context to make it.

For a longer sequence, use my [guide to stopping a workflow after a reply or booking](/blog/stop-gohighlevel-workflow-when-lead-replies). The first response from the prospect is an important test of the handover. I want a colleague to own the conversation before any further automated invitation goes out.

## How do I test a CRM migration before launch?

### Run a small rehearsal with invented records

Make a sample containing a new contact, a returning buyer, an old deal with no owner, a record with a missing optional field and two people at the same company. Add a sixth row that deliberately repeats the first enquiry. Write the expected outcome beside each row before you import or enter anything.

Keep messaging disconnected from real recipients during the rehearsal. Use addresses and phone numbers under your control. If you cannot isolate a test from live actions, review the mapping offline and arrange a safe test environment with the account administrator before continuing.

For each sample, record what changed on the person and what changed on the project. Look at the packaging quote after you enter the website request. Its value, owner and agreed scope should survive. This one test catches a mistake that a run of six brand-new buyers would never expose.

### Reconcile the records in three separate counts

Say the studio receives 12 form submissions. Two repeat an earlier request, one asks about an existing job and the remaining nine concern new work. Subject to manual review, I expect nine new opportunities. I would be suspicious of a dashboard that showed twelve without any explanation.

The number of new people could be lower again. If three of the nine new projects came from returning buyers, only six new buyers would be involved in those projects. That is why I keep submissions, people and deals in separate columns. These numbers illustrate the checking method and are unrelated to my client results.

When you find a gap, select the symptom below. Each check is designed to narrow the search before you change anything.

<div class="rrguide" style="margin:24px 0;padding:20px;background:#eff8f1;border:1px solid #96bba9;border-radius:16px;color:#143c2b">
<b>Where did the enquiry go?</b>
<details style="border-bottom:1px solid #94b3a3;padding:10px 0;color:#143c2b"><summary style="cursor:pointer;font-weight:650;color:#123e2b;padding:6px 0">1. The form confirms, but the person is missing</summary><div style="padding:10px 0">Check the exact form and sub-account. Submit a unique test address, note the time and compare the original response with the destination record. A second form with the same title may still be live on an older page.</div></details>
<details style="border-bottom:1px solid #94b3a3;padding:10px 0;color:#143c2b"><summary style="cursor:pointer;font-weight:650;color:#123e2b;padding:6px 0">2. The person exists, but the pipeline is empty</summary><div style="padding:10px 0">Look for the step responsible for creating the deal. Confirm its entry conditions, destination pipeline and stage. Repeat the test with a genuinely new project and check whether your duplicate handling explains the first result.</div></details>
<details style="border-bottom:1px solid #94b3a3;padding:10px 0;color:#143c2b"><summary style="cursor:pointer;font-weight:650;color:#123e2b;padding:6px 0">3. The wrong team member received the enquiry</summary><div style="padding:10px 0">Write down the owner before and after each step. Check the default route with a blank service choice, then try one named service. Agree who should cover work that arrives when the usual owner is away.</div></details>
<details style="border-bottom:1px solid #94b3a3;padding:10px 0;color:#143c2b"><summary style="cursor:pointer;font-weight:650;color:#123e2b;padding:6px 0">4. The first job changed when the second arrived</summary><div style="padding:10px 0">Compare the field dictionary with the live record. Identify the first write that changed a shared contact value. Restore the original job from verified evidence and move the project-specific detail into the correct place before testing again.</div></details>
</div>

### Plan the switch from the old system

I give one person responsibility for declaring the switch complete. Record the last entry processed in the old system and the first one accepted by the new one. Keep a list of submissions that arrived while work was moving across. Check each entry once and mark who handled it.

If a serious issue appears, stop the affected automation and use an agreed manual route for new enquiries. Preserve the evidence from the failed run. Replaying every submission could send a second acknowledgement to people whose first message arrived correctly.

The following morning, ask the owner of each open enquiry to state the next action and its due date. A fully populated record with nobody accountable for the next step is still a missed handover. Fix that gap before adding another dashboard.

## What happens when the usual owner is away?

Test the handover with the person who normally handles enquiries unavailable. In the studio example, the project lead takes Friday off. A bakery owner sends a brief at noon and expects a reply before an event on Monday. Reception can see the submission but the only person authorised to prepare a quote will be back after the deadline.

I would give the covering colleague three decisions. Can they acknowledge the brief? Can they give a realistic time for a quote? Can they decline a deadline the studio cannot meet? A CRM assignment answers none of these questions unless the team has a shared rule for acting on it.

Give the covering person access to the minimum information needed for that decision and ask them to work through a test enquiry using their own account. Check whether they can open the project, read the brief, contact the right person and record what they promised. If they can see the contact but cannot open the opportunity, note the exact step that failed and ask the administrator to review that permission.

### Leave a handover that survives the weekend

I use a short note with four parts. Name the project, summarise the request, record the promise made and assign the next decision. For the bakery it might read, “Website project WEB-026. Client needs a launch date before Monday’s event. Reception explained that Monday is the earliest estimate. Account lead to confirm availability by 10 am Monday.”

When the lead returns, ask them to find all commitments made in their absence. Agree who takes the project back and how the covering colleague learns that the handover is complete. Without that last step, two thoughtful employees can both send an answer and leave the customer wondering which promise to trust.

For a larger account, repeat the exercise for each source that creates a different assignment. A web enquiry may go to reception while a partner referral goes straight to a named project lead. Record the fallback for each route in the same field dictionary so a new colleague can find it without reading an entire automation.

<figure style="margin:28px 0"><picture><source media="(max-width: 640px)" srcset="/blog/img/inline/gohighlevel-crm-setup-key-takeaways-mobile.webp" width="800" height="960"><img src="/blog/img/inline/gohighlevel-crm-setup-key-takeaways.webp" alt="Three key takeaways for setting up a GoHighLevel CRM" title="GoHighLevel CRM setup, in three points" width="1200" height="675" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px"></picture><figcaption style="font-size:15px;margin-top:8px">The order and checks that stop leads slipping through.</figcaption></figure>

## Resources and tools

Use the [custom field reference](https://help.gohighlevel.com/support/solutions/articles/155000008031-how-to-use-custom-fields) while planning the objects and the [opportunity action guide](https://help.gohighlevel.com/support/solutions/articles/155000004752-workflow-action-create-opportunity) while checking the first sale. Once the team trusts those records, my [GoHighLevel dashboard walkthrough](/blog/gohighlevel-dashboard) shows how to check their dates and values.

## What are the most common GoHighLevel setup mistakes?

- **Building workflows first.** It's the exciting part, but without fields and stages in place it fails.
- **Inconsistent field names.** "Practice Name" in one place and "Clinic name" in another creates duplicate fields.
- **Forgetting a lead source.** One unconnected form means leads that never get a follow-up.
- **Skipping tests.** A form that looks fine can still write to the wrong field.
- **Trusting old configurations.** Verify anything you didn't build yourself.

## The bottom line

A GoHighLevel CRM is only as good as its foundations. Plan your fields, build in dependency order, connect every lead source, and verify each phase before the next. Keep a named owner for any enquiry that breaks the pattern.

If you need a hands-on build or repair, explore my [GoHighLevel CRM setup and automation service](/gohighlevel-expert) or [get in touch](/#contact).

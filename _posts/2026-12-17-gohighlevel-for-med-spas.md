---
title: "How to Set Up GoHighLevel for a Med Spa"
seo_title: "GoHighLevel for Med Spas: Setup Guide | Rashed Rahman"
description: "Set up GoHighLevel for a med spa: a consultation pipeline, service calendars, shared rooms, short booking forms and reminders, with a test for each step."
summary: "Set up med spa bookings in GoHighLevel. Test shared rooms, staff schedules and reminders."
slug: gohighlevel-for-med-spas
date: 2026-12-17T13:47:00+06:00
updated: 2026-12-21T13:45:00+06:00
category: "GHL for Industries"
keywords: [GoHighLevel for med spas, med spa CRM setup, GoHighLevel service calendars, med spa consultation booking]
linkedin: |
  In a med spa, two available practitioners can still mean only one bookable appointment if both need the same room.

  When I set up a GoHighLevel Service Calendar, I check which resources each service needs alongside the practitioner’s working hours.

  Here’s a simple way to test the setup. Suppose Anna and Jo are both free at 9 am and share one consultation room. Book Anna on a test calendar, then refresh the booking page in a second browser.

  Jo’s 9 am slot should disappear for consultations that need that room. If Jo also offers a service in a different room, check that it’s still available. That second check tells you whether the calendar is blocking more time than necessary.

  I also test a booking made by reception. The Customer Booked Appointment trigger covers self-bookings, so I check the Appointment Status workflow separately and confirm that the client receives just one confirmation.

  I’ve covered the calendar settings, forms and follow-up steps here.

  https://www.rashedrahman.com/blog/gohighlevel-for-med-spas
linkedin_tags: "#GoHighLevel #CRM #SmallBusiness"
static_title: "Build GoHighLevel Around the Med Spa Booking Journey"
static_points:
  - "Separate consultation and treatment calendars"
  - "Assign the right provider, room and equipment"
  - "Capture service interest before the booking"
  - "Automate confirmations, no-show and rebooking follow-up"
tldr:
  - "Use GoHighLevel as the med spa's marketing and booking CRM, while keeping clinical records in the appropriate clinical system."
  - "Build separate service calendars for consultations and treatments, with the correct staff, availability and required rooms or equipment."
  - "Use a short booking form to capture service interest, preferred location and contact details without collecting unnecessary clinical information."
  - "Use Customer Booked Appointment for self-bookings and Appointment Status for confirmed, cancelled, showed and no-show follow-up."
faq:
  - q: How do you set up GoHighLevel for a med spa?
    a: Build a pipeline for the commercial journey, separate Service Calendars for consultations and treatments with the right staff, rooms and equipment, a short booking form, and focused confirmation and reminder workflows. Test the full journey before sending traffic, and keep clinical records in the clinical system.
  - q: "Can GoHighLevel be used as a CRM for a med spa?"
    a: "Yes. GoHighLevel can manage enquiries, contact records, sales pipelines, consultation booking, reminders and marketing follow-up for a med spa. I would keep clinical charts and treatment records in the dedicated clinical system rather than treating a marketing CRM as a clinical record."
  - q: "Does GoHighLevel have a service calendar for med spas?"
    a: "Yes. HighLevel documents Service Calendars for med spas, including services, staff availability, rooms and equipment, grouped service menus and optional multiple-service booking. The exact options depend on the calendar setup and enabled features in the sub-account."
  - q: "Can a med spa prevent double-booking a treatment room in GoHighLevel?"
    a: "HighLevel's med spa Service Calendar guide describes assigning rooms and equipment to services. Check the resource or room availability in a test booking before publishing the menu, because the slot should only be offered when the required capacity is available."
  - q: "Should a med spa store patient or treatment details in GoHighLevel?"
    a: "Keep the marketing CRM limited to the information needed to manage enquiries and bookings, such as contact details, service interest and appointment status. Store clinical history, assessments and treatment notes in the system intended for clinical records, and confirm your own data-handling requirements with the appropriate professional."
---

**GoHighLevel can work well as the marketing and booking CRM for a med spa: it can capture enquiries, organise consultations, manage service calendars and automate follow-up.** The important part is to configure it around the difference between a consultation and a treatment, rather than forcing every appointment into one generic calendar. I would keep clinical records in the system designed for them and use GHL to manage the customer journey around those records.

I start with a receptionist answering a call. Can they see what the caller booked, which location owns the appointment and whether someone has already replied? Those questions determine the design below.

Here is how I would structure the setup.

## At a glance

| Step | What to build in GoHighLevel | Why it matters |
|---|---|---|
| 1 | A pipeline for the real sales journey | Shows the commercial status of each enquiry |
| 2 | Service Calendars for consultations and treatments | Matches providers, durations, rooms and equipment |
| 3 | A short booking form | Captures service interest without clinical detail |
| 4 | Confirmation and reminder workflows | Prevents message collisions |
| 5 | Pipeline stages linked to bookings | Keeps the calendar and pipeline in step |
| 6 | An end-to-end test | Catches errors before ads send traffic |

<figure style="margin:28px 0"><picture><source media="(max-width: 640px)" srcset="/blog/img/inline/gohighlevel-med-spa-setup-steps-mobile.webp" width="800" height="1028"><img src="/blog/img/inline/gohighlevel-med-spa-setup-steps.webp" alt="Six steps to set up GoHighLevel for a med spa, from pipeline to end-to-end test" title="Setting up GoHighLevel for a med spa" width="1200" height="675" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px"></picture><figcaption style="font-size:15px;margin-top:8px">Test the whole journey before ads send traffic.</figcaption></figure>

## What should GoHighLevel handle for a med spa?

Use GHL for website, social and advertising enquiries; contact details and lead source; consultation booking; reminders; front-desk tasks; and marketing follow-up. Keep medical history, clinical assessments and treatment notes in the dedicated system your practice uses for clinical records. The marketing team needs to know that a consultation was booked or a follow-up is due, not copy the clinical file into a marketing workflow.

<figure style="margin:28px 0"><picture><source media="(max-width: 640px)" srcset="/blog/img/inline/gohighlevel-med-spa-crm-vs-clinical-system-mobile.webp" width="800" height="920"><img src="/blog/img/inline/gohighlevel-med-spa-crm-vs-clinical-system.webp" alt="Comparison of what a med spa keeps in GoHighLevel versus its clinical system" title="What belongs in GoHighLevel and what doesn't" width="1200" height="600" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px"></picture><figcaption style="font-size:15px;margin-top:8px">Marketing needs to know a consultation was booked, not the clinical file.</figcaption></figure>

## 1. Build a pipeline around the med spa's real sales journey

A pipeline should show the current commercial status of an enquiry. It should not try to duplicate the appointment calendar or clinical workflow.

For a typical med spa, I would start with these stages:

| Pipeline stage | What it means |
|---|---|
| New enquiry | A new lead has arrived and needs a response. |
| Contacted | The front desk has made contact or started a conversation. |
| Consultation booked | A consultation appointment is in the calendar. |
| Consultation completed | The consultation took place and the next commercial step is known. |
| Follow-up required | The prospect needs a human follow-up or has asked for more time. |
| Treatment booked | The client has booked a treatment. |
| Rebooking due | A future marketing reminder or rebooking task is appropriate. |
| Closed / not proceeding | The enquiry is no longer active. |

Adapt the stages to your locations and service lines, but keep them easy for the front desk to understand. Useful fields include original lead source, preferred location, service category, preferred contact method and the team member responsible for follow-up. Avoid creating a field unless it helps staff make a decision, route a lead or report on performance.

## 2. Use Service Calendars for consultations and treatments

This is the most important med spa-specific part of the build. One generic calendar is too blunt when services use different providers, durations, rooms and equipment.

HighLevel's [MedSpa Service Calendar Setup Guide](https://help.gohighlevel.com/support/solutions/articles/155000002744-medspa-service-calendar-setup-guide) describes service calendars for treatments such as microneedling, laser therapy and injectables. It covers staff schedules, service groups, treatment rooms and equipment, and a Service Menu that can present multiple services through one booking page.

### Create service groups that make sense to clients

For example, a med spa might organise its menu into:

- Consultations
- Skin and facial treatments
- Laser services
- Injectables
- Follow-up visits

Use categories that match how clients browse, not your internal department chart.

### Create a separate service for each booking type

HighLevel's [How to Create Service Calendars](https://help.gohighlevel.com/support/solutions/articles/155000001159-how-to-create-service-calendars) explains how to configure a service calendar with service details, availability, forms and payments, notifications, and rooms or equipment.

Create separate booking types for consultations and treatments. They may need different durations, providers, rooms and equipment; separating them keeps availability meaningful.

### Assign the right people and resources

The med spa guide shows the staff setup under **Settings → My Staff → Add User**. Add each relevant team member, set their working availability and apply permissions appropriate to their role.

Assign staff and the required room or equipment to each service. HighLevel notes that missing staff, room or equipment availability can explain why no slots appear. Before publishing, test overlapping bookings and confirm the same limited room or device cannot be reserved twice.

A useful detail from HighLevel's [resources guide](https://help.gohighlevel.com/support/solutions/articles/155000003505-resources-in-services): resources should represent real capacity limits, such as rooms or machines, and their capacity must be configured correctly. Do not create artificial resources for every small item; model the things that genuinely constrain the schedule.

## 3. Make the booking form short and useful

Keep the booking form short. For an initial consultation, collect:

1. Name and contact details.
2. Preferred location.
3. Service category of interest.
4. Preferred contact method or availability.
5. Any booking or marketing consent wording approved by the business.

Do not turn a marketing form into a clinical questionnaire. Its job is to route the enquiry and organise the booking; the practice team handles clinical assessment through its normal process.

HighLevel documents how to connect custom forms to calendars in its [Adding Custom Forms to Calendars guide](https://help.gohighlevel.com/support/solutions/articles/48001076135-adding-custom-forms-to-calendars). For standard calendars, the verified path is **Calendars → Calendar Settings → Edit the calendar → Forms & Payment → Select Form → Save**. The guide also explains that form responses are saved to the contact record when the fields are mapped to custom fields.

For a Service Menu, the MedSpa guide includes a form selection as part of the menu setup. The exact screen can differ between calendar types, so follow the relevant service-calendar instructions rather than assuming every calendar uses the same form panel.

One warning: HighLevel says a custom form must be added individually to each standard calendar. Reusing a form does not attach it everywhere, so check each booking path.

## 4. Automate confirmations and reminders without creating message collisions

Once the calendars are correct, build two focused workflows rather than one large automation.

### Workflow A: customer books online

HighLevel's [Customer Booked Appointment trigger guide](https://help.gohighlevel.com/support/solutions/articles/155000002675-workflow-trigger-customer-booked-appointment) confirms that this trigger fires when a customer independently books through a booking link or online scheduling system. It can be filtered by a specific calendar or calendar group.

The verified path is **Automation → Workflows → Create a workflow → Add New Trigger → Customer Booked Appointment**. Filter by the consultation or treatment calendar, then send a confirmation, notify the responsible team member, schedule a reminder and create an internal task if a human check is needed.

Do not assume this trigger catches every appointment. HighLevel states that it only fires when the customer books independently through the online booking link. If a staff member books the appointment manually, this trigger does not activate. That distinction matters if your front desk regularly books on behalf of callers.

### Workflow B: appointment status changes

For attended, cancelled and no-show outcomes, use the [Appointment Status workflow trigger](https://help.gohighlevel.com/support/solutions/articles/155000002619-workflow-trigger-appointment-status). It supports filters such as appointment status and calendar, so you can build separate follow-up for a consultation that was attended versus one that was cancelled or missed.

The trigger is configured in **Automation → Workflows → Add New Trigger → Appointment Status**. Choose the relevant status and use the calendar filter to keep the automation specific.

A simple starting logic is: **Confirmed** → keep reminders active; **Showed** → update the pipeline and create the next agreed task; **Cancelled** → stop old reminders and offer a rebooking route; **No-show** → notify the front desk and create a personal follow-up task. Keep messages operational. Have the practice team approve any pre- or post-treatment instructions and decide which system should deliver them.

## 5. Connect the pipeline to the booking process

Let the calendar track the appointment and the pipeline track the commercial journey. A booked consultation should move the opportunity to **Consultation booked**; an attended consultation can move it to **Consultation completed** or **Follow-up required**. Do not mark someone **Treatment booked** just because they booked a consultation. Automate clear status changes, but leave commercial decisions to the team when a human needs to confirm the outcome.

## 6. Test the complete journey before sending traffic

Before connecting ads or replacing a booking link, test with a staff contact. Check that the enquiry creates the right contact, source and service interest; the correct menu appears; staff and room availability are accurate; the form saves; online and manual bookings follow the intended workflows; cancellations and no-shows stop old reminders; and the opportunity reaches the right stage. Repeat the test for each location and service group.

HighLevel's changelog on [blocked calendars and blocked-slot notes](https://ideas.gohighlevel.com/announcements/block-whole-calendars-add-a-note-and-use-blocked-slots-in-field-services), is worth checking if your team blocks time for closures or equipment maintenance. It describes calendar-wide blocking and notes on blocked slots in Calendars, Services and Rentals. Review the options in your own account before changing the live schedule.

## What should a med spa measure in GoHighLevel?

Review results by lead source and location: new enquiries, time to first human response, consultations booked, attendance and no-show rate, treatments booked after consultation, and rebooking tasks completed. Look at the gaps between stages. Many enquiries but few consultations may point to lead quality or follow-up; booked consultations with low attendance may point to reminders or the front-desk handover. Use the CRM to identify where a human follow-up is needed, not to send more generic messages.

For a broader foundation, my [GoHighLevel CRM setup checklist](/blog/gohighlevel-crm-setup-checklist) covers the underlying contact structure, fields, pipeline and forms. This med spa setup builds on that foundation with service-specific booking and appointment logic.

## How do I test room availability when two providers share one room?

Draw the actual morning schedule before you configure the service. I use an example location with two staff members, Anna and Jo, one shared consultation room and a separate reception area. Both team members work from 9 am to noon. The room is unavailable for maintenance between 10 and 10.30 am.

Each booking in this exercise occupies the room for half an hour, including any preparation time the business has decided to allow. Nobody can share the room. The example concerns calendar capacity only. The practice must set the appropriate duration, staffing and preparation requirements for its own services.

| Start time | Anna | Jo | Room | Bookings possible |
| --- | --- | --- | --- | --- |
| 9 am | Available | Available | Free | One |
| 9.30 am | Available | Available | Free | One |
| 10 am | Available | Available | Maintenance | None |
| 10.30 am | Available | Available | Free | One |
| 11 am | Away | Available | Free | One |
| 11.30 am | Available | Available | Free | One |

There are eleven available staff slots and only five usable room slots. The maximum for this timetable is five consultations. If the public page appears to offer Anna and Jo at the same time, that alone does not prove the calendar is wrong. The important test is whether the second option disappears once someone takes the only room.

### Try to reserve the same resource from two sessions

Use a test calendar with notifications restricted to the team. In one browser session, book Anna at 9 am. Refresh the booking page in a second session and try to book Jo at the same time for a service using the same room. Then check Jo’s availability at 9.30.

If both times disappear, inspect the duration and preparation time before changing room capacity. A booking occupying 45 minutes would legitimately overlap the second slot. Write down the start and end of the occupied interval for each test. This helps distinguish correct protection of the room from an accidental block.

Now create the opposite test. Choose a service that truly needs a different space and an available member of staff. It should remain bookable during the consultation. A resource assigned to every service can remove legitimate capacity as easily as a missing resource can create a collision.

[HighLevel’s resource guide](https://help.gohighlevel.com/support/solutions/articles/155000003505-resources-in-services) describes the distinction between quantity and capacity. I ask the manager to point to each physical resource on a floor plan. Two names for the same room should never become two independent pools of availability.

### Test a change after a booking exists

Move the 9 am appointment to 11.30 in your test environment. Inspect both times again. At the old time, check whether the room and staff member are available to another person. At the new time, check whether the room is protected and whether the confirmation shows the updated details.

The most useful evidence is a short record of what the client would have seen. Keep the booking reference, time of the change, expected time zone, previous time and new time. You should be able to check the result without putting any private client details into a shared project document.

## Which appointment changes need a separate test?

There is a meaningful difference between someone choosing a time online and someone agreeing a new time by phone. An online-only test can give the marketing team confidence while leaving the front desk with a manual gap.

The [Customer Booked Appointment documentation](https://help.gohighlevel.com/support/solutions/articles/155000002675-workflow-trigger-customer-booked-appointment) is explicit about another limit.

> It works only for regular appointments and does not support recurring appointments.

I would run the following checks in order. Expand a case to see the evidence I would ask the receptionist to collect. Each case uses an invented booking and a team-controlled contact address.

<div class="rrguide" style="margin:24px 0;padding:20px;background:#eff8f1;border:1px solid #96bba9;border-radius:16px;color:#143c2b">
<b>Front desk booking rehearsal</b>
<details style="border-bottom:1px solid #94b3a3;padding:10px 0;color:#143c2b"><summary style="cursor:pointer;font-weight:650;color:#123e2b;padding:6px 0">1. A caller asks reception to make the first booking</summary><div style="padding:10px 0">Have a staff member enter the appointment without using the public link. Confirm which event the account recorded. Look for one confirmation, the right location and a visible next action. If nothing happened, inspect the status route before adding another general reminder.</div></details>
<details style="border-bottom:1px solid #94b3a3;padding:10px 0;color:#143c2b"><summary style="cursor:pointer;font-weight:650;color:#123e2b;padding:6px 0">2. The client moves from Friday to Monday</summary><div style="padding:10px 0">Record both dates. Check the old slot, the new slot and any messages still due. Run the test beyond the original reminder time. Passing this check means the Friday invitation stays silent and Monday’s information is correct.</div></details>
<details style="border-bottom:1px solid #94b3a3;padding:10px 0;color:#143c2b"><summary style="cursor:pointer;font-weight:650;color:#123e2b;padding:6px 0">3. A person cancels without choosing another date</summary><div style="padding:10px 0">Confirm that the original reminders have stopped. Assign one person to decide whether any further contact is appropriate. Keep the cancellation separate from a missed appointment in your report.</div></details>
<details style="border-bottom:1px solid #94b3a3;padding:10px 0;color:#143c2b"><summary style="cursor:pointer;font-weight:650;color:#123e2b;padding:6px 0">4. The person already has a future booking</summary><div style="padding:10px 0">Create two distinct test appointments. Cancel one and verify that the other remains visible with the correct reminders. A contact-wide removal can affect more work than the single booking the caller wanted to change.</div></details>
<details style="border-bottom:1px solid #94b3a3;padding:10px 0;color:#143c2b"><summary style="cursor:pointer;font-weight:650;color:#123e2b;padding:6px 0">5. A second location receives the enquiry</summary><div style="padding:10px 0">Choose the second site from the actual public page. Follow the address, time zone, phone number, reply destination and assignment through each message. Check that the first location receives no task unless it genuinely provides central reception.</div></details>
</div>

## What should a med spa confirmation and reminder include?

I draft the shortest message that helps someone take the next step. In a shared household, a phone notification might be visible to another person. Keep the wording neutral and have the practice approve the channel, recipient, wording and timing before activating any message.

### Enquiry acknowledgement

> Thanks for getting in touch with our reception team. We’ve received your request. We’ll contact you to arrange a suitable time. If you already have an appointment, please contact reception before making another booking.

That wording avoids suggesting that a form submission has reserved a slot. If the website already gave someone a confirmed time, remove the invitation to arrange one. Keep a separate version for that route and test it from the website confirmation page onward.

### Confirmed appointment

> Your appointment is confirmed for Tuesday at 2 pm at our Riverside location. If you need to change the time, please contact reception using the details in your booking confirmation.

Riverside and the time are placeholders for this example. Send a test to the receptionist and ask them to find the change instructions on a phone. If the confirmation itself is the only message, include the approved contact route directly so the person can act without searching for another email.

### Change of time

> We’ve moved your appointment to Thursday at 11 am at Riverside. This replaces the Tuesday appointment. Please contact reception if the new details look wrong.

I include the old day because it answers the immediate question, “Do I still have both appointments?” I avoid extra detail about the purpose of the visit. If somebody replies with information the marketing team should not handle, use the practice’s approved private process.

## How do you calculate attendance without counting the same booking twice?

Imagine a weekly report with 30 appointments originally scheduled. Five were moved to a later week and three were cancelled without a replacement. That leaves 22 appointments due to take place this week. Of those, 18 were attended, two were recorded as missed and two are still awaiting a status update.

I would report **18 attended out of 22 due**, or 81.8% so far, with two unresolved. Looking only at the 20 known outcomes gives 90%. Both calculations use the same fictional register. The difference comes from excluding the two unfinished records. I would put the unfinished count beside the rate until reception closes the gap.

A rescheduled appointment belongs in the future week when it becomes due. Preserve a link to the earlier booking in your reconciliation notes so the same person does not look like two new enquiries. If a manager wants to understand workload, count the rescheduling call separately as an administrative task.

### Separate an advertising problem from an availability problem

Suppose a campaign attracts enquiries on Saturday evening but the next public consultation is several weeks away. Before rewriting the campaign, check the first available slot for each location and service. Compare that with what reception can actually offer and with the promise on the landing page.

If reception can see suitable times but the public page cannot, inspect the resource and staff rules. If both calendars agree that the next appointment is weeks away, discuss capacity and advertising expectations with the manager. Spending more to create an even longer queue could make the original problem harder to solve.

### Give the reception lead a daily exception list

At opening, review appointments that were moved overnight and enquiries without an owner. At midday, inspect any booking with more than one confirmation. At close, ask the team to resolve appointments that have passed without an outcome. Keep the list short enough for one person to work through during a normal shift.

I would pilot the process at one location for a complete booking cycle before copying it elsewhere. Keep a note of which settings are common and which belong to the individual site. A location name in the message is easy to change. A shared room or a provider who travels between sites needs a fresh availability test.

<figure style="margin:28px 0"><picture><source media="(max-width: 640px)" srcset="/blog/img/inline/gohighlevel-med-spa-key-takeaways-mobile.webp" width="800" height="846"><img src="/blog/img/inline/gohighlevel-med-spa-key-takeaways.webp" alt="Four key takeaways for setting up GoHighLevel for a med spa" title="GoHighLevel for med spas, in four points" width="1200" height="675" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px"></picture><figcaption style="font-size:15px;margin-top:8px">Keep clinical records in the clinical system.</figcaption></figure>

## Resources and tools

Keep the [med spa calendar guide](https://help.gohighlevel.com/support/solutions/articles/155000002744-medspa-service-calendar-setup-guide) beside the physical room plan. Use [Appointment Status](https://help.gohighlevel.com/support/solutions/articles/155000002619-workflow-trigger-appointment-status) for the event review and my [workflow exit tests](/blog/stop-gohighlevel-workflow-when-lead-replies) if an old reminder survives a change.

## The bottom line

GoHighLevel can give a med spa a clearer system for enquiries, consultations, service bookings and marketing follow-up. The strongest setup separates consultation and treatment calendars, assigns real staff and room capacity, keeps forms short, and uses different workflows for online bookings and appointment status changes. Keep clinical records in the right system, test every booking route and measure the full journey from enquiry to attended consultation.

If you want help setting up or fixing the CRM and booking journey, explore my [GoHighLevel CRM setup and automation service](/gohighlevel-expert) or [get in touch](/#contact).

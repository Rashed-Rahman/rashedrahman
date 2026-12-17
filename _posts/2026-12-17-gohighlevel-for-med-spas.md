---
title: "How to Set Up GoHighLevel for a Med Spa"
seo_title: "GoHighLevel for Med Spas: Setup Guide | Rashed Rahman"
description: "Set up GoHighLevel for a med spa with service calendars, consultation forms, lead pipelines and follow-up workflows that keep bookings organised."
slug: gohighlevel-for-med-spas
date: 2026-12-17T13:47:00+06:00
updated: 2026-12-17T18:23:00+06:00
category: "GHL for Industries"
keywords: [GoHighLevel for med spas, med spa CRM setup, GoHighLevel service calendars, med spa consultation booking, med spa lead follow-up]
linkedin: |
  A med spa does not need another generic CRM pipeline. It needs a booking journey that matches how consultations and treatments actually happen.

  I would build GoHighLevel around three separate jobs: capture the enquiry, organise the appointment, and make the next step obvious for the front desk.

  → Use a pipeline that tracks enquiry, consultation, treatment booking and rebooking separately.
  → Use Service Calendars for provider availability, treatment rooms and equipment—not one catch-all calendar.
  → Attach a short booking form to collect service interest and preferred location before the appointment.
  → Use Customer Booked Appointment for online bookings, then Appointment Status for attended, cancelled and no-show follow-up.

  One important boundary: keep clinical notes and treatment records in the system designed for them. Use GHL for marketing, lead handling and the booking journey, not as a substitute for clinical software.

  If you run a med spa, where does the process usually break: first response, consultation booking or getting the client back?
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
  - q: "Can GoHighLevel be used as a CRM for a med spa?"
    a: "Yes. GoHighLevel can manage enquiries, contact records, sales pipelines, consultation booking, reminders and marketing follow-up for a med spa. I would keep clinical charts and treatment records in the dedicated clinical system rather than treating a marketing CRM as a clinical record."
  - q: "Does GoHighLevel have a service calendar for med spas?"
    a: "Yes. HighLevel documents Service Calendars for med spas, including services, staff availability, rooms and equipment, grouped service menus and optional multiple-service booking. The exact options depend on the calendar setup and enabled features in the sub-account."
  - q: "Can a med spa prevent double-booking a treatment room in GoHighLevel?"
    a: "HighLevel's med spa Service Calendar guide describes assigning rooms and equipment to services. Check the resource or room availability in a test booking before publishing the menu, because the slot should only be offered when the required capacity is available."
  - q: "How do I send appointment reminders in GoHighLevel?"
    a: "Create a workflow with the Customer Booked Appointment trigger, filter it to the relevant consultation or treatment calendar, then add confirmation and reminder messages. Use Appointment Status for later actions such as attended, cancelled or no-show follow-up."
  - q: "Should a med spa store patient or treatment details in GoHighLevel?"
    a: "Keep the marketing CRM limited to the information needed to manage enquiries and bookings, such as contact details, service interest and appointment status. Store clinical history, assessments and treatment notes in the system intended for clinical records, and confirm your own data-handling requirements with the appropriate professional."
---

GoHighLevel can work well as the marketing and booking CRM for a med spa: it can capture enquiries, organise consultations, manage service calendars and automate follow-up. The important part is to configure it around the difference between a consultation and a treatment, rather than forcing every appointment into one generic calendar. I would keep clinical records in the system designed for them and use GHL to manage the customer journey around those records.

I see the same design mistake in many CRM builds: the software is configured around its default features, not the way the business actually sells and delivers its services. For a med spa, that can mean a consultation blocks a treatment room, a treatment is booked with the wrong provider, or a lead receives a generic sales message after they have already booked.

Here is how I would structure the setup.

## What should GoHighLevel handle for a med spa?

Use GHL for website, social and advertising enquiries; contact details and lead source; consultation booking; reminders; front-desk tasks; and marketing follow-up. Keep medical history, clinical assessments and treatment notes in the dedicated system your practice uses for clinical records. The marketing team needs to know that a consultation was booked or a follow-up is due—not copy the clinical file into a marketing workflow.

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

HighLevel's changelog on [blocked calendars and blocked-slot notes](https://ideas.gohighlevel.com/announcements/block-whole-calendars-add-a-note-and-use-blocked-slots-in-field-services), published on 16 December 2026, is worth checking if your team blocks time for closures or equipment maintenance. It describes calendar-wide blocking and notes on blocked slots in Calendars, Services and Rentals. Review the options in your own account before changing the live schedule.

## What should a med spa measure in GoHighLevel?

Review results by lead source and location: new enquiries, time to first human response, consultations booked, attendance and no-show rate, treatments booked after consultation, and rebooking tasks completed. Look at the gaps between stages. Many enquiries but few consultations may point to lead quality or follow-up; booked consultations with low attendance may point to reminders or the front-desk handover. Use the CRM to identify where a human follow-up is needed, not to send more generic messages.

For a broader foundation, my [GoHighLevel CRM setup checklist](/blog/gohighlevel-crm-setup-checklist) covers the underlying contact structure, fields, pipeline and forms. This med spa setup builds on that foundation with service-specific booking and appointment logic.

## The bottom line

GoHighLevel can give a med spa a clearer system for enquiries, consultations, service bookings and marketing follow-up. The strongest setup separates consultation and treatment calendars, assigns real staff and room capacity, keeps forms short, and uses different workflows for online bookings and appointment status changes. Keep clinical records in the right system, test every booking route and measure the full journey from enquiry to attended consultation.

If you want help setting up or fixing the CRM and booking journey, explore my [GoHighLevel CRM setup and automation service](/gohighlevel-expert) or [get in touch](/#contact).
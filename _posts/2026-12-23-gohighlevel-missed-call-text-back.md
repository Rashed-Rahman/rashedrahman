---
title: "GoHighLevel Missed Call Text Back: Setup, Workflow and Fixes"
seo_title: "GoHighLevel Missed Call Text Back Setup | Rashed Rahman"
description: "Turn on missed call text back in GoHighLevel, choose between the built-in setting and a workflow, and fix texts that never send. Includes costs and messages."
summary: "Set up GoHighLevel missed call text back, compare SMS options and fix messages that fail to send."
slug: gohighlevel-missed-call-text-back
date: 2026-12-23T14:55:00+06:00
category: "GHL Lead Generation"
cover_title: "GoHighLevel missed call text back"
keywords: [gohighlevel missed call text back, missed call text back gohighlevel, gohighlevel missed call text back pricing, gohighlevel call details trigger]
seo_research:
  provider: "Semrush Keyword Overview (free account)"
  market: "United States"
  language: "English"
  checked: 2026-12-23
  primary_keyword: "gohighlevel missed call text back"
  monthly_search_volume: "40"
  keyword_difficulty: "2 / 100"
  search_intent: "informational"
  candidates_reviewed: ["gohighlevel missed call text back (40, KD 2)", "missed call text back gohighlevel (20, KD n/a)", "gohighlevel missed call text back pricing 2026 (10, KD n/a)", "gohighlevel funnel builder (50, KD 30)", "gohighlevel conversation ai (30, KD 24)", "gohighlevel round robin (0)", "gohighlevel facebook lead ads (n/a)", "gohighlevel facebook lead ads integration (0)", "gohighlevel google lead form integration (bulk row hidden on free plan)", "gohighlevel landing page (not returned: free plan limit)", "gohighlevel utm tracking (bulk row hidden on free plan)", "gohighlevel chat widget (bulk row hidden on free plan)"]
linkedin: |
  Missed call text back in GoHighLevel usually fails for one quiet reason: the system thinks the call was answered.

  If your HighLevel number forwards to a mobile and that mobile's voicemail picks up, the call can be logged as connected. No missed call, so no text. HighLevel's fix is Call Connect, a whisper prompt that asks whoever picks up to press a key. A voicemail box can't press a key, so the call stays missed and the text goes out.

  Three other settings decide most of the behaviour. The incoming call timeout sets how long the phone rings before the call counts as missed; HighLevel suggests 10 to 20 seconds. The built-in setting texts on every missed call, so a caller who rings three times gets three texts unless you use a workflow instead. And the text may come from a different number than the one they dialled, because HighLevel falls back to an eligible SMS number when the called number can't send.

  Before launch, ring your own number from a phone that isn't in the CRM, let it go to voicemail, and check the conversation tab. Then do it twice in a row and once after hours.

  Full setup, workflow, templates and cost calculator: https://www.rashedrahman.com/blog/gohighlevel-missed-call-text-back
static_title: "Why GoHighLevel missed call text back doesn't send"
static_points:
  - "Voicemail answered the call: turn on Call Connect"
  - "Timeout too long: try 10 to 20 seconds"
  - "No SMS-ready number: finish A2P or toll-free"
  - "Built-in and workflow both on: pick one"
tldr:
  - "Turn on missed call text back in Settings, Phone System, Voice, Voicemail & Missed Call Text Back, then set a 10 to 20 second incoming call timeout and send yourself a test."
  - "If calls forward to a mobile, turn on Call Connect so a voicemail pickup isn't logged as an answered call."
  - "Use the built-in setting for a simple reply; switch to a Call Details workflow when you need one text per caller, after-hours wording, tasks or owner alerts. Never run both."
  - "Keep the message to one 160-character SMS segment with no emoji or curly quotes, and make sure a number in the sub-account is registered for SMS."
faq:
  - q: "How do I set up missed call text back in GoHighLevel?"
    a: "Open Settings in the sub-account, then Phone System, Voice, Voicemail & Missed Call Text Back, and click Missed Call Text Back. Tick Enable Missed Call Text Back, click Customize, write the message, send a test to your own phone and save. Set the incoming call timeout to 10 to 20 seconds."
  - q: "Why is my GoHighLevel missed call text back not sending?"
    a: "The usual causes are a forwarded call answered by a mobile voicemail and logged as connected, no number in the sub-account registered for SMS, the contact being on Do Not Disturb, or the feature switched off after a workflow was built. Turn on Call Connect, check A2P 10DLC or toll-free verification, and read the failure reason in the contact's conversation."
  - q: "Does GoHighLevel send a text for every missed call?"
    a: "Yes. The built-in setting sends a text for each missed call, even when the same person rings several times in a few minutes. To send one text per caller, turn the setting off and use a Call Details workflow with a wait step or tags."
  - q: "Which number does missed call text back send from?"
    a: "HighLevel uses the number the person called if it can send SMS. If not, it tries a number that has messaged the contact successfully before, then your default outbound number, then any other eligible number in the sub-account. That is why number pools and tracking numbers sometimes reply from a different number."
  - q: "How much does missed call text back cost in GoHighLevel?"
    a: "There is no separate fee for the feature. Each text is billed as normal SMS usage: HighLevel's US phone system lists $0.00747 per outbound segment, plus carrier fees, and US local numbers need A2P 10DLC registration, which has one-time and monthly campaign fees."
---

**To set up missed call text back in GoHighLevel, open Settings, Phone System, Voice, Voicemail & Missed Call Text Back, tick Enable Missed Call Text Back, write your message and set a 10 to 20 second ring timeout.** That covers the basic reply. Most setups that fail do so because a forwarded call was logged as answered, no number could send SMS, or both the setting and a workflow were switched on.

This guide is for business owners and agencies who run GoHighLevel (GHL) on a HighLevel phone number and want every missed caller to get a useful text. By the end you'll know which of HighLevel's three missed-call options to use, how to build each one, what to write, what it costs per message, and how to test and fix it before a real customer rings.

## At a glance

| Option | Where you set it | Best for | Main limit |
|---|---|---|---|
| Built-in Missed Call Text Back | Settings › Phone System › Voice › Voicemail & Missed Call Text Back | One simple SMS reply, set up in minutes | Texts on every missed call; one message for day and night |
| Call Details workflow | Automation › Workflows, trigger Call Details | One text per caller, after-hours wording, tasks, owner alerts, pipeline updates | Takes longer to build and test; you must turn the built-in setting off |
| Missed Call WhatsApp Back | Same settings page, WhatsApp toggle | Markets where customers use WhatsApp more than SMS | Contact must be on WhatsApp; you need WhatsApp consent |
| Prerequisites for any SMS option | Phone System numbers and Trust Center | Making texts deliver | Local numbers need A2P 10DLC; toll-free numbers need verification |

## What is missed call text back in GoHighLevel?

**Missed call text back in GoHighLevel is a phone system feature that automatically sends an SMS to anyone whose inbound call to your HighLevel number goes unanswered.** HighLevel's [setup article](https://help.gohighlevel.com/support/solutions/articles/48001239140-where-and-how-to-configure-the-missed-call-text-back-feature) describes it as a way to acknowledge every inbound call, including after hours.

It works only on calls that reach a HighLevel number, whether that number rings in the HighLevel app, on a desk phone or forwards to someone's mobile. It doesn't see calls to a personal mobile or to a separate phone system that HighLevel isn't connected to. Some teams use third-party apps and webhooks to catch those calls, but that's a different build with its own limits.

A call counts as missed when nobody answers before the incoming call timeout ends. Answered calls never trigger a text. The feature respects Do Not Disturb, and every message counts towards your phone messaging usage, according to the same article.

The point of the feature is simple. Someone who rang you wanted something now. A text within seconds tells them the call was noticed and gives them an easy way to carry on without ringing again.

## Why should you text a missed caller instead of calling back?

**Texting a missed caller works better than relying on a callback because most people no longer answer calls from numbers they don't recognise.** A callback from a business number the person hasn't saved often goes unanswered, while a text sits in their messages until they're ready.

Pew Research Center put it bluntly in 2020: "Americans just aren't picking up the phone much anymore." Its [survey of 10,211 US adults](https://www.pewresearch.org/short-reads/2020/12/14/most-americans-dont-answer-cellphone-calls-from-unknown-numbers/), run from 13 to 19 July 2020, asked what people generally do when an unknown number calls their mobile.

<figure style="margin:28px 0;padding:20px;border:1px solid #abc7ba;border-radius:18px;background:#f0faf4;color:#113929">
<figcaption><strong style="color:#113929">What do US adults do when an unknown number calls their mobile?</strong><br>Share of US adults, July 2020 (n = 10,211)</figcaption>
<div style="margin:20px 0 7px">Generally answer · <b>19%</b></div>
<div style="background:#d8e7df;border-radius:6px"><div style="background:#116445;width:19%;height:22px;border-radius:6px"></div></div>
<div style="margin:16px 0 7px">Don't answer, but check voicemail · <b>67%</b></div>
<div style="background:#d8e7df;border-radius:6px"><div style="background:#99501b;width:67%;height:22px;border-radius:6px"></div></div>
<div style="margin:16px 0 7px">Don't answer, and generally ignore voicemail · <b>14%</b></div>
<div style="background:#d8e7df;border-radius:6px"><div style="background:#7a3412;width:14%;height:22px;border-radius:6px"></div></div>
<div style="display:flex;justify-content:space-between;font-size:14px;margin:6px 0 18px"><span>0%</span><span>Share of US adults</span><span>100%</span></div>
<small>Source: Colleen McClain, <a style="color:#115439;text-decoration:underline" href="https://www.pewresearch.org/short-reads/2020/12/14/most-americans-dont-answer-cellphone-calls-from-unknown-numbers/">"Most Americans don't answer cellphone calls from unknown numbers"</a>, Pew Research Center, 14 December 2020. Web survey of the American Trends Panel, 13 to 19 July 2020, weighted to represent US adults.</small>
</figure>

Only 19% said they generally answer. Two-thirds don't answer but check voicemail, and 14% ignore both. The same survey found that 91% think people often or sometimes pretend to be someone else to steal personal information, which helps explain the caution.

Read these numbers for what they are. The survey is from 2020, from the US, and it measured what people say they do with unknown numbers, not how they treat a business they just rang. Someone who called you a minute ago may well answer your callback. The useful point is narrower: a callback alone is a weak follow-up, and a text gives the caller a second, low-effort way to reach you. I keep the callback in the plan too. The text just makes sure the first reply doesn't depend on someone picking up.

Speed matters for the same reason it does with web forms. I covered the research on lead response times in my guide to [GoHighLevel lead nurturing workflows](/blog/gohighlevel-lead-nurturing-workflow). A missed call is a lead with an even shorter fuse, because the caller can simply ring the next business on the list.

## What do you need before turning on missed call text back?

**Before turning on missed call text back, you need a HighLevel phone number that can receive calls, at least one number registered to send SMS, and accurate call status tracking.** Skipping any of these is the main reason the feature looks switched on but never sends.

Work through this list first:

- **A HighLevel number for inbound calls.** The number customers ring must be on HighLevel's phone system (LC Phone or a connected Twilio account), so HighLevel can see the call and its outcome.
- **A number that can send SMS.** HighLevel's article says local numbers need [A2P 10DLC registration](https://help.gohighlevel.com/support/solutions/articles/155000005200) and toll-free numbers need toll-free verification. If no eligible number exists, the failed attempt shows in the contact's conversation with a reason.
- **Call Connect, if calls forward to a mobile or another phone.** [Call Connect](https://help.gohighlevel.com/support/solutions/articles/48001181825-using-call-connect-to-ensure-accurate-call-status-tracking) plays a whisper message to whoever picks up and asks them to press a key before the caller is connected. Without it, a mobile's voicemail can pick up and the call can be recorded as answered.
- **A default outbound number.** HighLevel uses it as one of the fallbacks when the dialled number can't send SMS.
- **A clear owner for replies.** Decide who reads and answers the replies in Conversations, and when.

Call Connect deserves the most attention. HighLevel's [phone number settings guide](https://help.gohighlevel.com/support/solutions/articles/48001229976-phone-number-settings-explained) lists missed-call text back as one of the reasons to turn it on. The logic is simple: a voicemail box can't press a key, so with Call Connect on, a call that ends in voicemail stays unanswered and the text goes out. The [Call Details trigger article](https://help.gohighlevel.com/support/solutions/articles/48001212511) makes the same point from the other side: a call marked completed doesn't necessarily mean a human connected.

<figure style="margin:28px 0"><picture><source media="(max-width: 640px)" srcset="/blog/img/inline/gohighlevel-missed-call-text-back-setup-steps-mobile.webp" width="800" height="822"><img src="/blog/img/inline/gohighlevel-missed-call-text-back-setup-steps.webp" alt="Five steps to set up missed call text back in GoHighLevel" title="Setting up missed call text back in GoHighLevel" width="1200" height="675" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px"></picture><figcaption style="font-size:15px;margin-top:8px">Settings, Phone System, Voice, Voicemail &amp; Missed Call Text Back.</figcaption></figure>

## How do you set up missed call text back in GoHighLevel?

**To set up missed call text back in GoHighLevel, enable it in the sub-account's phone system settings, customise the message, set the ring timeout and send a test.** The steps below follow HighLevel's [current help article](https://help.gohighlevel.com/support/solutions/articles/48001239140-where-and-how-to-configure-the-missed-call-text-back-feature), last updated in September 2026. Older blog posts send you to Business Profile or Phone Numbers; the setting has moved.

### Step 1: Open the voice settings

In the sub-account, click **Settings** at the bottom of the left menu. Choose **Phone System**, then **Voice** in the top navigation. Open **Voicemail & Missed Call Text Back**, and click **Missed Call Text Back** in the side panel.

### Step 2: Set the incoming call timeout

In the voicemail settings in the same area, use the slider to set how long the phone rings before the call counts as missed. HighLevel recommends 10 to 20 seconds.

This one slider controls when your text goes out. A long timeout delays the text and gives a forwarded mobile's voicemail more time to pick up first. A short one can cut off a colleague who was about to answer. I start at 15 seconds for a small team and adjust after a week of real calls.

You can also upload your own voicemail greeting as an MP3 or WAV file here. It replaces the carrier's generic greeting, which is worth doing anyway. If your greeting says "we'll text you in a moment", the caller isn't surprised when the message arrives.

### Step 3: Enable and customise the message

Tick **Enable Missed Call Text Back**, then click **Customize**. Type your message in the **Enter message** field. You can insert custom values with the tag icon, but HighLevel notes that contact fields such as the first name only fill in if the system already recognises the caller from a previous interaction. For a first-time caller, the name comes out blank. Write a message that reads well with no name in it, or leave the name out.

### Step 4: Send a test and save

Use the test field under the editor to send the message to your own mobile. Check how it looks, how long it is and which number it comes from. Then click **Save**.

### Step 5: Ring the number for real

The test message checks the wording, not the call flow. Ring the business number from a phone that isn't in the CRM, let it ring out, and confirm the text arrives. Then open the contact in Conversations and check that the call and the text are both logged. I cover a full test plan further down.

## Which number does GoHighLevel send the text from?

**GoHighLevel sends the missed call text from the number the person dialled if that number can send SMS, and otherwise falls back through a fixed order of eligible numbers.** HighLevel added this fallback recently, so that a text that would have failed goes out from another number instead.

The order, from HighLevel's [setup article](https://help.gohighlevel.com/support/solutions/articles/48001239140-where-and-how-to-configure-the-missed-call-text-back-feature):

1. The number the customer called, if it can send SMS.
2. A number that has previously messaged this contact successfully.
3. Your default outbound number.
4. Any other eligible messaging number in the sub-account.

You don't switch this on; it applies automatically. It does mean the reply can come from a different number than the one the caller rang. HighLevel says this happens most often with number pools, call tracking numbers and toll-free numbers that haven't been verified.

That has two practical effects. First, say who you are in the opening words of the text, because the caller may not recognise the number. Second, if you use tracking numbers for ads, check your reporting. The call belongs to the tracking number, but the conversation may continue on your main number. That's fine, as long as you attribute the lead by the call, not by the number that sent the text.

<figure style="margin:28px 0"><picture><source media="(max-width: 640px)" srcset="/blog/img/inline/gohighlevel-missed-call-setting-vs-workflow-mobile.webp" width="800" height="920"><img src="/blog/img/inline/gohighlevel-missed-call-setting-vs-workflow.webp" alt="Comparison of the built-in missed call text back setting and a Call Details workflow in GoHighLevel" title="Built-in setting or Call Details workflow?" width="1200" height="600" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px"></picture><figcaption style="font-size:15px;margin-top:8px">Never run both, or callers get two texts.</figcaption></figure>

## Should you use the built-in setting or a workflow?

**Use the built-in setting when one standard reply is enough, and use a Call Details workflow when you need control over repeat callers, timing, tasks or routing.** Don't run both: if the setting and a workflow both react to the same missed call, the caller gets two texts.

HighLevel's article says the built-in feature sends a text for every missed call, even when someone rings several times in a short window. To limit that, it suggests customising the missed-call workflow recipe, for example with a wait of about 20 minutes or with tags such as "1st call" and "2nd call". Several agency help desks describe the same recipe as "Auto Missed Call Text Back" and add the same warning: switch the built-in setting off when you move to the workflow.

| Need | Built-in setting | Call Details workflow |
|---|---|---|
| Send one standard SMS after a missed call | Yes | Yes |
| Send only one text when the same person rings three times | No, it texts every time | Yes, with a wait step, tags or re-entry rules |
| Different message at night or at weekends | No, one message | Yes, with an if/else branch on time |
| Create a callback task or alert the owner | No | Yes |
| Create or move an opportunity in a pipeline | No | Yes |
| Treat voicemail differently from no-answer | No | Yes, filter by call status |
| Limit to one number, such as the sales line | Applies to the sub-account's numbers | Yes, In Phone Number filter |
| Limit to a campaign's tracking pool | No | Yes, In Number Pool filter |
| Setup time | Minutes | An hour or two, including tests |

My rule of thumb: a solo trade or a one-location clinic can start with the built-in setting the same day. Anyone with staff answering calls, ads running to tracking numbers, or a pipeline they report on should build the workflow, because the task and the alert matter as much as the text.

## How do you build a missed call text back workflow in GoHighLevel?

**To build a missed call text back workflow, create a workflow with the Call Details trigger, filter for incoming calls with a missed status, send the SMS, then add a task, an owner alert and a pipeline update.** Turn off the built-in setting before you publish, so callers don't get two texts.

The [Call Details trigger](https://help.gohighlevel.com/support/solutions/articles/48001212511) enrols a contact when a call log matches every filter you set. Its filters are Call Direction, Call Status, In Number Pool, Custom Disposition and In Phone Number. You can select several call statuses in one filter. HighLevel's own missed-call example uses Direction set to Incoming and Status set to busy or no-answer.

Here is the workflow I'd build for a local service business.

### Step 1: Create the workflow and trigger

Go to **Automation › Workflows**, create a workflow from scratch (or from the missed-call recipe) and name it clearly, for example "Missed call – text back". Add the **Call Details** trigger. Set **Call Direction** to Incoming and **Call Status** to no-answer, busy and voicemail. Add **In Phone Number** if only some of your numbers should trigger it.

Include voicemail only if you want callers who left a message to get the same text. Some businesses prefer a different reply for them: "Thanks for your message, we'll call you back today."

### Step 2: Stop duplicate texts from repeat callers

A contact can't re-enter a workflow while still active in it, and whether they can re-enter after finishing depends on the **Allow Re-entry** setting. Use that to your advantage. Put a **Wait** of about 20 minutes near the end of the workflow, after the SMS. While the contact is waiting, a second missed call can't start a second run, so they get one text, not three. Leave Allow Re-entry on, so the same person still gets a text if they ring again tomorrow.

If you want to see repeat callers, add a tag on each run ("missed call 1", then an if/else that checks for it and adds "missed call 2"), as HighLevel's article suggests.

### Step 3: Branch on business hours

Add an **If/Else** step that checks the time. HighLevel's [If/Else upgrade notes](https://help.gohighlevel.com/support/solutions/articles/155000003975) describe a Date - Time condition with Current Hour and Time of the Day options; add a day-of-week check too if you close at weekends. In hours, send a message promising a call back shortly. Out of hours, send your opening times and a booking link. Keep both messages to one SMS segment (see the calculator below).

### Step 4: Send the SMS

Add a **Send SMS** action with the message for each branch. Start with who you are, because the text may come from a different number than the one they dialled.

### Step 5: Give a person the next step

Add an **internal notification** to the owner or the team's channel with the caller's number and the time. In hours, add a **task** to call back within your target time. Without this step, the text goes out and nobody follows up.

### Step 6: Update the pipeline

If the caller isn't in your pipeline yet, **create an opportunity** in your first stage, with the lead source set to "Phone – missed call". If they're an existing opportunity, leave the stage alone and just add a note. This makes missed calls visible in reporting.

### Step 7: Stop the follow-up when they reply

If you add more messages after the first text, turn on **Stop on Response** so the sequence ends when they reply. I explain the options for ending a workflow in [how to stop a GoHighLevel workflow when a lead replies, books or pays](/blog/stop-gohighlevel-workflow-when-lead-replies). For most businesses, one text plus a callback task is enough; a missed caller wanted a conversation, not a sequence.

### Workflow map

| Step | Action | Setting to check |
|---|---|---|
| Trigger | Call Details | Incoming; no-answer, busy, voicemail; In Phone Number if needed |
| 1 | If/Else on time (Date - Time condition) | Your opening hours, days and timezone |
| 2a | Send SMS (in hours) | One segment; business name first |
| 2b | Send SMS (out of hours) | Opening times and booking link |
| 3 | Internal notification | Right person, with caller number |
| 4 | Create task (in hours) | Due within your callback target |
| 5 | Create or update opportunity | Lead source "Phone – missed call" |
| 6 | Wait 20 minutes | Blocks duplicate runs while active |
| Settings | Allow Re-entry on; built-in setting off | No double texts |

Before you publish, remember that drafts don't process live calls. The workflow only runs once it's published.

## What should a missed call text back message say?

**A missed call text back message should say who you are, acknowledge the missed call and give one easy next step, in under 160 characters.** It doesn't need to sell. The caller already wants to talk to you.

Templates I use as a starting point. Replace the business name and link with your own, and keep them free of emoji and curly quotes so each stays in one SMS segment.

| Situation | Template | Characters |
|---|---|---|
| In hours | Hi, it's Northside Plumbing. Sorry we missed your call. We'll ring you back shortly, or reply here with what you need. | 118 |
| Out of hours | Hi, it's Northside Plumbing. We're closed now and open 8am-6pm Mon-Sat. Reply with what you need and we'll call you first thing. | 128 |
| Booking-led (clinic, salon) | Hi, it's Bright Smile Dental. Sorry we missed you! Reply here, or book a time online: brightsmile.example/book | 110 |
| Voicemail left | Hi, it's Northside Plumbing. Thanks for your message. We'll call you back today. Reply here if it's easier to text. | 115 |
| WhatsApp (HighLevel's prefilled text) | Hi this is {{location.name}}, I saw that we just missed your call. How can I help? | varies by name |

A few rules that save problems:

- **Name the business first.** The reply may come from a fallback number, and people ignore texts from strangers.
- **Ask for a reply, not another call.** The point is to move the conversation to text.
- **Don't promise what you can't keep.** "We'll call you in five minutes" at 11 pm creates a complaint.
- **Avoid contact names on the built-in setting.** First-time callers aren't in the CRM yet, so the name field comes out blank.
- **Keep any link short and on your own domain.** Long tracking links push the message into two segments and look less trustworthy.

## How much does missed call text back cost in GoHighLevel?

**Missed call text back has no separate fee in GoHighLevel; each text is billed as ordinary SMS usage on your phone system.** HighLevel's [phone system pricing guide](https://help.gohighlevel.com/support/solutions/articles/48001223556), updated in October 2026, lists US SMS at $0.00747 per segment for both outbound and inbound messages. That's a 10% discount on a $0.0083 list price. Carrier fees are charged on top, per segment; the same page lists AT&T's outbound SMS fee at $0.0035, for example.

Other costs to plan for in the US:

- **The phone number.** HighLevel lists US local numbers at $1.15 a month and toll-free numbers at $2.15 a month.
- **A2P 10DLC registration** for local numbers. HighLevel's [A2P fees article](https://help.gohighlevel.com/support/solutions/articles/155000005200) lists a one-time bundle of $22.50 for sole proprietor and low-volume standard brands, or $64.00 for high-volume standard, plus monthly campaign fees such as $10.00 for a standard campaign and $2.00 for a sole proprietor starter campaign.
- **Replies.** Inbound texts are billed per segment too, at the same rate.

The part most people miss is segments. An SMS segment holds up to 160 characters when every character is in the GSM-7 set. Twilio's [character limit documentation](https://twilio.com/docs/glossary/what-sms-character-limit) explains that a message using even one character outside GSM-7, such as an emoji or a curly quotation mark from a text editor, switches to UCS-2 encoding, which cuts a segment to 70 characters. Longer messages split into parts of 153 GSM-7 characters or 67 UCS-2 characters, and each part is billed.

So a 140-character text with one emoji is billed as three segments, not one. Paste your message into the checker below to see its segments and an estimated monthly cost.

<div id="mctb-calc" style="padding:clamp(15px,4vw,28px);border-radius:18px;background:#103c30;color:white;margin:24px 0">
<div style="font-size:14px;letter-spacing:.08em">SMS SEGMENT AND COST CHECKER</div>
<fieldset hidden style="border:0;padding:0;margin:14px 0;min-width:0">
<legend style="padding:0;margin-bottom:8px">Check your missed call text before you save it</legend>
<label style="display:block;margin-bottom:12px">Your message
<textarea name="msg" rows="4" style="display:block;width:100%;margin-top:6px;font:inherit;padding:10px;border-radius:8px;border:0;box-sizing:border-box">Hi, it's Northside Plumbing. Sorry we missed your call. We'll ring you back shortly, or reply here with what you need.</textarea></label>
<div style="display:flex;flex-wrap:wrap;gap:12px 18px">
<label style="display:flex;flex-direction:column;gap:4px">Missed calls a month<input type="number" name="calls" min="0" step="1" value="100" style="font:inherit;padding:7px;border-radius:8px;border:0;width:9em"></label>
<label style="display:flex;flex-direction:column;gap:4px">SMS price per segment (USD)<input type="number" name="rate" min="0" step="0.00001" value="0.00747" style="font:inherit;padding:7px;border-radius:8px;border:0;width:9em"></label>
<label style="display:flex;flex-direction:column;gap:4px">Carrier fee per segment (USD)<input type="number" name="fee" min="0" step="0.0001" value="0.0035" style="font:inherit;padding:7px;border-radius:8px;border:0;width:9em"></label>
</div>
</fieldset>
<div role="status" aria-live="polite" style="border-radius:12px;padding:16px;background:#e6f8e8;color:#103c30"><ul style="margin:0;padding-left:20px">
<li>Characters: 118</li>
<li>Encoding: GSM-7 (160 characters per single segment)</li>
<li>Segments per text: 1</li>
<li>Estimated monthly cost for 100 texts: $1.10 (100 segments)</li>
</ul></div>
<noscript><p>With JavaScript off, this shows the result for the in-hours template above: 118 characters, GSM-7, 1 segment, about $1.10 for 100 texts a month at $0.00747 plus a $0.0035 carrier fee per segment.</p></noscript>
<small style="display:block;margin-top:12px;color:#d6efe0">Assumptions: default rates are HighLevel's listed US SMS price and its AT&amp;T outbound carrier fee example; other carriers differ. Custom values such as a contact name are counted as typed, not as they will appear. Excludes replies, number rental and A2P fees. An estimate, not a quote.</small>
</div>
<script>
(function(){
var root=document.getElementById('mctb-calc');if(!root)return;
var fs=root.querySelector('fieldset'),out=root.querySelector('ul');
var basic="@£$¥èéùìòÇ\nØø\rÅåΔ_ΦΓΛΩΠΨΣΘΞÆæßÉ !\"#¤%&'()*+,-./0123456789:;<=>?¡ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÑÜ§¿abcdefghijklmnopqrstuvwxyzäöñüà";
var ext="^{}\\[~]|€\f";
function money(n){return '$'+(Math.round(n*100)/100).toFixed(2);}
function render(){
 var msg=fs.querySelector('[name=msg]').value;
 var chars=Array.from(msg);var gsm=true,units=0,bad=[];
 chars.forEach(function(c){if(basic.indexOf(c)>-1){units+=1;}else if(ext.indexOf(c)>-1){units+=2;}else{gsm=false;if(bad.indexOf(c)<0&&bad.length<6)bad.push(c);}});
 var len,single,multi;
 if(gsm){len=units;single=160;multi=153;}else{len=0;chars.forEach(function(c){len+=c.codePointAt(0)>0xFFFF?2:1;});single=70;multi=67;}
 var segs=len===0?0:(len<=single?1:Math.ceil(len/multi));
 var calls=Math.max(0,+fs.querySelector('[name=calls]').value||0),rate=Math.max(0,+fs.querySelector('[name=rate]').value||0),fee=Math.max(0,+fs.querySelector('[name=fee]').value||0);
 var total=calls*segs*(rate+fee);
 var items=['Characters: '+chars.length,
  'Encoding: '+(gsm?'GSM-7 ('+single+' characters per single segment)':'UCS-2 ('+single+' characters per single segment), caused by: '+bad.map(function(c){return c===' '?'space':'"'+c+'"';}).join(' ')),
  'Segments per text: '+segs,
  'Estimated monthly cost for '+calls+' texts: '+money(total)+' ('+(calls*segs)+' segments)'];
 if(!gsm)items.push('Tip: swap curly quotes for straight ones and remove emoji to get back to GSM-7.');
 else if(segs>1)items.push('Tip: cut to 160 characters or fewer to send one segment.');
 out.innerHTML='';items.forEach(function(t){var li=document.createElement('li');li.textContent=t;out.appendChild(li);});
}
fs.addEventListener('input',render);fs.hidden=false;render();
})();
</script>

At these rates, the texts themselves cost very little even for a busy business. The real costs are the registration fees and, more importantly, the staff time to answer the replies. Budget for that before you switch it on.

## How do you test missed call text back before going live?

**Test missed call text back by ringing your own business number from a phone that isn't in the CRM and checking each outcome in Conversations.** A test message from the settings page only checks the wording; it doesn't prove that a real missed call triggers it.

Use a spare mobile or a colleague's phone, and run each case:

| Test | How to run it | What should happen |
|---|---|---|
| New caller, no answer | Ring from a number not in the CRM; let it ring out | Contact created, call logged, one text arrives |
| Forwarded call, mobile voicemail | Let the forwarded mobile go to its voicemail | Text still arrives (needs Call Connect) |
| Answered call | Pick up and press the key if Call Connect asks | No text |
| Repeat caller | Ring three times in two minutes | Built-in: three texts. Workflow: one text |
| After hours | Ring outside opening hours (or change the hours for the test) | Out-of-hours message, no callback task |
| Caller replies | Reply to the text | Reply lands in Conversations; owner notified |
| DND contact | Ring from a contact with SMS Do Not Disturb on | No text |
| Tracking number | Ring a number from a pool or campaign | Text arrives; note which number sent it |

After each test, open the contact and check the conversation. If a text failed, HighLevel logs the reason there. For a workflow, also check **Enrollment History** and **Execution Logs**; HighLevel's trigger article lists both among its troubleshooting checks.

Delete or tag your test contacts afterwards so they don't sit in your pipeline reports.

## Why is GoHighLevel missed call text back not working?

**GoHighLevel missed call text back usually fails because the call was logged as answered, no number could send SMS, or the setup changed and nobody retested it.** Most fixes take minutes once you know where to look.

| Symptom | Likely cause | Fix |
|---|---|---|
| No text when the call goes to a mobile's voicemail | The voicemail answered and the call was logged as connected | Turn on Call Connect on that number |
| No text at all, failure shown in the conversation | No SMS-eligible number in the sub-account | Finish A2P 10DLC or toll-free verification; set a default number |
| No text and nothing in the conversation | Feature disabled, or workflow still in draft | Check the setting is ticked and saved; publish the workflow |
| Two texts for one missed call | Built-in setting and a workflow both on | Turn the built-in setting off |
| Three texts when someone rings three times | Built-in setting texts every missed call | Move to a workflow with a wait step |
| Text arrives late | Incoming call timeout set high | Lower it towards 10 to 20 seconds |
| Colleagues miss calls they would have answered | Timeout too short | Raise it a few seconds and retest |
| Text comes from a different number | HighLevel's fallback number selection | Expected; name the business in the first words |
| Name shows blank in the text | Caller wasn't a known contact | Remove the name field from the message |
| Workflow doesn't trigger | A filter doesn't match the call, or the contact is still active | Remove filters one at a time; check Allow Re-entry |
| One contact never gets texts | Contact on Do Not Disturb | Expected; DND is respected |

If you've checked all of these, ring the number again from a fresh phone and read the call record. The call status in the log tells you whether HighLevel saw a missed call at all. If it says completed for a call nobody answered, it's Call Connect. If it says no-answer and still nothing was sent, it's the number or the workflow.

## What mistakes should you avoid with missed call text back?

**The most common missed call text back mistakes are running two systems at once, skipping Call Connect, and sending a text with no one ready to answer the reply.** Each one is easy to avoid if you know about it.

- **Leaving the built-in setting on after building a workflow.** Callers get two texts and it looks automated in the wrong way.
- **Assuming forwarding just works.** A personal mobile's voicemail is the classic cause of silent failures. Turn on Call Connect and test it.
- **Writing for a known contact.** "Hi {{contact.first_name}}" turns into "Hi ," for a new caller.
- **Long, link-heavy messages.** Two or three segments per text triples the cost and buries the useful part.
- **No owner for replies.** A text that invites a reply and then gets silence is worse than no text.
- **Ignoring tracking numbers in reports.** The reply may come from your main number, so attribute by the call.
- **Sending marketing in a service reply.** A missed caller asked for help. Keep offers for a separate, consented campaign.
- **Never retesting.** Number changes, new forwarding rules or a new phone app can quietly break the flow. Retest after any phone change.

## How do you measure whether missed call text back is working?

**Measure missed call text back by comparing missed calls with replies, booked appointments and callbacks over the same period.** The number of texts sent tells you the feature runs; it doesn't tell you it helps.

Track these each week:

- **Missed calls** by number, from the call log.
- **Texts sent** and **failed**, from Conversations.
- **Replies** to missed-call texts, as a share of texts sent.
- **Callbacks completed** within your target time, from tasks.
- **Opportunities and bookings** with the lead source "Phone – missed call".

If replies are low, test a shorter message that asks a direct question. If replies are high but bookings are low, the problem is the follow-up, not the text. A simple pipeline report helps here; my guide to [building a GoHighLevel dashboard](/blog/gohighlevel-dashboard) shows how to set up opportunity widgets that make these numbers easy to read.

Compare equal periods, and don't read much into one week. Call volumes swing with seasons and ad spend.

## A rollout plan for the first two weeks

**Roll out missed call text back in three stages: prepare the numbers, launch the simple version, then upgrade to a workflow once you've seen real calls.**

| When | Task | Done when |
|---|---|---|
| Day 1 | Check A2P 10DLC or toll-free verification and the default number | At least one number can send SMS |
| Day 1 | Turn on Call Connect for any number that forwards to a mobile | Whisper prompt heard on a test call |
| Day 1 | Set the timeout to 15 seconds and upload your greeting | Test call rings out at about 15 seconds |
| Day 2 | Enable the built-in setting with the in-hours template | Test missed call gets one text |
| Day 2 | Run the eight tests in the test table | All pass, or fixes noted |
| Days 3–9 | Watch missed calls, replies and failures daily | Any failures explained |
| Day 10 | Build the Call Details workflow with hours branch, task and alert | Workflow published, built-in setting off |
| Day 10 | Rerun the test table | All pass with the workflow |
| Day 14 | Review replies and bookings against missed calls | Next change decided and written down |

If you're setting up a new sub-account, add this to your build list. My [GoHighLevel CRM setup checklist](/blog/gohighlevel-crm-setup-checklist) covers the rest of the account, from custom fields to pipelines.

<figure style="margin:28px 0"><picture><source media="(max-width: 640px)" srcset="/blog/img/inline/gohighlevel-missed-call-text-back-key-takeaways-mobile.webp" width="800" height="792"><img src="/blog/img/inline/gohighlevel-missed-call-text-back-key-takeaways.webp" alt="Four key takeaways for GoHighLevel missed call text back" title="Missed call text back, in four points" width="1200" height="675" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px"></picture><figcaption style="font-size:15px;margin-top:8px">Make sure a number in the sub-account is registered for SMS.</figcaption></figure>

## Resources and tools

- [HighLevel: Where and how to configure the Missed Call Text Back feature](https://help.gohighlevel.com/support/solutions/articles/48001239140-where-and-how-to-configure-the-missed-call-text-back-feature) (updated September 2026)
- [HighLevel: Workflow trigger, Call Details](https://help.gohighlevel.com/support/solutions/articles/48001212511) and [If/Else action upgrades](https://help.gohighlevel.com/support/solutions/articles/155000003975)
- [HighLevel: Using Call Connect for accurate call status tracking](https://help.gohighlevel.com/support/solutions/articles/48001181825-using-call-connect-to-ensure-accurate-call-status-tracking) and [phone number settings explained](https://help.gohighlevel.com/support/solutions/articles/48001229976-phone-number-settings-explained)
- [HighLevel: Missed Call WhatsApp Back, overview and setup](https://help.gohighlevel.com/support/solutions/articles/155000002417-missed-call-whatsapp-back-overview-setup)
- [HighLevel: Phone system pricing and billing guide](https://help.gohighlevel.com/support/solutions/articles/48001223556) and [A2P 10DLC messaging fees](https://help.gohighlevel.com/support/solutions/articles/155000005200)
- [Twilio: SMS character limits and segments](https://twilio.com/docs/glossary/what-sms-character-limit) and [Telnyx: message encoding](https://developers.telnyx.com/docs/messaging/messages/message-encoding)
- [Pew Research Center: Most Americans don't answer cellphone calls from unknown numbers](https://www.pewresearch.org/short-reads/2020/12/14/most-americans-dont-answer-cellphone-calls-from-unknown-numbers/) (2020)
- Related guides: [GoHighLevel lead nurturing workflows](/blog/gohighlevel-lead-nurturing-workflow), [stopping a workflow when a lead replies](/blog/stop-gohighlevel-workflow-when-lead-replies), [GoHighLevel for med spas](/blog/gohighlevel-for-med-spas)

## The bottom line

Missed call text back is one of the quickest wins in GoHighLevel, but only if the call is recognised as missed and a number can actually send the text. Get a number registered for SMS, turn on Call Connect where calls forward to mobiles, set a 10 to 20 second timeout and write a short message that names the business. Start with the built-in setting, then move to a Call Details workflow when you need one text per caller, after-hours wording and a callback task.

If you'd like help setting up or fixing missed call text back in your GoHighLevel account, [get in touch](/#contact).

---
title: "How to Build a GoHighLevel Dashboard That Explains Your Wins"
seo_title: "Build a GoHighLevel Sales Dashboard | Rashed Rahman"
description: "Build a GoHighLevel dashboard with five widgets for one pipeline, learn why two reports show different sales totals and check the figures before you share them."
summary: "Build a GoHighLevel dashboard with five widgets and check why date filters change sales totals."
slug: gohighlevel-dashboard
date: 2026-12-18T12:24:00+06:00
updated: 2026-12-21T13:45:00+06:00
category: "GHL Reporting"
keywords: [gohighlevel dashboard, ghl dashboard, gohighlevel reporting, ghl reporting]
seo_research:
  provider: "OpenSEO"
  market: "United States"
  language: English
  checked: 2026-12-18
  primary_keyword: "gohighlevel dashboard"
  monthly_search_volume: 210
  keyword_difficulty: "10/100"
  search_intent: "Navigational with an informational setup and troubleshooting segment"
  candidates_reviewed: ["gohighlevel dashboard","ghl dashboard","gohighlevel reporting","ghl reporting","gohighlevel custom dashboard","gohighlevel analytics","gohighlevel reports","gohighlevel attribution reporting","gohighlevel pipeline reporting","gohighlevel call reporting","gohighlevel conversion tracking","gohighlevel dashboard widgets","gohighlevel vs google analytics","gohighlevel reporting not working","gohighlevel dashboard templates","gohighlevel lead source tracking","gohighlevel sales pipeline"]
tldr:
  - "Start with one pipeline and five widgets that you can check against individual deals."
  - "Use Created On to follow a group of new opportunities and Status Change to inspect recent wins."
  - "A reopened deal can change a past total. Keep a dated record of the figures you shared."
faq:
  - q: How do you build a sales dashboard in GoHighLevel?
    a: Open Dashboard in the sub-account, create a blank dashboard and add five opportunity widgets for one pipeline. Use Created On for new business and Status Change for recent wins, then check one deal that crossed a month boundary appears where you expect.
  - q: "Where do I create a custom dashboard in GoHighLevel?"
    a: "Open Dashboard in the sub-account and use Dashboard Selection, then + Add Dashboard. Start with a blank dashboard and check visibility before inviting colleagues."
  - q: "Why does a won deal disappear when I change the date range?"
    a: "A widget using Created On checks the date the opportunity entered the system. A deal created last month can be won this month and still fall outside a view of this month’s new opportunities."
  - q: "Can I use Won Opportunity Value to report cash collected?"
    a: "That widget adds the monetary values on won opportunities. Check payments separately, particularly when buyers pay deposits or instalments."
  - q: "Why do two users see different dashboard totals?"
    a: "Compare their saved date ranges and filters first. Then look for a For You widget and check whether both people should have access to the same records."
linkedin: |
  In GoHighLevel, the date field you choose for Won Opportunities determines which deals count towards a monthly total.

  I use Created On to check how many deals created in a particular month the team has since won. I use Status Change with the Won filter to see which deals are currently won and last changed status during that month.

  For example, imagine a $4,000 project entered the pipeline on 26 November and the client signed on 3 December. If the team marked it Won that day, it belongs to November’s intake and December’s wins.

  There’s a reason I save a copy of each month-end report. If the team reopens that project in January, the live December total can fall by $4,000. Status Change reflects the latest change, so the saved report helps explain the difference.

  I’ve included the widget settings and a worked example here.

  https://www.rashedrahman.com/blog/gohighlevel-dashboard
static_title: "How GoHighLevel dates a won deal"
static_points:
  - "Created On groups deals by when they entered."
  - "Status Change uses the latest status update."
  - "Filter by Won to count current wins."
  - "Save month-end totals before deals reopen."
linkedin_tags: "#GoHighLevel #SalesReporting #CRM"
---

**To build a GoHighLevel dashboard for sales, open Dashboard in your sub-account, create a blank dashboard and add five opportunity widgets for one pipeline.** Use **Created On** to measure new business entering the pipeline and **Status Change** to check which deals most recently moved to Won during the period. Then pick a deal that crossed a month boundary and prove it appears in the right place.

Suppose a customer accepts a $4,000 proposal on 3 December. You created the opportunity on 26 November. The sales manager includes it in December’s wins. The person running your December lead campaign leaves it out of their figures. I would keep both reports.

The first person wants to know what the team closed. The second wants to know what became of the opportunities their campaign brought in. A single tile labelled “December sales” leaves both people guessing.

I wrote this for business owners and agency teams who need to explain the numbers on a weekly call. You can follow along with a quiet pipeline, use the examples below without touching your live data, then give a colleague a short test before sharing the dashboard.

## What should a GoHighLevel dashboard show first?

I start with the decision someone will make on Monday morning. If the team needs more enquiries, I want to see new opportunities. If the team has plenty of enquiries but few decisions, I want to see what remains open. If the owner is planning delivery capacity, I want the wins and their values.

I keep one pipeline in view while I build. Imagine a company that sells website projects and monthly maintenance. A signed project might be worth $6,000 once. A maintenance agreement might be recorded as $250 a month. Adding the two amounts gives a precise answer to a question nobody meant to ask.

Before choosing a chart, write down how people enter a deal value. For this guide I use the agreed project fee in US dollars, excluding optional future work. A team that sells subscriptions could choose monthly recurring value instead. Put the unit in the title so the next person can reproduce the calculation.

I also agree when a deal counts as won. For the website company, I would use a signed proposal. If your team requires a deposit, write that rule down and check one recent deal with the person who changed its status. A report cannot tell you whether two salespeople used the same standard.

Here is the first layout I would build. The names in the second column come from [HighLevel’s opportunity widget catalogue](https://help.gohighlevel.com/support/solutions/articles/155000008109-opportunities-widgets-in-dashboards-reports). The labels in the first column are my suggestions.

| Label on my dashboard | Widget to choose | Date property | Condition in addition to pipeline |
| --- | --- | --- | --- |
| New project opportunities | Opportunity Count | Created On | All statuses |
| New projects still open | Opened Opportunities | Created On | Open |
| New projects now won | Won Opportunities | Created On | Won |
| Projects won in period | Won Opportunities | Status Change | Won |
| Fees won in period, USD | Won Opportunity Value | Status Change | Won |

Read the first three together. They describe a group of deals that entered during the selected period. Analysts call this group a cohort. You can come back in a month to see how many more have reached Won.

Read the last two together. They show the count and value of opportunities currently marked Won whose latest status change falls inside the period. An older opportunity can qualify. A deal that has since reopened will drop out.

One number I deliberately leave off this first screen is the value of every open deal. The second tile only covers open opportunities created in the selected period. A large project from three months ago could still need a phone call. Give the sales team a separate backlog review with dates wide enough to include those older records.

<figure style="margin:28px 0"><picture><source media="(max-width: 640px)" srcset="/blog/img/inline/gohighlevel-sales-dashboard-five-widgets-mobile.webp" width="800" height="822"><img src="/blog/img/inline/gohighlevel-sales-dashboard-five-widgets.webp" alt="Five GoHighLevel dashboard widgets for one sales pipeline" title="Five widgets for a GoHighLevel sales dashboard" width="1200" height="675" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px"></picture><figcaption style="font-size:15px;margin-top:8px">Start with one pipeline and five widgets you can check against individual deals.</figcaption></figure>

## How do I create a custom dashboard in GoHighLevel?

### 1. Create a private working copy

In the relevant sub-account, open **Dashboard**, then **Dashboard Selection** and **+ Add Dashboard**. Choose a blank dashboard. Give it a specific name such as “Website projects | Weekly sales | USD”. Turn on **Private Dashboard** while you test it and confirm creation.

If the add option is missing, go back to view mode. [HighLevel’s custom dashboard instructions](https://help.gohighlevel.com/support/solutions/articles/155000001531) explain where the button appears and how visibility works. When you share a dashboard, review the access levels for each role before confirming who should see it.

I prefer a separate working view because it lets me compare the old and new numbers side by side. If the team has a familiar report, take a copy of its definitions first. A change from creation dates to status dates can look like a sudden improvement in sales when all you changed was the question.

### 2. Build one control total

Select the new dashboard, choose **Edit Dashboard** and open the **Widget Gallery**. Find **Opportunity Count**. The [Widget Gallery guide](https://help.gohighlevel.com/support/solutions/articles/155000001206) walks through the editor, the available categories and how to save the finished layout.

Set the chart to a number. In **Configure**, change the title to “New project opportunities” and use **Created On** as the date property. In **Conditions**, select **Pipeline**, choose **Is** and select the project pipeline. Leave the status unrestricted. Save the widget and your dashboard changes.

Pick a short completed period with a manageable number of records. I like a day when someone remembers exactly which enquiries arrived. Write down the matching opportunity IDs independently, then compare the count. If you expected four and see five, find the extra record before you add the next widget.

A common source of confusion here is the unit. One buyer can ask for two genuinely separate projects. If you have two opportunities, the widget should count both. If the owner wants the number of distinct buyers, label that as a separate question and do a separate count.

### 3. Build the two views of a win

Add **Won Opportunities** twice. Save the first with **Created On** and the second with **Status Change**. Keep the same pipeline condition and confirm the Won filter on both. Put the date idea into each title before you leave the editor.

The [widget configuration guide](https://help.gohighlevel.com/support/solutions/articles/155000001207) distinguishes **Date Property** from **Date Range Override**. The property picks the date on the record. The override lets a widget use a different reporting window from the rest of the dashboard.

I leave overrides off during the first test. Set the dashboard to December and find a November opportunity that moved to Won in December. It should appear only in the status-based count. Now find a December opportunity won in December. It should appear in both. Those two records test more than a glance at the totals ever will.

### 4. Add open work and the value of wins

Add **Opened Opportunities** using Created On and **Won Opportunity Value** using Status Change. Apply the same pipeline and confirm each status. Put the value next to the count of wins in the period. Save the dashboard, leave edit mode and read the labels without opening the settings.

For the value check, add up the fees on the exact records you used for the status-based count. If three deals total $8,500 on your list, you should be able to identify all three on the dashboard. A matching grand total alone can hide two equal-sized deals that traded places.

To examine individual records, use a table chart with matching conditions. [HighLevel’s table chart instructions](https://help.gohighlevel.com/support/solutions/articles/155000002098-how-to-use-table-charts-for-dashboard-widgets) explain how to select columns. I include the opportunity name, status and value where available, then open the source record for any date I cannot verify in the table.

### 5. Check which widgets follow the date picker

The [June 2026 opportunity catalogue](https://help.gohighlevel.com/support/solutions/articles/155000008109-opportunities-widgets-in-dashboards-reports) lists 17 presets, six chart types and 24 condition fields. The most useful detail for a monthly review is tucked into the last three rows of the preset list.

<figure style="margin:28px 0;padding:20px;border:1px solid #abc7ba;border-radius:18px;background:#f0faf4;color:#113929">
<figcaption><strong style="color:#113929">Which presets follow your dashboard dates?</strong><br>Default date scope across 17 opportunity widgets</figcaption>
<div style="margin:20px 0 7px">Dashboard date range · <b>14</b></div>
<div style="background:#d8e7df;border-radius:6px"><div style="background:#116445;width:82.35294%;height:22px;border-radius:6px"></div></div>
<div style="margin:16px 0 7px">Fixed to This Month · <b>3</b></div>
<div style="background:#d8e7df;border-radius:6px"><div style="background:#99501b;width:17.64706%;height:22px;border-radius:6px"></div></div>
<div style="display:flex;justify-content:space-between;font-size:14px;margin:6px 0 18px"><span>0</span><span>Number of presets</span><span>17</span></div>
<small>Source: <a style="color:#115439;text-decoration:underline" href="https://help.gohighlevel.com/support/solutions/articles/155000008109-opportunities-widgets-in-dashboards-reports">HighLevel widget inventory</a>, 18 June 2026. I counted rows 1–14 and 15–17 by default date scope. Configuration can change these settings.</small>
</figure>

The three to look for are **Won Opportunities This Month (For You)**, **Won Opportunities Value This Month** and **Won Opportunities Value This Month (For You)**. HighLevel says they default to This Month unless modified in Configure. Two also restrict results to the logged-in user by default.

Imagine presenting November figures in December. You change the dashboard dates, the new opportunity count updates and the won value stays exactly where it was. Before asking anyone to rebuild the pipeline, inspect the preset behind the value. A title someone edited six months ago may give you very little clue about its original settings.

<figure style="margin:28px 0"><picture><source media="(max-width: 640px)" srcset="/blog/img/inline/gohighlevel-created-on-vs-status-change-mobile.webp" width="800" height="742"><img src="/blog/img/inline/gohighlevel-created-on-vs-status-change.webp" alt="Comparison of the Created On and Status Change date properties in GoHighLevel dashboards" title="Two date rules, two different totals" width="1200" height="600" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px"></picture><figcaption style="font-size:15px;margin-top:8px">The same deals can produce different totals depending on the date property.</figcaption></figure>

## Why do two GoHighLevel reports show different sales totals?

Try the following example with a 1 to 31 December reporting window. These are fictional projects, each with one opportunity in the same pipeline. All amounts are project fees in USD. The initial view is what you would see at the end of December.

| Project | Created | Latest status and date | Fee |
| --- | --- | --- | --- |
| A · Bakery | 26 Nov | Won, 3 Dec | $4,000 |
| B · Studio | 4 Dec | Won, 12 Dec | $2,500 |
| C · Florist | 8 Dec | Open, 8 Dec | $3,000 |
| D · Gallery | 11 Dec | Lost, 20 Dec | $1,800 |
| E · Garage | 15 Dec | Won, 22 Dec | $2,000 |
| F · Hotel | 28 Nov | Open, 28 Nov | $7,000 |

Four opportunities were created in December. The studio and garage have won, the florist remains open and the gallery is lost. The bakery belongs to November’s intake. It adds $4,000 to December’s status-based wins. The hotel still needs attention even though it contributes nothing to any of the five December tiles.

### Test the date rule on the same six projects

Choose either date field below. Then imagine the bakery asks to revise the scope on 5 January and the team reopens its opportunity. Keep December selected as the reporting period. See what happens to the deal list and the sum.

<div id="rr-deals" style="padding:clamp(15px,4vw,28px);border-radius:18px;background:#103c30;color:white;margin:24px 0">
<div style="font-size:14px;letter-spacing:.08em">DECEMBER 2026 · EXAMPLE</div>
<fieldset hidden style="border:0;padding:0;margin:14px 0;min-width:0"><legend>Which date falls in December?</legend>
<label style="display:block;padding:9px 0"><input type="radio" name="rr-date" value="created"> Created On</label>
<label style="display:block;padding:9px 0"><input type="radio" name="rr-date" value="status" checked> Status Change</label>
<label style="display:block;padding:12px 0;border-top:1px solid #8db5a0"><input type="checkbox"> Reopen the bakery deal on 5 January</label>
</fieldset>
<div role="status" aria-live="polite" aria-atomic="true" style="border-radius:12px;padding:16px;background:#e6f8e8;color:#103c30"><b style="font-size:24px">3 wins · $8,500</b><br><span>Bakery, Studio, Garage</span></div>
<noscript>Created On gives two wins worth $4,500. Status Change gives three worth $8,500 until the bakery reopens. After that, both show two worth $4,500.</noscript>
</div>
<script>
(function(){
const root=document.getElementById('rr-deals');
const fields=root.querySelector('fieldset');
const deals=[['Bakery',4000,11,12],['Studio',2500,12,12],['Garage',2000,12,12]];
function render(){
 const created=fields.querySelector('input:checked').value==='created';
 const reopened=fields.querySelector('[type=checkbox]').checked;
 const wins=deals.filter(d=>d[created?2:3]===12 && !(reopened && d[0]==='Bakery'));
 root.querySelector('b').textContent=wins.length+' wins · $'+wins.reduce((v,d)=>v+d[1],0).toLocaleString('en-US');
 root.querySelector('span').textContent=wins.map(d=>d[0]).join(', ');
}
fields.addEventListener('change',render);
fields.hidden=false;
render();
})();
</script>


[HighLevel explains the date rule](https://help.gohighlevel.com/support/solutions/articles/155000008109-opportunities-widgets-in-dashboards-reports) in one sentence.

> The Status Change date reflects the most recent status change, not when the opportunity originally entered a given status.

That matters if you send a December report on 2 January and someone checks it again on the sixth. In this example, the original $8,500 described the records correctly on the second. The live view now shows $4,500. The difference has a name, a date and a reason. You can explain it without changing the December report you already sent.

A creation-based view has a different limitation. The florist will always belong to December’s intake as long as its creation date stays the same. If the florist signs in February, the number of December opportunities now won goes up. The membership of the group stayed fixed while the outcome changed.

This is why I put an “as of” date beside a result. “Two of four December projects won by 31 December” remains a useful statement in February. “December converted at 50%” invites the reader to assume the other two opportunities have both finished their sales journey.

## How do you calculate a sales win rate without mixing periods?

There are at least three reasonable percentages you could calculate from the example. The labels matter more than the decimal places. I ask the person requesting a conversion rate to choose which decision they are making before I give them a figure.

### How much of the new intake has converted so far?

Take the two December-created winners and divide by all four December-created opportunities. That gives **50% as of 31 December**. The open florist project stays in the denominator because it arrived in December. If that deal closes successfully later, the result rises to three out of four, or 75%.

I use this version when a marketing manager wants to follow new business through the pipeline. If the team is comparing November and December campaigns, give both groups the same time to mature. A practical rule is to check each opportunity 30 days after creation. That requires a record of its status at that point.

For a simpler review, record each month’s result at the end of the following month and explain the timing. Someone who arrived on the first still had longer to decide than someone who arrived on the last day. That trade-off might be acceptable for a small team as long as everyone understands it.

### What share of decided projects did the team win?

For a review of decisions made during December, start with the three wins and the one loss in the example. All four have a latest status change in December at the initial review. Divide three by four and you get **75%**. I exclude open work and would agree a separate rule for abandoned work before publishing this measure.

To reproduce the denominator, add a **Lost Opportunities** widget with the same pipeline and Status Change date rule as the wins. [HighLevel lists its default Lost condition](https://help.gohighlevel.com/support/solutions/articles/155000008109-opportunities-widgets-in-dashboards-reports). Check that the team actually records losses. If salespeople leave every unsuccessful proposal open, the calculation answers a much narrower question than the owner expects.

### Which calculation looks right by accident?

Divide the three December wins by the four new opportunities and you also get **75%**. That happens to match the previous answer. Look at the names. The numerator includes the bakery, while the denominator excludes it and includes the open florist project.

Imagine another two November buyers sign in December. You would now have five wins against four new opportunities, or 125%. The sales team may have had an excellent month clearing older work. Calling that figure a conversion rate would make it impossible to tell how the four new projects performed.

My quick check is to ask whether every record in the numerator could appear in the denominator. If I cannot point to the bakery on the list below the fraction, I stop and change the calculation or its label.

## What should you check when GoHighLevel dashboard numbers look wrong?

I compare the record lists before I compare charts. Take the smallest period where you can reproduce the disagreement. Make two columns of opportunity IDs and mark every ID that appears on only one side. If the lists are long, start with one owner or a single day, then widen the period once you know what to look for.

### Two colleagues see different totals

Ask each person to read out the dashboard name, start date, end date and active filters. The [HighLevel changelog on date and filter persistence](https://ideas.gohighlevel.com/changelog/dashboard-date-picker-filter-persistence) says selections are saved per user. Two colleagues can open the same dashboard and bring different settings back with them.

Next, look for a **For You** preset or an Assigned User condition. A manager who owns no deals could see an empty personal widget while a salesperson sees several wins. Confirm the intended audience before changing access. I would never broaden someone’s permissions simply to make two screenshots match.

### The fees disagree even though the deal counts match

Sort both lists by amount, largest first. Check the highest-value mismatch against the agreed proposal. Look for an optional service included on one side, a monthly figure entered as an annual fee, or a project split across two opportunities. Then check the zero-value deals, which can be easy to miss in a total.

Suppose the garage signs for $2,000 and pays a $500 deposit. The opportunity contributes $2,000 to the signed project value under our rule. A separate payments check shows $500 received. The remaining $1,500 explains the difference. I would leave the agreed fee intact and label the cash figure separately.

### A deal appears after someone fixes a spelling mistake

Check whether the widget uses **Updated On**. [HighLevel defines this as the last modification of the opportunity record](https://help.gohighlevel.com/support/solutions/articles/155000008109-opportunities-widgets-in-dashboards-reports). If someone edits an old opportunity today, a report based on recent updates can pick it up even though there was no new sale.

I use that date for a different job. After a data clean-up, I might review recently touched records to see whether the team applied a new naming rule consistently. I would keep that quality check away from the sales figures.

### The pipeline is busier than the inbox

Follow a single enquiry from the form to its opportunity. Write down the points where a team member or automation can create a new deal. A customer who asks for a quote and then books a call may have triggered two separate processes. Check whether those processes are meant to represent one project or two.

If the same project appears twice, agree which record should carry the fee and who will review the duplicate. Preserve the history while you investigate. My [GoHighLevel CRM setup checklist](/blog/gohighlevel-crm-setup-checklist) covers the field and pipeline decisions I would revisit before changing the dashboard.

## How do you hand over a weekly dashboard to a client?

I run the new view alongside the existing report for one complete reporting cycle. On the first day, the sales lead chooses the pipeline and defines a win. During the week, the person who prepares the report checks one recent opportunity from each status. At the end, a second person explains the figures without opening my notes.

I give that person three questions. Which deals arrived this week? Which older deals did we close? Which open project needs an owner to take action? If the third question requires a separate backlog list, they should know exactly where to find it and why it covers a longer period.

Here is the handover note I would send for the example. Replace the dates, IDs and amounts with your own. Keep the supporting record list in an access-controlled workspace and share only the summary with people who need the totals.

> **Website projects, 1–31 December 2026, reviewed 31 December.** We created four opportunities. Two have signed, one remains open and one was lost. Three projects signed during December for $8,500 in agreed fees. The $4,000 bakery project came from November. The next action is to confirm the florist’s decision date and review the older hotel proposal separately.

For a repeatable weekly check, I keep this list beside the report.

1. Record the reporting window, review time, currency and pipeline name.
2. Check a deal created before the window and won inside it.
3. Check a new opportunity that remains open and a new one that was lost.
4. Match the won count to the individual IDs and add their fees independently.
5. Confirm the intended viewer can see the right records using their own account.
6. Save the figures you sent and assign a reviewer for any later changes.

When a deal reopens, add a dated correction below the original summary. For the bakery I would write, “5 January. Project A reopened for a scope revision. The live December won value is now $4,500. The original review included its $4,000 fee.” That short note saves the next person from reconstructing the difference during a client call.

<figure style="margin:28px 0"><picture><source media="(max-width: 640px)" srcset="/blog/img/inline/gohighlevel-dashboard-key-takeaways-mobile.webp" width="800" height="732"><img src="/blog/img/inline/gohighlevel-dashboard-key-takeaways.webp" alt="Three key takeaways for building a GoHighLevel sales dashboard" title="GoHighLevel dashboards, in three points" width="1200" height="675" loading="lazy" decoding="async" style="width:100%;height:auto;border-radius:14px"></picture><figcaption style="font-size:15px;margin-top:8px">A reopened deal can change a past total.</figcaption></figure>

## Resources and tools

- [HighLevel’s opportunity widget reference](https://help.gohighlevel.com/support/solutions/articles/155000008109-opportunities-widgets-in-dashboards-reports) is the page I keep open when checking default filters, chart types and date behaviour.
- [Marketecs’ dashboard walkthrough](https://www.marketecs.com/gohighlevel-dashboards-kpi-reports/) includes video timestamps for readers who prefer to follow the build on screen.
- [GHL.Support’s guide to reading widgets](https://ghl.support/blog/gohighlevel-dashboard-widgets-numbers-filters-explained/) covers the wider dashboard when you need to investigate more than opportunities.
- [Pivot2Thrive’s planning guide](https://pivot2thrive.com.au/post/gohighlevel-custom-dashboards-reporting-guide) helps you choose which figures belong in a separate owner or team view.

Related guides: [how to stop a GoHighLevel workflow when a lead replies](/blog/stop-gohighlevel-workflow-when-lead-replies) and [GoHighLevel lead nurturing workflows](/blog/gohighlevel-lead-nurturing-workflow), which feed the pipeline stages this dashboard reports on.

## The bottom line

When two numbers disagree, find the first deal that appears in only one report. Check when it arrived, when its status last changed and what its value represents. Once you can explain that deal, you have a much better chance of fixing the right part of the report.

If you’d like me to build or check your GoHighLevel dashboard against your actual pipeline, [get in touch](/#contact).

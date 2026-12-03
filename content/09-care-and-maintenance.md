---
title: Care and maintenance
summary: "What happens after launch: updates, backups, monitoring, support and change requests."
status: ready
in_short:
  - A website is never finished. Behind the scenes it needs **updates, backups, monitoring and fixes**, every week, whether or not anyone is looking.
  - Most of it runs **automatically and alerts me** when something's wrong. The owner sees a **short monthly report**, not a list of chores.
  - "A care plan covers **keeping the site safe, fast and working**. New features are **change requests**, agreed and planned separately, so nothing grows by surprise."
  - Once a year we **look at the whole site** together. That covers what's working, what's changed in the business and what's new on the web, including whether AI would now save a real job.
---

## What a care plan includes

The [client journey](08-client-journey.md) ends at launch, but the site's life starts there. A care plan is the agreement that covers what happens next:

- **Updates and security:** the code underneath, kept up to date and patched.
- **Backups:** taken automatically, kept somewhere safe and tested.
- **Monitoring:** uptime, speed and errors, watched all the time.
- **Support:** fixes when something breaks, and help when the owner is stuck.
- **Small changes:** a new page section, a tweak to a form.
- **Check-ins:** a monthly report and a yearly review.

Here's how often each job happens:

{% diagram care-calendar %}

## Updates and security

Every website depends on code written by other people: the framework, the libraries, the payment provider's scripts. Those get security fixes, and the fixes only help once they're installed.

The numbers show why this can't wait. WordPress is the most common platform, and the flaws found in it and its add-ons keep climbing:

{% chart wordpress-vulnerabilities %}

Patchstack found 91% of the new flaws in 2025 were in plugins, the add-ons site owners install, and only a handful in WordPress itself. Attackers also move quickly once a flaw is published, often within hours.

A custom build has far fewer moving parts, but it still has dependencies. So on every site I run:

- **Automatic checks for updates,** with a pull request opened for each one, tested and then installed. My own repos use the same approach (GitHub's Dependabot).
- **Security fixes within days,** not saved for a quiet month.
- **Passkeys or two-factor sign-in** on the dashboard, and roles so staff only reach what they need, as covered in [UK essentials](07-uk-essentials.md#taking-payments-safely).

## Backups and recovery

The NCSC's advice to small businesses is simple: back up the data the business needs, regularly, and test that it can actually be restored. So:

- **Every day,** the database and uploaded files are backed up automatically.
- **Backups are kept away from the site,** in a separate account that an attacker on the site couldn't reach or delete.
- **Every quarter,** I restore a backup to a test copy of the site to prove it works. A backup that has never been restored is a hope, not a backup.
- **If the worst happens,** I can roll the site back to yesterday's copy, and the owner hears from me before customers notice.

## Monitoring: uptime, speed and errors

- **Uptime:** the site is checked every few minutes. If it goes down, I'm alerted straight away.
- **Errors:** if a page breaks or a booking fails, I see it in the error log, usually before anyone reports it.
- **Speed:** Core Web Vitals are checked each week, so a heavy photo or a new script can't slowly make the site slower.
- **Forms and payments:** a test booking or message runs each week to prove the most important journeys still work end to end.

## Support and change requests

There are two kinds of request, and keeping them apart keeps the site healthy and the bills predictable.

| A fix | A change |
|---|---|
| Something that worked has stopped working | Something new, or different from what was agreed |
| Covered by the care plan | Quoted and planned on its own |
| Dealt with quickly, starting with the worst | Scheduled, built on the preview link and signed off |
| "The booking confirmation email has stopped arriving" | "Can we add a waiting list to workshops?" |

Most everyday changes don't need me at all. Words, photos, prices, timetables and stock are the owner's, through the [dashboard](04-owner-dashboard.md).

## Checking in and keeping it current

**A short monthly report** gives the numbers that matter in plain English: visits, bookings or sales, the busiest pages, speed, and anything I fixed or updated.

**A yearly review** steps back:

- **What's working,** and what customers struggle with (from the data and the owner's inbox).
- **What's changed in the business:** new services, staff, prices or opening hours.
- **What's changed on the web:** new rules, new ways people search and pay, and what the browsers can now do.
- **Whether AI would now save a real job,** such as answering common questions from the business's own information, or drafting replies for the owner. As [Modern features](05-modern-features.md) says, it's only worth adding when it saves a real job, and there's always an easy route to a person.
- **A light design refresh,** if the site is starting to look its age.

## The owner's part

Some of the work is the owner's, and the handover covers it:

- **Keep content fresh:** prices, timetables and photos up to date, and old news removed.
- **Reply to messages and reviews,** which also helps with being found on Google.
- **Keep their own accounts safe:** two-factor sign-in on email and banking, and care with phishing emails.
- **Tell me early** when something changes, such as a new service or a move.

## For the three examples

| | Wagtail & Co | Still Room Yoga | Fernbrook Primary School |
|---|---|---|---|
| **Most important check** | Walk bookings and reminders arrive | Class bookings, packs and waiting lists work | Letters and required information are current |
| **Busy times to watch** | School holidays (day care and boarding) | January and September sign-ups | The start of each term |
| **Typical change requests** | A new walk area, a puppy class | A new workshop type, a teacher page | A new club, a change of head teacher |
| **Yearly review looks at** | Repeat bookings and reviews | Pack and membership renewals | Accessibility statement and policy review dates |

## Questions to ask the client

- What would hurt most if the site went down for an afternoon?
- Who should I contact if something breaks, and how?
- How quickly do you need a fix for something urgent, such as bookings failing?
- Which changes do you expect to want in the first year?
- Would a monthly report be useful? What numbers matter to you?
- Who in the business will keep content fresh?
- Are there busy times of year when nothing should change on the site?

## Sources

- Patchstack, [State of WordPress Security in 2026](https://patchstack.com/whitepaper/state-of-wordpress-security-in-2026/), data updated 25 February 2026. The 2022 and 2023 figures are from Patchstack's earlier reports, as compiled by [Colorlib](https://colorlib.com/wp/wordpress-hacking-statistics/), March 2026.
- NCSC, [Small Business Guide: backing up your data](https://www.ncsc.gov.uk/collection/small-business-guide/backing-your-data), checked 3 December 2026; NCSC, [Small Business Guide: Response and Recovery](https://www.ncsc.gov.uk/collection/small-business-guidance--response-and-recovery/step-1-prepare-for-incidents), checked 3 December 2026.
- More detail is in the [research notes](https://github.com/ShazMoghaddam/website-blueprint/blob/main/research/sources.md).

---
title: The common base
summary: "The shared foundation every business website is built on: the customer site, the owner dashboard, the back end, the database and the services it connects to."
status: ready
in_short:
  - Every business website does the same four jobs. It shows what's on offer, takes something in (a booking, an order or a question), lets the owner change things, and remembers it all.
  - So I build the same **base** every time and add **modules** on top for each business. The base is proven, quicker to deliver and cheaper to look after.
  - The base has five parts. The **customer website** and the **owner dashboard** are what people see. The **back end**, the **database** and the **connected services** make it work.
  - The owner runs day-to-day changes from the dashboard without calling me. I look after everything underneath.
---

## One base, many businesses

A dog walker, a yoga studio and a primary school look nothing alike, but their websites do the same four jobs:

1. **Show** what's on offer, clearly, on a phone.
2. **Take something in:** a booking, an order, a payment or a question.
3. **Let the owner change things:** prices, photos, the timetable, opening hours.
4. **Remember it all:** customers, bookings, orders and messages, kept safe.

Because those jobs never change, I don't start from a blank page. Every site gets the same tested base, and each business adds the [modules](02-modules.md) it needs on top: a shop, bookings, memberships and so on. For the client, that means a faster build, fewer surprises and a site that's easy to extend later.

{% diagram system-map %}

## What visitors see: the customer website

This is the **front end**: the pages, the look and the buttons people tap. It's what most people mean by "the website".

Phones come first. In November 2026, 52% of web page views in the UK were on a mobile, against 44% on desktop ([StatCounter](https://gs.statcounter.com/platform-market-share/desktop-mobile-tablet/united-kingdom), November 2026). So I design every page for a thumb first and a mouse second.

Every customer website I build does these well:

- **Answers the first questions at a glance:** what you do, where, when and how much.
- **Has one main action per page,** such as *Book a walk*, *Buy now* or *Arrange a visit*, always within reach.
- **Loads fast** on a normal phone connection.
- **Works for everyone,** including people using a keyboard, a screen reader or larger text.

[Design and user experience](03-design-and-ux.md) goes into how.

## What the owner uses: the dashboard

The **owner dashboard** is a private part of the site, behind a login. The owner and their staff use it to run the business online: change a price, add a class, swap a photo, see today's bookings and answer a message.

It's a second front end on the same system, so there's one set of data and nothing to copy between places. A change saved in the dashboard is live on the website straight away. Staff can have their own logins with only the access they need. [The owner dashboard](04-owner-dashboard.md) covers it in detail.

## Behind the scenes: the back end and API

The **back end** is the part nobody sees. It holds the business rules and checks every request against them:

- Is Tuesday at 10:00 still free, and how long can we hold it while they pay?
- What's the price today, with any discount, shown in full before checkout?
- Is the item in stock?
- Is this person allowed to see this page or change this booking?

The **API** is how the front end and the back end talk. Think of it as a counter: the website asks a question or places an order there, and the back end answers. Because both the website and the dashboard use the same counter, the rules are applied the same way every time.

{% diagram front-and-back %}

## Where the data lives: the database and file storage

The **database** is the business's memory: customers, bookings, orders, products, members and messages, each in its own table and linked together. A booking knows which customer made it, which session it's for and whether it's paid.

**File storage** holds photos, menus and documents. Images are stored once and resized automatically for each screen, which keeps pages fast.

Two rules I follow from day one:

- **Keep only what's needed.** Personal data is a responsibility under UK data protection law, so the form asks for what the business actually uses. [UK essentials](07-uk-essentials.md) explains the rules.
- **Back it up and test the backups.** [Care and maintenance](09-care-and-maintenance.md) covers how.

## Services it plugs into

Some jobs are done better by specialist services than by anything built from scratch. The back end connects to them, so the owner never has to juggle separate logins.

| Service | What it does | Why I connect it rather than build it |
|---|---|---|
| **Payments** | Takes card and wallet payments, refunds and deposits | Digital wallets such as Apple Pay and Google Pay already account for 40% of UK online spending ([Worldpay](https://worldpay.com/en-GB/insights/articles/what-63000-shoppers-just-told-us-about-paying), 2026). The provider handles card details, so the site never touches them. |
| **Email and SMS** | Confirmations, reminders and receipts | Reliable delivery to inboxes is a specialist job. |
| **Calendars and maps** | Syncs bookings with the owner's calendar and shows directions | Fits the tools the owner already uses. |
| **Search and reviews** | Google Business Profile, reviews and local search | It's where most customers find a local business first. |
| **Visitor statistics** | Shows which pages work and where people drop off | A privacy-friendly, first-party option keeps cookie banners simple. |

## Who looks after what

| Part | Customers | Owner and staff | Me |
|---|---|---|---|
| Customer website | Use it | Change the words, photos and prices | Design, build and improve it |
| Owner dashboard | Never see it | Use it every day | Design, build and train them on it |
| Back end and API | Never see it | Set the rules (opening times, prices) | Build and maintain it |
| Database and files | Their own details, through their account | See and export their data | Security, backups and updates |
| Connected services | Pay, get emails | Own the accounts | Set up and connect them |

The owner owns their data and their accounts with the payment and email services. If we ever part ways, they keep everything.

## For the three examples

Three fictional businesses run through the blueprint. Any resemblance to a real business is a mistake.

| | Wagtail & Co | Still Room Yoga | Fernbrook Primary School |
|---|---|---|---|
| **What it is** | Dog walking and day care that also sells food, treats and grooming products | A yoga studio with a class timetable, class packs and memberships, and a small shop | A primary school for families and the local community |
| **Main job of the customer site** | Book a walk or a day-care place, and add treats to the same checkout | Find a class, book it, and buy a pack or membership | Find term dates and news, enquire about admissions, and pay for trips and clubs |
| **Main job of the dashboard** | See today's walks by area, manage stock | Edit the timetable, see who's booked, manage packs | Post news and dates, keep required information up to date, see enquiries |
| **Key services** | Payments, SMS reminders, calendar | Payments, email reminders, calendar | Email, payments for trips, calendar |

The base is the same for all three. What changes is the modules on top, which the [next chapter](02-modules.md) works through.

## Questions to ask the client

- What do customers most often phone or email you about? That's what the site should answer or handle.
- What do you want people to *do* on the site: book, buy, enquire or visit?
- Who will update the site, and how comfortable are they with computers and phones?
- Which tools do you already use for payments, email, calendars and bookings? Which of them do you like?
- Do you already have a domain name, a Google Business Profile and accounts with any payment providers?
- What information do you collect from customers today, and what do you actually use?
- Who else needs access: staff, a bookkeeper, a marketing helper?
- What would make you say in six months' time that the site was worth it?

## Sources

- StatCounter Global Stats, [desktop, mobile and tablet share, United Kingdom](https://gs.statcounter.com/platform-market-share/desktop-mobile-tablet/united-kingdom), November 2026, checked 2 December 2026.
- Worldpay (Global Payments), [What 63,000 shoppers just told us about paying](https://worldpay.com/en-GB/insights/articles/what-63000-shoppers-just-told-us-about-paying), from the Global Payments Report 2026, published 31 March 2026.
- More detail on both is in the [research notes](https://github.com/ShazMoghaddam/website-blueprint/blob/main/research/sources.md).

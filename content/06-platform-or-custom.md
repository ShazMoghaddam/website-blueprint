---
title: Platform or custom build
summary: When Shopify, Squarespace or a booking tool is the right answer, when a custom build is, and when to mix them.
status: ready
in_short:
  - There are five routes. They are a **website builder, a shop platform, a booking tool, a custom build, or the middle ground** of a custom front with a platform behind it.
  - Platforms are the right answer more often than developers admit. They're **quick to launch and look after themselves**, and for a simple site or a straightforward shop, I'd recommend one.
  - They get in the way when a business **needs several modules working together**. Then the owner ends up stacking apps, paying for each, slowing the site and juggling logins.
  - "A custom build gives the business **one site, one dashboard and a design and data it owns**. The trade is that someone has to look after it, and I say so up front."
---

## The five routes

Every website in this blueprint is built one of five ways:

1. **A website builder,** such as Squarespace, Wix or WordPress with a ready-made theme. The owner gets pages, a blog, forms and simple selling.
2. **A shop platform,** such as Shopify. Products, stock, checkout and payments come ready, and apps add the rest.
3. **A booking tool,** such as Mindbody, Momence or Time To Pet. Timetables, bookings, memberships and payments come ready, and the website is often part of the tool.
4. **A custom build.** I design and build the site and its dashboard around how the business works, using the [common base](01-the-common-base.md) and the [modules](02-modules.md) it needs.
5. **The middle ground.** I build a custom front (the part customers see), and a platform does the heavy lifting behind it, such as Shopify's checkout or a booking tool's timetable.

Most of the web runs on the first three:

{% chart cms-share %}

## What platforms do well

- **They're quick to launch.** A builder site or a Shopify shop can be live in days, not weeks.
- **They look after themselves.** Security updates, hosting, backups and card payments are the platform's job. For a small business with no one to call, that matters.
- **They're well tested.** Millions of businesses use the same checkout and the same booking screens, so the common problems were found long ago.
- **Booking tools know their trade.** Mindbody includes a bookable website on every plan and lists studios in its app, which it says reaches more than 3 million people a month. Time To Pet gives dog walkers a staff app with GPS check-in and check-out and visit report cards. Squarespace's own scheduling (Acuity) handles classes, packages, gift certificates and memberships. Rebuilding any of that from scratch rarely makes sense.

For a business that's mostly information, or mainly a shop with straightforward products, I'd recommend a platform and set it up well. That's a better use of the owner's budget than a custom build they don't need.

## Where platforms get in the way

The problems start when a business needs more than one thing done well, such as walks, day care and a shop, or classes, memberships and workshops.

**Apps pile up.** A shop platform does selling well, but bookings, memberships, reviews and loyalty schemes usually come from extra apps. Each one has its own settings, its own login and often its own monthly bill. A study of 422 Shopify stores counted nearly six apps on the average store's pages, and a long tail running ten or more:

{% chart shopify-apps %}

**Every app slows the site a little.** The same study found that apps for chat, popups, upsells and session recording did the most damage to page speed, because each adds its own code to every page. The [research notes on speed](https://github.com/ShazMoghaddam/website-blueprint/blob/main/research/sources.md#6-speed) shows why that costs sales on phones.

**The design has limits.** Themes can be changed, but only so far. Getting a site to feel like the business, rather than like a theme, often means fighting the platform.

**Leaving is hard.** Squarespace, for example, exports blog posts and pages in a WordPress format, and products as a spreadsheet, but not the design, and images can't be downloaded in one go. Moving means rebuilding. That's not a reason to avoid platforms, but the owner should know before they start.

**The owner's day gets split.** Bookings in one tool, orders in another, email in a third. The [owner dashboard](04-owner-dashboard.md) works because everything is in one place, and that's hard to get from a stack of apps.

## What a custom build gives you, and what it asks of you

A custom build is worth it when the business needs several modules working together, or wants a site that feels like nobody else's.

**What it gives the business:**

- **One site and one dashboard,** with bookings, orders, members and messages together, and forms made for each job.
- **Pages that are fast by default,** because nothing loads that the business doesn't use.
- **A design that's theirs,** in any of the [three personalities](03-design-and-ux.md), with nothing fighting it.
- **Its own data.** Customers, bookings and content sit in a database the business owns and can export.
- **Room to grow.** A new module, such as memberships or a waiting list, fits in rather than being bolted on.

**What it asks of the business:**

- **Someone has to look after it.** Updates, backups, monitoring and fixes don't happen by themselves. That's what [care and maintenance](09-care-and-maintenance.md) covers, and I explain it before we start, not after.
- **It takes longer to launch** than a theme, because it's designed and tested for this business.
- **Some things are better left to specialists.** Card payments always go through a payment provider such as Stripe, and I don't rebuild a walker's GPS app or a marketplace that brings in new customers.

## The middle ground: custom front, platform behind

Often the best answer is both. The customer sees a site I've designed and built, and a platform runs the part it's best at behind the scenes.

- **A custom shop front with Shopify behind it.** Shopify calls this "headless". The custom front fetches products, prices and stock from Shopify through its Storefront API, and Shopify handles the cart, checkout and orders. The catch is that small design changes need a developer, because the owner loses Shopify's drag-and-drop theme editor.
- **A custom site with a booking tool behind it.** The site carries the design, the story and the content, and the booking tool handles the timetable, memberships and payments that it already does well.
- **A custom site linked to a system the business already uses,** such as a school's parent payment system. The site doesn't copy the data. It links to the right place and keeps the information side simple.

The middle ground keeps what the business already trusts and fixes what customers see. It does mean two systems to look after, so I only choose it when the tool behind earns its place.

## How I decide

I ask four questions, in order, and stop at the first yes:

{% diagram platform-decision %}

Then I check the answer against what matters most to the owner. No route is strong at everything:

{% chart build-options %}

The questions sometimes give a different answer from the one the owner expected. A business that came asking for a custom build may be better off with Squarespace, and I'll tell them. One that started on a platform and now runs on six apps may be ready to move.

## For the three examples

| | Wagtail & Co | Still Room Yoga | Fernbrook Primary School |
|---|---|---|---|
| **What it needs** | Walks, day care, a small shop and packs | Classes, memberships, packs and workshops | Information, news, letters, events and enquiries |
| **What I'd choose** | Custom build | Custom build, or a booking tool if the marketplace matters | Middle ground |
| **Why** | Three modules together, run from one dashboard on a phone | Classes, packs and a shop in one place, in a design that feels like the studio | A fast, accessible site the office can update, linked to the systems the school already uses for payments |
| **What I'd leave to others** | Card payments to a payment provider. If the walkers already use Time To Pet, I'd connect it rather than rebuild its GPS app | Card payments to a payment provider | Parent payments and school records stay where they are |

## Questions to ask the client

- What do you use today for your website, bookings, payments and emails? What do you like about each, and what annoys you?
- Do your staff already rely on a tool you'd rather keep?
- How many different things does the site need to do: sell, book, take memberships, publish news?
- Would you rather change the site yourself through a simple dashboard, or have someone do it for you?
- How much do new customers come from a booking app's marketplace, if you use one?
- If you moved away in a few years, what would you need to take with you?
- Who will look after the site once it's live?

## Sources

- W3Techs, [Usage statistics of content management systems](https://w3techs.com/technologies/overview/content_management), 2 December 2026. The grouping of platforms in the chart is mine.
- Hyperspeed, [How many Shopify apps does the average store have? (2026 data)](https://hyperspeed.me/blog/how-many-shopify-apps-the-average-store-have/), 11 June 2026. 422 stores with at least one app. Only apps visible in the page code were counted, so the author calls the counts an undercount. Grouping the counts into five bands is mine.
- Mindbody, [Best yoga studio software 2026](https://www.mindbodyonline.com/business/education/comparison/best-yoga-studio-software-2026-10-tools-compared), checked 3 December 2026. Mindbody's own comparison, so a vendor source.
- Capterra, [Time To Pet review](https://www.capterra.com/p/144329/Time-To-Pet/), updated 27 April 2026.
- Acuity Scheduling, [Help centre FAQ](https://help.acuityscheduling.com/hc/articles/16676930385933), checked 3 December 2026.
- Comparedge, [Squarespace migration and switching guide 2026](https://comparedge.com/tools/squarespace/migration), checked 3 December 2026.
- Shopify, [Headless commerce: complete guide for businesses (2026)](https://www.shopify.com/ca/enterprise/blog/headless-commerce), checked 3 December 2026; Shopify Community, [To headless or not to headless?](https://community.shopify.com/t/to-headless-or-not-to-headless-a-shopify-expert-s-guide-to-the-pros-and-cons/588578), checked 3 December 2026.
- The route comparison is my estimate, December 2026. Its data is in [`data/build-options.csv`](https://github.com/ShazMoghaddam/website-blueprint/blob/main/data/build-options.csv).
- More detail is in the [research notes](https://github.com/ShazMoghaddam/website-blueprint/blob/main/research/sources.md).

---
title: Modules by business type
summary: The building blocks added on top of the base, and which ones each kind of business needs.
status: ready
in_short:
  - Six modules cover almost every business. **Shop**, **Bookings**, **Memberships**, **Listings**, **Enquiries** and **Events** each sit on top of the same [base](01-the-common-base.md).
  - Hybrids are where it gets interesting. A yoga studio sells a class pack in the shop, which becomes credits it can spend on bookings. A dog care business books walks and sells treats in the same checkout.
  - The rule for hybrids is **one account, one checkout, one dashboard**, never three tools stitched together.
  - In my estimate, **bookings** is the module most businesses can't do without, and a small **shop** is worth adding for nearly all of them.
---

## The module menu

Every site already has the base: pages, news, contact details, legal pages and the owner dashboard. Modules add the jobs that differ from business to business.

| Module | What visitors do | What the owner manages |
|---|---|---|
| **Shop** | Browse products, add to a basket, pay, track an order | Products, photos, prices, stock, sales and orders |
| **Bookings** | Pick a service, a time and sometimes a person or place, then confirm and pay | Availability, staff, prices, deposits, cancellations and reminders |
| **Memberships** | Buy a plan or pack, see what's left, renew or pause | Plans, credits, renewals and members |
| **Listings** | Search and filter items such as properties or vacancies, and save favourites | Listings, photos, status (available, under offer, sold) |
| **Enquiries** | Ask a question, request a quote, arrange a visit | Enquiries in one inbox, with status and follow-ups |
| **Events** | See what's on, register or buy tickets | Dates, places, capacity and attendees |

**Bookings or events?** A booking is a time a customer picks for themselves, such as a walk at 10:00 or a court at 18:00. A timetabled class works the same way. An event is a set date for many people at once, such as an open day, a workshop or a tournament.

## How modules combine

Most businesses need more than one module, and that's where a site can feel smooth or clumsy. Three rules keep it smooth:

1. **One customer account.** The same login shows a customer's orders, bookings and membership.
2. **One checkout.** A customer can book a walk and add a bag of treats, then pay once.
3. **One dashboard.** The owner sees bookings, orders and members in one place, with one set of customer details.

Modules also feed each other:

- **Shop → Memberships → Bookings:** a yoga class pack bought in the shop becomes ten credits, and each booking uses one.
- **Bookings → Shop:** after booking a groom, the confirmation suggests the shampoo used on the day.
- **Enquiries → Bookings:** a new dog's meet-and-greet enquiry becomes the first booking once it's approved.
- **Events → Enquiries:** an open day registration starts an admissions enquiry.

The clumsy alternative is common: a website builder for the pages, a separate booking app, a separate shop and a newsletter tool. That means three logins for the owner, customers asked for the same details twice, and data that never joins up. [Platform or custom build](06-platform-or-custom.md) covers when that mix is still the right call.

## Which business needs what

{% chart modules-matrix %}

How to read it (all of this is my judgement, not a survey):

- **Bookings is the most common core module,** core for five of the eight business types. If a business sells time, booking is the site's main job.
- **A small shop suits nearly everyone.** It's optional for six of the eight. Gift cards, merchandise and products used in the service are easy extra income.
- **Memberships turn one-off visits into regular income** for gyms, studios and clubs.
- **Listings are specialist.** Only the estate agent needs them, but they need them badly.
- **Enquiries matter most where the decision is big,** such as choosing a school or selling a house.

## How to choose modules for a client

1. **Start from what customers come to do.** If most calls are "Have you got a space on Thursday?", bookings is core.
2. **Look at what eats the owner's time.** Repeated phone calls, double bookings and chasing payments all point to a module.
3. **Build the core modules first and plan the optional ones.** A site that does two things brilliantly beats one that does six things badly. Optional modules can follow in a second phase, on the same base.

## For the three examples

| Module | Wagtail & Co | Still Room Yoga | Fernbrook Primary School |
|---|---|---|---|
| **Shop** | Core: food, treats, grooming products and poo bags | Core: mats, bottles, bands, class packs and gift cards | Optional: links to the uniform supplier |
| **Bookings** | Core: walks, day care and grooming | Core: the class timetable and private sessions | Optional: parents' evening slots and after-school clubs |
| **Memberships** | Optional: weekly walk plans | Core: class packs and monthly memberships | Not needed |
| **Listings** | Not needed | Not needed | Not needed |
| **Enquiries** | Core: a meet-and-greet for every new dog | Optional: private and corporate sessions | Core: admissions enquiries and visits |
| **Events** | Optional: puppy socials | Optional: workshops and retreats | Core: term dates, open days and trips with payment |

**Wagtail & Co** is a hybrid: a booking business that also sells products. In the chart, a shop is only optional for dog care in general. Wagtail & Co makes it core because regular customers already buy food and treats, and adding them to a booking costs the customer one tap. Its meet-and-greet enquiry is core too, because no new dog is walked before a visit.

**Still Room Yoga** is the most connected of the three. The shop, memberships and bookings all share one account and one set of credits, so a customer can see at a glance how many classes they have left.

**Fernbrook Primary School** has different jobs. It sells little but has to keep a lot of information up to date. Maintained schools in England must publish set information on their website, such as their behaviour policy and details of their governors ([DfE](https://www.gov.uk/guidance/what-maintained-schools-must-publish-online), checked 2 December 2026). So its site gets a statutory information section the school can update from the dashboard, alongside admissions enquiries, events and payments for trips.

## Questions to ask the client

- What do customers come to you for most often: to buy, to book, to join or to ask?
- Do people pay before, during or after the service? Do you take deposits?
- Do customers come back regularly? Would a pack or membership suit them?
- Do you sell any products alongside the service, or could you?
- Which questions do you answer again and again by phone or email?
- Do you run one-off dates, such as workshops, open days or tournaments?
- Which tools do you use for each of these today, and what's frustrating about them?
- What has to work on day one, and what could wait for a second phase?

## Sources

- The module levels in the chart are my estimate, December 2026. The data is in [`data/business-modules.csv`](https://github.com/ShazMoghaddam/website-blueprint/blob/main/data/business-modules.csv).
- Department for Education, [What maintained schools must or should publish online](https://www.gov.uk/guidance/what-maintained-schools-must-publish-online), checked 2 December 2026.

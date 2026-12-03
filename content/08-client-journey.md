---
title: From first call to launch
summary: How a project runs, from the first conversation to a site the client owns and knows how to use.
status: ready
in_short:
  - A project has **six steps**. They are the first call, discovery, design, build, testing and launch. At each step the owner knows what I'm doing and what I need from them.
  - The owner sees the design **on a phone before any code is written**, and the site on a **private preview link** while it's built.
  - "Nothing goes live until **the owner has tried every journey and signed it off**, and the UK checklist is done."
  - A typical bookings site takes **about eight weeks**. The most common reason a project slips is late content, so we plan it from day one.
---

## The journey at a glance

Every project follows the same six steps. What changes is how long each one takes.

{% diagram client-journey %}

## First call

The first call is about the business, not the website. I want to know:

- **What the business does,** who its customers are and how they find it today.
- **What isn't working,** such as phone tag over bookings, a shop nobody can update or a site that looks dated on a phone.
- **What a good result looks like,** in the owner's words: more bookings, fewer calls, a full Saturday class.

By the end of the call, I can usually say whether a platform would do (see [Platform or custom build](06-platform-or-custom.md)) and roughly what the project involves. If a platform is the better answer, I say so then.

## Discovery: what I find out

Discovery turns the conversation into a plan the owner can check. I go through the questions at the end of each chapter, then write it up in plain English:

- **Pages and modules.** Which of the [common base](01-the-common-base.md) pages the site needs, and which [modules](02-modules.md), such as bookings or a shop.
- **The route.** A builder, a platform, a booking tool, a custom build or the middle ground.
- **What exists already.** Domain, email, booking tools, payment accounts, logins, photos and brand files.
- **The rules.** Cancellation and refund terms, delivery, opening hours, who needs access to what, and the [UK essentials](07-uk-essentials.md).
- **What we won't do yet.** Good ideas for later go on a list, so the first version launches on time.

The owner signs off the plan before design starts. That one page saves weeks of "I thought it would also…".

## Design: wireframes, then mockups

Design happens in two passes, both on a phone first.

1. **Wireframes** are plain grey sketches of each page. They settle what goes where, and in what order, without anyone getting distracted by colours.
2. **Mockups** are the real look: the colours, type, photos and one of the [three personalities](03-design-and-ux.md). The owner sees the home page and the main journey (booking or checkout) as they'll look on their own phone.

I show two directions at most. More than that makes the choice harder, not easier. Feedback is gathered in one round per pass, so it doesn't drip in for weeks.

## Build and the preview link

I build on a **private preview link** (sometimes called staging). It's the real site, hidden from search engines and the public, so the owner can watch it take shape.

- **A short update every week:** what's done, what's next and anything I need.
- **The dashboard comes early.** The owner starts adding their own words, photos, prices and timetable while I finish the rest. That's the best training there is.
- **Payments run in test mode,** so every booking and order can be tried without real money.

## Content, testing and sign-off

**Content** is the words, photos, prices and policies. It's the owner's knowledge, so it's the owner's job, with help from me where they want it. It's also the most common reason projects slip, so I ask for it in small pieces from the first week, not all at the end.

**Testing** is mine, and it's thorough:

- Every journey on real phones: book, buy, cancel, sign in, get in touch.
- Speed and accessibility checks, as set out in [Design and user experience](03-design-and-ux.md).
- Payments, emails and reminders, end to end.
- The [UK launch checklist](07-uk-essentials.md#checklist-before-launch).

**Sign-off** is the owner's. They try every journey themselves on their own phone, and the site goes live only when they're happy.

## Launch day

- **The domain is switched** to the new site, at a quiet time of day.
- **Old links still work.** Every page address from the old site is pointed (redirected) to the right new page, so search rankings and bookmarks aren't lost.
- **Payments switch to live,** and I make one real booking or order to prove it.
- **Search engines are told:** the sitemap is submitted and the Google Business Profile updated with the new links.
- **I watch it** for the first few days, checking errors, speed and the first real bookings.

## Handover and training

The site belongs to the business from day one: the domain, the content and the data are theirs.

- **A live training session** on the dashboard, on the owner's own phone, covering the jobs they'll actually do.
- **Short how-to videos** for the less common jobs, so nobody has to remember everything.
- **A one-page guide** saying where everything lives, who to call and what's in the [care plan](09-care-and-maintenance.md).

## Who does what

Most UK businesses already share the work on their website with someone else:

{% chart website-management %}

That matches how I work. The owner runs the business side of the site day to day, and I look after everything underneath.

| The owner | Me |
|---|---|
| Words, photos and prices | Design, build and testing |
| Timetables, stock and bookings | Payments, emails and reminders set up |
| Replying to customers | Security, updates, backups and monitoring |
| Signing off each stage | Training and the care plan |

## How long it takes

{% chart project-timeline %}

A simple information site can be quicker. A site with a shop and bookings and memberships takes longer. The estimate is agreed after discovery, not guessed at the first call.

## For the three examples

| | Wagtail & Co | Still Room Yoga | Fernbrook Primary School |
|---|---|---|---|
| **First call with** | The owner, between walks | The owner and the studio manager | The head teacher and the office manager |
| **Discovery focus** | Walk areas, day care capacity, keys and dog details | Timetable, packs, teachers and the move from the old booking tool | Required information, letters, term dates and the payment system already in use |
| **Signed off by** | The owner | The owner | The head teacher, after the governors have seen it |
| **Training for** | The owner and the walkers (their own walks only) | The owner, manager and teachers | The office team, and teachers for news |

## Questions to ask the client

- Who will make decisions and sign off each stage?
- What do you already have: domain, email, logins, photos, logo and brand colours?
- What content can you write yourself, and where would you like help?
- Are there any dates the site must be ready for, such as a new term or a launch?
- Who needs training, and how do they prefer to learn?
- What should happen to the old site and its addresses?
- How would you like updates: a weekly email, a short call or messages?

## Sources

- DSIT, [UK Business Data Survey 2026](https://www.gov.uk/government/statistics/uk-business-data-survey-2026/uk-business-data-survey-2026), official statistics, 18 June 2026. Fieldwork with 4,450 businesses, October 2025 to January 2026.
- The project timeline is my estimate, December 2026. Its data is in [`data/project-timeline.csv`](https://github.com/ShazMoghaddam/website-blueprint/blob/main/data/project-timeline.csv).
- More detail is in the [research notes](https://github.com/ShazMoghaddam/website-blueprint/blob/main/research/sources.md).

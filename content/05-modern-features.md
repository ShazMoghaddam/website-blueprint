---
title: Modern features for 2026
summary: Features customers now expect, researched and dated, and which ones are worth it for which business.
status: ready
in_short:
  - Most of what feels modern in 2026 is **taking effort away**. That means paying in one tap, booking in three taps, signing in without a password, and finding answers without phoning.
  - Being found has changed. AI summaries take clicks from normal results, and people now ask AI for local recommendations. The fix is not a trick but the basics done well, through **Google Business Profile, fresh reviews and a clear, fast site**.
  - "**AI is worth adding when it saves a real job,** such as answering questions from the business's own information, helping people book or drafting replies for the owner. There must always be an easy route to a person."
  - A website is never finished. Behind the scenes it needs **updates, backups, monitoring and a regular refresh**, and I explain that cost up front.
---

## Paying in one tap

{% chart payment-mix %}

Digital wallets already account for 40% of UK online spending, more than credit or debit cards, and are forecast to reach half by 2030 ([Worldpay](https://worldpay.com/en-GB/insights/articles/what-63000-shoppers-just-told-us-about-paying), 2026). So every checkout and every paid booking I build offers Apple Pay and Google Pay first, with cards as the fallback.

- **The provider handles the card.** Payment fields come from the payment provider (such as Stripe), so card details never touch the site. That's safer, and it keeps the security paperwork to the simplest level ([PCI Security Standards Council](https://blog.pcisecuritystandards.org/important-updates-announced-for-merchants-validating-to-self-assessment-questionnaire-a), 2025).
- **The full price shows up front.** UK law now bans adding unavoidable fees late in checkout. [UK essentials](07-uk-essentials.md) explains this.
- **Buy now, pay later** is 8% of online spending. It's worth offering for larger purchases, such as furniture or a course of sessions, and rarely for a £14 class.

## Booking in three taps

For a booking business, the booking flow *is* the product. Every extra screen is a chance to lose someone, and in one US survey of salon and spa regulars, 71% said they had skipped booking at some point because it was too hard ([Zenoti](https://www.zenoti.com/thecheckin/salon-medspa-booking-flow-revenue), 2025, vendor research).

{% diagram booking-flow %}

- **Show only what's free,** with spaces left on each slot.
- **Hold the space while they pay,** so two people can't book the last place.
- **Let people manage their own bookings.** Changing, cancelling and joining a waiting list without phoning saves the owner hours a week.
- **Get booked from Google too.** Booking tools that are Google partners can add a *Book* button to the business's Google profile, so people book without visiting the site ([Google Business Profile Help](https://support.google.com/business/answer/7475773), checked 3 December 2026). Google has also been adding booking links to some profiles on its own, so I check what a client's profile shows ([Search Engine Roundtable](https://www.seroundtable.com/google-business-profiles-adding-booking-links-42477.html), November 2026).

## Signing in without passwords

{% chart passkeys %}

A passkey lets people sign in with their face, fingerprint or phone PIN instead of a password. The FIDO Alliance, which sets the standard, estimates five billion passkeys are now in use, and its survey found nearly half of consumers have abandoned a purchase because they couldn't remember a password ([FIDO Alliance](https://fidoalliance.org/fido-alliance-reports-accelerating-global-passkey-adoption-on-world-passkey-day-2026/), May 2026).

My rule: **let people buy and book as a guest, and offer a passkey when they want an account.** Owners and staff sign in to the dashboard with a passkey too, which is safer than a shared password on a sticky note.

## Being found: search, AI answers and reviews

Search is changing faster than anything else on this page.

{% chart ai-summaries %}

{% chart local-discovery %}

The good news is that there's no secret trick. Google's own guide to its AI features, published in May 2026, says they use the same index and ranking systems as normal search. It names an accurate Google Business Profile, reviews and consistent business details as signals that matter, and lists `llms.txt` files and special AI markup as things you don't need ([WordStream](https://wordstream.com/blog/google-ai-search-guidelines), 2026; [Search Engine Roundtable](https://www.seroundtable.com/google-llms-txt-files-hurt-help-41512.html), 2026). So what I do for every client is:

- **A complete Google Business Profile:** hours, services, photos, a booking link and posts, kept current from the dashboard routine.
- **A steady flow of fresh reviews.** 74% of people care about reviews from the last three months ([BrightLocal](https://www.brightlocal.com/learn/local-consumer-review-survey/), February 2026). The site asks happy customers at the right moment, honestly and without incentives.
- **Clear facts on the site:** services, prices, area and hours, written plainly and marked up with standard structured data so search engines can show them.
- **The same name, address and phone number everywhere.**

One change to know about: Google switched off the chat feature in Business Profiles in July 2024 ([Google](https://support.google.com/business/answer/14919056), 2024). Questions now come through the website, phone or messaging apps, which is another reason the site has to answer them well.

## Adding AI when it helps

Customers are open to AI, but not as a wall. In a Gartner survey of 3,566 customers in early 2026, 87% said companies using generative AI for customer service must give them access to a person ([Gartner](https://www.gartner.com/en/newsroom/press-releases/2026-08-04-gartner-survey-finds-87-percent-of-customers-say-companies-using-genai-for-customer-service-must-provide-access-to-a-human-agent0), August 2026). So I add AI where it saves a real job, never to hide the owner.

| Where AI helps | What it does | Good fit for |
|---|---|---|
| **An assistant that knows the business** | Answers "Do you take puppies?" or "Is there parking?" from the business's own pages, and hands over to a person when it's unsure | Busy owners who answer the same questions all day |
| **Smart site search** | Understands "something for a sore back on Thursday evening", not just keywords | Shops and studios with lots to choose from |
| **Help in the dashboard** | Drafts product descriptions, replies to enquiries and social posts for the owner to check | Everyone |
| **Translation** | Generates other languages from one source at build time, so pages stay fast | Businesses with customers in more than one language |

The rules I build to are simple. AI answers only from the business's own information, it says it's an assistant, a person is always one tap away, and nothing personal is shared with an AI service without the customer knowing. My [Orbs](https://github.com/ShazMoghaddam/orbs) animations have named states (listening, thinking, speaking) designed for exactly this kind of assistant, so customers can see what it's doing.

## Dashboards that work on a phone

Owners run their business from their phone, between walks, classes and viewings. So the dashboard is designed phone first, just like the site. Today's bookings come first, then a quick way to change a price or add a class, and notifications for anything that needs a reply. [The owner dashboard](04-owner-dashboard.md) covers it in detail.

## What it takes to keep a site running

A website is closer to a car than a poster: it needs looking after. In plain English, here's what happens behind the scenes after launch:

- **Renewals.** The domain name and hosting renew every year. If they lapse, the site and email go down.
- **Updates.** The code, the tools it's built on and the security certificates are kept up to date, because most hacks use known holes in old software.
- **Backups.** The site and its data are backed up automatically, and the backups are tested by restoring them.
- **Monitoring.** I'm alerted if the site goes down, slows down or starts showing errors, usually before the owner notices.
- **Small improvements.** New photos, a new service, a seasonal offer and fixes from customer feedback.
- **A yearly refresh.** Once a year we review the results and bring in what's new in design and technology that's worth having, so the site doesn't quietly age.

The owner handles day-to-day content from the dashboard, and I handle the rest. [Care and maintenance](09-care-and-maintenance.md) sets out what a care plan includes.

## What modern looks like

Three sites I learn from, each modern in its own way, in both design and technology:

- **Mantis, New York.** An experience studio working across experiential, digital and brand ([Awwwards](https://www.awwwards.com/mantisnyc), checked 3 December 2026). Its launch reel moves from architecture and installations into digital and spatial work, so the studio's craft reads the same on screen as in a room ([Motion Design Awards](https://www.motiondesignawards.com/project/2324/mantis-launch-reel)). The lesson: a site should feel like the business, not like a template.
- **Locomotive, Montreal.** A small, digital-first design agency named Awwwards Agency of the Year for the seventh year running in 2025, with two Webby Awards ([Newswire](https://www.newswire.ca/news-releases/locomotive-crowned-awwwards-agency-of-the-year-for-the-7th-year-in-a-row-and-wins-a-second-webby-award-832281317.html), September 2025). Its sites pair bold, experimental design with the engineering to make it smooth. The lesson: ambitious design only works when the build is just as good.
- **My own site,** [shazmoghaddam.github.io](https://shazmoghaddam.github.io/). It's built from scratch with no framework, and it shows what I mean by modern:
  - It has a light and dark switch, and it dims itself gently after sunset using the visitor's local sunrise and sunset times.
  - It's in five languages, generated from one English source when the site is built. That means no live translation service, and every language loads instantly.
  - It has live world clocks, a stats bar drawn in my KNOK digits and an Orbs animation you can tap to change shape.
  - It respects reduced-motion settings throughout.

None of these is a template, and every one is fast. That's the standard I hold client sites to, whatever their budget.

## Where I find ideas

Good ideas come from anywhere: studios, other designers, open-source projects, and even tools written for AI coding assistants. Trends and technology move quickly, so I keep a short list and look through it whenever I start a new design.

- **Hallmark** ([Nutlope/hallmark](https://github.com/Nutlope/hallmark), MIT licence, from Together AI). A set of design rules for AI coding assistants, written so the interfaces they make don't look AI-generated. Its audit mode scores a page against a list of generic patterns and returns a punch list without changing anything. I use the same idea as a checklist on my own designs.
- **Unslop** ([heydamir/unslop](https://github.com/heydamir/unslop), CC BY 4.0, by Damir Sokolovsky). The same goal from another angle. It names the usual tells of an AI-made screen, such as purple gradients, glows, gradient text and emoji labels, and replaces them with a design that has its own character. Its licence asks for credit on any copy.
- **Astryx** ([facebook/astryx](https://github.com/facebook/astryx), MIT licence). Meta's open-source design system, built on React and StyleX from years of internal tools. I don't build client sites in React, but it's a good model for naming components, spacing and states consistently, and for writing a design system that AI tools can follow.
- **21st** ([21st.dev](https://21st.dev/)). A marketplace of interface components published by many designers. It's the quickest way I know to see what's current: buttons, menus, cards, loaders and the small details that make a site feel new.
- **Hairline** ([on 21st](https://21st.dev/@lucasmarkes/library/hairline), by Lucas Markes). A library of 27 interactive line drawings that react to the pointer. It's a good reminder that one small, well-made moment can lift a whole page.

**How I use them.** I borrow ideas, not artwork. Before I copy any code, I check its licence and keep the credit it asks for. Then I rebuild the idea in the site's own style, so it fits the business and not the library. And I never add a heavy library for one effect: if it slows the site on a phone or gets in the way of a screen reader, it doesn't go in.

## What's hype and what's worth it

| Feature | Worth it? | My view |
|---|---|---|
| Apple Pay and Google Pay | **Yes, always** | The biggest way people pay online in the UK |
| Three-tap booking with self-service changes | **Yes, for booking businesses** | It's the product, not a feature |
| Fresh reviews and a complete Google profile | **Yes, always** | Feeds both normal and AI search |
| Passkeys | **Yes, for accounts and dashboards** | Fewer forgotten passwords, better security |
| An AI assistant grounded in the business | **Sometimes** | Worth it when the same questions take hours a week |
| Translations built in | **Sometimes** | When customers really do use other languages |
| An `llms.txt` file "for AI" | **No** | Google says its search doesn't use it |
| A chatbot with no route to a person | **No** | Customers expect to reach someone |
| Heavy 3D and video on every page | **Rarely** | Lovely in a portfolio, slow on a phone in a field |

## For the three examples

| Feature | Wagtail & Co | Still Room Yoga | Fernbrook Primary School |
|---|---|---|---|
| **One-tap payments** | Walks, day care and treats in one checkout | Classes, packs and the shop | Trips and clubs |
| **Three-tap booking** | Walks and day care, with a meet-and-greet first | The whole timetable, with waiting lists | Parents' evening slots |
| **Passkeys** | Regular customers' accounts | Members' accounts | Staff dashboard sign-in |
| **Google profile** | Book button and walk-area photos | Book button and the class timetable | Term dates, events and the Ofsted link |
| **AI** | An assistant for "Do you walk reactive dogs?" questions | Smart search for "gentle class, Thursday evening" | Help drafting newsletters, checked by staff |

## Questions to ask the client

- How do your customers prefer to pay today? Do you take deposits or payment in advance?
- How many steps does it take to book with you now? Where do people give up?
- Do customers come back often enough to want an account?
- Is your Google Business Profile complete, and who answers your reviews?
- Which questions take up most of your week? Could an assistant answer them from your own information?
- Do your customers use languages other than English?
- Who will renew the domain and hosting, and who should be alerted if the site goes down?
- Once a year, would you like to review the site's results together and plan improvements?

## Sources

- Worldpay (Global Payments), [What 63,000 shoppers just told us about paying](https://worldpay.com/en-GB/insights/articles/what-63000-shoppers-just-told-us-about-paying), Global Payments Report 2026, published 31 March 2026; UK method table via [Retail Times](https://retailtimes.co.uk/how-britain-pays-online-in-2026-cards-wallets-and-open-banking-in-one-table/), 19 October 2026.
- PCI Security Standards Council, [Updates for merchants validating to SAQ A](https://blog.pcisecuritystandards.org/important-updates-announced-for-merchants-validating-to-self-assessment-questionnaire-a), 2025.
- Zenoti, [How booking flow affects revenue](https://www.zenoti.com/thecheckin/salon-medspa-booking-flow-revenue), 2025 (vendor research, US).
- Google Business Profile Help, [Set up bookings through a provider](https://support.google.com/business/answer/7475773) and [Changes to chat and call history](https://support.google.com/business/answer/14919056), checked 3 December 2026.
- Search Engine Roundtable, [Google adding booking links to Business Profiles automatically?](https://www.seroundtable.com/google-business-profiles-adding-booking-links-42477.html), 9 November 2026, and [llms.txt files won't help or hurt](https://www.seroundtable.com/google-llms-txt-files-hurt-help-41512.html), 2026.
- FIDO Alliance, [State of Passkeys 2026](https://fidoalliance.org/fido-alliance-reports-accelerating-global-passkey-adoption-on-world-passkey-day-2026/), 7 May 2026, and [Passkey Index](https://fidoalliance.org/wp-content/uploads/2026/10/Passkey-Index-October-2026.pdf), October 2026.
- Pew Research Center, [Google users are less likely to click on links when an AI summary appears](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/), 22 July 2025.
- BrightLocal, [Local Consumer Review Survey 2026](https://www.brightlocal.com/learn/local-consumer-review-survey/), 11 February 2026.
- WordStream, [Google's AI search guidelines](https://wordstream.com/blog/google-ai-search-guidelines), 2026.
- Gartner, [87% of customers say companies using GenAI must provide access to a human agent](https://www.gartner.com/en/newsroom/press-releases/2026-08-04-gartner-survey-finds-87-percent-of-customers-say-companies-using-genai-for-customer-service-must-provide-access-to-a-human-agent0), 4 August 2026.
- Awwwards, [Mantis](https://www.awwwards.com/mantisnyc), and Motion Design Awards, [Mantis launch reel](https://www.motiondesignawards.com/project/2324/mantis-launch-reel), checked 3 December 2026.
- Newswire, [Locomotive crowned Awwwards Agency of the Year for the 7th year in a row](https://www.newswire.ca/news-releases/locomotive-crowned-awwwards-agency-of-the-year-for-the-7th-year-in-a-row-and-wins-a-second-webby-award-832281317.html), 18 September 2025.
- GitHub: [Hallmark](https://github.com/Nutlope/hallmark), [Unslop](https://github.com/heydamir/unslop) and [Astryx](https://github.com/facebook/astryx); [21st](https://21st.dev/) and [Hairline on 21st](https://21st.dev/@lucasmarkes/library/hairline). All checked 3 December 2026.
- More detail is in the [research notes](https://github.com/ShazMoghaddam/website-blueprint/blob/main/research/sources.md).

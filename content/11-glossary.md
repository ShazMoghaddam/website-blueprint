---
title: Plain-English glossary
summary: Industry terms, for developers and for clients, each with what it actually means.
status: ready
kind: reference
in_short:
  - Every term used in this blueprint, explained in **one or two plain sentences**.
  - Grouped by who's likely to hear it. The groups are **terms clients will hear**, **terms from the project** and **terms developers use**.
  - Where a chapter covers a term properly, the entry **links to it**.
---

## Terms clients will hear

**Accessibility**
: Making a site work for everyone, including people who use a screen reader, a keyboard instead of a mouse, or large text. See [Design and user experience](03-design-and-ux.md).

**Analytics**
: Counting how people use the site: how many visit, which pages they read and where they give up. First-party statistics that stay with the business don't need a cookie banner in the UK. See [UK essentials](07-uk-essentials.md#cookies-and-consent).

**Booking tool**
: Software built for one kind of booking, such as Mindbody for studios or Time To Pet for pet care. See [Platform or custom build](06-platform-or-custom.md).

**Cookie**
: A small file a site saves in the visitor's browser, for example to remember a basket or a setting. Some need the visitor's consent first.

**Core Web Vitals**
: Google's three measures of how a page feels: how fast the main content appears, how quickly it responds to a tap, and whether things jump around as it loads.

**Domain**
: The site's address, such as `wagtailandco.co.uk`. The business should always own it in its own name.

**Google Business Profile**
: The panel that shows a business's hours, reviews, photos and map pin in Google Search and Maps. Often the first thing customers see.

**Hosting**
: The computers, run by a hosting company, where the site lives so it's always online.

**HTTPS (and SSL)**
: The padlock in the address bar. It means the connection between the visitor and the site is encrypted. Every page should use it. SSL is the older name for the technology.

**Passkey**
: A way to sign in with a fingerprint, face or phone PIN instead of a password. Harder to steal and easier to use.

**Payment provider**
: A company such as Stripe that takes card and wallet payments for the business, so the site never handles card details.

**Phishing**
: An email or message pretending to be from someone trusted, to trick people into giving away passwords or money. The most common attack on UK businesses.

**Platform**
: A ready-made service for building and running a site, such as Shopify, Squarespace or Wix.

**SEO (search engine optimisation)**
: Helping a site appear when people search. For local businesses, that mostly means a complete Google Business Profile, fresh reviews and a clear, fast site.

**Soft opt-in**
: The UK rule that lets a business email its own customers about similar products or services without asking first, as long as it offered an opt-out. See [UK essentials](07-uk-essentials.md#marketing-emails).

**Uptime**
: The share of time the site is online and working. Monitoring checks it every few minutes.

**Wallet (digital wallet)**
: Apple Pay, Google Pay and similar, where people pay with one tap using a card saved on their phone.

## Terms from the project

**Care plan**
: The agreement covering what happens after launch: updates, backups, monitoring, support and check-ins. See [Care and maintenance](09-care-and-maintenance.md).

**Change request**
: Something new or different from what was agreed, planned and quoted on its own, as opposed to a fix.

**Content**
: The words, photos, prices and policies on the site. The business knows them best, so it supplies them.

**Discovery**
: The step after the first call, where we agree the pages, modules, route and rules in a one-page plan. See [From first call to launch](08-client-journey.md).

**Handover**
: The end of the build, when the owner gets training, logins, a short guide and the care plan.

**Launch (go live)**
: The moment the new site replaces the old one at the real address.

**Mockup**
: A realistic picture of a page as it will look, with real colours, type and photos.

**Module**
: A self-contained part of a site that does one job, such as bookings, a shop or memberships. See [Modules](02-modules.md).

**Preview link (staging)**
: A private copy of the site where it's built and tested before going live, hidden from the public and search engines.

**Redirect**
: An instruction that sends an old page address to the right new one, so links and search rankings still work after launch.

**Sign-off**
: The owner's written OK that a stage is done, such as the plan, the design or the finished site.

**Wireframe**
: A plain grey sketch of a page, used to agree what goes where before any design.

## Terms developers use

**API**
: A way for two pieces of software to talk to each other, such as the site asking a booking tool for today's free slots.

**Back end**
: The part of a site the visitor never sees: the database, the dashboard, payments and emails. See [The common base](01-the-common-base.md).

**CMS (content management system)**
: The software owners use to change a site's content. In this blueprint, that's the owner dashboard.

**Database**
: Where the site stores its records, such as customers, bookings, orders and products.

**Dependency**
: Code written by someone else that a site relies on. Dependencies get security fixes, so they need updating.

**Framework**
: A set of tools and rules developers build a site with, so they don't start from nothing.

**Front end**
: The part of a site the visitor sees and taps: the pages, layout, text and buttons.

**Headless**
: A set-up where a custom front end gets its data from a platform behind it, such as a custom shop front with Shopify handling the checkout. See [Platform or custom build](06-platform-or-custom.md#the-middle-ground-custom-front-platform-behind).

**Plugin (or app)**
: An add-on that gives a platform a new feature. Useful, but each one adds code, cost and something else to keep updated.

**Repository (repo)**
: The folder where a site's code and its full history are kept, usually on GitHub.

**Structured data**
: Hidden labels in a page's code that tell search engines exactly what something is, such as a business's opening hours or an event's date.

**WCAG**
: The Web Content Accessibility Guidelines, the international standard for accessible sites. This blueprint builds to WCAG 2.2 at level AA.

## Sources

- MDN Web Docs, [Glossary of web terms](https://developer.mozilla.org/en-US/docs/Glossary), checked 3 December 2026.
- web.dev, [Web Vitals](https://web.dev/vitals/), checked 3 December 2026.
- W3C, [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/), October 2023.
- The UK terms (cookies, the soft opt-in and phishing figures) are sourced in [UK essentials](07-uk-essentials.md).

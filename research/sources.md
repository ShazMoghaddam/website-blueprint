# Research notes and sources

What I found when researching the blueprint in December 2026, in my own words, with a link and a date for every source. The chapters build on these notes. The figures used in charts are also in [`data/`](../data/README.md).

**How to read this**

- **Dates:** "published" is the date the source gives. Where a page shows no date, I say so and give the date I checked it.
- **Scope:** UK, US or global is stated for every figure. US figures are a useful signal for the UK, not proof.
- **Vendor research:** surveys by companies that sell the thing being measured (booking software, website builders) are marked as such. They're useful for direction, but I don't lean on their exact numbers.
- **My take:** the "What this means" lines at the end of each section are my judgement, not the source's.

**Contents:** [Design in 2026](#1-design-in-2026) · [Phones first](#2-phones-first) · [Paying online](#3-paying-online) · [Booking online](#4-booking-online) · [Being found: search, AI and reviews](#5-being-found-search-ai-and-reviews) · [Speed](#6-speed) · [Accessibility](#7-accessibility) · [Platforms](#8-platforms) · [UK businesses and their websites](#9-uk-businesses-and-their-websites) · [UK rules](#10-uk-rules) · [Modern features](#11-modern-features-added-for-chapter-05) · [Checkout](#12-checkout-added-for-chapter-04) · [Still to research](#still-to-research)

---

## 1. Design in 2026

- **Colour is back, as whole systems.** Figma's 2026 trends list puts bright, saturated palettes and high-contrast pairings ahead of muted tones. Webflow describes brands using a full, coherent colour system instead of a single accent colour. ([Figma, Top web design trends for 2026](https://www.figma.com/resource-library/web-design-trends/), no date shown, written late 2025, checked 2 Dec 2026; [Webflow, 8 web design trends to watch in 2026](https://webflow.com/blog/web-design-trends-2026), updated 23 Dec 2025)
- **Type carries the story.** Both lists name big, bold, often animated or variable fonts in headlines and navigation. (Figma; Webflow, as above)
- **Scan first, then dig in.** Webflow describes a "TL;DR" pattern, where a summary at the top gives the whole picture. It also describes copy cut to essentials and scrolling used as wayfinding, with progress cues. (Webflow, as above)
- **Dark mode is expected,** often with a light/dark switch. Motion is mostly small and purposeful: micro-interactions and scroll-led stories that don't slow the page. (Figma, as above)
- **Lean, sustainable pages** (lighter code, optimised images, efficient hosting) appear alongside accessibility and avoiding manipulative "dark patterns". (Figma, as above)
- **Crafted, ownable details.** Webflow sees brands building their own visual effects so the look can't be copied from a template. It also sees hand-made or vintage art paired with modern interactions. (Webflow, as above)
- **Evolution, not revolution.** IONOS sums up 2026 as building on earlier trends rather than reshaping the web. ([IONOS Digital Guide, web design trends 2026](https://www.ionos.co.uk/digitalguide/websites/web-design/webdesign-trends/), checked 2 Dec 2026)

**What this means (my take):** use bold colour systems and confident type, a summary-first layout, built-in dark mode and calm, purposeful motion. Skip the "experimental navigation" trend (radial menus, hidden drawers) for small business sites. Visitors need to find opening times and the Book button without thinking.

## 2. Phones first

- **Most UK web traffic is now on phones:** 52.0% mobile, 43.6% desktop and 4.4% tablet in November 2026. ([StatCounter, UK platform share](https://gs.statcounter.com/platform-market-share/desktop-mobile-tablet/united-kingdom), November 2026, checked 2 Dec 2026)
- **Local searches start on phones even more:** BrightLocal reports 73% of local business searches begin on a mobile device (US). ([BrightLocal, Local SEO statistics](https://brightlocal.com/reports/local-seo-statistics/), citing its Consumer Search Behavior 2026 study, checked 2 Dec 2026)

- **Most people use a phone one-handed some of the time.** Steven Hoober watched 1,333 people using phones in public: 49% used one hand, 36% cradled the phone and tapped with the other hand, and 15% used two thumbs, switching grips often. ([UXmatters](https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php), 18 Feb 2013. Older, but still the most cited observational study.)
- **Hidden navigation is found less.** In Nielsen Norman Group's quantitative test with 179 people on six sites, hiding the main navigation behind a menu cut discoverability almost in half, and made tasks slower and feel harder, on desktop more than on phones. ([NN/g](https://www.nngroup.com/articles/hamburger-menus/), 2016, study run December 2015)
- **Tap targets have a minimum size.** WCAG 2.2 added a minimum target size of 24 by 24 CSS pixels (success criterion 2.5.8, level AA). ([W3C, WCAG 2.2](https://www.w3.org/TR/WCAG22/#target-size-minimum), Oct 2023)

**What this means (my take):** design and test on a phone first, especially booking and checkout. Put the main action within thumb reach, keep the main links visible, and make tap targets generous.

## 3. Paying online

- **Digital wallets lead UK online spending.** Apple Pay, Google Pay and PayPal took 40% of UK e-commerce value in 2025 and are forecast to reach 50% by 2030. Credit cards took 23%, debit cards 22%, buy now pay later 8% and pay by bank 6%. ([Worldpay / Global Payments, Global Payments Report 2026](https://worldpay.com/en-GB/insights/articles/what-63000-shoppers-just-told-us-about-paying), published 31 Mar 2026, article 20 Apr 2026; method table from [Retail Times](https://retailtimes.co.uk/how-britain-pays-online-in-2026-cards-wallets-and-open-banking-in-one-table/), 19 Oct 2026)
- **More than half of UK adults use a digital wallet,** and Worldpay expects double-digit growth both online and in store. (Worldpay, as above)
- **Payment security rules favour hosted payment fields.** Since 31 March 2025, PCI DSS v4.0.1 requires sites that host or control their own payment page to manage and monitor every script on it. Merchants whose card entry is fully handled by the payment provider (the simpler "SAQ A" route) had those two script requirements removed. ([PCI Security Standards Council](https://blog.pcisecuritystandards.org/important-updates-announced-for-merchants-validating-to-self-assessment-questionnaire-a), 2025)

**What this means (my take):** offer Apple Pay and Google Pay at checkout and when paying for bookings. Let the payment provider (such as Stripe) handle card entry, so the site never touches card details. That's safer and keeps the paperwork light.

## 4. Booking online

- **Hard booking loses customers.** In Zenoti's 2025 survey of 1,000 US salon and spa regulars, 71% said they had skipped booking at some point because it was too hard to reach someone or use the online system. *Vendor research, US.* ([Zenoti](https://www.zenoti.com/thecheckin/salon-medspa-booking-flow-revenue), 2025, checked 2 Dec 2026)
- **People want to book and get reminders on their phones:** about 8 in 10 salon and spa customers said so in Zenoti's 2024 survey. *Vendor research, US.* (Zenoti, as above)

**What this means (my take):** the booking flow is the product for dog care and yoga. Aim for three taps from "Book" to confirmed, wallet payment, instant confirmation and reminders, and easy self-service changes and cancellations.

## 5. Being found: search, AI and reviews

- **AI summaries mean fewer clicks.** In Pew's study of 900 US adults' real browsing (March 2025), people clicked a normal search result on 8% of visits to Google pages with an AI summary, against 15% without one. They clicked a link inside the summary only about 1% of the time, and ended their browsing more often after a summary (26% against 16%). ([Pew Research Center](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/), 22 Jul 2025)
- **AI Mode is live in the UK.** Google began rolling out AI Mode, a chat-style search tab, to UK users on 28 July 2025. AI Overviews had already been in the UK since 2024. ([Google blog](https://blog.google/around-the-globe/google-europe/united-kingdom/ai-mode-search-uk/), 28 Jul 2025)
- **People now ask AI for local recommendations.** The share of US consumers using AI tools to find local businesses jumped from 6% in 2025 to 45% in 2026. ([BrightLocal, Local Consumer Review Survey 2026](https://www.brightlocal.com/learn/local-consumer-review-survey/), 11 Feb 2026, 1,002 US adults)
- **Reviews still decide, and they must be fresh.** 97% read reviews for local businesses, and 74% care about reviews from the last three months. Google was the most used review platform (71%), and Apple Maps nearly doubled to 27%. (BrightLocal, as above)
- **A good review sends people to the website:** 54% visit the business's website after reading positive reviews, up from 32% in 2019. (BrightLocal, as above)
- **Businesses are acting on it:** 52% of marketing leaders plan to prioritise optimising for AI-driven search and summaries in 2026. Survey of 1,000 marketing and technology leaders in the US, UK and Canada. ([Webflow, The 2026 State of the Website](https://www.webflow.com/resources/report/2026-state-of-the-website), with Vanson Bourne, released Oct 2025)

**What this means (my take):** being found now means three things working together. First, a complete, active Google Business Profile with recent reviews. Second, clear, structured facts on the site (services, prices, hours, area) that both search engines and AI tools can read. Third, a fast site that turns the visit into a booking or a sale.

## 6. Speed

- **Phones lag behind.** The share of mobile sites with good Core Web Vitals (Google's measures of loading, responsiveness and stability) rose from 36% in 2023 to 44% in 2024 and 48% in 2025. Desktop reached 56%. ([HTTP Archive, Web Almanac 2025: Performance](https://almanac.httparchive.org/de/2025/performance), published 15 Jan 2026, updated 5 May 2026)

- **The thresholds.** A page passes Core Web Vitals when, for at least 75% of visits, the main content appears within 2.5 seconds (LCP), the page responds to a tap within 200 milliseconds (INP) and the layout shifts by 0.1 or less (CLS). ([web.dev, Web Vitals](https://web.dev/vitals/); [how the thresholds were defined](https://web.dev/defining-core-web-vitals-thresholds/), updated 7 May 2025, checked 3 Dec 2026)

**What this means (my take):** a site that passes Core Web Vitals on phones is still in the minority, so it's an easy way to beat competitors. Set a speed budget and check it before every launch.

## 7. Accessibility

- **Most sites still fail the basics.** WebAIM's scan of the top million home pages (February 2026) found detectable WCAG 2 failures on 95.9%, worse than 94.8% in 2025. That was the first rise after years of slow improvement. It found 56.1 errors per page on average, up from 51. ([WebAIM Million 2026](https://webaim.org/projects/million/), updated 30 Mar 2026)
- **The same six failures every year:** low contrast text (83.9% of pages), missing image alt text (53.1%), missing form labels (51%), empty links (46.3%), empty buttons (30.6%) and missing page language (13.5%). (WebAIM, as above)
- **The standard to build to is WCAG 2.2 AA.** WCAG 2.2 became a W3C Recommendation in October 2023, and the EU's accessibility standard EN 301 549 was updated in September 2026. ([W3C, WCAG 2.2](https://www.w3.org/TR/WCAG22/); [Level Access, European Accessibility Act](https://www.levelaccess.com/topics/laws-and-standards/european-union/european-accessibility-act), checked 2 Dec 2026)

**What this means (my take):** all six common failures are cheap to avoid when they're built in from the start. That's a selling point: every site I build passes automated checks and a keyboard and screen reader test before launch.

## 8. Platforms

- **Hosted builders keep growing.** On 2 December 2026, WordPress ran 38.2% of all websites (57.2% of sites using a known platform), Shopify 5.5%, Wix 4.1%, Squarespace 2.4% and Webflow 0.8%. A third of sites (33.2%) use no detectable platform, which includes custom builds. ([W3Techs](https://w3techs.com/technologies/overview/content_management), 2 Dec 2026)
- **Shopify sells well but books poorly.** Shopify relies on third-party apps for bookings, often at extra monthly cost. Squarespace includes scheduling suited to service businesses. ([NerdWallet, Shopify vs Squarespace](https://www.nerdwallet.com/business/software/learn/shopify-vs-squarespace), checked 2 Dec 2026)

**What this means (my take):** platforms are the right answer more often than developers admit, especially for a straightforward shop. The case for a custom build gets strong for hybrids (bookings plus a shop plus memberships), where stacking apps on a platform gets costly, slow and awkward for the owner. Chapter 6 turns this into a decision guide.

## 9. UK businesses and their websites

- **78% of UK businesses have a website,** up from 68% in 2023-24. The figure is 76% for sole traders, 84% for micro businesses, 92% for small, 97% for medium and 99% for large businesses. Fieldwork with 4,450 businesses, October 2025 to January 2026. ([DSIT, UK Business Data Survey 2026](https://www.gov.uk/government/statistics/uk-business-data-survey-2026/uk-business-data-survey-2026), official statistics, 18 Jun 2026)
- **The smallest businesses are catching up fastest:** micro businesses rose from 74% and sole traders from 65%. (DSIT, as above)
- **Who looks after the site varies.** 29% use a mix of in-house and external help, 27% do it all in-house, 24% rely entirely on an external developer or platform and 17% do it in-house on a platform. (DSIT, as above)
- **Few use cookies to collect personal data:** 12% of businesses that handle personal data and have a website, rising to 40% of large businesses. (DSIT, as above)

**What this means (my take):** around a quarter of sole traders still have no website, and that's the market for dog walkers and small studios. Many businesses already split the work between themselves and outside help. That supports my pitch: a dashboard the owner can run, with me there for the bigger jobs.

## 10. UK rules

*Plain-English notes, not legal advice.*

- **Data (Use and Access) Act 2025.** It became law on 19 June 2025 and came in stages. The ICO confirmed on 19 June 2026 that all its data protection provisions are now in force. ([ICO](https://ico.org.uk/about-the-ico/what-we-do/legislation-we-cover/data-use-and-access-act-2025/the-data-use-and-access-act-2025-what-does-it-mean-for-organisations), updated 19 Jun 2026; [GOV.UK](https://www.gov.uk/guidance/data-use-and-access-act-2025-data-protection-and-privacy-changes), 27 Jun 2025)
- **Some cookies no longer need consent.** Low-risk uses such as first-party statistics (to understand how the site is used) and remembering appearance settings can now be set without asking. The statistics exemption is narrow: it doesn't cover analytics providers that combine your data with other data or use it for their own purposes. Advertising cookies still need consent, and visitors must still be told. ([ICO](https://ico.org.uk/about-the-ico/what-we-do/legislation-we-cover/data-use-and-access-act-2025/the-data-use-and-access-act-2025-what-does-it-mean-for-organisations), as above; [CMS law firm](https://cms.law/en/gbr/legal-updates/uk-data-protection-what-s-changed-what-s-next), checked 2 Dec 2026)
- **Hidden fees and fake reviews are banned.** Since 6 April 2025, under the Digital Markets, Competition and Consumers Act 2024, prices must include unavoidable fees up front ("drip pricing" is banned). Fake or undisclosed incentivised reviews are banned too, and businesses must take reasonable steps to stop fake reviews appearing. The CMA can now fine directly, up to 10% of global turnover. ([CMS law firm](https://cms.law/en/gbr/legal-updates/the-dmcc-act-consumer-elements-come-into-force-from-6-april-2025), 2025; [Cooley](https://www.cooley.com/news/insight/2025/2025-04-14-new-uk-consumer-law-regime-comes-into-force), 14 Apr 2025; [CMS regulatory hub](https://cms.law/en/gbr/publication/cms-interactive-digital-markets-competition-and-consumer-law-regulatory-hub/cms-articles/consumer-law), checked 2 Dec 2026)
- **The CMA is checking.** It swept over a hundred businesses to see whether they have a fake reviews policy, and sent advisory letters about pricing practices. ([Gowling WLG podcast](https://gowlingwlg.com/en/insights-resources/podcasts/2026/fake-reviews-and-pricing-under-the-dmcca-spotlight), 2026)
- **Accessibility in UK law.** The Equality Act 2010 already expects reasonable adjustments for disabled people. The EU's European Accessibility Act has applied since 28 June 2025 to UK businesses selling to EU consumers. Microenterprises providing services (fewer than 10 staff and no more than €2 million turnover or balance sheet) are exempt, but businesses selling products are not. ([Lewis Silkin](https://www.lewissilkin.com/insights/2025/03/05/accessibility-directive-overview-and-compliance-102k2sk), 5 Mar 2025; [CCPC Ireland, microenterprise guidelines](https://www.ccpc.ie/business/enforcement/accessibility/european-accessibility-act-guidelines-for-microenterprises/), checked 2 Dec 2026)
- **Schools must publish set information.** Maintained schools in England must publish specific information on their websites, for example their behaviour policy, governance details and, for secondary schools, careers information. Academies have their own list. ([DfE, What maintained schools must or should publish online](https://www.gov.uk/guidance/what-maintained-schools-must-publish-online), checked 2 Dec 2026)

**What this means (my take):** the rules suit a well-built site. That means a simple cookie banner (or none, if the site only uses first-party statistics), total prices shown up front in booking and checkout, a published reviews policy and a review flow that can't be gamed, accessibility built in, and for schools, a statutory information section the school can keep up to date itself.

## 11. Modern features (added for chapter 05)

- **Google Business Profile chat has gone.** Google switched off chat and call history in Business Profiles on 31 July 2024. Customers still find and contact businesses through Search and Maps by other routes. ([Google Business Profile Help](https://support.google.com/business/answer/14919056), checked 3 Dec 2026)
- **Booking from Google.** Booking tools that partner with Google (Reserve with Google) can add a *Book* button to a Business Profile, usually within a week of linking. ([Google Business Profile Help](https://support.google.com/business/answer/7475773), checked 3 Dec 2026) Some businesses have seen Google add booking links to profiles automatically, sometimes broken. ([Search Engine Roundtable](https://www.seroundtable.com/google-business-profiles-adding-booking-links-42477.html), 9 Nov 2026)
- **Google's own AI search guide.** Google published guidance in May 2026 saying its AI features use the same index and ranking systems as normal search. It names Business Profile, reviews and consistent business details as signals that matter, and says `llms.txt` files, content "chunking" and special AI markup aren't needed. Structured data still matters for rich results. ([WordStream](https://wordstream.com/blog/google-ai-search-guidelines), 2026; [Search Engine Roundtable](https://www.seroundtable.com/google-llms-txt-files-hurt-help-41512.html), 2026)
- **People want a person behind the AI.** In Gartner's survey of 3,566 B2B and B2C customers (February to March 2026), 87% said companies using generative AI for customer service must provide access to a human agent. ([Gartner](https://www.gartner.com/en/newsroom/press-releases/2026-08-04-gartner-survey-finds-87-percent-of-customers-say-companies-using-genai-for-customer-service-must-provide-access-to-a-human-agent0), 4 Aug 2026)
- **Passkeys are mainstream.** The FIDO Alliance estimates 5 billion passkeys in use, and found 90% of consumers aware of them and nearly half having abandoned a purchase over a forgotten password. Its survey covered 11,000 consumers in ten countries, including the UK, in April 2026. ([FIDO Alliance](https://fidoalliance.org/fido-alliance-reports-accelerating-global-passkey-adoption-on-world-passkey-day-2026/), 7 May 2026) Across the 12 companies in its Passkey Index, 36% of sign-ins used a passkey in 2026, against 26% in 2025, described as directional. ([Passkey Index](https://fidoalliance.org/wp-content/uploads/2026/10/Passkey-Index-October-2026.pdf), Oct 2026)
- **Studios to learn from.** Mantis is a New York experience studio working across experiential, digital and brand ([Awwwards](https://www.awwwards.com/mantisnyc), checked 3 Dec 2026). Locomotive, a small, digital-first design agency in Montreal, was named Awwwards Agency of the Year for the seventh year running in February 2025 and won a second Webby. ([Newswire](https://www.newswire.ca/news-releases/locomotive-crowned-awwwards-agency-of-the-year-for-the-7th-year-in-a-row-and-wins-a-second-webby-award-832281317.html), 18 Sep 2025)

**What this means (my take):** the modern features that matter are the ones that remove effort: wallet payments, short booking flows, passkeys and answers without a phone call. AI belongs where it saves a real job, with a person always reachable. For being found, the basics (profile, reviews, clear facts, speed) beat any new file or trick.

## 12. Checkout (added for chapter 04)

- **Seven in ten baskets are abandoned.** Baymard Institute's average across 50 studies published from 2006 to 2025 is 70.22%. ([Baymard Institute](https://baymard.com/blog/cart-abandonment-rate), updated 28 Oct 2026)
- **Why ready buyers give up.** Leaving aside people who were just browsing, US shoppers in Baymard's survey most often gave up because extra costs were too high (40%), delivery was too slow (20%), they didn't trust the site with their card (19%), the site wanted an account (18%), checkout was too long (17%) or the site had errors (17%). Smaller reasons included not seeing the total up front (12%) and too few ways to pay (9%). (Baymard Institute, as above)

**What this means (my take):** most reasons are design problems with design fixes: show the full cost early, allow guest checkout, keep to three steps, offer wallets and test the checkout properly. Delivery speed and returns are business decisions, so I raise them with the owner rather than hide them.

## 13. Platforms, booking tools and custom builds (added for chapter 06)

- **App stacks on Shopify.** Across 422 Shopify stores with at least one app, Hyperspeed detected 5.94 apps on average (median 4), and some stores ran up to 25. Only apps visible in the page code were counted, so the author calls this an undercount. Chat and support widgets, session recording, upsell tools and analytics put the most work on the browser, and stores with shipping, popup and support apps had the lowest average mobile speed scores (273 stores, May 2026). ([Hyperspeed](https://hyperspeed.me/blog/how-many-shopify-apps-the-average-store-have/), 11 Jun 2026) Other 2026 estimates put the average at about six apps (Uptek, via [Exploding Topics](https://explodingtopics.com/blog/shopify-stats), 2026) or six to eight, with 87% of merchants relying on apps ([Craftberry, via Branvas](https://branvas.com/blogs/news/shopify-ecosystem-statistics), 7 Apr 2026).
- **Mindbody** says every plan includes a bookable website, and that its app marketplace reaches more than 3 million monthly active users. It covers drop-ins, memberships, packs, workshops, waitlists and waivers. This is Mindbody's own comparison, so I treat it as a vendor claim. ([Mindbody](https://www.mindbodyonline.com/business/education/comparison/best-yoga-studio-software-2026-10-tools-compared), checked 3 Dec 2026)
- **Momence** is aimed at boutique studios and mixed wellness businesses, with a marketplace, booking, memberships and customer records. (Mindbody's comparison, as above; [Capterra](https://capterra.com/p/229516/Ribbon/), updated 13 Mar 2026)
- **Time To Pet** brings scheduling, invoicing, payments, a client portal and app, GPS check-in and check-out, visit report cards and staff permissions together for pet care businesses. ([Capterra](https://www.capterra.com/p/144329/Time-To-Pet/), updated 27 Apr 2026; [Time To Pet](https://www.timetopet.com/dog-walking-software), checked 3 Dec 2026)
- **Squarespace scheduling (Acuity)** handles one-to-one appointments, classes and group events, and sells packages, gift certificates and subscriptions that clients redeem when they book. It can also be embedded in sites not built on Squarespace. ([Acuity help centre](https://help.acuityscheduling.com/hc/articles/16676930385933), checked 3 Dec 2026; [Acuity features](https://acuityscheduling.com/features), checked 3 Dec 2026)
- **Leaving Squarespace.** The export is a WordPress-format file of pages and posts, products export to a spreadsheet, and the design doesn't export at all. Images can't be downloaded in bulk. ([Comparedge](https://comparedge.com/tools/squarespace/migration), checked 3 Dec 2026; [Swell](https://www.swell.is/content/migrating-squarespace-swell), 23 Sep 2026)
- **Headless Shopify.** A custom front can use Shopify as its back end through the Storefront API, with Shopify handling cart, checkout and orders. Shopify itself says a custom front needs developers to build and maintain it, and takes longer to launch. ([Shopify](https://www.shopify.com/ca/enterprise/blog/headless-commerce), checked 3 Dec 2026; [Shopify, headless ecommerce platforms](https://www.shopify.com/enterprise/blog/headless-ecommerce-platform), checked 3 Dec 2026) Owners lose the drag-and-drop theme editor, so small changes need a developer. ([Shopify Community](https://community.shopify.com/t/to-headless-or-not-to-headless-a-shopify-expert-s-guide-to-the-pros-and-cons/588578), checked 3 Dec 2026)

**What this means (my take):** booking tools are very good at the job they were built for, and their marketplaces can bring in customers, so I'd connect one before rebuilding it. Shop platforms are the same for selling. The cost shows up when a business needs several of these together: apps and tools pile up, pages slow down and the owner's day is split across logins. That's where a custom build, or a custom front with the tool behind it, pays its way.

---

## Still to research

These come up in later steps, and I'll research them when I write each chapter:

- **School-specific needs:** parent payments, the public sector accessibility rules, and how they apply to maintained schools and academies.
- **Modern browser features** that make the build lighter (view transitions, scroll-driven animation, container queries).

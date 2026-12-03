---
title: UK essentials
summary: The rules a UK business website has to follow, in plain English. Not legal advice.
status: ready
in_short:
  - A UK site has to **say who's behind it, look after personal data, be honest about prices and work for disabled people**. None of this is hard when it's built in from the start.
  - Recent changes help small businesses. **Many sites no longer need a cookie banner**, but hidden fees and fake reviews are now banned, and the regulator can fine directly.
  - "**Card details never touch the site.** The payment provider takes them, which keeps the business's security job small."
  - Schools have extra duties. They **must publish set information**, and the forms and services parents use online are covered by the **public sector accessibility rules**.
---

*This chapter explains the rules in plain English so owners know what to ask about. It isn't legal advice, and for anything unusual the business should check with a solicitor or the regulator.*

## Who you are: business details on the site

Customers should be able to see who they're dealing with.

- **Companies must show their registered name on their website,** along with the registered number and registered office address.
- **Sole traders and partnerships** should show the address of their main place of business.
- **Contact details,** including an email address, belong in the footer of every page, not hidden on one page.

I put these in the site footer and in the dashboard's settings, so the owner can update them without me.

## Privacy and personal data

UK data protection law applies to every business that handles personal data, however small. The Data (Use and Access) Act 2025 updated it, and the ICO confirmed in June 2026 that all its data protection changes are now in force.

- **The data protection fee.** Most businesses that handle personal data must pay an annual fee to the ICO, unless they're exempt. The ICO has an online check to see if it applies. It's an easy thing to forget, so I raise it before launch.
- **A plain privacy notice** says what the business collects, why, who it's shared with (such as the payment provider and the booking tool) and how long it's kept.
- **Only what's needed.** Every form asks only for what the business uses, as the [common base](01-the-common-base.md) explains.
- **People's rights are built in.** If a customer asks to see their data, or to be deleted, the owner can do it from the [dashboard](04-owner-dashboard.md) in a couple of taps.

## Cookies and consent

Since the 2025 Act, some low-risk cookies no longer need consent. That includes first-party statistics, which count how the site is used without sharing the data, and remembering a visitor's settings, such as light or dark mode. Visitors must still be told about them, which the privacy notice does.

Advertising and tracking cookies still need consent, and so do analytics providers that combine the data with other data or use it for themselves.

So my default is a site with **no cookie banner at all**: first-party statistics only, and no advertising trackers. If the owner wants advertising cookies, the site asks first, with "Reject" as easy as "Accept".

## Marketing emails

Under the email marketing rules (PECR), a business must not send marketing emails or texts to people without their consent. There's one exception, often called the "soft opt-in": the business can email its own customers about similar products or services, as long as it offered them a way to opt out when it collected their details, and in every message after.

That shapes the forms I build:

- **The newsletter box is unticked by default,** and says plainly what people are signing up for.
- **Checkout and booking offer an opt-out** at the point the email address is collected, so the soft opt-in can be used properly.
- **Every email has a one-click unsubscribe,** and the dashboard keeps a list of people who've opted out, so they're never emailed again.

Since February 2026, charities have a soft opt-in of their own for their charitable purposes. That matters if a client is a charity.

## Accessibility

- **The Equality Act 2010** expects businesses to make reasonable adjustments for disabled people, and that includes their websites.
- **Selling to the EU.** The European Accessibility Act has applied since June 2025 to UK businesses selling to EU consumers. Very small service businesses are exempt, but businesses selling products aren't.
- **Schools and other public bodies** have their own rules, the public sector accessibility regulations. Schools and nurseries are mostly outside them, but the content people need to use the school's services online is covered, such as a form for choosing school meals. Covered content must meet WCAG 2.2, and the school must publish an accessibility statement and keep it up to date.

I build every site to WCAG 2.2 AA, whatever the law requires, because it's cheaper to build in than to fix later. The [design chapter](03-design-and-ux.md) explains how.

## Selling online: prices, cancellations and reviews

**The full price, up front.** Since April 2025, prices must include any fees the customer can't avoid. Adding a booking fee at the last step ("drip pricing") is banned, and the regulator (the CMA) can now fine businesses directly. Every checkout and booking flow I build shows the total from the first step.

**Cancellation rights.** When people buy online, they usually have 14 days to change their minds:

- **Goods:** 14 days from the day they arrive.
- **Services,** such as dog walking or a course of sessions: 14 days from booking. If the customer asks for the service to start within those 14 days and then cancels, the business can charge for what's already been done.
- **Leisure services on a set date,** such as a yoga class or workshop booked for a particular day, don't have to carry the 14-day right. The business's own cancellation rules apply instead, and they must be clear before people pay.

Where a booking falls between these, such as a class pack with no set dates, I ask the owner to check their terms with a solicitor. The site then shows those terms at the right step, and the dashboard applies them the same way every time.

**Honest reviews.** Fake reviews, and reviews that hide an incentive, are banned. Businesses must take reasonable steps to stop fake reviews appearing. So the review flow I build only asks real customers after a real booking or order, shows bad reviews as well as good, and comes with a short published reviews policy.

## Taking payments safely

The safest card details are the ones the site never sees.

- **Cards go straight to the payment provider,** such as Stripe, through its own secure form or its checkout page. The business never stores, sees or handles a card number.
- **That keeps the security standard simple.** The card industry's standard (PCI DSS) has a short self-assessment for businesses that hand all card handling to a provider. Since 2025, those businesses must also confirm their own site can't be used to tamper with the payment form, so I keep payment pages free of third-party scripts.
- **Wallets and stronger checks** such as Apple Pay, Google Pay and the bank's own approval step are handled by the provider too.

The bigger risk for most small businesses isn't the card form but their email inbox:

{% chart cyber-breaches %}

Phishing emails were by far the most common attack, hitting 38% of businesses. Some of the basic defences are down to the business, and some come with a well-built site:

{% chart cyber-controls %}

Every dashboard I build has **passkeys or two-factor sign-in**, roles so staff only see what they need, a history of who changed what, and daily backups. The business's own habits, such as keeping devices updated and spotting phishing, I cover in the handover.

## Checklist before launch

Before a site goes live, I check every one of these:

{% diagram launch-checklist %}

## For the three examples

| | Wagtail & Co | Still Room Yoga | Fernbrook Primary School |
|---|---|---|---|
| **Business details** | Name and address in the footer | Company name, number and registered office in the footer | School name, address, phone and email |
| **Data to watch** | Dogs' health notes and owners' keys and alarm codes, stored securely and seen only by the walker on the job | Health questions before a first class, asked only if needed | Children's details stay in the school's own systems, not the website |
| **Cancellations** | Service rules, with the 14-day right explained at booking | Classes on a set date use the studio's own rules. Packs and memberships get their terms checked | Not selling to the public, so the school's own policies |
| **Extra duties** | None beyond the basics | Reviews policy, if reviews are shown | Information the school must publish, and an accessibility statement for online services |

## Questions to ask the client

- Are you a company, a sole trader or a partnership? What should the footer show?
- Have you paid the ICO data protection fee, or checked whether you need to?
- What personal data do you collect today, where does it live and who sees it?
- Do you want to send marketing emails? Have your current subscribers agreed to them?
- What are your cancellation and refund rules, and has anyone checked them against the 14-day rules?
- Do you sell to customers in the EU?
- Do you collect reviews today? How?
- Who in the business would spot a phishing email, and do you use two-factor sign-in for email and banking?

## Sources

- GOV.UK, [Running a limited company: signs, stationery and promotional material](https://www.gov.uk/running-a-limited-company/signs-stationery-and-promotional-material), checked 3 December 2026; nibusinessinfo.co.uk, [Business websites: legal requirements](https://www.nibusinessinfo.co.uk/content/business-websites-legal-requirements), checked 3 December 2026.
- ICO, [Data protection fee](https://ico.org.uk/fee), checked 3 December 2026; GOV.UK, [Pay the data protection fee](https://www.gov.uk/data-protection-register-notify-ico-personal-data), checked 3 December 2026.
- ICO, [The Data (Use and Access) Act 2025: what does it mean for organisations?](https://ico.org.uk/about-the-ico/what-we-do/legislation-we-cover/data-use-and-access-act-2025/the-data-use-and-access-act-2025-what-does-it-mean-for-organisations), updated 19 June 2026.
- ICO, [Electronic mail marketing](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guide-to-pecr/electronic-and-telephone-marketing/electronic-mail-marketing/), checked 3 December 2026; ICO, [Guidance on direct marketing using electronic mail](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-direct-marketing-using-electronic-mail/), updated 28 April 2026; Lewis Silkin, [The charitable purposes soft opt-in](https://www.lewissilkin.com/insights/2026/05/08/the-charitable-purposes-soft-opt-in-ico-issues-updated-direct-marketing-guidanc-102ms57), 8 May 2026.
- GOV.UK, [Understanding accessibility requirements for public sector bodies](https://www.gov.uk/guidance/accessibility-requirements-for-public-sector-websites-and-apps), checked 3 December 2026; [The Public Sector Bodies (Websites and Mobile Applications) (No. 2) Accessibility Regulations 2018](https://www.legislation.gov.uk/uksi/2018/952/part/1/data.pdf), legislation.gov.uk.
- [The Consumer Contracts (Information, Cancellation and Additional Charges) Regulations 2013, Part 3](https://www.legislation.gov.uk/uksi/2013/3134/part/3), legislation.gov.uk, up to date to 15 April 2026; Which?, [Consumer Contracts Regulations](https://www.which.co.uk/consumer-rights/regulation/consumer-contracts-regulation), checked 3 December 2026.
- PCI Security Standards Council, [Important updates announced for merchants validating to SAQ A](https://blog.pcisecuritystandards.org/important-updates-announced-for-merchants-validating-to-self-assessment-questionnaire-a), checked 3 December 2026; Adyen, [SAQ A eligibility](https://docs.adyen.com/development-resources/pci-dss-compliance-guide/saq-a-eligibility), checked 3 December 2026.
- DSIT and Home Office, [Cyber Security Breaches Survey 2025/2026](https://www.gov.uk/government/statistics/cyber-security-breaches-survey-20252026/cyber-security-breaches-survey-20252026), official statistics, 30 April 2026. 2,112 businesses surveyed from August to December 2025. Grouping the controls by who covers them is my judgement.
- The rules on drip pricing, fake reviews, cookies, the European Accessibility Act and what schools must publish are sourced in section 10 of the [research notes](https://github.com/ShazMoghaddam/website-blueprint/blob/main/research/sources.md#10-uk-rules).

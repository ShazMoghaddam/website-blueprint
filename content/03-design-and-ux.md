---
title: Design and user experience
summary: How the site looks, feels and works for visitors, on phones first.
status: ready
in_short:
  - Design for **a phone held in one hand** first. More than half of UK web traffic is on phones, and the main action belongs at the bottom of the screen, where a thumb reaches.
  - Make the next step obvious. Use **visible navigation in the customer's own words**, and **one main action per page**.
  - Build **accessibility** in from day one, to WCAG 2.2 AA. The six most common failures on the web are all cheap to avoid when they're designed out.
  - The 2026 look is confident colour and type, **summary first**, dark mode designed properly and calm motion. **Speed** is part of the design, not an afterthought.
---

## Navigation people understand without thinking

Visitors arrive with one question, such as "Can I book Thursday?", "Is school open on Friday?" or "What's for sale near the station?". Navigation's job is to get them to the answer without making them think.

- **Use the customer's words.** *Timetable*, *Term dates* and *Book a viewing* work. *Our offering* and *Explore* don't.
- **Keep the main links visible.** In Nielsen Norman Group's tests with 179 people, hiding a site's main navigation behind a menu icon cut how often people found it almost in half. It also made tasks take longer and feel harder ([NN/g](https://www.nngroup.com/articles/hamburger-menus/), 2016). On a phone, I show the top three or four links as a visible row and put the rest under a menu that says *Menu*. On a computer, nothing is hidden.
- **Add search where there's a lot to find,** such as a shop with many products or a list of properties.
- **Use the footer for everything else:** contact details, opening hours, the address, policies and legal pages.

## Phone first, thumb first

{% chart device-share %}

Designing for phones first is about more than small screens. It's about how people hold them. Steven Hoober watched 1,333 people using their phones in public. 49% held the phone in one hand and tapped with their thumb, 36% cradled it in one hand and tapped with the other, and 15% used both thumbs. People also switched between grips all the time ([UXmatters](https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php), 2013). It's an older study, but it's still the most widely used evidence on how people hold their phones.

{% diagram thumb-zone %}

What that means in practice:

- **Put the main action at the bottom.** A bar at the bottom of the screen that stays put as you scroll keeps *Book a class* or *Buy now* in reach, on every page.
- **Make targets big enough.** WCAG 2.2 sets a minimum of 24 by 24 pixels for things people tap ([W3C](https://www.w3.org/TR/WCAG22/#target-size-minimum), 2023). I aim for around 44, with space between targets.
- **Make forms easy on a phone.** Show the right keyboard (numbers for a phone number, an @ for an email address), let the phone fill in saved details, and offer Apple Pay and Google Pay so most people never type a card number.

## Accessibility from day one

An accessible site works for everyone, including people who use a screen reader, a keyboard, larger text or a slow connection, and anyone using their phone in bright sun. Most of the web still gets the basics wrong.

{% chart accessibility-trend %}

The failures are the same every year, and they're all cheap to avoid when they're designed out from the start:

{% chart accessibility-failures %}

| Common failure | How I design it out |
|---|---|
| Low contrast text | Colours are chosen and checked for contrast before any page is built, in light and dark mode |
| Missing alt text | Every image added in the dashboard asks for a short description |
| Missing form labels | Every field has a visible label. A greyed-out example inside the box isn't enough |
| Empty links and buttons | Icon-only buttons get a hidden text name that screen readers announce |
| Missing page language | Set once in the template, for every page |

On top of those, I check that every page works with just a keyboard, that you can always see where you are on the page, that motion is turned down for people who ask their device for less, and that the writing is plain. The standard I build to is WCAG 2.2 AA. [UK essentials](07-uk-essentials.md) covers what UK law expects.

## The look in 2026

Trends come and go, but a few in 2026 are useful because they make a site easier to use, not just newer looking.

- **Colour as a system, not one accent.** Brands are using bold, full palettes with a clear job for each colour: action, information, warning and success ([Figma](https://www.figma.com/resource-library/web-design-trends/), late 2025; [Webflow](https://webflow.com/blog/web-design-trends-2026), December 2025). I set the palette once, check its contrast and use it everywhere, including in charts and the dashboard.
- **Confident type.** Big, expressive headings with calm, readable text underneath, at no smaller than 16 pixels on a phone. I use two typefaces at most, served from the site itself so nothing is sent to a font company.
- **Summary first.** A short summary at the top, then the detail, for people who scan. This blueprint does it with the *In short* box at the top of every chapter.
- **Dark mode, designed.** Many people now expect a dark version. It needs its own colours rather than an inverted copy of the light ones. Every mockup below has both, so switch your device to dark mode to see them.
- **Calm, purposeful motion.** Small movements that confirm an action, such as a button settling or a basket count ticking up. Nothing that slows the page or makes people feel sick, and all of it turned down for people who ask their device for less.
- **Details that are hard to copy.** A custom illustration, a hand-drawn diagram or a live tile says more about a business than a stock template ([Webflow](https://webflow.com/blog/web-design-trends-2026), December 2025).

What I avoid, whatever's in fashion: hiding the main links behind clever menus, rotating carousels on the home page (anything after the first slide is easy to miss), video that plays with sound by itself, and pop-ups before a visitor has read a word.

## Speed is part of the design

A slow page is a design problem: people leave before they see anything. Google's Core Web Vitals measure three things. How quickly the main content appears (LCP, aim for 2.5 seconds or less), how quickly the page responds to a tap (INP, aim for 200 milliseconds or less) and how much the layout jumps around while it loads (CLS, aim for 0.1 or less). A page passes when it hits all three for at least three in four visits ([web.dev](https://web.dev/vitals/), checked 3 December 2026).

{% chart core-web-vitals %}

Fewer than half of sites pass on phones, so passing them is an easy way to beat the competition. How I keep a site fast:

- Images are resized for each screen and saved in modern formats.
- Fonts are few, small and served from the site itself.
- Pages are built lean, without heavy page builders or piles of third-party scripts.
- Every launch has a speed budget, checked on a mid-range phone, not just on my computer.

## For the three examples

Here are the home screens, designed at a real phone width. For these mockups I've swapped Wagtail & Co for **Larchmere Homes**, a fictional estate agent. Wagtail & Co's home screen would look a lot like Still Room Yoga's, since both are booking-led, while an estate agent shows the one module the others don't use: listings.

The three also show three design personalities a client might choose from, all built on the same rules (navigation in their words, the main action at the bottom, accessible colours):

- **Calm** (Fernbrook Primary School): warm neutrals and quiet type, with one bright colour saved for what matters.
- **Vibrant** (Larchmere Homes): bold colour blocks and real photography doing the selling.
- **Experimental** (Still Room Yoga): a gradient, oversized type and live motion, for a brand that wants to feel different.

{% mockups still-room-yoga fernbrook-primary larchmere-homes %}

They're made with my own open-source tools. The breathing dots are [Orbs](https://github.com/ShazMoghaddam/orbs), the clock and calendar are live [Bezel](https://github.com/ShazMoghaddam/bezel) tiles, and the "24" is drawn in [KNOK](https://github.com/ShazMoghaddam/knok-matrix) digits. The scripts are served from this site and load only on this page. The house photos are of a real London home, used with permission, with their location data removed.

- **Still Room Yoga** leads with today, because "Can I get to a class today?" is the first question. Every class card shows spaces left, so nobody taps into a full class, and the pack balance sits in view to nudge a renewal. The motion is slow and calm, and it stops for anyone whose device asks for less. *Book a class* stays at the bottom on every page.
- **Fernbrook Primary School** leads with this week's notice, because a closure matters more than a welcome message. The four jobs parents come for are big buttons, and the statutory information the school must publish is one tap away, not buried.
- **Larchmere Homes** leads with search, because that's what buyers come to do. Filters stay visible, a real photo sells each home better than any words, each listing shows the facts that decide a viewing (price, distance to the station, energy rating) and a free valuation, the agent's most valuable lead, is always in reach.
- **Wagtail & Co** follows the same pattern as Still Room Yoga: the next walk, spaces in today's day care and *Book a walk* at the bottom, with a strip of treats and food under the bookings.

## Questions to ask the client

- What are the three questions customers ask most before they buy, book or visit?
- What's the one action you most want a visitor to take?
- Which words do your customers use for what you offer?
- Do you have brand colours, fonts and a logo? Are they working for you, or due a refresh?
- Do you have good photos of your place, team and products, or do we need a shoot?
- Do any of your customers have access needs we should design for in particular?
- Which websites, in any industry, do you enjoy using, and why?
- Is there anything on your current site that customers complain about or get stuck on?

## Sources

- StatCounter Global Stats, [desktop, mobile and tablet share, United Kingdom](https://gs.statcounter.com/platform-market-share/desktop-mobile-tablet/united-kingdom), November 2026.
- Nielsen Norman Group, [Hamburger menus and hidden navigation hurt UX metrics](https://www.nngroup.com/articles/hamburger-menus/), 2016 (study run December 2015).
- Steven Hoober, [How do users really hold mobile devices?](https://www.uxmatters.com/mt/archives/2013/02/how-do-users-really-hold-mobile-devices.php), UXmatters, 18 February 2013.
- W3C, [Web Content Accessibility Guidelines (WCAG) 2.2](https://www.w3.org/TR/WCAG22/), Recommendation, October 2023.
- WebAIM, [The WebAIM Million 2026](https://webaim.org/projects/million/), updated 30 March 2026.
- Figma, [Top web design trends for 2026](https://www.figma.com/resource-library/web-design-trends/), late 2025, checked 2 December 2026.
- Webflow, [8 web design trends to watch in 2026](https://webflow.com/blog/web-design-trends-2026), updated 23 December 2025.
- Google, [Web Vitals](https://web.dev/vitals/) and [how the thresholds were defined](https://web.dev/defining-core-web-vitals-thresholds/) (updated 7 May 2025), checked 3 December 2026.
- HTTP Archive, [Web Almanac 2025: Performance](https://almanac.httparchive.org/de/2025/performance), published 15 January 2026.
- More detail is in the [research notes](https://github.com/ShazMoghaddam/website-blueprint/blob/main/research/sources.md).

---
title: The owner dashboard
summary: What the business manages behind the scenes, and how to make it easy enough that they actually use it.
status: ready
in_short:
  - A dashboard has three jobs. It shows **today** at a glance, makes everyday changes **take seconds** and makes it **impossible to break the site**.
  - Owners change words, photos, prices, stock and timetables through **simple forms, not a page builder**, with preview, undo and history.
  - Bookings, orders, customers and messages live **in one place**, with roles so staff see only what they need.
  - It's designed **phone first**, because owners run their business between walks, classes and viewings. Every client gets the same tested design with their own colours.
---

## What owners need from a dashboard

When an owner opens the dashboard, they want answers to three questions, in this order:

1. **What's happening today?** Today's bookings, new orders, messages waiting and anything that needs attention.
2. **How do I change this?** A price, a photo, a class time, an opening hour, in seconds, from a phone.
3. **Will I break anything?** No. The dashboard is built so that's not possible.

Everything else, such as reports and settings, sits one step further away. If the dashboard doesn't answer those three questions, owners stop using it and go back to phoning me, which costs them time and money.

## Updating images, descriptions and prices

Owners edit content through **forms made for each thing**: a product has a name, photos, a description, a price and sizes, and a class has a time, a teacher, a room and a capacity. They don't get a blank page builder where one wrong drag wrecks the layout.

- **Photos are resized automatically** for every screen, and each one asks for a short description for people who can't see it. That fixes one of the most common accessibility failures on the web before it happens.
- **Prices can be scheduled,** such as a Black Friday price from Friday to Monday that ends by itself. The full price, with any fees, is always what customers see.
- **Every change can be previewed** on a phone-sized view before it goes live, and undone afterwards. The history shows who changed what, and when.
- **Drafts are allowed.** A new product or class can be prepared and published later.

## Sales, stock and orders

- **Orders arrive in one list,** with what was bought, how it's being delivered or collected, and its status.
- **Refunds take one tap.** They go back through the payment provider, so the owner never handles card details.
- **Stock counts itself.** Every sale lowers the stock, and the owner gets an alert before something sells out.
- **Sales are shown simply:** this week against last week, best sellers and packs sold, not a wall of numbers.

### The checkout behind the orders

The orders in the dashboard come from the checkout, and that's where most online shops lose people.

{% chart abandonment-rate %}

{% chart checkout-reasons %}

Most of those reasons are design problems with design fixes. So every checkout I build shows the full cost early, lets people buy as a guest, keeps to three steps and offers the ways people actually pay:

{% diagram checkout-flow %}

## Timetables, bookings and cancellations

For booking businesses, this is the heart of the dashboard.

- **Repeating sessions are set up once.** For example, "Vinyasa, every Tuesday at 18:00, 18 places, with Jon" repeats until it's changed, and holidays are blocked out in one go.
- **Capacity is enforced.** The site never sells the 19th place in an 18-place class.
- **Waiting lists fill themselves.** When someone cancels, the next person is offered the space automatically.
- **Cancellation rules are the owner's.** The owner sets how late people can cancel, whether a deposit is kept and when reminders go out, and the site applies them the same way every time.
- **Staff and rooms are booked too,** so two classes can't land in one room, and a walker can't be in two places at once.
- **It syncs with the owner's calendar,** so bookings appear on their phone like any other appointment.

## Customers and messages

- **One inbox** for enquiries from the site, with each customer's history alongside: past bookings, orders and notes.
- **Customer records** show who agreed to marketing emails, and only those people are sent them.
- **Data rights are built in.** If a customer asks for their data, or asks to be deleted, the owner can do it in a couple of taps, as UK data protection law requires. [UK essentials](07-uk-essentials.md) explains the rules.

## Roles: owner, staff and helpers

Not everyone needs to see everything. Each person gets their own login, ideally with a passkey, and a role:

| Role | Can do | Can't do |
|---|---|---|
| **Owner** | Everything, including prices, payments, staff and settings | Nothing is hidden from the owner |
| **Manager** | Bookings, orders, stock, content and customers | Change payment settings or remove the owner |
| **Staff** | See and manage their own sessions and today's bookings, mark attendance | See takings or other staff's details |
| **Content helper** | Edit news, photos and descriptions | See customers, orders or money |

When someone leaves, their access is removed in one tap, without changing anyone else's password.

## Built so it can't break

The dashboard has guard rails, so owners can make changes confidently:

- **Structured content:** words and photos go into set places, so the design always holds together.
- **Checks before publishing:** a missing image description, an empty price or a heading in the wrong order gets flagged.
- **Preview, undo and history** on everything.
- **Sensible limits:** a price of £0, a class with no capacity or a sale ending before it starts is caught before it's saved.

## Phone first

Owners run their business on the move, so I design the dashboard for a phone first, with the main tabs at the bottom where a thumb reaches. Every client gets the same tested dashboard design, with their own accent colour. That means it's quicker to build, easier to train people on and easier for me to look after, while the customer-facing site is where each business gets its own personality.

{% mockups wagtail-dashboard stillroom-dashboard fernbrook-dashboard %}

The charts inside these dashboards are drawn with [Bezel Charts](https://github.com/ShazMoghaddam/bezel-charts), which I also use for every chart in this blueprint. The figures in them are made-up examples.

## For the three examples

| | Wagtail & Co | Still Room Yoga | Fernbrook Primary School |
|---|---|---|---|
| **Opens on** | Today: walks by route, day care places, messages | Insights: takings, tonight's classes, waiting lists | Website: news, required information, enquiries |
| **Changed most** | Walk slots, stock, prices | Timetable, teachers, packs | News, letters, term dates, policies |
| **Roles** | Owner, walkers (own walks only) | Owner, manager, teachers (own classes) | Office (everything), teachers (news only) |
| **Alerts** | Low stock, new dog enquiries | Full classes, freed spaces | Documents due for review, new admissions enquiries |

## Questions to ask the client

- What do you check first thing every morning?
- Which changes do you make most often, and how long do they take now?
- Who else needs access, and what should each person be able to see and change?
- How do you handle cancellations, deposits and no-shows today?
- How do you keep track of stock? What happens when something runs out?
- What would you like an alert about, and what would just be noise?
- Will you mostly use the dashboard on a phone, a tablet or a computer?
- Who will we train, and would short videos help alongside a live session?

## Sources

- Baymard Institute, [Cart abandonment rate: 50 statistics and why people abandon](https://baymard.com/blog/cart-abandonment-rate), updated 28 October 2026. The abandonment rate is an average of 50 studies from 2006 to 2025, and the reasons come from Baymard's own survey of US online shoppers. Grouping the reasons into "a better checkout" and "the business" is my judgement.
- WebAIM, [The WebAIM Million 2026](https://webaim.org/projects/million/), updated 30 March 2026 (missing image descriptions).
- More detail is in the [research notes](https://github.com/ShazMoghaddam/website-blueprint/blob/main/research/sources.md).

# Data

The figures behind the charts. One CSV per chart, one row per value. The findings behind them are in [research/sources.md](../research/sources.md).

## Columns every file has

| Column | What it holds |
|---|---|
| `estimate` | `no` for a sourced figure. `yes` for my own estimate, which must also say so in the chapter text. |
| `source` | Who published it. "(via …)" means I read it in a report of the original. |
| `source_url` | Where to check it (`https://` only). |
| `published` | When the source was published or last updated: `YYYY`, `YYYY-MM` or `YYYY-MM-DD`. |
| `checked` | When I last checked the figure against the source: `YYYY-MM-DD`. |

`tests/test_data.py` fails if any row is missing one of these, if a date isn't in one of the formats above, or if an estimate's source doesn't say it's my estimate (`Shaz Moghaddam (my estimate)`).

## Files

| File | What it shows | Scope |
|---|---|---|
| `business-modules.csv` | Which modules each business type needs: core, optional or not needed. **My estimate** | 8 business types, Dec 2026 |
| `cart-abandonment-rate.csv` | Average share of online baskets never bought | 50 studies, 2006 to 2025 |
| `checkout-abandonment.csv` | Why shoppers who were ready to buy gave up at checkout. `fixed_by` is my grouping | US, Baymard 2026 |
| `uk-device-share.csv` | Share of web page views by device | UK, Nov 2026 |
| `uk-online-payment-mix.csv` | Share of online spending by payment method, 2025 and 2030 forecast | UK |
| `uk-business-websites.csv` | Share of businesses with a website, by size | UK, 2023-24 and 2025-26 |
| `uk-website-management.csv` | Who looks after the website, by business size | UK, 2025-26 |
| `accessibility-failures.csv` | Share of the top million home pages with detectable WCAG failures | Global, 2019 to 2026 |
| `accessibility-top-failures-2026.csv` | The six most common accessibility failures | Global, 2026 |
| `core-web-vitals.csv` | Share of sites with good Core Web Vitals | Global, 2023 to 2025 |
| `cms-share.csv` | Share of websites by platform | Global, Dec 2026 |
| `shopify-apps-per-store.csv` | Shopify stores by number of apps detected on the page, in bands I chose | 422 stores, 2026 |
| `build-options.csv` | How five ways of building a site compare: weak, OK or strong. **My estimate** | Dec 2026 |
| `uk-cyber-breaches.csv` | Share of businesses that identified a cyber breach or attack in the past year, by size | UK, 2025/26 |
| `uk-cyber-controls.csv` | Share of businesses with each basic security control. `covered_by` is my grouping | UK, 2025/26 |
| `project-timeline.csv` | Weeks per stage for a typical bookings site. **My estimate** | Dec 2026 |
| `wordpress-vulnerabilities.csv` | New security vulnerabilities found in WordPress, its plugins and themes, per year | Global, 2022 to 2025 |
| `search-ai-summaries.csv` | What people did next on Google, with and without an AI summary | US, March 2025 |
| `passkeys.csv` | Share of sign-ins made with a passkey, across the companies in the FIDO Alliance's index | 12 companies, 2025 and 2026 |
| `local-discovery.csv` | How people find and check local businesses | US, 2025 and 2026 |

## Notes

- Shares that come from rounded figures may not add up to exactly 100.
- `accessibility-failures.csv`: WebAIM's report page states 2019, 2025 and 2026 directly. The 2020 to 2024 values come from a published table compiled from the earlier annual reports, so their rows name that source.
- US-only figures are labelled as such wherever they're used. UK behaviour is likely to be similar, but I don't claim it is.

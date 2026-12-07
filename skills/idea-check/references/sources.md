# Evidence sources

All free, no account or sign-up. In environments with a shell (Claude Code, the desktop app with a connected folder) the research engine `scripts/research.py` queries them directly and returns structured JSON with source URL, date and status. Elsewhere use the web-search fallback in the last column.

| Source | Engine command | What it measures | How to read it | Limits | Fallback without a shell (web search) |
|---|---|---|---|---|---|
| Hacker News (Algolia API) | `hn` | Discussion volume last 12 months vs the 12 before; top threads; Ask HN questions | Rising mentions and Ask HN threads with many comments = live pain among tech buyers | Tech-heavy audience; mentions ≠ buyers | `site:news.ycombinator.com <keywords>` |
| Apple App Store (iTunes Search API) | `appstore --country <cc>` | Apps, sellers, list prices, rating, number of ratings, release and update dates | Many apps with 10k+ ratings = proven consumer demand and a crowded store; old apps not updated = weak incumbents | About 20 calls a minute; list price, not revenue | `site:apps.apple.com <keywords>` |
| GitHub (search API) | `github` | Open-source projects, stars, last activity | Strong, active open-source alternatives lower willingness to pay for technical buyers; abandoned ones signal unmet need | About 10 searches a minute without sign-in | `site:github.com <keywords>` |
| npm registry and downloads | `npm` (with `--dev` in `scan`) | Packages and monthly downloads | Developer adoption of a technical building block | Developer tools only | `<keywords> npm package` |
| Stack Exchange API | `stack --site <site>` | Number of questions and the most-voted ones | Many unanswered or highly viewed questions = recurring pain; use `webapps`, `superuser`, `softwarerecs`, `money`, `travel` etc. for non-developer topics | 300 requests a day per IP | `site:stackexchange.com <keywords>` |
| GDELT DOC 2.0 (news) | `news` | News coverage volume by month for the last year, recent articles | Rising coverage = growing attention, new rules or new entrants | Coverage ≠ demand; about one request per 5 seconds | `<keywords> news <current year>` |
| Wikipedia pageviews (Wikimedia API) | `wiki --lang <code>` | Monthly views of the topic's article, year-over-year change | Proxy for public interest trend (a free substitute for search-trend tools) | Awareness, not purchase intent; needs a matching article | Open the article's "Page information" / pageviews tool link for the user |
| WordPress.org plugin directory | `wordpress` | Plugins, active installs, ratings | Demand inside the WordPress market; installs show adoption | WordPress ideas only | `site:wordpress.org/plugins <keywords>` |
| Internet Archive (Wayback CDX) | `wayback <domain>` | First capture of a competitor's site, years active | Incumbent age: 10+ years = entrenched; under 2 years = young market | Site age ≠ company age | Ask the user to open `web.archive.org/web/*/<domain>` |
| Internet Archive, pricing page | `pricing-history <url>` | Dates the pricing page content changed, snapshot links | Frequent changes or price rises = pricing power or churn pressure; open two snapshots to compare | Content change ≠ price change; check snapshots | Ask the user to open the snapshot list link |
| World Bank indicators | `country <ISO2>` | Population, share of internet users, GDP per head | Sizing a local market and price level | Country level only | `<country> population internet users World Bank` |
| Competitor pricing pages | (web fetch) | Plans and prices | Benchmarks for Money and Demand | Must be opened, not guessed | Web search `<competitor> pricing` |
| Reviews: G2, Capterra, Trustpilot, app reviews | (web search) | Complaints and praise | Gaps: what users hate about incumbents | Read a sample, quote nothing long | `<competitor> reviews complaints` |
| Reddit, Product Hunt, Indie Hackers | (web search) | Pain posts, launches, founder revenue posts | Pain language, recent launches, revenue claims (label as claims) | Self-reported numbers | `site:reddit.com <keywords> alternative`, `site:producthunt.com <keywords>`, `site:indiehackers.com <keywords>` |

## Paid sources for consideration (not used)

Similarweb (traffic), Semrush or Ahrefs (search volume, keyword difficulty), Crunchbase (funding), Exploding Topics or Glimpse (trend data), Sensor Tower or Appfigures (app revenue estimates), SparkToro (audience channels). Mention one only when the user asks how to go deeper.

## Status values

Every engine result has a `status`: OK, EMPTY, NOT_FOUND, RATE_LIMITED, NETWORK_ERROR, BAD_RESPONSE, BLOCKED_BY_PLUGIN. Anything other than OK means that source did not contribute evidence; say so in the report's evidence line and never fill the gap from memory.

<p align="center"><img src=".claude-plugin/icon.png" width="120" alt="Noozex"></p>

# Noozex — startup idea decision engine for Claude

**Check an idea against the live market before you build it.** Noozex pulls real evidence from free public data — discussions, app stores, open-source projects, questions people ask, news coverage, interest trends, competitors' pricing pages and their history — scores the idea 0–10 with a build tier 1–5, and shows **how to enter the niche** given that competition. Then it keeps your ideas in a portfolio with a cache of rejected ones and re-checks them as the market moves.

Not a chatbot opinion: every number has a source and a date, every verdict states its evidence strength and ends with one cheap test and a kill criterion.

## Install

**Claude app (web, desktop):** Plugins → add a marketplace from a GitHub repository → `xelA31B/noozex` → install **Noozex**. Once approved in the Claude directory, search for **Noozex** in Plugins.

**Claude Code (VS Code or terminal):**

```
/plugin marketplace add xelA31B/noozex
/plugin install noozex@noozex
```

No accounts or sign-up. The research engine and the portfolio need `python3` (preinstalled on macOS and most Linux).

## Commands

| Command | What it does |
|---|---|
| `/noozex:check <idea>` | Live research, competitors and prices, market signals, score, tier, how to enter, test before building |
| `/noozex:signals <keywords> [country]` | Raw market signals from free public data, with sources |
| `/noozex:portfolio [section or idea]` | Your ideas: portfolio, needs more work, cache |
| `/noozex:top [N]` | What to start now — re-checks the leaders before recommending |
| `/noozex:recheck [idea, due or cache]` | What changed in the market since the last check, proposed score changes |
| `/noozex:schedule` | Automatic re-checks on a frequency, day, time and delivery you choose |

You can also just describe an idea in plain words, in any language — the skill starts on its own.

## Where the evidence comes from

Free, no sign-up, queried directly by the built-in research engine (`scripts/research.py`, Python standard library only):

| Source | What it adds |
|---|---|
| Hacker News (Algolia API) | Discussion volume and 12-month trend, top threads, Ask HN pain questions |
| Apple App Store (iTunes Search API) | Competing apps, prices, ratings and rating counts by country |
| GitHub search | Open-source alternatives, stars, activity |
| npm registry | Developer packages and monthly downloads |
| Stack Exchange API | Questions people ask, views, unanswered pain |
| GDELT news | News coverage volume and trend, recent articles |
| Wikipedia pageviews (Wikimedia) | Public interest trend over 24 months |
| WordPress.org plugins | Active installs and ratings |
| Internet Archive (Wayback) | Competitors' site age and pricing-page change history |
| World Bank | Population, internet use and GDP per head for market sizing |

Plus web search and page reads for competitors' pricing pages, reviews (G2, Capterra, Trustpilot, app reviews), Reddit, Product Hunt and Indie Hackers.

**Paid sources for consideration (not used):** Similarweb (traffic), Semrush or Ahrefs (search volume), Crunchbase (funding), Exploding Topics or Glimpse (trends), Sensor Tower or Appfigures (app revenue), SparkToro (audiences).

## How an idea is scored

| Factor | Weight |
|---|---|
| Demand & willingness to pay | 25 % |
| Room to enter (gap, no free giant) | 20 % |
| Reach — first 100 users cheaply | 15 % |
| Money — payer, price, repeat revenue | 15 % |
| Fit & feasibility for **your** budget and skills | 15 % |
| Risk — legal, platform, trust | 10 % |

Each factor has evidence-based anchors; a factor without evidence is scored conservatively and marked unverified. **Evidence strength** (strong, medium, weak) is shown with every verdict; weak evidence makes the verdict provisional.

**Tier:** 1 no code · 2 simple build in days · 3 app with accounts and payments · 4 marketplace, real-time or many integrations · 5 hardware, heavy ML or regulated.

On first use Noozex asks three questions — budget, skills, market and who pays — and scores every idea against that profile.

## Where it works best

- **Claude Code or the Claude desktop app with a project folder:** full experience — the research engine queries all sources directly, and the portfolio is saved in your folder.
- **Claude app on web or phone:** checks run with web search instead of the engine, and the portfolio is kept in the conversation (or in a spreadsheet or document if your Claude offers them). The report says which sources could not be queried.

## Your data

Everything stays in your project folder: `noozex/portfolio.json` (source of truth, with a `.bak` copy), `noozex/PORTFOLIO.md` (readable version) and `noozex/cache/` (public data cached for 24 hours). The engine contacts only the public services listed above, sends only your search keywords, and never runs anything it downloads. Noozex records an idea or a change **only after you approve it**.

## Reports

Concise, in the language of your request, presented as a branded HTML report where supported.

## Limits

- Scores are judgment backed by evidence, not a forecast. A 3/10 idea can still win with the right angle — that is why every report includes a way in.
- Public data has blind spots (private revenue, closed communities, non-English markets). Noozex says what it could not verify.
- Free services have rate limits (for example about 20 App Store and 10 GitHub searches a minute); the engine paces requests and caches results.

## Version history

See [CHANGELOG.md](CHANGELOG.md).

## License

MIT

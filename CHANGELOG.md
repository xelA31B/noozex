# Changelog

## 0.2.0 — 2026-12-07
- Research engine (`scripts/research.py`): live evidence from free, keyless public sources — Hacker News, App Store, GitHub, npm, Stack Exchange, GDELT news, Wikipedia pageviews, WordPress.org, Internet Archive (site age, pricing-page history), World Bank. Allow-listed hosts, polite pacing, 24-hour cache, status for every source.
- New command `/noozex:signals`.
- Evidence-based scoring anchors and evidence strength (strong, medium, weak; weak = provisional).
- Market-signals table and evidence line in every report; branded HTML report.
- Re-checks compare stored signals with today's.
- Works without a shell (web-search fallbacks, portfolio in the conversation).
- Untrusted-content rules for everything read during research.
- Portfolio script: numeric score validation, clear "not found" errors, profile validation, backup file.
- Privacy policy, terms, displayName, icon, quoted command metadata, install steps for the Claude app.

## 0.1.0
- First version: idea check, portfolio, re-checks, schedule.

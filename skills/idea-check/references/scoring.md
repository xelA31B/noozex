# Scoring rubric

Score each factor 0–10 using the anchors below, then weight. Each factor score must cite at least one piece of evidence from this check (engine result, fetched page or search result with URL); a factor with no evidence is scored conservatively (at most 4) and marked **unverified**.

| Factor | Weight | 9–10 | 6–8 | 3–5 | 0–2 |
|---|---|---|---|---|---|
| Demand & willingness to pay | 25 % | 3+ competitors with public paid plans **and** fresh pain signals (Ask HN, Stack Exchange, Reddit, reviews within 12 months) **and** stable or rising interest (HN, Wikipedia, news trend) | Paid competitors **or** strong pain signals, not both | Mostly free tools, few discussions, flat or falling interest | No sign of pain or payment |
| Room to enter | 20 % | Incumbents leave a named segment or job underserved (review complaints, abandoned open-source, stale apps); no free giant bundling it | Crowded, but a specific angle is visible and defensible | Crowded with mature players or strong open-source alternatives | A free giant or platform owner does it well |
| Reach | 15 % | A named channel where the first 100 buyers gather, with size evidence (community, directory, marketplace, app-store category, search demand) | Channel exists but costly or slow | Only paid ads or cold outreach | No identifiable channel |
| Money | 15 % | Clear payer, competitor price benchmarks support a healthy price, repeat revenue | Payer clear, price pressure from free tools | One-off or low price, unclear payer | No one pays |
| Fit & feasibility | 15 % | Tier 1–2 and fully within the owner's budget and skills | Tier 3, feasible with effort | Tier 4 or outside skills | Tier 5 or far beyond budget |
| Risk | 10 % | No serious legal, platform or trust risk | Manageable risk with known steps | Material risk (regulation, platform rules, liability) | Blocking risk |

Total = Σ(weight × factor score), rounded to 0.5.

## Evidence strength

Count the independent sources that returned usable evidence in this check (engine sources with status OK, competitor pages opened, review pages read).

| Strength | Rule | How to show the verdict |
|---|---|---|
| Strong | 5+ sources, every factor has evidence | Normal verdict |
| Medium | 3–4 sources, or one factor unverified | Verdict plus "medium evidence" |
| Weak | 0–2 sources, or two or more factors unverified | Verdict labelled **provisional**; recommend what to check before deciding |

## Reading the signals

- App with 10k+ ratings, or WordPress plugin with 100k+ installs, or npm package with 1M+ monthly downloads = proven demand **and** a strong incumbent.
- Popular open-source alternative updated in the last 6 months = technical buyers may not pay; position for non-technical buyers or as a hosted service.
- Ask HN or Stack Exchange questions with many views and no accepted answer = unsolved pain.
- Interest falling 30 %+ year over year (Wikipedia, HN, news) = shrinking or saturated topic; rising 30 %+ = growing.
- Competitor site captured since 10+ years ago = entrenched incumbent; pricing page changed several times in a year = price experimentation or pressure.
- Revenue claims from founders' posts are claims: label them, never treat as fact.

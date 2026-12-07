# Portfolio files

The portfolio lives in the `noozex/` folder of the current project. Claude reads and writes these files with its file tools.

- `noozex/portfolio.json` — source of truth.
- `noozex/portfolio.json.bak` — copy of the previous version, written before every change.
- `noozex/PORTFOLIO.md` — readable version, regenerated after every change.

## portfolio.json

```json
{
  "version": 1,
  "profile": {"budget": "$200 per idea, evenings", "skills": "not a programmer, builds with Claude Code", "market": "Hungary, individuals pay"},
  "next_id": 3,
  "ideas": [
    {
      "id": 1,
      "name": "Idea name",
      "summary": "one line",
      "market": "country or segment",
      "score": 5.0,
      "tier": "3 (2 for MVP)",
      "evidence": "medium",
      "section": "main",
      "status": "Demand test",
      "competitors": [{"name": "X", "note": "$24.99/month, 300+ courses"}],
      "signals": {"hn_mentions_12m": 120, "appstore_top_ratings": 51234, "checked": "2026-12-07"},
      "entry_plan": "...",
      "next_action": "...",
      "kill_criteria": "fewer than 2 pre-orders in 3 weeks",
      "sources": ["https://..."],
      "recheck_every_days": 30,
      "created_at": "2026-12-07",
      "checked_at": "2026-12-07",
      "next_recheck": "2027-01-06",
      "notes": [{"date": "2026-12-07", "text": "..."}],
      "history": [{"date": "2026-12-07", "event": "created", "changes": {}, "reason": "first check"}]
    }
  ]
}
```

Rules:
- `section` is one of `main` (portfolio), `rework` (needs more work), `cache` (rejected or parked).
- `score` is a number from 0 to 10 (0.5 steps); never store it as text.
- New idea: take `next_id`, then increase it by one. Never reuse an id.
- Every change to score, tier, status or section appends a `history` entry with the old and new values and a short `reason`.
- `next_recheck` = `checked_at` + `recheck_every_days` (90 for cache, 30 for active ideas by default).
- "Reject" means move to `cache`; delete an idea only when the user asks.
- If `portfolio.json` is not valid JSON, stop and offer to restore `portfolio.json.bak`.

## PORTFOLIO.md

```
# Noozex — idea portfolio
_Updated <date>_

## Owner profile
- budget · skills · market

## Portfolio (<n>)
| # | Idea | Score | Tier | Evidence | Status | Checked |

## Needs more work (<n>)
(same table)

## Cache — rejected or parked (<n>)
(same table)

## Details
### <id>. <name>
- Summary · Market · Entry plan · Next action · Kill criteria · Next re-check
- Competitors: name — note; …
- Notes (dated) · Sources
```

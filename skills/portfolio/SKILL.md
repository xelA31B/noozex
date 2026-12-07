---
name: portfolio
description: >
  Manage the user's startup idea portfolio kept by Noozex: list ideas with score, tier and status, show
  one idea, change score, tier or status, add approved notes, move ideas between portfolio, needs more
  work and cache, and recommend the top ideas to start now. Use for "show my ideas", "what's in the
  cache", "update the score", "move to cache", "what should I start now", or /noozex:portfolio and
  /noozex:top. Also triggers in Russian ("покажи мои идеи", "что в кеше", "что начинать сейчас") and
  Hungarian.
metadata:
  version: "0.2.0"
---

# Noozex — portfolio

The portfolio lives in `./noozex/portfolio.json` of the current folder and is rendered to
`./noozex/PORTFOLIO.md` after every change. All changes go through the script:

```
S="${CLAUDE_PLUGIN_ROOT}/scripts/portfolio.py"
python3 "$S" list [main|rework|cache|all]
python3 "$S" show <id or name>
python3 "$S" top 3
python3 "$S" due
```

Writes take JSON on stdin:

```bash
python3 "$S" upsert <<'EOF'
{"id": 4, "score": 5, "tier": "3", "reason": "new competitor data"}
EOF

python3 "$S" note <<'EOF'
{"id": 4, "text": "..."}
EOF

python3 "$S" move <<'EOF'
{"id": 4, "section": "cache", "status": "Parked until spring"}
EOF
```

Answer in the user's language, short, conclusion first.

**Without a shell** (Claude app on web or phone) the script cannot run: ask the user to paste their portfolio table, work on it in the conversation, and return the updated table; if the environment offers spreadsheets or documents (artifacts), offer to keep the portfolio there.

## Rules

- **Change only what the user explicitly approved.** A note or score you proposed is not approved
  until the user says so. Approving one change does not approve the others you suggested.
- Every score change gets a short `reason` — the history keeps old values, so the user can see why.
- Never delete an idea unless the user asks to delete it. "Reject" means move to `cache`.
- When asked for a list, show the table from the script; add one line of summary at most.

## "What should I start now?" (/noozex:top)

1. Read `top 5` and the profile.
2. Re-check the facts behind the leaders before recommending: run `research.py scan` (or the
   web-search fallbacks) and a quick search for new competitors or price changes on each of the top 3. If a score is stale (checked more than
   30 days ago) or based on an older version of the idea, say so and correct it — do not rank on
   an outdated number.
3. Recommend at most 3, ranked by: fit with who-pays preference in the profile, cost and time to a
   money signal, then score. For each: why now, the first test, and its kill criterion.
4. Say plainly which one to focus on; the others run in the background or wait.
5. Offer to update any score you corrected — and change it only after the user agrees.

"""Offline tests for scripts/research.py: every source is parsed from canned responses.
Run: python3 tests/test_research.py"""
import importlib.util
import os
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("research", os.path.join(HERE, "..", "scripts", "research.py"))
R = importlib.util.module_from_spec(spec)
spec.loader.exec_module(R)
os.environ["NOOZEX_DIR"] = tempfile.mkdtemp()
NOW = int(time.time())

CANNED = {
    "hn.algolia.com": lambda u: {"nbHits": 120 if "hitsPerPage=0" in u else 2,
                                 "hits": [{"title": "Ask HN: invoicing pain", "points": 50, "num_comments": 30,
                                           "created_at": "2026-05-01T00:00:00Z", "objectID": "1", "url": None}]},
    "itunes.apple.com": lambda u: {"results": [{"trackName": "Invoice Maker", "sellerName": "X", "formattedPrice": "Free",
                                                "averageUserRating": 4.72, "userRatingCount": 51234,
                                                "releaseDate": "2019-01-01T00:00:00Z", "primaryGenreName": "Business",
                                                "trackViewUrl": "https://apps.apple.com/app/1"}]},
    "api.github.com": lambda u: {"total_count": 3, "items": [{"full_name": "a/b", "stargazers_count": 10,
                                                             "pushed_at": "2026-01-01T00:00:00Z", "html_url": "https://github.com/a/b",
                                                             "license": None, "description": "x"}]},
    "registry.npmjs.org": lambda u: {"objects": [{"package": {"name": "@s/p", "description": "d", "version": "1.0.0",
                                                               "date": "2026-01-01T00:00:00Z"}}]},
    "api.npmjs.org": lambda u: {"downloads": 999},
    "api.stackexchange.com": lambda u: {"total": 77} if "filter=total" in u else
        {"quota_remaining": 290, "items": [{"title": "How to automate invoices", "score": 5, "view_count": 900,
                                            "answer_count": 1, "is_answered": True, "creation_date": NOW, "link": "https://so/1"}]},
    "api.gdeltproject.org": lambda u: {"timeline": [{"data": [{"date": f"2026{m:02d}01T000000Z", "value": m} for m in range(1, 13)]}]}
        if "timelinevolraw" in u else {"articles": [{"title": "News", "domain": "n.com", "seendate": "20261101T000000Z", "url": "https://n.com/a"}]},
    "en.wikipedia.org": lambda u: ["invoice", ["Invoice"], [""], ["https://en.wikipedia.org/wiki/Invoice"]],
    "wikimedia.org": lambda u: {"items": [{"timestamp": f"{2024 + i // 12}{i % 12 + 1:02d}0100", "views": 1000 + 10 * i} for i in range(24)]},
    "api.wordpress.org": lambda u: {"plugins": [{"name": "WP Invoice", "active_installs": 20000, "rating": 90, "num_ratings": 40,
                                                 "last_updated": "2026-10-01 1:00pm GMT", "slug": "wp-invoice"}]},
    "web.archive.org": lambda u: [["timestamp", "digest", "statuscode"], ["20180105000000", "A", "200"], ["20240203000000", "B", "200"]]
        if "digest" in u else [["timestamp"], ["20150101000000"], ["2016"]],
    "api.worldbank.org": lambda u: [{}, [{"value": 9600000, "date": "2025"}]],
}


def fake_get(url, expect="json"):
    host = R.urllib.parse.urlparse(url).hostname
    if host not in R.ALLOWED_HOSTS and not host.endswith(R.WIKI_SUFFIX):
        return "BLOCKED_BY_PLUGIN", None, url
    return "OK", CANNED[host](url), url


REAL_GET = R.get
R.get = fake_get
p = f = 0


def check(name, cond):
    global p, f
    print(("  ok   " if cond else "  FAIL ") + name)
    p, f = p + bool(cond), f + (not cond)


h = R.hn("invoice")
check("hn counts and trend", h["mentions_last_12m"] == 120 and h["trend_pct"] == 0 and h["top_stories"][0]["hn"].endswith("id=1"))
a = R.appstore("invoice")
check("appstore parses rating and count", a["apps"][0]["rating"] == 4.7 and a["apps"][0]["ratings_count"] == 51234)
g = R.github("invoice")
check("github parses repos", g["total_repos"] == 3 and g["top_repos"][0]["stars"] == 10)
n = R.npm("invoice")
check("npm scoped package downloads", n["packages"][0]["downloads_last_month"] == 999)
s = R.stack("invoice", "webapps")
check("stack total and items", s["total_questions"] == 77 and s["top_questions"][0]["views"] == 900)
nw = R.news("invoice")
check("gdelt monthly and trend", len(nw["articles_by_month"]) == 12 and nw["trend_second_half_vs_first_pct"] > 0)
w = R.wiki("invoice")
check("wikipedia yoy", w["article"] == "Invoice" and w["yoy_pct"] is not None and w["views_last_12m"] > 0)
wp = R.wordpress("invoice")
check("wordpress installs", wp["plugins"][0]["active_installs"] == 20000)
wb = R.wayback("https://example.com/")
check("wayback first capture", wb["first_capture"] == "2015-01-01" and wb["domain"] == "example.com")
ph = R.pricing_history("example.com/pricing")
check("pricing history changes", ph["content_changes"] == 2 and "web.archive.org/web/2024" in ph["changes"][-1]["snapshot"])
c = R.country("hu")
check("world bank indicators", c["population"]["value"] == 9600000 and c["country"] == "HU")
sc = R.scan("invoice", dev=True)
check("scan bundles 6 sources with statuses", len(sc["evidence"]) == 6 and all(v == "OK" for v in sc["statuses"].values()))
st, _, _ = REAL_GET("https://evil.example.com/x")
check("non-allow-listed host refused", st == "BLOCKED_BY_PLUGIN")
check("clip shortens long text", len(R.clip("x" * 500)) == R.SNIPPET)
print(f"{p} passed, {f} failed")
sys.exit(1 if f else 0)

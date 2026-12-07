#!/usr/bin/env python3
"""Noozex portfolio store: one JSON file per project folder, rendered to Markdown.

Data lives in ./noozex/ of the current folder (override with NOOZEX_DIR).
Writes take JSON on stdin so names and notes in any language need no shell quoting.

  portfolio.py init
  portfolio.py profile                 < {"budget": "...", ...}      set/merge owner profile
  portfolio.py upsert                  < {"name": ..., "score": ...}  add or update an idea
  portfolio.py note                    < {"id": 3, "text": "..."}
  portfolio.py move                    < {"id": 3, "section": "cache", "status": "..."}
  portfolio.py delete                  < {"id": 3}
  portfolio.py list [main|rework|cache|all]
  portfolio.py show <id|name>
  portfolio.py top [N]
  portfolio.py due                     ideas whose re-check date has come
  portfolio.py render                  write noozex/PORTFOLIO.md
"""
import datetime as dt
import json
import os
import sys

SECTIONS = {"main": "Portfolio", "rework": "Needs more work", "cache": "Cache (rejected / parked)"}
FIELDS = ["name", "summary", "score", "tier", "status", "section", "entry_plan", "next_action",
          "kill_criteria", "competitors", "sources", "recheck_every_days", "market", "signals",
          "evidence"]


def home():
    d = os.environ.get("NOOZEX_DIR") or os.path.join(os.getcwd(), "noozex")
    os.makedirs(d, exist_ok=True)
    return d


def path():
    return os.path.join(home(), "portfolio.json")


def today():
    return dt.date.today().isoformat()


def load():
    try:
        with open(path(), encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return {"version": 1, "profile": {}, "next_id": 1, "ideas": []}
    except ValueError:
        sys.exit(f"error: {path()} is not valid JSON; restore it from {path()}.bak")


def save(db):
    if os.path.exists(path()):
        try:
            with open(path(), encoding="utf-8") as src, open(path() + ".bak", "w", encoding="utf-8") as dst:
                dst.write(src.read())
        except OSError:
            pass
    tmp = path() + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(db, f, ensure_ascii=False, indent=2)
    os.replace(tmp, path())
    render(db, quiet=True)


def stdin_json():
    raw = sys.stdin.read().strip()
    if not raw:
        sys.exit("error: expected JSON on stdin")
    try:
        return json.loads(raw)
    except ValueError as e:
        sys.exit(f"error: invalid JSON on stdin: {e}")


def find(db, key):
    key = str(key).strip()
    for i in db["ideas"]:
        if str(i["id"]) == key or i["name"].lower() == key.lower():
            return i
    return None


def next_recheck(idea):
    days = idea.get("recheck_every_days")
    if not days:
        return None
    base = dt.date.fromisoformat(idea.get("checked_at") or today())
    return (base + dt.timedelta(days=int(days))).isoformat()


def number(v, field):
    if v is None or isinstance(v, (int, float)) and not isinstance(v, bool):
        return v
    try:
        return float(str(v).replace(",", "."))
    except ValueError:
        sys.exit(f"error: {field} must be a number, got {v!r}")


def upsert(db, data):
    if not isinstance(data, dict):
        sys.exit("error: expected a JSON object")
    if "score" in data:
        data["score"] = number(data["score"], "score")
        if data["score"] is not None and not 0 <= data["score"] <= 10:
            sys.exit("error: score must be between 0 and 10")
    if "id" in data:
        idea = find(db, data["id"])
        if idea is None:
            sys.exit(f"error: idea #{data['id']} not found")
    else:
        idea = find(db, data["name"]) if data.get("name") else None
    if idea is None:
        if not data.get("name"):
            sys.exit("error: new idea needs a name")
        idea = {"id": db["next_id"], "created_at": today(), "section": "main", "notes": [], "history": []}
        db["next_id"] += 1
        db["ideas"].append(idea)
        created = True
    else:
        created = False
    if data.get("section") and data["section"] not in SECTIONS:
        sys.exit(f"error: section must be one of {', '.join(SECTIONS)}")
    old = {k: idea.get(k) for k in ("score", "tier", "status", "section")}
    for k in FIELDS:
        if k in data:
            idea[k] = data[k]
    if data.get("checked") or created:
        idea["checked_at"] = today()
    idea["next_recheck"] = next_recheck(idea)
    changes = {k: [old[k], idea.get(k)] for k in old if old[k] != idea.get(k) and not created}
    if created or changes:
        idea["history"].append({"date": today(), "event": "created" if created else "updated",
                                "changes": changes, "reason": data.get("reason", "")})
    if data.get("note"):
        idea["notes"].append({"date": today(), "text": data["note"]})
    return idea, created


def fmt_score(i):
    s = i.get("score")
    return "—" if s is None else (f"{s:g}" if isinstance(s, (int, float)) else str(s))


def table(ideas):
    if not ideas:
        return "(empty)"
    rows = ["| # | Idea | Score | Tier | Status | Checked |", "|---|---|---|---|---|---|"]
    for i in ideas:
        rows.append(f"| {i['id']} | {i['name']} | {fmt_score(i)} | {i.get('tier', '—')} | "
                    f"{i.get('status', '—')} | {i.get('checked_at', '—')} |")
    return "\n".join(rows)


def render(db, quiet=False):
    out = ["# Noozex — idea portfolio", "", f"_Updated {today()}_", ""]
    p = db.get("profile") or {}
    if p:
        out += ["## Owner profile", ""] + [f"- **{k}:** {v}" for k, v in p.items()] + [""]
    for sec, title in SECTIONS.items():
        ideas = [i for i in db["ideas"] if i.get("section") == sec]
        out += [f"## {title} ({len(ideas)})", "", table(ideas), ""]
    out += ["## Details", ""]
    for i in db["ideas"]:
        out.append(f"### {i['id']}. {i['name']}")
        for label, key in (("Summary", "summary"), ("Market", "market"), ("Entry plan", "entry_plan"),
                           ("Next action", "next_action"), ("Kill criteria", "kill_criteria"),
                           ("Next re-check", "next_recheck")):
            if i.get(key):
                out.append(f"- **{label}:** {i[key]}")
        if i.get("competitors"):
            out.append("- **Competitors:** " + "; ".join(
                c if isinstance(c, str) else f"{c.get('name')} — {c.get('note', '')}".rstrip(" —")
                for c in i["competitors"]))
        for n in i.get("notes", []):
            out.append(f"- Note ({n['date']}): {n['text']}")
        if i.get("sources"):
            out.append("- Sources: " + ", ".join(i["sources"]))
        out.append("")
    with open(os.path.join(home(), "PORTFOLIO.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    if not quiet:
        print(os.path.join(home(), "PORTFOLIO.md"))


def main():
    a = sys.argv[1:]
    cmd = a[0] if a else "help"
    db = load()
    if cmd == "init":
        save(db)
        print(f"ready: {path()}")
    elif cmd == "profile":
        d = stdin_json()
        if not isinstance(d, dict):
            sys.exit("error: profile must be a JSON object")
        db.setdefault("profile", {}).update(d)
        save(db)
        print(json.dumps(db["profile"], ensure_ascii=False, indent=2))
    elif cmd == "get-profile":
        print(json.dumps(db.get("profile") or {}, ensure_ascii=False, indent=2))
    elif cmd == "upsert":
        idea, created = upsert(db, stdin_json())
        save(db)
        print(f"{'added' if created else 'updated'} #{idea['id']} {idea['name']}")
    elif cmd == "note":
        d = stdin_json()
        if not isinstance(d, dict) or not d.get("text"):
            sys.exit("error: expected {\"id\": ..., \"text\": ...}")
        idea = find(db, d.get("id", d.get("name", "")))
        if not idea:
            sys.exit("error: idea not found")
        idea["notes"].append({"date": today(), "text": d["text"]})
        save(db)
        print(f"note added to #{idea['id']}")
    elif cmd == "move":
        d = stdin_json()
        idea = find(db, d.get("id", d.get("name", "")))
        if not idea:
            sys.exit("error: idea not found")
        upsert(db, {"id": idea["id"], **{k: v for k, v in d.items() if k != "id"}})
        save(db)
        print(f"#{idea['id']} -> {idea['section']}")
    elif cmd == "delete":
        d = stdin_json()
        idea = find(db, d.get("id", d.get("name", "")))
        if not idea:
            sys.exit("error: idea not found")
        db["ideas"].remove(idea)
        save(db)
        print(f"deleted #{idea['id']} {idea['name']}")
    elif cmd == "list":
        sec = a[1] if len(a) > 1 else "all"
        for s, title in SECTIONS.items():
            if sec in ("all", s):
                ideas = [i for i in db["ideas"] if i.get("section") == s]
                print(f"## {title} ({len(ideas)})\n{table(ideas)}\n")
    elif cmd == "show":
        idea = find(db, " ".join(a[1:]))
        if not idea:
            sys.exit("error: idea not found")
        print(json.dumps(idea, ensure_ascii=False, indent=2))
    elif cmd == "top":
        n = int(a[1]) if len(a) > 1 else 3
        ideas = [i for i in db["ideas"] if i.get("section") == "main" and isinstance(i.get("score"), (int, float))]
        ideas.sort(key=lambda i: (-i["score"], str(i.get("tier", ""))))
        print(table(ideas[:n]))
    elif cmd == "due":
        ideas = [i for i in db["ideas"] if i.get("next_recheck") and i["next_recheck"] <= today()]
        print(table(ideas))
    elif cmd == "render":
        render(db)
    else:
        print(__doc__)


if __name__ == "__main__":
    main()

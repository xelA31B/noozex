#!/bin/bash
# Tests for scripts/portfolio.py: tests/test_portfolio.sh
set -u
S="$(cd "$(dirname "$0")/.." && pwd)/scripts/portfolio.py"
export NOOZEX_DIR="$(mktemp -d)"
p=0; f=0
ok(){ echo "  ok   $1"; p=$((p+1)); }; bad(){ echo "  FAIL $1"; f=$((f+1)); }
python3 "$S" init >/dev/null && ok init || bad init
echo '{"budget":"$200","market":"English-speaking"}' | python3 "$S" profile >/dev/null
python3 "$S" get-profile | grep -q '\$200' && ok profile || bad profile
python3 "$S" upsert <<'J' | grep -q "added #1" && ok "add idea" || bad "add idea"
{"name":"Карта стоматологов","summary":"медтуризм","score":3,"tier":"3","section":"cache","status":"Кеш","recheck_every_days":90,"competitors":[{"name":"WhatClinic","note":"мало отзывов"}]}
J
python3 "$S" upsert <<'J' >/dev/null
{"name":"BoomGate","score":5,"tier":"4 (3 MVP)","section":"main","status":"В разработке","recheck_every_days":30}
J
python3 "$S" upsert <<'J' >/dev/null
{"name":"SKILL","score":6.5,"tier":"3","section":"main","status":"В работе"}
J
python3 "$S" upsert <<'J' | grep -q "updated #2" && ok "update by name" || bad "update by name"
{"name":"BoomGate","score":5.5,"reason":"re-check"}
J
python3 "$S" show 2 | grep -q 're-check' && ok "history keeps reason" || bad history
python3 "$S" top 2 | sed -n 3p | grep -q SKILL && ok "top sorted by score" || bad top
echo '{"id":1,"section":"main","status":"Ожидание"}' | python3 "$S" move >/dev/null
python3 "$S" list main | grep -q "Карта" && ok "move to main" || bad move
echo '{"id":1,"text":"проверить Шопрон"}' | python3 "$S" note >/dev/null
grep -q "Шопрон" "$NOOZEX_DIR/PORTFOLIO.md" && ok "note rendered in Markdown" || bad render
python3 "$S" upsert <<'J' 2>&1 | grep -q "section must be" && ok "bad section rejected" || bad "section validation"
{"name":"X","section":"trash"}
J
python3 - "$NOOZEX_DIR" <<'PY'
import json,sys,datetime as dt
p=sys.argv[1]+"/portfolio.json"; d=json.load(open(p))
d["ideas"][0]["next_recheck"]=(dt.date.today()-dt.timedelta(days=1)).isoformat()
json.dump(d,open(p,"w"),ensure_ascii=False)
PY
python3 "$S" due | grep -q "Карта" && ok "due list" || bad due
echo '{"id":3}' | python3 "$S" delete | grep -q "deleted #3" && ok delete || bad delete
echo '{"name":"Str","score":"6,5","section":"main"}' | python3 "$S" upsert >/dev/null
python3 "$S" top 5 | grep -q "Str" && ok "string score coerced" || bad "score coercion"
echo '{"id":99,"score":5}' | python3 "$S" upsert 2>&1 | grep -q "#99 not found" && ok "unknown id reported" || bad "unknown id"
echo '[1]' | python3 "$S" profile 2>&1 | grep -q "must be a JSON object" && ok "bad profile rejected" || bad "profile validation"
echo '{"name":"Big","score":12}' | python3 "$S" upsert 2>&1 | grep -q "between 0 and 10" && ok "score range checked" || bad "score range"
[ -f "$NOOZEX_DIR/portfolio.json.bak" ] && ok "backup kept" || bad backup
echo "$p passed, $f failed"; rm -rf "$NOOZEX_DIR"; [ $f = 0 ]

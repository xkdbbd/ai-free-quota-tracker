#!/usr/bin/env python3
"""Query the free-quota dataset. Usage:
  python3 query.py            # list all platforms
  python3 query.py daily      # only daily-reset platforms
  python3 query.py login      # only login-triggered claims
  python3 query.py 可灵        # search by name/company/category
"""
import json, sys, pathlib
data = json.loads((pathlib.Path(__file__).parent / "data/platforms.json").read_text(encoding="utf-8"))
q = sys.argv[1] if len(sys.argv) > 1 else ""
rows = [p for p in data["platforms"] if not q or q.lower() in json.dumps(p, ensure_ascii=False).lower()]
print(f"数据更新: {data['updated']}  共 {len(rows)} 家")
for p in rows:
    print(f"- {p['name']}（{p['company']}）{p['free_quota']}｜重置:{p['reset']}｜领取:{p['claim']}｜{p['expires']}｜{p['url']}")

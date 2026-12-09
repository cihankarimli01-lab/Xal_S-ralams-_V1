import csv, glob, json, os, re

os.makedirs("docs/data", exist_ok=True)
for fn in glob.glob("top_reqib_*.csv"):
    d = re.search(r"(\d{4}-\d{2}-\d{2})", fn).group(1)
    with open(fn, encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        try:
            r["detal"] = json.loads(r.get("detal") or "[]")
        except Exception:
            r["detal"] = []
    with open(f"docs/data/{d}.json", "w", encoding="utf-8") as o:
        json.dump(rows, o, ensure_ascii=False)
dates = sorted(re.search(r"(\d{4}-\d{2}-\d{2})", p).group(1) for p in glob.glob("docs/data/2*.json"))
with open("docs/data/index.json", "w") as o:
    json.dump(dates, o)

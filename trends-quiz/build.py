#!/usr/bin/env python3
"""Build a studynow site: one index.html holding the whole class.

Usage: python3 build.py course.py OUT_DIR
course.py defines COURSE (see the skill). app.html must sit next to this script.
Pictures named in notes ({"img": "img/x.png"}) are read from beside course.py and inlined.
"""
import sys, os, json, re, runpy, base64, subprocess, datetime

HERE = os.path.dirname(os.path.abspath(__file__))
src, out = sys.argv[1], sys.argv[2]
C = runpy.run_path(src)["COURSE"]
base = os.path.dirname(os.path.abspath(src))
problems, notes = [], []
DASH = re.compile(r"\s[—–-]\s|—")

def texts(o):
    if isinstance(o, str): yield o
    elif isinstance(o, list):
        for x in o: yield from texts(x)
    elif isinstance(o, dict):
        for k, v in o.items():
            if k not in ("img", "id", "date"): yield from texts(v)

ids = set()
for t in C["tests"]:
    if not re.fullmatch(r"[a-z0-9]+", t.get("id", "")): problems.append(f"test id {t.get('id')!r} must be lowercase letters and digits")
    if t["id"] in ("home", "settings", "sidebar", "customize", "upgrade", "downloads"): problems.append(f"test id {t['id']} is reserved")
    try: datetime.date.fromisoformat(t["date"])
    except Exception: problems.append(f"{t['id']}: date must be YYYY-MM-DD")
    if not 3 <= len(t["topics"]) <= 7: notes.append(f"{t['id']}: {len(t['topics'])} topics, aim for 3 to 7")
    for tp in t["topics"]:
        tid = tp.get("id", "")
        if not re.fullmatch(r"[a-z0-9]+", tid) or tid in ids: problems.append(f"{t['id']}: missing, repeated or invalid topic id {tid!r}")
        ids.add(tid)
        if not tp.get("notes"): problems.append(f"{tid}: no notes")
        cards = tp.get("cards", [])
        if len(cards) < 6: problems.append(f"{tid}: fewer than 6 short questions (the check and the retest need different ones)")
        fronts = [c[0].strip().lower() for c in cards]
        if len(fronts) != len(set(fronts)): problems.append(f"{tid}: repeated question")
        if not tp.get("written"): notes.append(f"{tid}: no written question; add one if the real test has written answers")
        for w in tp.get("written", []):
            if not w.get("model"): problems.append(f"{tid}: written question without a model answer")
            if not w.get("marks"): notes.append(f"{tid}: written question without marking points")
        for p in tp.get("passages", []):
            if not p.get("text") or len(p.get("qs", [])) < 3: problems.append(f"{tid}: a passage needs text and at least 3 questions")
            if any(not q.get("model") for q in p.get("qs", [])): problems.append(f"{tid}: passage question without a model answer")
        if not any(k in b for b in tp["notes"] for k in ("img", "ex", "table")): notes.append(f"{tid}: no picture, worked example or table in the notes")
        for b in tp["notes"]:
            if "img" in b and not b["img"].startswith("data:"):
                p = os.path.join(base, b["img"])
                if not os.path.exists(p): problems.append(f"{tid}: missing image {b['img']}"); continue
                if os.path.getsize(p) > 200_000: notes.append(f"{tid}: {b['img']} is over 200 KB")
                ext = "jpeg" if p.lower().endswith((".jpg", ".jpeg")) else "svg+xml" if p.endswith(".svg") else "png"
                b["img"] = f"data:image/{ext};base64," + base64.b64encode(open(p, "rb").read()).decode()
        for s in texts({k: v for k, v in tp.items()}):
            if not s.startswith("data:") and DASH.search(s): notes.append(f"{tid}: dash used as punctuation: {s[:60]}")

page = open(os.path.join(HERE, "app.html"), encoding="utf-8").read()
a, b = page.index("/*DATA*/"), page.index("/*END*/")
data = json.dumps(C, ensure_ascii=False).replace("</", "<\\/")
page = page[:a] + data + page[b + len("/*END*/"):]
os.makedirs(out, exist_ok=True)
open(os.path.join(out, "index.html"), "w", encoding="utf-8").write(page)

js = "\n;\n".join("{" + x + "\n}" for x in re.findall(r"<script>(.*?)</script>", page, re.S))
chk = os.path.join(out, ".check.js"); open(chk, "w", encoding="utf-8").write(js)
try:
    r = subprocess.run(["node", "--check", chk], capture_output=True, text=True)
    if r.returncode: problems.append("script does not parse: " + r.stderr[:300])
except FileNotFoundError:
    notes.append("node not found, parse check skipped")
os.remove(chk)

nt = sum(len(t["topics"]) for t in C["tests"])
nq = sum(len(tp.get("cards", [])) + len(tp.get("written", [])) + sum(len(p["qs"]) for p in tp.get("passages", [])) for t in C["tests"] for tp in t["topics"])
print(f"Built {out}/index.html: {len(C['tests'])} test(s), {nt} topics, {nq} questions, {os.path.getsize(os.path.join(out, 'index.html')) // 1024} KB")
for n in notes: print("note:", n)
for p in problems: print("PROBLEM:", p)
sys.exit(1 if problems else 0)

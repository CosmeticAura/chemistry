# Shareable version of course.py: same lessons, no personal results, progress kept per person.
import os, re, runpy
COURSE = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), "course.py"))["COURSE"]
for k in ("profile", "plan"):
    COURSE.pop(k, None)
COURSE["sync"] = False  # each person keeps their own progress in their browser
for t in COURSE["tests"]:
    t.pop("seed", None)
    for tp in t["topics"]:
        tp["notes"] = [n for n in tp.get("notes", []) if not (isinstance(n, dict) and "fix" in n)]
_sub = [(r"\bHe is a capable 15 year old\. ", ""), (r"\bHe\b", "The student"), (r"\bhe\b", "the student"),
        (r"\bHis\b", "Their"), (r"\bhis\b", "their"), (r"\bhim\b", "them")]
for k in ("tutorBase", "markrule", "tutorRules"):
    for a, b in _sub:
        COURSE[k] = re.sub(a, b, COURSE[k])
COURSE["days"] = [{**d, "text": d["text"]} for d in COURSE["days"]]
COURSE["key"] = "Chemistry-shared"

# Builds game/index.html: the tap-to-answer chem game, from quiz_bank.MC.
import json, os, re, hashlib

TOPICS = [
 ("radius", "Atomic radius", "heat-radius",
  "Size depends on two things: energy levels and Zeff, the pull from the nucleus. Going down a group adds an energy level, so atoms get bigger. Going across a period the energy level stays the same but Zeff goes up and pulls it in, so atoms get smaller. Biggest at the bottom left, smallest at the top right."),
 ("ie", "Ionization energy", "heat-ie",
  "Ionization energy is the energy it takes to pull one electron off an atom. Small atoms with a high Zeff hold on tight. So it is highest at the top right and lowest at the bottom left, the opposite of radius."),
 ("en", "Electronegativity", "heat-en",
  "Electronegativity is how hard an atom pulls on shared electrons in a bond. It follows the same pattern as ionization energy: fluorine is highest, cesium is lowest. Metallic character is the opposite, highest at the bottom left."),
 ("react", "Reactivity", "react",
  "Metals react by losing electrons, so the metal that loses most easily wins: bottom left, like cesium. Nonmetals react by gaining electrons, so the strongest puller wins: top right, fluorine. Noble gases already have 8 valence electrons and barely react."),
 ("ions", "Ions and ion size", "react",
  "Metals lose electrons and become smaller positive ions. Nonmetals gain electrons and become bigger negative ions. Only electrons change. The protons never change."),
 ("groups", "Groups and blocks", "groups",
  "Columns are groups: same valence electrons, so similar behavior. Rows are periods: same number of energy levels. Group 1 is the alkali metals, group 2 the alkaline earth metals, 17 the halogens, 18 the noble gases. The s block is on the left, the p block on the right, the d block in the middle."),
 ("atoms", "Atoms and the table", "atom",
  "The atomic number is the number of protons, and it decides which element it is. A neutral atom has as many electrons as protons. Neutrons equal the mass number minus the atomic number."),
 ("history", "Metals, nonmetals, history", "metals",
  "Metals are on the left of the stair step line: shiny, bendable, good conductors. Nonmetals are on the right: dull and brittle. Metalloids sit on the line and act like a bit of both. Mendeleev left gaps for elements nobody had found yet, like germanium."),
]

data = {"topics": [{"id": i, "title": t, "vis": v, "idea": idea,
                     "qs": []}
                    for i, t, v, idea in TOPICS]}

# Pre-recorded voice: every spoken line becomes audio/<id>.mp3 (made by tts/gen.mjs).
SUB = str.maketrans("₀₁₂₃₄₅₆₇₈₉", "0123456789")
def speak(t):
    t = t.translate(SUB)
    for a, b in [("²⁻", " two minus"), ("²⁺", " two plus"), ("³⁺", " three plus"), ("³⁻", " three minus"), ("⁺", " plus"), ("⁻", " minus"),
                 ("Zeff", "Z eff"), ("kJ/mol", "kilojoules per mole"), (" − ", " minus "), ("+7", "plus 7"), ("+1", "plus 1"), ("+2", "plus 2"), ("+5", "plus 5")]:
        t = t.replace(a, b)
    return t
clips = {}
def clip(text):
    k = hashlib.sha1(text.encode()).hexdigest()[:10]
    clips[k] = speak(text)
    return k
clip("Right.")
for t in data["topics"]:
    t["ia"] = clip(t["idea"])
data["right"] = clip("Right.")
import importlib.util
_spec = importlib.util.spec_from_file_location("course", os.path.join(os.path.dirname(os.path.abspath(__file__)), "course.py"))
_c = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_c)
data["facts"] = _c.COURSE["tests"][0]["must"]
_tps = {tp["id"]: tp for tp in _c.COURSE["tests"][0]["topics"]}
for t in data["topics"]:
    # Not on the quiz (CosmeticAura, Dec 7): the ionization equation.
    _cards = [c for c in _tps[t["id"]]["cards"] if c[0] != "Write the equation for ionization energy."]
    t["qs"] = [{"q": q, "a": an, "acc": acc, "why": why, "qa": clip(q), "wa": clip(why), "na": clip("Not quite. The answer is " + an + ".")} for q, an, acc, why in _cards]
    assert len(t["qs"]) >= 10, t["id"]
    t["wr"] = [{"q": w["q"], "model": w["model"], "marks": w["marks"], "qa": clip(w["q"]), "ma": clip(w["model"])} for w in _tps[t["id"]].get("written", [])]
    assert t["wr"], t["id"]
    _dump = [("Coulombic attraction depends on charge and distance" if d.startswith("Ionization equation:") else d) for d in _tps[t["id"]]["dump"]]
    t["dump"] = [{"p": d, "a": clip(d)} for d in _dump]
data["fa"] = [clip(f) for f in data["facts"]]
data["fintro"] = clip("Here is everything you need to know for the quiz. Listen once, then sleep.")


json.dump(clips, open("game_clips.json", "w"), ensure_ascii=False, indent=0)

# Pack the recorded clips: one file per topic plus "common", so each topic loads in one small request.
groups = {"common": [data["right"], data["fintro"]] + data["fa"]}
for t in data["topics"]:
    ids = [t["ia"]] + [x for q in t["qs"] for x in (q["qa"], q["wa"], q["na"])] + [x for w in t["wr"] for x in (w["qa"], w["ma"])] + [d["a"] for d in t["dump"]]
    groups[t["id"]] = ids
amap, src = {}, "game/audio"
if os.path.isdir(src):  # packs whatever is recorded; missing clips just stay silent
    os.makedirs("game/pack", exist_ok=True)
    for g, ids in groups.items():
        buf = b""
        for k in dict.fromkeys(ids):
            if k in amap or not os.path.exists(f"{src}/{k}.mp3"): continue
            b = open(f"{src}/{k}.mp3", "rb").read()
            amap[k] = [g, len(buf), len(b)]
            buf += b
        open(f"game/pack/{g}.mp3", "wb").write(buf)
    print("audio clips packed:", len(amap), "of", len(clips))
else:
    print("WARNING: audio missing, run tts/gen.mjs first")
data["amap"] = amap
html = open(os.path.join(os.path.dirname(__file__), "game_template.html")).read()
html = html.replace("/*DATA*/null", json.dumps(data, ensure_ascii=False))
html = html.replace("__BUILD__", hashlib.sha1(html.encode()).hexdigest()[:10])
os.makedirs("game", exist_ok=True)
open("game/index.html", "w").write(html)
print("wrote game/index.html", len(html), "bytes,", sum(len(t["qs"]) for t in data["topics"]), "questions")

#!/usr/bin/env python3
"""Build questions.json for the Starry, Starry Night quiz.

Sources: tools/core_questions.py (constellations, stars, celestial sphere; from the student's cue cards,
corrected against the official 2026 rules) plus data/research_*.json (researched questions with source URLs).
In both, the correct answer is listed FIRST; the app shuffles at display time.

Usage: python3 tools/build_questions.py
"""
import glob, json, pathlib, sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
from core_questions import CORE  # noqa: E402
from choice_patches import PATCHES  # noqa: E402

RULES_URL = "https://macombso.org/images/Elementary/Events/Rules/2026%20Rules/2026%20Starry%20Starry%20Night%20-%20Solar%20System.pdf"
CATS = ["Constellations", "Stars & Deep-Sky", "Celestial Sphere", "Earth, Moon & Sun", "Planets",
        "Small Bodies & Dwarf Planets", "Moons", "Space Missions"]

out = []
for i, (cat, topic, q, right, wrong, expl) in enumerate(CORE, 1):
    ch = [right] + wrong
    assert len(ch) == 4 and len(set(ch)) == 4, q
    assert cat in CATS, cat
    out.append(dict(id=f"c{i:03d}", category=cat, topic=topic, question=q, choices=ch,
                    answerIndex=0, explanation=expl, source="cards", url=RULES_URL))

n = 0
for f in sorted(glob.glob(str(ROOT / "data" / "research_*.json"))):
    for x in json.loads(pathlib.Path(f).read_text(encoding="utf8")):
        n += 1
        assert len(x["choices"]) == 4 and len(set(x["choices"])) == 4, x["question"]
        assert x["category"] in CATS, (x["category"], x["question"])
        assert x.get("url", "").startswith("http"), x["question"]
        out.append(dict(id=f"r{n:03d}", category=x["category"], topic=x["topic"], question=x["question"],
                        choices=x["choices"], answerIndex=0, explanation=x["explanation"],
                        source="research", url=x["url"]))

import json as _j
RESEARCH_PATCHES = {
"What makes an object a dwarf planet instead of a full planet?": 1, "What is Charon?": 1,
}
for q in out:
    if q["question"] in PATCHES:
        right, wrong = PATCHES[q["question"]]
        q["choices"] = [right or q["choices"][0]] + (wrong or q["choices"][1:])
        assert len(set(q["choices"])) == 4, q["question"]

assert len({q["id"] for q in out}) == len(out)
assert len({q["question"] for q in out}) == len(out), "duplicate question text"
out.sort(key=lambda q: CATS.index(q["category"]))
(ROOT / "questions.json").write_text(json.dumps(out, indent=1, ensure_ascii=False) + "\n", encoding="utf8")
longest = sum(1 for q in out if len(q["choices"][0]) == max(len(c) for c in q["choices"]) and
              sum(len(c) == len(q["choices"][0]) for c in q["choices"]) == 1)
print(len(out), "questions;", dict(Counter(q["category"] for q in out)))
print(f"correct answer is strictly longest in {longest} ({100*longest//len(out)}%)")

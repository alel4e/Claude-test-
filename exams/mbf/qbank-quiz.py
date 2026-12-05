# The 200-question MB Final Exam Practice Quiz, kept word for word (stems, options, answer key and rationale).
# quiz.json comes from parse-quiz.py; the quiz-meta files add the concept, wrong-option explanations,
# misconception labels and notes where the key differs from the slides. Every question is in the last pass.
import json as _json, os as _os, runpy as _runpy
_H = _os.path.dirname(_os.path.abspath(__file__))
_META = {}
for _f in ("quiz-meta-1.py", "quiz-meta-2.py", "quiz-meta-3.py"):
    _META.update(_runpy.run_path(_os.path.join(_H, _f))["META"])
for _q in _json.load(open(_os.path.join(_H, "quiz.json"), encoding="utf-8")):
    _c, _w, _m, _note = _META[_q["n"]]
    if _q["n"] == 93 and _q["c"] == [2]:  # key typo: the rationale describes caput succedaneum (B), not subgaleal hemorrhage (C)
        _q["c"] = [1]
        _note = "The quiz answer key lists C (subgaleal hemorrhage), but its own rationale describes caput succedaneum, option B. The drill keys B."
    _L = "ABCDEF"
    _opts = []
    for _i, _t in enumerate(_q["o"]):
        if _i in _q["c"]:
            _opts.append("*" + _t)
        else:
            _opts.append((_t, _w[_L[_i]], _m.get(_L[_i])))
    _typ = "sata" if (len(_q["c"]) > 1 or "Select All" in _q["s"]) else "mc"
    _why = _q["r"].rstrip() + ("" if _q["r"].rstrip().endswith(".") else ".") + ((" Note: " + _note) if _note else "") + " (practice quiz)"
    Q(_c, _typ, _q["s"], _opts, _why, lp=True)

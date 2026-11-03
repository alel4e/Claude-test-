# Maternal Newborn Unit 3 - question bank (authoring file).
# Each question is written once with its wrong-option explanations and misconception labels beside it.
# This file exposes ITEMS in the engine format: (topic, type, question, options, correct, why).
# The other per-exam files (explanations-, misconceptions-, last-pass-, row-stems-, numeric-, concepts-)
# load the matching dictionaries from here, so every key is the exact question text.
#
# IDs follow file order and saved progress is keyed to them: add NEW questions only at the END
# of the last part file (or in a new part file listed last).
#
# Option shorthand:  "*text"            = a correct option
#                    ("text", "why", "misconception label")  = a wrong option (label optional)
import os

UNITS = {"a": "Antepartum care", "i": "Intrapartum care", "h": "High-risk OB"}
ITEMS, EXPLAIN, MISC, LAST_PASS, ROW_STEMS, NUMERIC, CMAP = [], {}, {}, [], {}, {}, {}


def _split(opts, q):
    texts, correct = [], []
    for k, o in enumerate(opts):
        if isinstance(o, str):
            assert o.startswith("*"), f"plain option must start with * : {o!r} in {q[:50]}"
            texts.append(o[1:]); correct.append(k)
        else:
            text, why = o[0], o[1]
            texts.append(text)
            EXPLAIN.setdefault(q, {})[text] = why
            if len(o) > 2 and o[2]:
                MISC.setdefault(q, {})[text] = o[2]
    return texts, correct


def Q(c, typ, q, opts, why, lp=False, extras=None, rows=None, num=None):
    topic = UNITS[c[0]]
    if typ in ("mc", "fill"):
        texts, cor = _split(opts, q)
        assert len(cor) == 1, f"mc/fill needs exactly one * option: {q[:60]}"
        item = (topic, typ, q, texts, cor[0], why)
    elif typ == "sata":
        texts, cor = _split(opts, q)
        item = (topic, typ, q, texts, cor, why)
    elif typ == "tf":
        truth, wrong_why = opts[0], opts[1]
        wrong = "False" if truth else "True"
        EXPLAIN[q] = {wrong: wrong_why}
        if len(opts) > 2 and opts[2]:
            MISC[q] = {wrong: opts[2]}
        item = (topic, typ, q, ["True", "False"], 0 if truth else 1, why)
    elif typ == "order":
        item = (topic, typ, q, list(opts), None, why)
    elif typ == "cloze":
        ex = []
        for e in extras or []:
            ex.append(e[0]); EXPLAIN.setdefault(q, {})[e[0]] = e[1]
            if len(e) > 2 and e[2]:
                MISC.setdefault(q, {})[e[0]] = e[2]
        item = (topic, typ, q, [list(r) for r in opts], ex, why)
        if rows:
            ROW_STEMS[q] = rows
    elif typ == "blanks":
        chs, ans = [], []
        for blank in opts:
            texts, cor = _split(blank, q)
            assert len(cor) == 1, f"each blank needs one * choice: {q[:60]}"
            chs.append(texts); ans.append(cor[0])
        item = (topic, typ, q, chs, ans, why)
    else:
        raise ValueError(typ)
    ITEMS.append(item)
    CMAP.setdefault(c, []).append(q)
    if lp:
        LAST_PASS.append(q)
    if num:
        NUMERIC[q] = num


_here = os.path.dirname(os.path.abspath(__file__))
for _part in ("qbank-1-antepartum.py", "qbank-2-intrapartum.py", "qbank-3-high-risk.py"):
    exec(compile(open(os.path.join(_here, _part), encoding="utf-8").read(), _part, "exec"))

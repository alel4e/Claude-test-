"""Authoring helper for question banks: write each question once, with its wrong-option
explanations, misconception labels and key word beside it. An exam's items file sets UNITS,
exec()s this file, then exec()s its qbank part files. See exams/peds4/items-peds4.py.

Option shorthand:  "*text" = correct option;  ("text", "why it is wrong", "misconception label") = wrong option.
kw = the key word or phrase in the stem that decides the answer (shown and highlighted after Check).
"""
import os

UNITS = {}  # concept-id prefix letter -> topic name; set by the exam file
ITEMS, EXPLAIN, MISC, LAST_PASS, ROW_STEMS, NUMERIC, CMAP, KEYWORDS = [], {}, {}, [], {}, {}, {}, {}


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


def Q(c, typ, q, opts, why, lp=False, extras=None, rows=None, num=None, kw=None):
    topic = UNITS[c.rstrip('0123456789')]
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
    if kw:
        KEYWORDS[q] = kw



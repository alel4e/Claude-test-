"""Authoring helper for the NUR 333 final study system.

Q()  multiple choice or SATA. Each option is "text || rationale"; a leading "*" marks a correct option.
     SATA is detected from "Select all that apply" in the stem.
M()  matrix (NGN): columns, then rows of (row text, correct column index, rationale).
F()  fill-in / dosage: numeric answer with a tolerance and unit.
D()  drop-down cloze: stem uses {0}, {1}...; blanks are (options, correct index, rationale).
Every question carries chapter, topic, a one-line takeaway and its source. flag= notes a
difference between sources (e.g., the Jeopardy key vs the arithmetic in the outline).
"""
QS = []
PEARLS = {}


def _opts(opts):
    out, correct = [], []
    for i, o in enumerate(opts):
        if o.startswith("*"):
            correct.append(i)
            o = o[1:]
        text, _, rat = o.partition("||")
        if not rat.strip():
            raise ValueError("option without rationale: " + text)
        out.append({"t": text.strip(), "r": rat.strip()})
    return out, correct


def Q(ch, topic, stem, opts, take, src, flag=None):
    o, c = _opts(opts)
    sata = "select all that apply" in stem.lower()
    if not sata and len(c) != 1:
        raise ValueError("MC needs exactly one correct: " + stem[:60])
    if sata and not (5 <= len(o) <= 6):
        raise ValueError("SATA needs 5-6 options: " + stem[:60])
    if not sata and len(o) != 4:
        raise ValueError("MC needs 4 options: " + stem[:60])
    QS.append({"ch": ch, "tp": topic, "ty": "sata" if sata else "mc", "s": stem, "o": o, "c": c,
               "k": take, "src": src, **({"fl": flag} if flag else {})})


def M(ch, topic, stem, cols, rows, take, src, flag=None):
    QS.append({"ch": ch, "tp": topic, "ty": "matrix", "s": stem, "cols": cols,
               "rows": [{"t": t, "a": a, "r": r} for t, a, r in rows], "k": take, "src": src,
               **({"fl": flag} if flag else {})})


def F(ch, topic, stem, answer, tol, unit, rationale, take, src, flag=None):
    QS.append({"ch": ch, "tp": topic, "ty": "fill", "s": stem, "ans": answer, "tol": tol, "u": unit,
               "r": rationale, "k": take, "src": src, **({"fl": flag} if flag else {})})


def D(ch, topic, stem, blanks, take, src, flag=None):
    bl = []
    for opts, a, r in blanks:
        bl.append({"o": opts, "a": a, "r": r})
    QS.append({"ch": ch, "tp": topic, "ty": "drop", "s": stem, "b": bl, "k": take, "src": src,
               **({"fl": flag} if flag else {})})


def P(ch, items):
    PEARLS.setdefault(ch, []).extend(items)

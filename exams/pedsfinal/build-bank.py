"""Collect every question for the NUR 333 final into bank.json.

New questions come from q-*.py (written with author.py). The Unit 4 drill bank
(exams/peds4) is converted into the same shape; its true/false and ordering items
are left out because the final has no such formats.
"""
import glob, json, os, re, runpy, sys, hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
ns = {}
exec(open(os.path.join(HERE, "author.py")).read(), ns)
for f in sorted(glob.glob(os.path.join(HERE, "q-*.py"))):
    exec(compile(open(f).read(), f, "exec"), ns)
QS, PEARLS = ns["QS"], ns["PEARLS"]

# ---- convert the Unit 4 drill ----
P4 = os.path.join(HERE, "..", "peds4")
d = runpy.run_path(os.path.join(P4, "items-peds4.py"))
cons = runpy.run_path(os.path.join(P4, "concepts-peds4.py"))["CONCEPTS"]
CH = {"Musculoskeletal": "Musculoskeletal", "Hematologic & oncologic": "Hem/Onc",
      "Endocrine, metabolic & genetic": "Endocrine/Genetic/Metabolic",
      "Child abuse & neglect": "Abuse/Neglect", "Care of the dying child": "Death"}
topic_of = {}
for c in cons:
    for q in c["items"]:
        topic_of[q] = c["title"]
    PEARLS.setdefault(CH[c["unit"]], []).extend(c["points"])
EXPL, NUM, ROWS = d["EXPLAIN"], d["NUMERIC"], d["ROW_STEMS"]


def src_of(why):
    m = re.search(r"\(([^()]*)\)\s*$", why)
    return m.group(1) if m else "Unit 4 slides"


def body(why):
    return re.sub(r"\s*\([^()]*\)\s*$", "", why).strip()


def sentences(t):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", t) if s.strip()]


def best_sentence(opt, why):
    words = set(w for w in re.findall(r"[a-z]{4,}", opt.lower()))
    best, score = None, -1
    for s in sentences(body(why)):
        sc = len(words & set(re.findall(r"[a-z]{4,}", s.lower())))
        if sc > score:
            best, score = s, sc
    return best or body(why)


def takeaway(why):
    s = sentences(body(why))
    return s[0] if s else body(why)


conv = 0
for unit, typ, stem, opts, correct, why in d["ITEMS"]:
    ch = CH[unit]
    tp = topic_of.get(stem, unit)
    base = {"ch": ch, "tp": tp, "k": takeaway(why), "src": src_of(why)}
    ex = EXPL.get(stem, {})
    if typ == "mc" and stem in NUM:
        n = NUM[stem]
        QS.append({**base, "ty": "fill", "s": stem, "ans": n["answer"], "tol": 0, "u": n.get("unit", ""),
                   "r": n.get("setup", body(why)) + " " + body(why)})
    elif typ == "mc":
        o = [{"t": t, "r": (body(why) if i == correct else ex.get(t, "This is not the best answer."))} for i, t in enumerate(opts)]
        QS.append({**base, "ty": "mc", "s": stem, "o": o, "c": [correct]})
    elif typ == "sata":
        o = [{"t": t, "r": ("Correct. " + best_sentence(t, why) if i in correct else ex.get(t, "This does not apply."))}
             for i, t in enumerate(opts)]
        if not 5 <= len(o) <= 6:
            print("note: SATA with", len(o), "options kept:", stem[:50])
        QS.append({**base, "ty": "sata", "s": stem, "o": o, "c": list(correct)})
    elif typ == "cloze":
        answers = []
        for _, a in opts:
            if a not in answers:
                answers.append(a)
        cols = answers + [e for e in (correct or []) if e not in answers]
        rs = ROWS.get(stem, {})
        rows = [{"t": rs.get(p, p), "a": cols.index(a), "r": a + ": " + best_sentence(p + " " + a, why)} for p, a in opts]
        QS.append({**base, "ty": "matrix", "s": stem, "cols": cols, "rows": rows})
    elif typ == "blanks":
        QS.append({**base, "ty": "drop", "s": stem,
                   "b": [{"o": o, "a": a, "r": body(why)} for o, a in zip(opts, correct)]})
    else:
        continue
    conv += 1

# ---- ids, checks ----
seen = set()
for q in QS:
    h = hashlib.sha1((q["ch"] + "|" + q["s"]).encode()).hexdigest()[:10]
    if h in seen:
        sys.exit("duplicate question: " + q["s"][:80])
    seen.add(h)
    q["id"] = h
    for key in ("s", "k", "src"):
        if not q.get(key):
            sys.exit("missing %s: %s" % (key, q["s"][:60]))

BLUEPRINT = [
    ("High Risk Newborn", 4, "Priorities for care, respiratory conditions, thermoregulation, feeding"),
    ("Concepts", 7, "Nurse's role, family, growth & development, medicating children/immunizations, pain"),
    ("Health Promotion & Maintenance", 10, "Nurse's role, SIDS, growth & development, assessment, activity, oral health, accident & injury prevention"),
    ("Care of the Hospitalized Child", 4, "Reactions, strategies to improve the stay, stressors & safety"),
    ("Communicable Diseases", 5, "Varicella, PPE, pertussis, parotitis, immunizations, measles, rubella"),
    ("Respiratory", 5, "Respiratory distress, RSV, croup, epiglottitis"),
    ("Cardiac", 4, "COA, VSD, TGV/TGA, PDA"),
    ("Renal", 1, "Nephrotic syndrome, acute glomerulonephritis"),
    ("GI", 4, "Celiac, pyloric stenosis, cleft lip repair, normal urine output"),
    ("Derm", 3, "Impetigo, eczema, pressure injuries"),
    ("Neuro", 5, "NAS, myelomeningocele, learning & intellectual disabilities, hydrocephalus, meningitis"),
    ("Musculoskeletal", 5, "Hip dysplasia, scoliosis, clubfoot"),
    ("Endocrine/Genetic/Metabolic", 4, "Newborn screening, galactosemia, T1DM, growth hormone deficiency"),
    ("Hem/Onc", 6, "Sickle cell, hemophilia B, leukemia, osteosarcoma, ANC, Wilms' tumor"),
    ("Abuse/Neglect", 2, "Abuse vs neglect, physical abuse"),
    ("Death", 2, "Family care, coping, developmental concepts of death"),
]
chs = {b[0] for b in BLUEPRINT}
for q in QS:
    if q["ch"] not in chs:
        sys.exit("unknown chapter " + q["ch"])

out = {"questions": QS, "pearls": PEARLS, "blueprint": [{"ch": c, "n": n, "sub": s} for c, n, s in BLUEPRINT]}
json.dump(out, open(os.path.join(HERE, "bank.json"), "w"), ensure_ascii=False)
from collections import Counter
print("questions:", len(QS), "(converted from Unit 4 drill:", conv, ")")
for c, n, _ in BLUEPRINT:
    qs = [q for q in QS if q["ch"] == c]
    print("  %-30s %3d  %s" % (c, len(qs), dict(Counter(q["ty"] for q in qs))))
print("types:", dict(Counter(q["ty"] for q in QS)), " flagged:", sum(1 for q in QS if q.get("fl")))

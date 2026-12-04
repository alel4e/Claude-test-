"""Convert the NUR 333 study-system questions (exams/pedsfinal/q-*.py) into engine author
calls (qbank-conv.py). Run once; qbank-conv.py is the content file the drill builds from."""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "pedsfinal")
ns = {}
exec(open(os.path.join(SRC, "author.py")).read(), ns)
for f in sorted(os.listdir(SRC)):
    if f.startswith("q-") and f.endswith(".py"):
        exec(compile(open(os.path.join(SRC, f)).read(), f, "exec"), ns)
QS = ns["QS"]

TOPIC = {
 ("High Risk Newborn", "Priorities for care"): "h1", ("High Risk Newborn", "Respiratory conditions"): "h1", ("High Risk Newborn", "NICU medications"): "h1",
 ("High Risk Newborn", "Thermoregulation"): "h2", ("High Risk Newborn", "Feeding considerations"): "h3", ("High Risk Newborn", "Dosage & I&O math"): "h3",
 ("High Risk Newborn", "Hypoglycemia"): "h4", ("High Risk Newborn", "Hyperbilirubinemia"): "h4", ("High Risk Newborn", "Infection prevention"): "h4", ("High Risk Newborn", "Neuro/sensory"): "h4",
 ("Concepts", "Nurse's role & family"): "c1", ("Concepts", "Growth & development"): "c1", ("Concepts", "Pain assessment"): "c2", ("Concepts", "Pain management"): "c2",
 ("Concepts", "Medicating children"): "c3", ("Concepts", "Fever management"): "c3", ("Concepts", "Dosage & I&O math"): "c3",
 ("Care of the Hospitalized Child", "Reactions to hospitalization"): "y1", ("Care of the Hospitalized Child", "Strategies to improve the hospital experience"): "y2", ("Care of the Hospitalized Child", "Stressors & safety"): "y3",
 ("Respiratory", "Respiratory distress"): "r1", ("Respiratory", "Croup"): "r2", ("Respiratory", "Epiglottitis"): "r2", ("Respiratory", "RSV"): "r3", ("Respiratory", "Cystic fibrosis"): "r3",
 ("GI", "Cleft lip repair"): "g1", ("GI", "Pyloric stenosis"): "g1", ("GI", "Celiac disease"): "g2", ("GI", "Normal urine output"): "g3",
 ("Derm", "Impetigo"): "s1", ("Derm", "Eczema"): "s2", ("Derm", "Pressure injuries"): "s3",
 ("Neuro", "Hydrocephalus & ICP"): "u1", ("Neuro", "Intraventricular hemorrhage"): "u1", ("Neuro", "Neonatal abstinence syndrome"): "u4", ("Neuro", "Meningitis"): "u3",
}
HP_P3 = {"Accident prevention", "Disease/injury prevention & safety"}
X1 = {"Varicella", "Measles", "Rubella", "PPE", "Immunizations", "Fifth disease", "Hand, foot & mouth"}
K1 = {"Patent ductus arteriosus", "Ventricular septal defect", "Congestive heart failure", "Endocarditis"}


def cid_of(q):
    ch, tp, s = q["ch"], q["tp"], q["s"]
    if (ch, tp) in TOPIC: return TOPIC[(ch, tp)]
    if ch == "Health Promotion & Maintenance": return "p3" if tp in HP_P3 else "p2" if tp in ("Immunizations", "Immunity") else "p1"
    if ch == "Communicable Diseases": return "x1" if tp in X1 else "x2"
    if ch == "Cardiac": return "k1" if tp in K1 else "k2"
    if ch == "Renal": return "n1"
    if ch == "Abuse/Neglect":
        if "Munchausen" in s or "documentation" in s or "preventing child abuse" in s: return "b3"
        if "higher risk" in s: return "b1"
        return "b2"
    if ch == "Death":
        if "Match each child" in s or "magical" in s or "5-year-old whose brother" in s: return "d1"
        if "postmortem" in s or "bereavement" in s: return "d3"
        return "d2"
    raise SystemExit("no concept for %s / %s" % (ch, tp))


DROP = ("Which neonatal conditions are listed as causes of later learning disabilities",
        "Which statement about infant safe sleep and SIDS risk is supported")
STEM_FIX = {
 "A pregnant nurse asks about rubella protection. Which statement is supported by the materials?": "A pregnant nurse asks about rubella protection. Which statement is accurate?",
 "Within what time does the ductus arteriosus normally close after birth, according to the PDA section?": "A parent of a newborn with a heart murmur asks how soon after birth the ductus arteriosus normally closes. What is the nurse's best answer?",
}
NUMS = {  # fill-in answer -> (keyed text, [(wrong, why)], unit, setup)
 13.6: ("13.6", [("13.85", "13.85 is the review key's figure; the weights as written give 13.6."), ("15.7", "15.7 divides the loss by the current weight instead of the birth weight."), ("14.2", "14.2 is the ounces lost, not the percent.")], "%", "6 lb 8.5 oz = 104.5 oz; 5 lb 10.3 oz = 90.3 oz; loss 14.2 oz; 14.2 / 104.5 x 100 = 13.6%."),
 0.25: ("0.25", [("0.51", "0.51 mg is the whole daily dose; divide it by 2 doses."), ("0.56", "0.56 skips the pound-to-kg conversion (16 x 0.07 / 2)."), ("1.12", "1.12 skips the kg conversion and the divide-by-2.")], "mg", "16 lb / 2.2 = 7.27 kg; 7.27 x 0.07 = 0.509 mg/day; / 2 = 0.25 mg."),
 540: ("540", [("480", "480 counts 1/2 cup as 60 mL; 1 cup is 240 mL."), ("600", "600 counts 1 oz as 60 mL; 1 oz is 30 mL."), ("420", "420 leaves out the ice cream; ice cream counts as intake.")], "mL", "2 oz x 30 = 60; 1/2 cup x 240 = 120; 360 + 60 + 120 = 540 mL."),
 445: ("445", [("460", "460 is the review key's figure; the conversions add to 445."), ("385", "385 leaves out the 1/4 cup of ice cream."), ("425", "425 counts each teaspoon as 1 mL instead of 5 mL.")], "mL", "5 tsp x 5 = 25; 4 Tbsp x 15 = 60; 120; 6 oz x 30 = 180; 1/4 cup x 240 = 60; total 445 mL."),
 32: ("32", [("26", "26 leaves out the 6 mL of measured urine."), ("22", "22 leaves out the 10 g diaper."), ("16", "16 counts only the urine/BM diaper.")], "mL", "1 g = 1 mL: 10 + 6 + 16 = 32 mL."),
 300: ("300", [("660", "660 multiplies pounds, not kg, by 15."), ("330", "330 divides 44 by 2 instead of 2.2."), ("200", "200 uses 10 mg/kg instead of 15 mg/kg.")], "mg", "44 / 2.2 = 20 kg; 20 x 15 = 300 mg."),
 1.06: ("1.06", [("10.6", "10.6 is mL per hour; divide by the 10 kg weight."), ("8.5", "8.5 is mL/kg for all 8 hours; divide by 8."), ("0.94", "0.94 divides weight x hours by output, upside down.")], "mL/kg/hr", "85 mL / 8 hr = 10.6 mL/hr; / 10 kg = 1.06 mL/kg/hr."),
}
EXTRA = {"Trust vs mistrust": "Trust vs mistrust is the infant stage, birth to 1 year."}
SRC_STEM = re.compile(r"outline|lecture|slide|Jeopardy|materials|according to|section", re.I)


def sent(t):
    t = t.strip()
    return t if not t or t[-1] in ".!?" else t + "."


def useful(r):
    return len(r) > 30 and not r.lower().startswith(("listed", "correct", "this is correct"))


out = ["# GENERATED by convert-bank.py from exams/pedsfinal/q-*.py. Edit the source files and re-run.\n"]
n = 0
for q in QS:
    if q["s"].startswith(DROP):
        continue
    stem = STEM_FIX.get(q["s"], q["s"])
    if SRC_STEM.search(stem):
        print("source word in stem:", stem[:90])
    cid, src = cid_of(q), q["src"]
    fl = q.get("fl", "")
    if "Neuro lecture" in fl or "not uploaded" in fl:
        fl = ""
    note = (" Note: " + sent(fl)) if fl else ""
    lp = "Jeopardy" in src
    t = q["ty"]
    if t == "mc":
        c = q["c"][0]
        opts = ["*" + o["t"] if i == c else (o["t"], o["r"], None) for i, o in enumerate(q["o"])]
        cr = q["o"][c]["r"]
        why = (sent(cr) + " " if useful(cr) else "") + sent(q["k"]) + note + " (" + src + ")"
        out.append("Q(%r, 'mc', %r, %r, %r, lp=%r)\n" % (cid, stem, opts, why, lp))
    elif t == "sata":
        opts = ["*" + o["t"] if i in q["c"] else (o["t"], o["r"], None) for i, o in enumerate(q["o"])]
        rs = [sent(q["o"][i]["r"].replace("Correct. ", "")) for i in q["c"] if useful(q["o"][i]["r"].replace("Correct. ", ""))][:3]
        why = sent(q["k"]) + (" " + " ".join(rs) if rs else "") + note + " (" + src + ")"
        out.append("Q(%r, 'sata', %r, %r, %r, lp=%r)\n" % (cid, stem, opts, why, lp))
    elif t == "matrix":
        rows = [[r["t"], q["cols"][r["a"]]] for r in q["rows"]]
        used = {r[1] for r in rows}
        extras = [(c, EXTRA[c], None) for c in q["cols"] if c not in used]
        why = sent(q["k"]) + " " + " ".join(sent(r["r"]) for r in q["rows"]) + note + " (" + src + ")"
        out.append("Q(%r, 'cloze', %r, %r, %r, lp=%r, extras=%r)\n" % (cid, stem, rows, why, lp, extras))
    elif t == "fill":
        key, wrongs, unit, setup = NUMS[q["ans"]]
        opts = ["*" + key] + [(w, y, None) for w, y in wrongs]
        why = "Setup: " + setup + " " + sent(q["k"]) + note + " (" + src + ")"
        num = {"answer": float(key) if "." in key else int(key), "unit": unit, "setup": setup, "wrong": {w: y for w, y in wrongs}}
        out.append("Q(%r, 'mc', %r, %r, %r, lp=%r, num=%r)\n" % (cid, stem, opts, why, lp, num))
    else:
        raise SystemExit("type " + t)
    n += 1
open(os.path.join(HERE, "qbank-conv.py"), "w").write("".join(out))
print("converted", n)

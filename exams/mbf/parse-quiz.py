"""Parse the MB Final Exam Practice Quiz (200) text into quiz.json: number, stem, options, correct, rationale.
Usage: python3 parse-quiz.py <quiz.txt>   (text extracted from the .docx, one paragraph per line)."""
import json, os, re, sys

lines = open(sys.argv[1], encoding="utf-8").read().split("\n")
key_at = next(i for i, l in enumerate(lines) if l.startswith("COMPREHENSIVE ANSWER KEY"))
qs, cur = {}, None
for l in lines[:key_at]:
    m = re.match(r"Question (\d+)\. (.*)", l)
    if m:
        cur = int(m.group(1)); qs[cur] = {"n": cur, "s": m.group(2).strip(), "o": [], "sata_marks": []}
        continue
    if cur is None or l.startswith("Module "):
        continue
    m = re.match(r"([A-F])\. (.*)", l)
    if m:
        qs[cur]["o"].append(m.group(2).strip()); continue
    m = re.match(r"\[(X| )\] (.*)", l)
    if m:
        qs[cur]["o"].append(m.group(2).strip()); qs[cur]["sata_marks"].append(m.group(1) == "X"); continue
    if l.strip():
        qs[cur]["s"] += " " + l.strip()
for l in lines[key_at:]:
    m = re.match(r"Question (\d+): Correct Answer: (.*?)Clinical Rationale: (.*)", l)
    if m:
        n = int(m.group(1)); ans = [a.strip() for a in m.group(2).split(",") if a.strip()]
        qs[n]["key"] = ans; qs[n]["r"] = m.group(3).strip()
out = []
for n in sorted(qs):
    q = qs[n]
    letters = [ord(a) - 65 for a in q["key"]]
    if q["sata_marks"]:
        marked = [i for i, x in enumerate(q["sata_marks"]) if x]
        if marked != letters:
            print("SATA key mismatch", n, marked, letters)
    q["c"] = letters
    del q["sata_marks"], q["key"]
    out.append(q)
assert len(out) == 200, len(out)
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "quiz.json"), "w"), indent=1, ensure_ascii=False)
print("parsed", len(out), "SATA:", sum(1 for q in out if len(q["c"]) > 1 or "Select All" in q["s"]))

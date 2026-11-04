#!/usr/bin/env python3
"""Build a self-contained active-recall drill from a config + content files.

Usage:  python3 engine/build-drill.py exams/<exam>/config-<exam>.json [--guide-index path.json]

A question is a tuple (topic, type, question, options, correct, why).
Types and their option/answer shapes:
  mc     options=[str,...]                 correct=index
  fill   question holds "_____"; options=word bank [str,...]; correct=index
  tf     options=["True","False"]           correct=0 (true) or 1 (false)
  sata   options=[str,...]                 correct=[index,...]
  order  options=[step,...] in the RIGHT order; correct=None
  cloze  matching table: options=[[row prompt, answer],...]; correct=[extra wrong choice,...]
  blanks question holds {0},{1}...; options=[[choice,...] per blank]; correct=[index per blank]
The builder refuses to build (exit 1, clear message) on any content error.
"""
import json, os, re, sys, runpy, html, hashlib

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TYPES = {"mc", "fill", "tf", "sata", "order", "cloze", "blanks"}
ERRORS = []


def err(msg):
    ERRORS.append(msg)


def die_if_errors():
    if ERRORS:
        print("\nBUILD REFUSED - fix these first:", file=sys.stderr)
        for e in ERRORS:
            print("  - " + e, file=sys.stderr)
        sys.exit(1)


def load_py(paths, name, default):
    """Merge a variable from a list of python files (lists extend, dicts update)."""
    out = None
    for p in paths or []:
        full = p if os.path.isabs(p) else os.path.join(CFG_DIR, p)
        if not os.path.exists(full):
            err(f"{name}: file not found: {p}")
            continue
        ns = runpy.run_path(full)
        if name not in ns:
            err(f"{p} does not define {name}")
            continue
        v = ns[name]
        if out is None:
            out = v if not isinstance(v, (list, dict)) else (list(v) if isinstance(v, list) else dict(v))
        elif isinstance(out, list):
            out.extend(v)
        else:
            for k in v:
                if k in out:
                    err(f"{name}: key defined twice across files: {k[:70]!r}")
            out.update(v)
    return default if out is None else out


def src_of(why):
    m = re.search(r"\(([^()]*)\)\s*$", why.strip())
    return m.group(1).strip() if m else ""


def num_of(text):
    m = re.search(r"-?\d+(?:\.\d+)?", str(text).replace(",", ""))
    return float(m.group(0)) if m else None


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip().lower()


def deck_items(deck_path, units, stem):
    """Quizlet deck (front TAB back) -> term questions with look-alike wrong options."""
    cards = []
    with open(deck_path, encoding="utf-8") as f:
        for line in f:
            if "\t" in line:
                a, b = line.rstrip("\n").split("\t", 1)
                cards.append((a.strip(), b.strip()))
    out = []
    for front, back in cards:
        root, suf = front.lower()[:4], front.lower()[-4:]
        alikes = [c[0] for c in cards if c[0] != front and (c[0].lower()[:4] == root or c[0].lower()[-4:] == suf)]
        if len(alikes) < 2:
            print(f"  deck: skipped {front!r} (fewer than 2 look-alike terms)")
            continue
        opts = [front] + alikes[:4]
        out.append((units[0], "mc", stem.format(back=back), opts, 0, f"{front}: {back} (deck)"))
    return out


def main():
    global CFG_DIR
    if len(sys.argv) < 2:
        print(__doc__)
        sys.exit(2)
    cfg_path = os.path.abspath(sys.argv[1])
    CFG_DIR = os.path.dirname(cfg_path)
    cfg = json.load(open(cfg_path, encoding="utf-8"))
    gidx_path = None
    if "--guide-index" in sys.argv:
        gidx_path = sys.argv[sys.argv.index("--guide-index") + 1]

    units = cfg["units"]
    items = load_py(cfg.get("items_module"), "ITEMS", [])
    if cfg.get("deck"):
        items += deck_items(os.path.join(CFG_DIR, cfg["deck"]), units, cfg.get("deck_stem", "A client's chart describes “{back}”. Which term should the nurse use when reporting this finding?"))
    explain = load_py(cfg.get("explanations"), "EXPLAIN", {})
    overrides = load_py(cfg.get("item_overrides"), "OVERRIDES", {})
    row_stems = load_py(cfg.get("row_stems"), "ROW_STEMS", {})
    numeric = load_py(cfg.get("numeric"), "NUMERIC", {})
    rationales = load_py(cfg.get("rationales"), "WHY", {})
    concepts = load_py(cfg.get("concepts"), "CONCEPTS", [])
    misc = load_py(cfg.get("misconceptions"), "MISC", {})
    last_pass = load_py(cfg.get("last_pass"), "LAST_PASS", [])
    keywords = load_py(cfg.get("keywords"), "KEYWORDS", {})
    links = {}
    if cfg.get("guide", {}).get("links"):
        links = load_py([cfg["guide"]["links"]], "LINKS", {})
    die_if_errors()

    # ---- items -------------------------------------------------------------
    qindex = {}
    out = []
    for n, it in enumerate(items):
        if not (isinstance(it, tuple) and len(it) == 6):
            err(f"item #{n} is not a 6-tuple (topic, type, question, options, correct, why)")
            continue
        topic, typ, q, opts, ans, why = it
        tag = f"item #{n} ({q[:60]!r})"
        if topic not in units:
            err(f"{tag}: topic {topic!r} does not exist (units: {units})")
        if typ not in TYPES:
            err(f"{tag}: unknown type {typ!r}")
            continue
        if q in qindex:
            err(f"{tag}: duplicate question text")
        qindex[q] = n
        if typ in ("mc", "fill"):
            if not isinstance(ans, int) or not (0 <= ans < len(opts)):
                err(f"{tag}: answer index {ans} out of range (0..{len(opts)-1})")
            if typ == "fill" and "_____" not in q:
                err(f"{tag}: fill question needs a _____ blank")
            if len(set(opts)) != len(opts):
                err(f"{tag}: duplicate options")
        elif typ == "tf":
            if opts != ["True", "False"] or ans not in (0, 1):
                err(f"{tag}: tf needs options ['True','False'] and answer 0 or 1")
        elif typ == "sata":
            if not isinstance(ans, list) or not ans or any((not isinstance(a, int)) or a < 0 or a >= len(opts) for a in ans):
                err(f"{tag}: select-all answers {ans} out of range")
            if len(set(opts)) != len(opts):
                err(f"{tag}: duplicate options")
        elif typ == "order":
            if not (3 <= len(opts) <= 8):
                err(f"{tag}: put-in-order needs 3 to 8 steps")
        elif typ == "cloze":
            if not (3 <= len(opts) <= 4) or any(len(r) != 2 for r in opts):
                err(f"{tag}: matching table needs 3 or 4 [prompt, answer] rows")
            if not isinstance(ans, list):
                err(f"{tag}: matching 'correct' must be a list of extra wrong choices")
        elif typ == "blanks":
            nb = len(re.findall(r"\{\d\}", q))
            if not (2 <= nb <= 4) or nb != len(opts) or not isinstance(ans, list) or len(ans) != nb:
                err(f"{tag}: blanks needs 2-4 {{n}} slots, one choice list and one answer index per slot")
            else:
                for b, (ch, a) in enumerate(zip(opts, ans)):
                    if not (0 <= a < len(ch)):
                        err(f"{tag}: blank {b} answer index {a} out of range")
        if not src_of(why):
            err(f"{tag}: explanation must end with its source in brackets, e.g. (study guide)")
        out.append(dict(id=n, u=units.index(topic) if topic in units else 0, t=typ, q=q, o=opts, a=ans, w=why))
    die_if_errors()

    def match(key, what):
        hits = [i for i in out if i["q"] == key]
        if len(hits) != 1:
            err(f"{what}: {'no' if not hits else 'more than one'} question matches {key[:80]!r}")
            return None
        return hits[0]

    for q, ov in overrides.items():
        it = match(q, "item_overrides")
        if it:
            it.update({k: v for k, v in ov.items() if k in ("o", "a", "w", "q", "t")})
    for q, why in rationales.items():
        it = match(q, "rationales (WHY)")
        if it:
            it["w"] = why

    # ---- wrong-option explanations ----------------------------------------
    def wrong_options(it):
        t, o, a = it["t"], it["o"], it["a"]
        if t in ("mc", "fill", "tf"):
            return [x for k, x in enumerate(o) if k != a]
        if t == "sata":
            return [x for k, x in enumerate(o) if k not in a]
        if t == "cloze":
            return list(a)
        if t == "blanks":
            return [c for ch, ai in zip(o, a) for k, c in enumerate(ch) if k != ai]
        return []

    def correct_options(it):
        t, o, a = it["t"], it["o"], it["a"]
        if t in ("mc", "fill", "tf"):
            return [o[a]]
        if t == "sata":
            return [o[k] for k in a]
        if t == "cloze":
            return [r[1] for r in o]
        if t == "blanks":
            return [ch[ai] for ch, ai in zip(o, a)]
        return []

    for q, d in explain.items():
        it = match(q, "explanations")
        if not it:
            continue
        for opt, why in d.items():
            if opt in correct_options(it) and opt not in wrong_options(it):
                err(f"explanation attached to a CORRECT option {opt!r} in {q[:60]!r}")
            elif opt not in wrong_options(it):
                err(f"explanation for {opt!r} matches no option of {q[:60]!r}")
        it["ex"] = d
    total_wrong = explained = 0
    missing = []
    for it in out:
        for w in wrong_options(it):
            total_wrong += 1
            if w in it.get("ex", {}):
                explained += 1
            else:
                missing.append(f"{it['q'][:60]!r} -> {w!r}")
    if missing and not cfg.get("allow_missing_explanations"):
        err(f"{len(missing)} wrong options have no explanation, e.g. " + "; ".join(missing[:5]))

    for q, d in misc.items():
        it = match(q, "misconceptions")
        if not it:
            continue
        for opt in d:
            if opt not in wrong_options(it):
                err(f"misconception label for {opt!r} matches no wrong option of {q[:60]!r}")
        it["mc"] = d

    for q, d in row_stems.items():
        it = match(q, "row_stems")
        if not it:
            continue
        if it["t"] != "cloze":
            err(f"row stem on a non-matching question {q[:60]!r}")
            continue
        prompts = [r[0] for r in it["o"]]
        rs = {}
        for p, stem in d.items():
            if p not in prompts:
                err(f"row stem prompt {p!r} matches no row of {q[:60]!r}")
            else:
                rs[prompts.index(p)] = stem
        it["rs"] = rs

    for q, d in numeric.items():
        it = match(q, "numeric")
        if not it:
            continue
        if it["t"] not in ("mc", "fill"):
            err(f"numeric override on a {it['t']} question {q[:60]!r} (needs mc or fill)")
            continue
        keyed = num_of(it["o"][it["a"]])
        if keyed is None or abs(keyed - float(d["answer"])) > 1e-9:
            err(f"numeric answer {d['answer']} does not equal the keyed option {it['o'][it['a']]!r} in {q[:60]!r}")
        it["num"] = {"answer": d["answer"], "unit": d.get("unit", ""), "accept": d.get("accept", {}), "wrong": d.get("wrong", {}), "setup": d.get("setup", "")}

    for q, kw in keywords.items():
        it = match(q, "keywords")
        if it:
            if kw.lower() not in it["q"].lower():
                err(f"key word {kw!r} does not appear in the question {q[:60]!r}")
            it["kw"] = kw
    lp_set = set()
    for q in last_pass:
        it = match(q, "last_pass")
        if it:
            lp_set.add(it["id"])
    for tag in cfg.get("last_pass_tags", []):
        for it in out:
            if tag in it["w"]:
                lp_set.add(it["id"])
    for it in out:
        it["lp"] = it["id"] in lp_set
        it["src"] = src_of(it["w"])

    # ---- concepts + guide links -----------------------------------------
    gidx = {}
    if gidx_path:
        gidx = json.load(open(gidx_path, encoding="utf-8"))
    seen_items = {}
    cout = []
    for c in concepts:
        cid = c.get("id")
        if c.get("unit") not in units:
            err(f"concept {cid}: unit {c.get('unit')!r} does not exist")
        ids = []
        for q in c.get("items", []):
            it = match(q, f"concept {cid}")
            if not it:
                continue
            if it["id"] in seen_items:
                err(f"question {q[:60]!r} is in two concepts ({seen_items[it['id']]} and {cid})")
            seen_items[it["id"]] = cid
            it["c"] = cid
            ids.append(it["id"])
        entry = dict(id=cid, u=units.index(c["unit"]) if c.get("unit") in units else 0, title=c["title"], points=c["points"], source=c.get("source", ""), items=ids)
        if gidx:
            secs = [s for s in str(links.get(cid, "")).split() if s]
            if not secs:
                err(f"concept {cid} has no guide section in LINKS")
            text = ""
            for s in secs:
                if s not in gidx:
                    err(f"concept {cid}: guide section {s!r} does not exist")
                    continue
                text += " " + gidx[s]["text"]
            for p in c["points"]:
                if strip_tags(p) not in text:
                    err(f"concept {cid}: card fact not found in its guide section(s) {secs}: {strip_tags(p)[:90]!r}")
            if secs and secs[0] in gidx:
                entry["sec"] = secs[0]
                entry["secTitle"] = gidx[secs[0]]["title"]
                entry["key"] = gidx[secs[0]]["key"]
        cout.append(entry)
    covered = len(seen_items)
    die_if_errors()

    # ---- write --------------------------------------------------------------
    for it in out:
        it.pop("w_src", None)
    readme = ""
    if cfg.get("readme"):
        readme = open(os.path.join(CFG_DIR, cfg["readme"]), encoding="utf-8").read()
    exam = dict(title=cfg["title"], eyebrow=cfg.get("eyebrow", ""), key=cfg["storage_key"], units=units,
                hi=[units.index(u) for u in cfg.get("high_roi_units", [])], lpNote=cfg.get("last_pass_note", ""),
                guideUrl=cfg.get("guide", {}).get("url", ""), items=out, concepts=cout, readme=readme,
                build=hashlib.sha1(json.dumps(out, sort_keys=True).encode()).hexdigest()[:8])
    tpl = open(os.path.join(ROOT, "engine", "drill-template.html"), encoding="utf-8").read()
    data = json.dumps(exam, ensure_ascii=False).replace("</", "<\\/")
    page = tpl.replace("/*__EXAM__*/null", data).replace("{{TITLE}}", html.escape(cfg["title"]))
    out_path = os.path.join(CFG_DIR, cfg["out"])
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    open(out_path, "w", encoding="utf-8").write(page)

    # ---- report -------------------------------------------------------------
    from collections import Counter
    print(f"Drill: {cfg['title']}  ->  {os.path.relpath(out_path, ROOT)}  ({len(page)//1024} KB)")
    print(f"  questions: {len(out)}   duplicates: 0")
    for k, u in enumerate(units):
        us = [i for i in out if i["u"] == k]
        tf = [i for i in us if i["t"] == "tf"]
        tf_true = sum(1 for i in tf if i["a"] == 0)
        print(f"  {u}: {len(us)} questions; formats {dict(Counter(i['t'] for i in us))}; true/false {tf_true} true / {len(tf)-tf_true} false")
        if tf and tf_true * 2 != len(tf):
            print(f"    WARNING: true/false not half true in {u}")
    print(f"  formats overall: {dict(Counter(i['t'] for i in out))}")
    print(f"  explained {explained} of {total_wrong} wrong options")
    print(f"  misconception labels: {sum(len(i.get('mc', {})) for i in out)} on {sum(1 for i in out if i.get('mc'))} questions")
    print(f"  concepts: {len(cout)}; questions covered {covered} of {len(out)}")
    if covered < len(out):
        print("    not in a concept: " + "; ".join(i["q"][:50] for i in out if "c" not in i))
    print(f"  last pass {len(lp_set)} questions")
    print(f"  key words marked: {sum(1 for i in out if 'kw' in i)} of {len(out)} questions")
    print(f"  numeric (typed) questions: {sum(1 for i in out if 'num' in i)}; matching rows with stems: {sum(len(i.get('rs', {})) for i in out)}")
    print(f"  sources: {dict(Counter(i['src'] for i in out))}")


if __name__ == "__main__":
    main()

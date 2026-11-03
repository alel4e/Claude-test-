#!/usr/bin/env python3
"""Build the Mastery Study Guide page from part files + guide-shell.html.

Usage: python3 engine/build-guide.py exams/<exam>/config-<exam>.json
Writes the guide page (config guide.out) and a section index (guide.out + '.index.json')
that build-drill.py uses to check concept-card facts and to show each section's Key ideas.

Part-file syntax (HTML fragments, in lecture order):
  <section id="g-x1" data-unit="Topic name"><h2>Title</h2> ... <div class="key-ideas"><ul><li>..</li></ul></div></section>
  [[answer]]  becomes a tap-to-reveal blank.
"""
import json, os, re, sys, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def strip_tags(s):
    s = re.sub(r"<[^>]+>", " ", s)
    s = html.unescape(s)
    return re.sub(r"\s+", " ", s).strip().lower()


def main():
    cfg_path = os.path.abspath(sys.argv[1])
    d = os.path.dirname(cfg_path)
    cfg = json.load(open(cfg_path, encoding="utf-8"))
    g = cfg["guide"]
    errors = []
    body, index, toc = [], {}, {}
    for part in g["parts"]:
        src = open(os.path.join(d, part), encoding="utf-8").read()
        for m in re.finditer(r'<section id="([^"]+)"([^>]*)>(.*?)</section>', src, re.S):
            sid, attrs, inner = m.group(1), m.group(2), m.group(3)
            if sid in index:
                errors.append(f"section id used twice: {sid}")
            if not re.fullmatch(r"[A-Za-z0-9-]+", sid):
                errors.append(f"section id {sid!r} must use letters, digits and hyphens only")
            um = re.search(r'data-unit="([^"]+)"', attrs)
            unit = um.group(1) if um else ""
            if unit not in cfg["units"]:
                errors.append(f"section {sid}: data-unit {unit!r} is not a topic")
            tm = re.search(r"<h2>(.*?)</h2>", inner, re.S)
            title = strip_tags(tm.group(1)).strip() if tm else sid
            title_raw = re.sub(r"<[^>]+>", "", tm.group(1)).strip() if tm else sid
            km = re.search(r'<div class="key-ideas">(.*?)</div>', inner, re.S)
            if not km:
                errors.append(f"section {sid} has no Key ideas box")
            key = [re.sub(r"\[\[(.*?)\]\]", r"\1", li.strip()) for li in re.findall(r"<li>(.*?)</li>", km.group(1), re.S)] if km else []
            for need in ("mech", "priority", "example", "trap", "trick"):
                if f'class="{need}' not in inner:
                    errors.append(f"section {sid} is missing its {need} block")
            if "[[" not in inner:
                errors.append(f"section {sid} has no tap-to-reveal blank")
            text = strip_tags(re.sub(r"\[\[(.*?)\]\]", r"\1", inner))
            index[sid] = {"title": title_raw, "unit": unit, "key": key, "text": text}
            rendered = re.sub(r"\[\[(.*?)\]\]", lambda mm: f'<button class="blank" type="button" aria-label="Tap to reveal">{mm.group(1)}</button>', inner)
            body.append(f'<section id="{sid}" class="gsec" data-unit="{html.escape(unit)}">{rendered}</section>')
            toc.setdefault(unit, []).append((sid, title_raw))
    if errors:
        print("GUIDE BUILD REFUSED:", file=sys.stderr)
        for e in errors:
            print("  - " + e, file=sys.stderr)
        sys.exit(1)
    toc_html = "".join(
        f'<div class="toc-unit"><div class="eyebrow">{html.escape(u)}</div><ol>' + "".join(f'<li><a href="#{s}">{html.escape(t)}</a></li>' for s, t in toc.get(u, [])) + "</ol></div>"
        for u in cfg["units"])
    readme = open(os.path.join(d, cfg["readme"]), encoding="utf-8").read() if cfg.get("readme") else ""
    shell = open(os.path.join(ROOT, "engine", "guide-shell.html"), encoding="utf-8").read()
    drill_url = g.get("drill_url", "")
    page = (shell.replace("{{TITLE}}", html.escape(g.get("title", cfg["title"] + " Study Guide")))
            .replace("{{EYEBROW}}", html.escape(cfg.get("eyebrow", "")))
            .replace("{{TOC}}", toc_html).replace("{{BODY}}", "\n".join(body)).replace("{{READ_ME}}", readme)
            .replace("{{DRILL_LINK}}", f'<a class="btn" href="{html.escape(drill_url)}" target="_blank" rel="noopener">Open the drill</a>' if drill_url else ""))
    out = os.path.join(d, g["out"])
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w", encoding="utf-8").write(page)
    open(out + ".index.json", "w", encoding="utf-8").write(json.dumps(index, ensure_ascii=False, indent=1))
    print(f"Guide: {len(index)} sections -> {os.path.relpath(out, ROOT)} ({len(page)//1024} KB)")
    for u in cfg["units"]:
        print(f"  {u}: {len(toc.get(u, []))} sections")


if __name__ == "__main__":
    main()

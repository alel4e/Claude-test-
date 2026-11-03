#!/usr/bin/env python3
"""Build the Mastery Study Guide, then the drill, from one exam config.

Usage: python3 engine/build-exam.py exams/<exam>/config-<exam>.json
Also writes an offline copy of each page (<out>-offline.html) with its own doctype,
for opening straight from a phone's or laptop's files with no internet.
"""
import json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WRAP = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"></head><body>{}</body></html>')


def offline(path):
    base, ext = os.path.splitext(path)
    page = open(path, encoding="utf-8").read()
    open(base + "-offline" + ext, "w", encoding="utf-8").write(WRAP.format(page))


def main():
    cfg_path = os.path.abspath(sys.argv[1])
    d = os.path.dirname(cfg_path)
    cfg = json.load(open(cfg_path, encoding="utf-8"))
    py = sys.executable
    subprocess.run([py, os.path.join(ROOT, "engine", "build-guide.py"), cfg_path], check=True)
    gout = os.path.join(d, cfg["guide"]["out"])
    subprocess.run([py, os.path.join(ROOT, "engine", "build-drill.py"), cfg_path, "--guide-index", gout + ".index.json"], check=True)
    offline(gout)
    offline(os.path.join(d, cfg["out"]))
    print("Offline copies written next to each page (-offline.html).")


if __name__ == "__main__":
    main()

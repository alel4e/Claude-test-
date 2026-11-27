"""Inject bank.json into app.html and write the single-file study system."""
import json, os
H = os.path.dirname(os.path.abspath(__file__))
bank = json.load(open(os.path.join(H, "bank.json")))
js = json.dumps(bank, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
page = open(os.path.join(H, "app.html")).read().replace("/*__BANK__*/", js)
out = os.path.join(H, "..", "..", "dist", "peds-final-study.html")
open(out, "w").write(page)
# downloaded copy: a full standalone document
head, _, rest = page.partition("<style>")
title_meta, style_and_body = head, "<style>" + rest
standalone = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
              + title_meta + style_and_body.split("</style>", 1)[0] + "</style></head><body>" + style_and_body.split("</style>", 1)[1] + "</body></html>")
open(os.path.join(H, "..", "..", "dist", "peds-final-study-download.html"), "w").write(standalone)
print("wrote dist/peds-final-study.html", round(len(page) / 1024), "KB")

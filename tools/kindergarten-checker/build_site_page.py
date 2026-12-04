#!/usr/bin/env python3
"""Assemble public/library/bucharest-kindergarten-checker/index.html from the parts in this folder.
Usage: python3 build_site_page.py kindergartens.json OUTPUT_HTML"""
import json, sys, os
here = os.path.dirname(os.path.abspath(__file__))
part = lambda f: open(os.path.join(here, f), encoding="utf-8").read()
data = json.load(open(sys.argv[1], encoding="utf-8"))
payload = json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
html = part("site_head.html").replace("__DATA__", payload, 1) + part("site_dicts.js") + part("site_texts.js") + part("site_logic.js")
os.makedirs(os.path.dirname(os.path.abspath(sys.argv[2])), exist_ok=True)
open(sys.argv[2], "w", encoding="utf-8").write(html)
print(f"{sys.argv[2]}: {len(html)//1024} KB, {len(data['units'])} kindergartens")

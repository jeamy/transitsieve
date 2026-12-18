#!/usr/bin/env python3
"""Splits a chapters file (blocks starting with a line `=== slug`) into site/content/<lang>/<slug>.html. Usage: split.py <lang> <file>"""
import pathlib, re, sys
lang, src = sys.argv[1], pathlib.Path(sys.argv[2]).read_text()
out = pathlib.Path(__file__).parent / "content" / lang
out.mkdir(parents=True, exist_ok=True)
for slug, body in re.findall(r"^=== ([\w-]+)\n(.*?)(?=^=== |\Z)", src, re.S | re.M):
    (out / f"{slug}.html").write_text(body.strip() + "\n")
    print(slug, len(body.split()))

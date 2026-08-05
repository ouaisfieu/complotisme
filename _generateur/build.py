# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from gen_layout import page
import gen_a, gen_b, gen_c

ALL = {}
ALL.update(gen_a.PAGES)
ALL.update(gen_b.PAGES)
ALL.update(gen_c.PAGES)

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dist")
os.makedirs(OUT, exist_ok=True)

for slug, (title, desc, body) in ALL.items():
    html = page(slug, title, desc, body)
    with open(os.path.join(OUT, slug), "w", encoding="utf-8") as f:
        f.write(html)
    print(f"{slug:26s} {len(html):>7,} octets")

print(f"\n{len(ALL)} pages générées dans {OUT}")

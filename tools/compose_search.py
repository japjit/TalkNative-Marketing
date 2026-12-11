#!/usr/bin/env python3
"""Composes the two Search screenshots (iPhone sizes): the Talk Native section of a Spotlight search,
and the word page a result opens. Real Simulator pixels, cropped to leave out other apps' and the
web's results. Usage: python3 Marketing/tools/compose_search.py
"""
import html, pathlib
from compose import MKT, SIZES, shoot

RAW = MKT / "Raw"

PAGE = """<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:{w}px;height:{h}px;overflow:hidden}}
body{{background:radial-gradient(120% 80% at 50% 0%, {c0} 0%, {c1} 100%);
  font-family:-apple-system,"SF Pro Display","Helvetica Neue",sans-serif;color:#fff;
  display:flex;flex-direction:column;align-items:center}}
.cap{{width:{capw}px;box-sizing:border-box;text-align:center;padding-top:{pt}px}}
.cards{{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;padding-bottom:{pt}px}}
.card.bar{{width:{bw}px;border-radius:999px}}
h1{{font-size:{t}px;line-height:1.04;margin:0;font-weight:800;letter-spacing:-0.02em}}
p{{font-size:{s}px;line-height:1.28;margin:{gap}px 0 0;font-weight:500;opacity:.9}}
.card{{width:{cw}px;border-radius:{r}px;overflow:hidden;margin-bottom:{cg}px;
  box-shadow:0 0 0 {rim}px rgba(255,255,255,.18), 0 {sh}px {sh2}px rgba(0,0,0,.35)}}
.card img{{display:block;width:100%}}
</style></head><body>
<div class="cap"><h1>{title}</h1><p>{sub}</p></div>
<div class="cards">{cards}</div>
</body></html>"""

FRAMES = [
    {"name": "10-search", "color": ["#3b3f8f", "#1b1d4a"],
     "title": "Search in your own language",
     "sub": "Type “cheese” on your Home Screen and Talk Native finds le fromage.",
     "cards": ["spotlight-bar.png", "spotlight-section.png"]},
    {"name": "11-word", "color": ["#6d63ff", "#4136c4"],
     "title": "Straight to the word",
     "sub": "Its meaning, gender, plural and a sentence you can hear.",
     "cards": ["word-header.png"]},
]

def render(frame, size, w, h):
    k = w / 1320
    cards = "".join(f'<div class="card{" bar" if "bar" in c else ""}"><img src="{(RAW / c).as_uri()}"></div>'
                    for c in frame["cards"])
    page = PAGE.format(w=w, h=h, c0=frame["color"][0], c1=frame["color"][1],
                       capw=round(1160 * k), pt=round(170 * k), t=round(118 * k),
                       s=round(50 * k), gap=round(30 * k), cw=round(1180 * k), bw=round(1000 * k), r=round(64 * k),
                       cg=round(48 * k), rim=round(3 * k), sh=round(40 * k), sh2=round(90 * k),
                       title=html.escape(frame["title"]), sub=html.escape(frame["sub"]), cards=cards)
    return shoot(page, MKT / "Screenshots" / size / f"{frame['name']}.png", w, h)

if __name__ == "__main__":
    for frame in FRAMES:
        for size, (w, h) in SIZES.items():
            print(render(frame, size, w, h).relative_to(MKT))

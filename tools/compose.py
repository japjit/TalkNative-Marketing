#!/usr/bin/env python3
"""Composes App Store screenshots: caption + raw Simulator screen in a device frame.

Reads tools/frames.json and Raw/<shot>.png, renders each frame with headless Chrome,
and writes Screenshots/<size>/<name>.png. Usage: python3 Marketing/tools/compose.py
"""
import html, json, pathlib, subprocess, tempfile

MKT = pathlib.Path(__file__).resolve().parent.parent
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SIZES = {"6.3in": (1206, 2622), "6.9in": (1320, 2868), "6.5in": (1284, 2778)}
# iPad 13" display (App Store Connect's iPad slot), framed from the iPad Pro 13-inch captures in Raw-iPad.
IPAD_SIZES = {"iPad-13in": (2064, 2752)}
# Mac App Store (16:10), framed from the 1200x760-point window captures in Raw-Mac (tools/capture-mac.sh).
MAC_SIZES = {"Mac": (2880, 1800)}
# Apple Watch (46mm, 416x496), framed from the watch Simulator captures in Raw-Watch; captions in tools/frames-watch.json.
WATCH_SIZES = {"Watch": (416, 496)}

WATCH_TEMPLATE = """<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:{w}px;height:{h}px;overflow:hidden}}
body{{background:radial-gradient(120% 80% at 50% 0%, {c0} 0%, {c1} 100%);
  font-family:-apple-system,"SF Pro Display","Helvetica Neue",sans-serif;color:#fff;
  display:flex;flex-direction:column;align-items:center}}
.cap{{height:96px;box-sizing:border-box;padding:20px 18px 0;text-align:center}}
h1{{font-size:27px;line-height:1.05;margin:0;font-weight:800;letter-spacing:-0.01em}}
p{{font-size:15px;line-height:1.2;margin:6px 0 0;font-weight:500;opacity:.85}}
.dev{{padding:9px;border-radius:78px;background:#0b0b0c;box-shadow:0 0 0 3px #3a3a3e, 0 14px 34px rgba(0,0,0,.4)}}
.dev img{{display:block;width:{iw}px;border-radius:66px}}
</style></head><body>
<div class="cap"><h1>{title}</h1><p>{sub}</p></div>
<div class="dev"><img src="{img}"></div>
</body></html>"""

def render_watch(frame, size, w, h):
    page = WATCH_TEMPLATE.format(w=w, h=h, c0=frame["color"][0], c1=frame["color"][1], iw=round(w * 0.76),
                                 title=html.escape(frame["title"]), sub=html.escape(frame["sub"]),
                                 img=(MKT / "Raw-Watch" / f"{frame['shot']}.png").as_uri())
    return shoot(page, MKT / "Screenshots" / size / f"{frame['name']}.png", w, h)

def shoot(page, out, w, h):
    out.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as f:
        f.write(page)
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                    "--force-device-scale-factor=1", f"--window-size={w},{h}", f"--screenshot={out}",
                    pathlib.Path(f.name).as_uri()], check=True, capture_output=True)
    pathlib.Path(f.name).unlink()
    return out

TEMPLATE = """<!doctype html><html><head><meta charset="utf-8"><style>
html,body{{margin:0;width:{w}px;height:{h}px;overflow:hidden}}
body{{background:radial-gradient(120% 80% at 50% 0%, {c0} 0%, {c1} 100%);
  font-family:-apple-system,"SF Pro Display","Helvetica Neue",sans-serif;color:#fff;
  display:flex;flex-direction:column;align-items:center}}
.cap{{width:{capw}px;height:{caph}px;box-sizing:border-box;text-align:center;padding-top:{pt}px}}
h1{{font-size:{t}px;line-height:1.04;margin:0;font-weight:800;letter-spacing:-0.02em}}
p{{font-size:{s}px;line-height:1.28;margin:{gap}px 0 0;font-weight:500;opacity:.9}}
.dev{{margin-top:0;padding:{bz}px;border-radius:{r}px;background:{devbg};
  box-shadow:0 0 0 {rim}px {rimc}, 0 {sh}px {sh2}px rgba(0,0,0,.35)}}
.dev img{{display:block;width:{iw}px;border-radius:{ir}px}}
</style></head><body>
<div class="cap"><h1>{title}</h1><p>{sub}</p></div>
<div class="dev"><img src="{img}"></div>
</body></html>"""

def render(frame, size, w, h, ipad=False, mac=False):
    if mac:
        k = w / 2880
        layout = dict(capw=round(2400 * k), caph=round(400 * k), pt=round(110 * k), t=round(120 * k),
                      s=round(52 * k), gap=round(22 * k), bz=0, r=round(24 * k), rim=round(2 * k),
                      sh=round(40 * k), sh2=round(120 * k), iw=round(2000 * k), ir=round(24 * k))
        raw = MKT / "Raw-Mac"
    elif ipad:
        k = w / 2064
        layout = dict(capw=round(1700 * k), caph=round(560 * k), pt=round(150 * k), t=round(150 * k),
                      s=round(62 * k), gap=round(34 * k), bz=round(34 * k), r=round(96 * k), rim=round(6 * k),
                      sh=round(50 * k), sh2=round(110 * k), iw=round(1500 * k), ir=round(64 * k))
        raw = MKT / "Raw-iPad"
    else:
        k = w / 1320
        layout = dict(capw=round(1160 * k), caph=round(640 * k), pt=round(170 * k), t=round(118 * k),
                      s=round(50 * k), gap=round(30 * k), bz=round(26 * k), r=round(150 * k), rim=round(5 * k),
                      sh=round(40 * k), sh2=round(90 * k), iw=round(940 * k), ir=round(124 * k))
        raw = MKT / "Raw"
    layout.setdefault("rimc", "rgba(0,0,0,.25)" if mac else "#3a3a3e")
    layout.setdefault("devbg", "transparent" if mac else "#0b0b0c")
    page = TEMPLATE.format(
        w=w, h=h, c0=frame["color"][0], c1=frame["color"][1], **layout,
        title=html.escape(frame["title"]), sub=html.escape(frame["sub"]),
        img=(raw / f"{frame['shot']}.png").as_uri())
    return shoot(page, MKT / "Screenshots" / size / f"{frame['name']}.png", w, h)

if __name__ == "__main__":
    for frame in json.loads((MKT / "tools" / "frames.json").read_text()):
        if frame.get("iphone", True):
            for size, (w, h) in SIZES.items():
                print(render(frame, size, w, h).relative_to(MKT))
        if frame.get("ipad", True):
            for size, (w, h) in IPAD_SIZES.items():
                print(render(frame, size, w, h, ipad=True).relative_to(MKT))
        if frame.get("mac", True):
            for size, (w, h) in MAC_SIZES.items():
                print(render(frame, size, w, h, mac=True).relative_to(MKT))
    for frame in json.loads((MKT / "tools" / "frames-watch.json").read_text()):
        for size, (w, h) in WATCH_SIZES.items():
            print(render_watch(frame, size, w, h).relative_to(MKT))

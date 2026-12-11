#!/usr/bin/env python3
"""Google Play phone screenshots: each raw Android capture (Marketing/Raw-Android) on its colour, with the same
title and line as the App Store set (frames.json), at 1080 x 1920. Play rejects screenshots whose long side is more
than twice the short side, and the raw captures (1080 x 2424) are, so they're always composed.

    python3 Marketing/tools/compose-android.py
"""
import json
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "Raw-Android"
OUT = ROOT / "Screenshots" / "Android"
W, H = 1080, 1920

# (output name, raw capture, frames.json entry whose colour and caption it shares)
SHOTS = [
    ("01-quiz", "fill-card", "03-fill"),
    ("02-flip", "flip-card", "04-flip"),
    ("03-verbs", "fill", "07-verbs"),
    ("04-home", "home", "08-home"),
]


def font(size, bold=False):
    return ImageFont.truetype("/System/Library/Fonts/HelveticaNeue.ttc", size, index=1 if bold else 0)


def gradient(top, bottom):
    img = Image.new("RGB", (W, H))
    a = tuple(int(top[i:i + 2], 16) for i in (1, 3, 5))
    b = tuple(int(bottom[i:i + 2], 16) for i in (1, 3, 5))
    draw = ImageDraw.Draw(img)
    for y in range(H):
        t = y / (H - 1)
        draw.line([(0, y), (W, y)], fill=tuple(round(a[i] + (b[i] - a[i]) * t) for i in range(3)))
    return img


def wrap(draw, text, fnt, width):
    lines, line = [], ""
    for word in text.split():
        trial = f"{line} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width:
            line = trial
        else:
            lines.append(line)
            line = word
    return lines + [line]


def compose(name, raw, frame):
    canvas = gradient(*frame["color"])
    draw = ImageDraw.Draw(canvas)
    y = 110
    title = font(76, bold=True)
    for line in wrap(draw, frame["title"], title, W - 140):
        draw.text((W / 2, y), line, font=title, fill="white", anchor="ma")
        y += 88
    sub = font(42)
    y += 10
    for line in wrap(draw, frame["sub"], sub, W - 160):
        draw.text((W / 2, y), line, font=sub, fill=(255, 255, 255, 230), anchor="ma")
        y += 54

    shot = Image.open(RAW / f"{raw}.png").convert("RGB")
    top = y + 50
    height = H - top + 40  # runs off the bottom edge, like the App Store set
    width = round(shot.width * height / shot.height)
    if width > W - 120:
        width = W - 120
        height = round(shot.height * width / shot.width)
    shot = shot.resize((width, height), Image.LANCZOS)
    mask = Image.new("L", shot.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, width - 1, height - 1], radius=48, fill=255)
    x = (W - width) // 2
    border = Image.new("L", (width + 16, height + 16), 0)
    ImageDraw.Draw(border).rounded_rectangle([0, 0, width + 15, height + 15], radius=56, fill=255)
    canvas.paste((20, 20, 20), (x - 8, top - 8), border)
    canvas.paste(shot, (x, top), mask)
    OUT.mkdir(parents=True, exist_ok=True)
    canvas.save(OUT / f"{name}.png")
    print(OUT / f"{name}.png")


def feature_graphic():
    """Play's required 1024 x 500 banner: the app's icon, name and subtitle on its blue."""
    global W, H
    W, H = 1024, 500
    canvas = gradient("#1f8bff", "#0a5fd1")
    draw = ImageDraw.Draw(canvas)
    icon_path = ROOT.parent / "TalkNative/Assets.xcassets/AppIcon.appiconset/AppIcon-1024x1024.png"
    if icon_path.exists():
        icon = Image.open(icon_path).convert("RGBA").resize((220, 220), Image.LANCZOS)
        mask = Image.new("L", icon.size, 0)
        ImageDraw.Draw(mask).rounded_rectangle([0, 0, 219, 219], radius=50, fill=255)
        canvas.paste(icon, (90, 140), mask)
    draw.text((360, 175), "Talk Native", font=font(88, bold=True), fill="white")
    draw.text((362, 285), "Speak French with confidence", font=font(44), fill="white")
    canvas.save(OUT / "feature-graphic.png")
    print(OUT / "feature-graphic.png")


frames = {f["name"]: f for f in json.loads((ROOT / "tools" / "frames.json").read_text())}
for name, raw, key in SHOTS:
    compose(name, raw, frames[key])
feature_graphic()

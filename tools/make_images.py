#!/usr/bin/env python3
"""Genererar ikoner och delningsbild (og.png) för webbplatsen."""
import math
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = Path(__file__).resolve().parent.parent / "assets" / "img"
OUT.mkdir(parents=True, exist_ok=True)

def pan(size, bg=None):
    S = size * 4
    im = Image.new("RGBA", (S, S), bg or (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c, R = S / 2, S * 0.47
    # radialgradient
    for i in range(int(R), 0, -2):
        t = i / R
        col = (int(201 * (1 - t) + 70 * t), int(138 * (1 - t) + 40 * t), int(75 * (1 - t) + 18 * t), 255)
        ox, oy = -R * 0.12 * (1 - t), -R * 0.15 * (1 - t)
        d.ellipse([c - i + ox, c - i + oy, c + i + ox, c + i + oy], fill=col)
    dark = (45, 26, 10, 150)
    r0 = R * 0.17
    d.ellipse([c - r0, c - r0, c + r0, c + r0], fill=dark)
    for k in range(8):
        a = k * math.pi / 4 + math.pi / 2
        x, y = c + R * 0.64 * math.cos(a), c + R * 0.64 * math.sin(a)
        rx, ry = R * 0.13, R * 0.16
        e = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        ImageDraw.Draw(e).ellipse([x - rx, y - ry, x + rx, y + ry], fill=dark)
        im = Image.alpha_composite(im, e.rotate(0))
    return im.resize((size, size), Image.LANCZOS)

for s, name in [(192, "icon-192.png"), (512, "icon-512.png")]:
    pan(s).save(OUT / name)
apple = Image.new("RGBA", (180, 180), (250, 247, 242, 255))
apple.alpha_composite(pan(160), (10, 10)); apple.convert("RGB").save(OUT / "apple-touch-icon.png")

# OG-bild 1200x630
W, H = 1200, 630
og = Image.new("RGB", (W, H), (250, 247, 242))
g = Image.new("RGB", (W, H), (245, 230, 214)).filter(ImageFilter.GaussianBlur(0))
mask = Image.new("L", (W, H), 0)
ImageDraw.Draw(mask).ellipse([600, -300, 1500, 500], fill=255)
mask = mask.filter(ImageFilter.GaussianBlur(120))
og.paste(g, (0, 0), mask)
p = pan(460)
og.paste(p, (690, 85), p)
d = ImageDraw.Draw(og)
serif = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
sans = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
d.text((70, 120), "SVERIGES GUIDE TILL HANDPAN", font=ImageFont.truetype(sans, 26), fill=(31, 111, 107))
d.text((70, 170), "Allt om", font=ImageFont.truetype(serif, 84), fill=(34, 32, 28))
d.text((70, 265), "handpan", font=ImageFont.truetype(serif, 84), fill=(125, 69, 21))
y = 400
for line in ["Historia · Skalor · Grundkurs", "Kurser · Artister · Tillverkare", "Köpguide · Skötsel · Ordlista"]:
    d.text((72, y), line, font=ImageFont.truetype(sans, 30), fill=(93, 88, 80)); y += 46
og.save(OUT / "og.png", optimize=True)
print("klart")

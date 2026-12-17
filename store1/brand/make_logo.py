#!/usr/bin/env python3
"""Quiet Desk Printables logo set. Run: python3 make_logo.py (writes PNGs next to this file)."""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
INK, PAPER, PAPER_D, WHITE, ACCENT = "#2B3A3A", "#F4EEE4", "#E2D8C8", "#FFFFFF", "#C8734F"
SERIF = "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"
SANS = "/System/Library/Fonts/Avenir Next.ttc"  # index 0 = Bold
SS = 2  # supersample


def sheet_mark(d, x, y, s):
    """Folded planner sheet with three checkbox rows (first one ticked). Box (x,y) size s."""
    lw = max(2, int(s * 0.026))
    x0, y0, x1, y1 = x + s * 0.24, y + s * 0.16, x + s * 0.76, y + s * 0.84
    f = s * 0.13
    body = [(x0, y0), (x1 - f, y0), (x1, y0 + f), (x1, y1), (x0, y1)]
    d.polygon(body, fill=WHITE)
    d.line(body + [body[0]], fill=INK, width=lw, joint="curve")
    d.polygon([(x1 - f, y0), (x1 - f, y0 + f), (x1, y0 + f)], fill=PAPER_D, outline=INK, width=lw)
    bx, bs = x0 + s * 0.065, s * 0.095
    blw, llw = max(2, int(s * 0.016)), max(2, int(s * 0.02))
    for i, ry in enumerate([0.34, 0.50, 0.66]):
        cy = y + s * ry
        d.rounded_rectangle([bx, cy - bs / 2, bx + bs, cy + bs / 2], radius=bs * 0.15, outline=INK, width=blw)
        d.line([(bx + bs + s * 0.05, cy), (x1 - s * 0.07 - (s * 0.08 if i == 2 else 0), cy)],
               fill=INK, width=llw)
        if i == 0:
            d.line([(bx + bs * 0.22, cy), (bx + bs * 0.45, cy + bs * 0.25), (bx + bs * 0.95, cy - bs * 0.75)],
                   fill=ACCENT, width=int(s * 0.026), joint="curve")


def canvas(w, h, bg):
    im = Image.new("RGB", (w * SS, h * SS), bg)
    return im, ImageDraw.Draw(im)


def save(im, name):
    w, h = im.size
    im = im.resize((w // SS, h // SS), Image.LANCZOS)
    im.save(os.path.join(OUT, name))
    return im


def spaced(d, xy, text, font, fill, track):
    x, y = xy
    for ch in text:
        d.text((x, y), ch, font=font, fill=fill)
        x += d.textlength(ch, font=font) + track
    return x


def text_w(d, text, font, track=0):
    return sum(d.textlength(c, font=font) for c in text) + track * (len(text) - 1)


S = 1000 * SS
# A: sheet mark (shop icon)
a, d = canvas(1000, 1000, PAPER)
sheet_mark(d, 0, 0, S)
A = save(a, "logo-A-sheet-icon.png")

# B: monogram Q
b, d = canvas(1000, 1000, PAPER)
d.ellipse([S * 0.1, S * 0.1, S * 0.9, S * 0.9], fill=INK)
fq = ImageFont.truetype(SERIF, int(S * 0.52))
d.text((S / 2, S * 0.49), "Q", font=fq, fill=PAPER, anchor="mm")
d.rounded_rectangle([S * 0.38, S * 0.805, S * 0.62, S * 0.828], radius=S * 0.012, fill=ACCENT)
B = save(b, "logo-B-monogram-icon.png")

# C: stacked wordmark in a square
c, d = canvas(1000, 1000, PAPER)
f1 = ImageFont.truetype(SERIF, int(S * 0.15))
f2 = ImageFont.truetype(SANS, int(S * 0.058), index=0)
d.text((S / 2, S * 0.36), "Quiet", font=f1, fill=INK, anchor="mm")
d.text((S / 2, S * 0.53), "Desk", font=f1, fill=INK, anchor="mm")
tr = S * 0.012
w = text_w(d, "PRINTABLES", f2, tr)
spaced(d, (S / 2 - w / 2, S * 0.64), "PRINTABLES", f2, ACCENT, tr)
d.line([(S * 0.38, S * 0.76), (S * 0.62, S * 0.76)], fill=INK, width=int(S * 0.006))
C = save(c, "logo-C-wordmark-icon.png")

# Horizontal lockup (banner / header) built on mark A
W, H = 2400, 600
h_, d = canvas(W, H, PAPER)
sheet_mark(d, int(H * SS * 0.05), 0, H * SS)
fx = ImageFont.truetype(SERIF, int(H * SS * 0.30))
fy = ImageFont.truetype(SANS, int(H * SS * 0.105), index=0)
tx = H * SS * 1.08
d.text((tx, H * SS * 0.50), "Quiet Desk", font=fx, fill=INK, anchor="ls")
spaced(d, (tx + H * SS * 0.01, H * SS * 0.60), "PRINTABLES", fy, ACCENT, H * SS * 0.028)
L = save(h_, "logo-lockup-horizontal.png")

# Contact sheet for review
pad = 40
sheet = Image.new("RGB", (3 * 600 + 4 * pad, 600 + 470 + 3 * pad + 60), "#FFFFFF")
dd = ImageDraw.Draw(sheet)
lab = ImageFont.truetype(SANS, 34, index=0)
for i, (im, t) in enumerate([(A, "A  Planner sheet"), (B, "B  Monogram"), (C, "C  Wordmark")]):
    x = pad + i * (600 + pad)
    sheet.paste(im.resize((600, 600), Image.LANCZOS), (x, pad + 50))
    dd.text((x, pad), t, font=lab, fill=INK)
lw_ = 3 * 600 + 2 * pad
sheet.paste(L.resize((lw_, lw_ * H // W), Image.LANCZOS), (pad, 600 + 2 * pad + 50))
sheet.save(os.path.join(OUT, "logo-options.png"))
print("ok")

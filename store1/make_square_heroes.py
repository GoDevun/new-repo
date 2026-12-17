#!/usr/bin/env python3
"""Square (2000x2000) thumbnail heroes so Etsy's square grid crop never cuts the title.
Reads products/<slug>/previews/01-hero.png, writes products/<slug>/previews/01-hero-square.png."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "products")
SERIF = "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"
SANS = "/System/Library/Fonts/Avenir Next.ttc"
INK = "#26302F"
N = 2000

PRODUCTS = [
    # slug, title lines, subtitle, pill, accent, crop-left fraction of the 4:3 hero
    ("adhd-daily-planner", ["ADHD-Friendly", "Planner"], "Daily & weekly · undated · low-overwhelm",
     "12 pages · US Letter + A4", "#3F7F76", 0.43),
    ("paycheck-budget-kit", ["Paycheck", "Budget Kit"], "For weekly & biweekly pay",
     "12 pages · US Letter + A4", "#1F7A6B", 0.42),
    ("small-business-planner", ["Small Business", "Planner"], "Orders · Inventory · Income · Pricing",
     "11 pages · US Letter + A4", "#B8654A", 0.47),
]


def build(slug, lines, sub, pill, accent, crop_l):
    hero = Image.open(os.path.join(ROOT, slug, "previews", "01-hero.png")).convert("RGB")
    bg = hero.getpixel((8, 8))
    im = Image.new("RGB", (N, N), bg)
    d = ImageDraw.Draw(im)

    ft = ImageFont.truetype(SERIF, 150)
    fs = ImageFont.truetype(SANS, 58, index=0)
    fp = ImageFont.truetype(SANS, 52, index=0)
    y = 150
    for ln in lines:
        d.text((N / 2, y), ln, font=ft, fill=INK, anchor="mt")
        y += 165
    d.text((N / 2, y + 20), sub, font=fs, fill="#5E6A69", anchor="mt")
    pw = d.textlength(pill, font=fp) + 90
    py = y + 120
    d.rounded_rectangle([N / 2 - pw / 2, py, N / 2 + pw / 2, py + 96], radius=48, fill=accent)
    d.text((N / 2, py + 48), pill, font=fp, fill="#FFFFFF", anchor="mm")

    region = hero.crop((int(hero.width * crop_l), 0, hero.width, hero.height))
    top = py + 140
    avail_h, avail_w = N - top - 40, N - 160
    k = min(avail_h / region.height, avail_w / region.width)
    region = region.resize((int(region.width * k), int(region.height * k)), Image.LANCZOS)
    im.paste(region, ((N - region.width) // 2, top))

    out = os.path.join(ROOT, slug, "previews", "01-hero-square.png")
    im.save(out)
    return out


if __name__ == "__main__":
    for p in PRODUCTS:
        print(build(*p))

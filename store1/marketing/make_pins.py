#!/usr/bin/env python3
"""Pinterest pins (1000x1500, 2:3) for each product, built from the listing previews.
Run: python3 make_pins.py  -> writes pins/<slug>-pin-1..3.png"""
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PROD = os.path.join(HERE, "..", "products")
OUT = os.path.join(HERE, "pins")
SERIF = "/System/Library/Fonts/Supplemental/Georgia Bold.ttf"
SANS = "/System/Library/Fonts/Avenir Next.ttc"
INK, MUTED = "#26302F", "#5E6A69"
W, H = 1000, 1500

P = {
    "adhd-daily-planner": dict(
        accent="#3F7F76", eyebrow="PRINTABLE · UNDATED",
        title="ADHD-Friendly Daily & Weekly Planner", sub="Low-overwhelm pages that help you focus",
        inside="05-whats-included.png", hero_crop=(0.43, 0, 1, 1),
        close="02-today-page.png", close_crop=(0.03, 0.04, 0.57, 0.97),
        hook="Plan your day in 3 boxes, not 30", hook_sub="Top 3 · time blocks · brain dump · done list"),
    "paycheck-budget-kit": dict(
        accent="#1F7A6B", eyebrow="PRINTABLE BUDGET KIT",
        title="Paycheck Budget Kit", sub="For weekly & biweekly pay",
        inside="07-whats-included.png", hero_crop=(0.42, 0, 1, 1),
        close="02-paycheck-budget-and-bills.png", close_crop=(0.05, 0.18, 0.49, 0.93),
        hook="Give every paycheck a plan", hook_sub="Bills · spending · savings · a \"left over\" line"),
    "small-business-planner": dict(
        accent="#B8654A", eyebrow="PRINTABLE PLANNER FOR MAKERS",
        title="Small Business Planner", sub="Orders · Inventory · Income · Pricing",
        inside="05-whats-included.png", hero_crop=(0.47, 0, 1, 1),
        close="02-order-log.png", close_crop=(0.47, 0.06, 0.99, 0.94),
        hook="Track every order on one page", hook_sub="Order log · inventory · supplies · monthly profit"),
}


def font(path, size, idx=0):
    return ImageFont.truetype(path, size, index=idx)


def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur)
            cur = w
    lines.append(cur)
    return lines


def base(bg):
    im = Image.new("RGB", (W, H), bg)
    return im, ImageDraw.Draw(im)


def header(d, eyebrow, title, sub, accent, y=90, tsize=86):
    d.text((W / 2, y), eyebrow, font=font(SANS, 30), fill=accent, anchor="mt")
    y += 70
    ft = font(SERIF, tsize)
    for ln in wrap(d, title, ft, W - 140):
        d.text((W / 2, y), ln, font=ft, fill=INK, anchor="mt")
        y += int(tsize * 1.15)
    if sub:
        y += 10
        fs = font(SANS, 36)
        for ln in wrap(d, sub, fs, W - 160):
            d.text((W / 2, y), ln, font=fs, fill=MUTED, anchor="mt")
            y += 48
    return y + 30


def footer(d, accent):
    d.rectangle([0, H - 170, W, H], fill=accent)
    d.text((W / 2, H - 112), "Instant download · US Letter + A4", font=font(SANS, 40), fill="#FFFFFF", anchor="mm")
    d.text((W / 2, H - 58), "Quiet Desk Printables on Etsy", font=font(SANS, 30, 2), fill="#FFFFFF", anchor="mm")


def place(im, src, box, top, bottom, side=60):
    w, h = src.size
    region = src.crop((int(w * box[0]), int(h * box[1]), int(w * box[2]), int(h * box[3])))
    aw, ah = W - 2 * side, bottom - top
    k = min(aw / region.width, ah / region.height)
    region = region.resize((int(region.width * k), int(region.height * k)), Image.LANCZOS)
    im.paste(region, ((W - region.width) // 2, top + (ah - region.height) // 2))


def build(slug, c):
    prev = os.path.join(PROD, slug, "previews")
    hero = Image.open(os.path.join(prev, "01-hero.png")).convert("RGB")
    bg = hero.getpixel((8, 8))
    outs = []

    im, d = base(bg)
    y = header(d, c["eyebrow"], c["title"], c["sub"], c["accent"], tsize=80)
    place(im, hero, c["hero_crop"], y, H - 200)
    footer(d, c["accent"])
    outs.append(im)

    im, d = base(bg)
    short = c["title"].replace("ADHD-Friendly Daily & Weekly Planner", "ADHD Planner")
    y = header(d, "WHAT'S INSIDE", short, None, c["accent"], tsize=80)
    inside = Image.open(os.path.join(prev, c["inside"])).convert("RGB")
    place(im, inside, (0, 0, 1, 1), y, H - 200, side=30)
    footer(d, c["accent"])
    outs.append(im)

    im, d = base(bg)
    y = header(d, c["eyebrow"], c["hook"], c["hook_sub"], c["accent"], tsize=80)
    close = Image.open(os.path.join(prev, c["close"])).convert("RGB")
    place(im, close, c["close_crop"], y, H - 200)
    footer(d, c["accent"])
    outs.append(im)

    os.makedirs(OUT, exist_ok=True)
    paths = []
    for i, im in enumerate(outs, 1):
        p = os.path.join(OUT, f"{slug}-pin-{i}.png")
        im.save(p)
        paths.append(p)
    return paths


if __name__ == "__main__":
    for s, c in P.items():
        for p in build(s, c):
            print(p)

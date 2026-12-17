#!/usr/bin/env python3
"""Pinterest batch 2: pins 4-6 per product, each spotlighting a different page.
Run: python3 make_pins_batch2.py  -> writes pins/<slug>-pin-4..6.png"""
import os
from PIL import Image
from make_pins import PROD, OUT, H, P, base, header, footer, place

# (pin number, preview file, crop box, headline, subline)
BATCH2 = {
    "adhd-daily-planner": [
        (4, "03-focus-routines.png", (0, 0.17, 1, 1), "One thing at a time",
         "Focus rings, routines and a distraction parking lot"),
        (5, "04-trackers.png", (0, 0.17, 1, 1), "Track habits without the guilt",
         "31-day habit, mood & energy trackers"),
        (6, "06-sizes.png", (0.03, 0.08, 0.56, 0.96), "Undated: start any day",
         "Print as many pages as you need, US Letter or A4"),
    ],
    "paycheck-budget-kit": [
        (4, "03-sinking-funds-and-savings.png", (0, 0.17, 1, 1), "Save for the big stuff",
         "6 sinking fund trackers + a 100-box savings challenge"),
        (5, "04-debt-and-no-spend.png", (0, 0.17, 1, 1), "Pay off debt one box at a time",
         "Debt payoff tracker + 31-day no-spend challenge"),
        (6, "06-review-goals-year.png", (0, 0.17, 1, 1), "See your money year on one page",
         "Monthly review, goals and year at a glance"),
    ],
    "small-business-planner": [
        (4, "03-income-expenses.png", (0.44, 0.04, 1, 0.96), "Know your profit every month",
         "Income & expense summary for small shops"),
        (5, "04-inventory.png", (0.44, 0.04, 1, 0.96), "Keep stock counts in one place",
         "Inventory tracker with reorder points"),
        (6, "01-hero.png", (0.47, 0, 1, 1), "Run your handmade shop from one binder",
         "Orders, stock, supplies and pricing, on paper"),
    ],
}


def main():
    os.makedirs(OUT, exist_ok=True)
    for slug, pins in BATCH2.items():
        c = P[slug]
        prev = os.path.join(PROD, slug, "previews")
        bg = Image.open(os.path.join(prev, "01-hero.png")).convert("RGB").getpixel((8, 8))
        for n, fname, crop, hook, sub in pins:
            im, d = base(bg)
            y = header(d, c["eyebrow"], hook, sub, c["accent"], tsize=80)
            src = Image.open(os.path.join(prev, fname)).convert("RGB")
            place(im, src, crop, y, H - 200, side=24)
            footer(d, c["accent"])
            p = os.path.join(OUT, f"{slug}-pin-{n}.png")
            im.save(p)
            print(p)


if __name__ == "__main__":
    main()

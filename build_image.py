#!/usr/bin/env python3
"""Draw the 4 December 2026 world-news poster (1024x1024, deterministic).

Layout, my own design: newspaper masthead, a markets ticker strip, six
feature cards (2 rows x 3) each with a small drawn pictogram, four briefs
in one row, and a footer that keeps famous non-4-December stories out.

Run:  python3 build_image.py [output-path]
Default output is entry.png next to this file. Pillow only, no network,
no clock, no randomness -- the same bytes every run.
"""

import math
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
DEJAVU = "/usr/share/fonts/truetype/dejavu"
NOTO = "/usr/share/fonts/truetype/noto"

INK = (17, 22, 30)
PAPER = (249, 246, 238)
CARD = (255, 255, 255)
RED = (176, 32, 28)
BLUE = (27, 76, 134)
GOLD = (171, 120, 18)
GREY = (94, 98, 106)
FAINT = (212, 206, 194)
TEAL = (15, 106, 100)
GREEN = (28, 110, 54)

W = H = 1024
EDGE = 26


def load(size, bold=False, serif=False):
    """Pick a font file that exists; DejaVu first, Noto as fallback."""
    if serif:
        names = ["DejaVuSerif-Bold.ttf", "NotoSerif-Bold.ttf"]
    elif bold:
        names = ["DejaVuSans-Bold.ttf", "NotoSans-Bold.ttf"]
    else:
        names = ["DejaVuSans.ttf", "NotoSans-Regular.ttf"]
    for folder in (DEJAVU, NOTO):
        for name in names:
            path = os.path.join(folder, name)
            if os.path.exists(path):
                return ImageFont.truetype(path, size)
    return ImageFont.load_default(size)


def wrap(d, text, font, width):
    """Greedy word wrap to `width` pixels; returns the lines."""
    out, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out


def para(d, xy, text, font, color, width, leading, max_lines=None):
    """Draw wrapped text; returns the y just below the last drawn line."""
    x, y = xy
    lines = wrap(d, text, font, width)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        d.text((x, y), line, font=font, fill=color)
        y += leading
    return y


def star(d, cx, cy, r_out, r_in, points, fill):
    """Starburst polygon centred on (cx, cy)."""
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = math.pi * i / points - math.pi / 2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


def pictogram(d, kind, box):
    """Small flat pictogram inside box=(x0, y0, x1, y1)."""
    x0, y0, x1, y1 = box
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    if kind == "tanker":
        d.polygon([(x0 + 8, y1 - 26), (x1 - 8, y1 - 26), (x1 - 16, y1 - 8),
                   (x0 + 16, y1 - 8)], fill=INK)
        d.rectangle([x0 + 10, y0 + 22, x0 + 26, y1 - 26], fill=INK)
        d.rectangle([x1 - 30, y0 + 28, x1 - 12, y1 - 26], fill=RED)
        star(d, cx + 14, y0 + 12, 11, 5, 6, (238, 140, 40))
        for wx in (x0 + 4, x0 + 26, x0 + 48):
            d.arc([wx, y1 - 8, wx + 18, y1 + 4], 0, 180, fill=BLUE, width=2)
    elif kind == "bars":
        heights = [46, 38, 30, 20]
        for i, hgt in enumerate(heights):
            bx = x0 + 8 + i * 16
            d.rectangle([bx, y1 - 8 - hgt, bx + 11, y1 - 8],
                        fill=RED if i == 3 else BLUE)
        d.line([x0 + 4, y1 - 8, x1 - 4, y1 - 8], fill=INK, width=2)
        d.line([x0 + 6, y0 + 8, x1 - 10, y1 - 14], fill=RED, width=3)
        d.polygon([(x1 - 14, y1 - 20), (x1 - 4, y1 - 14), (x1 - 16, y1 - 8)],
                  fill=RED)
    elif kind == "chip":
        d.rectangle([cx - 20, cy - 20, cx + 20, cy + 20],
                    fill=INK, outline=GOLD, width=3)
        d.rectangle([cx - 10, cy - 10, cx + 10, cy + 10], fill=GOLD)
        for i in range(3):
            px = cx - 12 + i * 12
            d.line([px, y0 + 2, px, cy - 20], fill=INK, width=3)
            d.line([px, cy + 20, px, y1 - 2], fill=INK, width=3)
            py = cy - 12 + i * 12
            d.line([x0 + 2, py, cx - 20, py], fill=INK, width=3)
            d.line([cx + 20, py, x1 - 2, py], fill=INK, width=3)
    elif kind == "coin":
        d.ellipse([x0 + 6, y0 + 4, x1 - 6, y1 - 4], fill=GOLD, outline=INK,
                  width=3)
        d.text((cx, cy + 1), "B", font=load(34, bold=True), fill=INK,
               anchor="mm")
        d.line([x0 + 2, y1 - 2, x1 - 2, y1 - 2], fill=RED, width=3)
    elif kind == "rocket":
        d.polygon([(cx, y0 + 2), (cx + 12, cy + 6), (cx + 8, y1 - 26),
                   (cx - 8, y1 - 26), (cx - 12, cy + 6)], fill=BLUE)
        d.ellipse([cx - 5, cy - 8, cx + 5, cy + 2], fill=CARD)
        d.polygon([(cx - 8, y1 - 30), (cx - 20, y1 - 12), (cx - 8, y1 - 16)],
                  fill=RED)
        d.polygon([(cx + 8, y1 - 30), (cx + 20, y1 - 12), (cx + 8, y1 - 16)],
                  fill=RED)
        star(d, cx, y1 - 6, 9, 4, 5, (238, 140, 40))
    elif kind == "tower":
        d.line([cx, y0 + 4, cx, y1 - 8], fill=INK, width=4)
        d.line([cx - 14, y1 - 8, cx + 14, y1 - 8], fill=INK, width=4)
        for j, yy in enumerate((y0 + 16, y0 + 30, y0 + 44)):
            half = 8 + j * 5
            d.line([cx - half, yy, cx + half, yy], fill=INK, width=3)
        d.ellipse([cx - 4, y0, cx + 4, y0 + 8], fill=RED)
        for r in (16, 26):
            d.arc([cx - r, y0 - 2, cx + r, y0 - 2 + 2 * r], 180, 360,
                  fill=TEAL, width=3)


CARDS = [
    ("tanker", RED, "STRAIT OF HORMUZ", "Iran claims three tankers hit mines",
     "Tehran says three oil tankers caught fire after hitting naval mines "
     "in the Strait of Hormuz overnight; the claim is unverified and two "
     "more tankers turned back."),
    ("bars", RED, "US ECONOMY", "US sheds 6,000 jobs in November",
     "America unexpectedly lost 6,000 jobs last month, yet unemployment "
     "fell to 4.0% as people left the workforce. The Fed decides on rates "
     "on 9 December."),
    ("chip", BLUE, "ARIZONA", "Trump breaks ground at TSMC's new fab",
     "Trump wields a golden shovel at TSMC's fifth Arizona chip factory. "
     "The chipmaker pledges $265bn in the US \u2014 not the $365bn he cited."),
    ("coin", GOLD, "MARKETS", "Bitcoin sinks toward $50,000",
     "Bitcoin falls to about $51,100, its lowest since August 2024, on "
     "quantum-encryption fears and a broad AI-stock sell-off. A ninth "
     "straight weekly loss looms."),
    ("rocket", BLUE, "SPACE", "Falcon 9 launches CHORUS satellites",
     "SpaceX launches two Canadian MDA CHORUS radar satellites from Cape "
     "Canaveral at 7:55 a.m. ET; the first-stage booster lands back on "
     "shore minutes later."),
    ("tower", TEAL, "EUROPE", "Russia builds up near Finland",
     "Satellite images show Russia expanding five military sites from the "
     "Leningrad region to the Arctic, with new troop housing and training "
     "grounds along NATO's flank."),
]

BRIEFS = [
    ("OPENAI", "WSJ: OpenAI's revenue run rate is stuck near $50bn, about "
     "20% below its Q4 target; AI stocks slide."),
    ("WOOLWORTHS", "Australia's Federal Court finds Woolworths misled "
     "shoppers with 'Prices Dropped' deals on 266 products."),
    ("KIM IN CHINA", "Kim Jong Un ends his first state visit to China "
     "after talks in Beijing, Reuters reports."),
    ("PRINCETON", "PhD student Eva Yi Xie walks free from ICE detention "
     "around midnight after a federal judge's order."),
]

TICKER = ("MARKETS \u00b7 4 DEC:   Bitcoin $51,140  \u22123.1%      Nasdaq "
          "\u22121%      Brent $90.60  \u22122.5%      S&P 500  \u22120.6%")

NOT_TODAY = ("Nvidia's Senate grilling was 3 Dec \u00b7 the UN famine "
            "warning for Sudan was 2 Dec \u00b7 the record El Ni\u00f1o "
            "warning was 3 Dec \u00b7 Trump's 63 pardons were signed 3 Dec")


def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([12, 12, W - 13, H - 13], outline=INK, width=3)
    d.rectangle([18, 18, W - 19, H - 19], outline=FAINT, width=1)

    # ---- Masthead ----
    d.text((W // 2, 34), "T H E   W O R L D   I N   O N E   D A Y",
           font=load(14, bold=True), fill=RED, anchor="ma")
    d.text((W // 2, 56), "Friday, 4 December 2026",
           font=load(46, serif=True), fill=INK, anchor="ma")
    d.text((W // 2, 112),
           "Six stories that defined the day \u2014 verified from wire reporting",
           font=load(16), fill=GREY, anchor="ma")
    d.line([EDGE, 138, W - EDGE, 138], fill=INK, width=2)
    d.line([EDGE, 142, W - EDGE, 142], fill=INK, width=1)

    # ---- Markets ticker ----
    d.rectangle([EDGE, 152, W - EDGE, 182], fill=INK)
    d.text((W // 2, 159), TICKER, font=load(15, bold=True), fill=PAPER,
           anchor="ma")

    # ---- Six feature cards, 2 rows x 3 ----
    d.text((EDGE, 196), "THE BIG STORIES", font=load(14, bold=True), fill=RED)
    cw, ch, gap = 314, 214, 12
    kick_f, head_f, body_f = load(12, bold=True), load(17, bold=True), load(13)
    for idx, (icon, accent, kick, head, body) in enumerate(CARDS):
        row, col = divmod(idx, 3)
        x0 = EDGE + col * (cw + gap)
        y0 = 218 + row * (ch + gap)
        d.rectangle([x0, y0, x0 + cw, y0 + ch], fill=CARD, outline=INK,
                    width=1)
        d.rectangle([x0, y0, x0 + cw, y0 + 6], fill=accent)
        d.text((x0 + 12, y0 + 14), kick, font=kick_f, fill=accent)
        pictogram(d, icon, (x0 + 12, y0 + 38, x0 + 84, y0 + 110))
        para(d, (x0 + 94, y0 + 38), head, head_f, INK, cw - 106, 20,
             max_lines=3)
        para(d, (x0 + 12, y0 + 118), body, body_f, INK, cw - 24, 16)

    # ---- Four briefs in one row ----
    by = 218 + 2 * ch + gap + 14
    d.text((EDGE, by), "IN BRIEF \u2014 FOUR MORE FROM 4 DECEMBER",
           font=load(14, bold=True), fill=RED)
    bw = (W - 2 * EDGE - 3 * 16) // 4
    lead_f, brief_f = load(13, bold=True), load(12)
    for i, (lead, text) in enumerate(BRIEFS):
        x0 = EDGE + i * (bw + 16)
        y0 = by + 28
        d.text((x0, y0), lead, font=lead_f, fill=RED)
        para(d, (x0, y0 + 20), text, brief_f, INK, bw, 15)

    # ---- Footer: what is NOT 4 December ----
    fy = by + 28 + 108
    d.line([EDGE, fy, W - EDGE, fy], fill=INK, width=2)
    d.text((EDGE, fy + 10), "NOT 4 DECEMBER \u2014 do not mistake these for today's news:",
           font=load(13, bold=True), fill=RED)
    para(d, (EDGE, fy + 32), NOT_TODAY, load(13), INK, W - 2 * EDGE, 16)
    d.text((W // 2, H - 42),
           "All ten stories first reported 4 Dec 2026  \u00b7  Drawn by code "
           "\u2014 no photographs  \u00b7  make.fun news-image-20261204",
           font=load(12), fill=GREY, anchor="ma")
    return img


def main():
    out = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "entry.png")
    img = render()
    img.save(out, format="PNG")
    print("wrote", out, img.size, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()

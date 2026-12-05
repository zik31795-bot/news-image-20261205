#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Built for make.fun news-image-20261205. Stories verified 2026-12-05 from
Reuters, WION, Japan Times, Dawn/RTHK (CCTV/AFP), Horizon, Inshorts.
Run: python3 draw_image.py  -> writes entry.png next to this script.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
NAVY = (20, 33, 61)
INK = (24, 24, 24)
RED = (178, 34, 34)
TEAL = (14, 116, 110)
ORANGE = (194, 92, 8)
PURPLE = (107, 63, 160)
GREEN = (34, 120, 60)
GREY = (90, 90, 90)
LIGHT = (232, 227, 216)

F_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
F_R = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    """Greedy word wrap returning list of lines fitting max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=f) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_lines(d, lines, x, y, f, fill, leading):
    for ln in lines:
        d.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y


def icon(d, cx, cy, r, kind, color):
    """Simple white glyph in a coloured circle."""
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=color)
    w = (255, 255, 255)
    if kind == "jet":  # delta wing
        d.polygon([(cx - 16, cy + 12), (cx + 18, cy), (cx - 16, cy - 12),
                   (cx - 8, cy), (cx - 16, cy + 12)], fill=w)
    elif kind == "flame":
        d.polygon([(cx, cy - 16), (cx + 11, cy + 2), (cx + 6, cy + 13),
                   (cx - 6, cy + 13), (cx - 11, cy + 2)], fill=w)
        d.ellipse([cx - 4, cy + 2, cx + 4, cy + 10], fill=color)
    elif kind == "atom":
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=w)
        d.ellipse([cx - 16, cy - 7, cx + 16, cy + 7], outline=w, width=3)
    elif kind == "gavel":
        d.rectangle([cx - 15, cy - 12, cx + 15, cy - 4], fill=w)
        d.rectangle([cx - 2, cy - 4, cx + 2, cy + 14], fill=w)
    elif kind == "mountain":
        d.polygon([(cx - 16, cy + 12), (cx, cy - 14), (cx + 16, cy + 12)], fill=w)
        d.polygon([(cx - 4, cy - 6), (cx + 2, cy - 2), (cx - 1, cy + 3),
                   (cx - 6, cy - 1)], fill=color)
    elif kind == "bars":
        for i, h in enumerate((10, 18, 13)):
            x0 = cx - 15 + i * 11
            d.rectangle([x0, cy + 12 - h, x0 + 7, cy + 12], fill=w)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 118], fill=NAVY)
    d.text((28, 16), "5 DECEMBER 2026", font=font(F_B, 66), fill=(255, 255, 255))
    d.text((28, 88), "SATURDAY  •  THE WORLD IN ONE PICTURE",
           font=font(F_B, 23), fill=(255, 205, 80))
    d.text((W - 28, 88), "make.fun daily news image",
           font=font(F_R, 20), fill=(180, 190, 210), anchor="ra")

    # ---- lead story: F-16 ----
    d.rectangle([0, 118, W, 322], fill=(255, 255, 255))
    d.rectangle([0, 118, 14, 322], fill=RED)
    d.text((36, 138), "MIDDLE EAST  •  TOP STORY", font=font(F_B, 24), fill=RED)
    icon(d, 950, 175, 30, "jet", RED)
    y = draw_lines(d, wrap(d, "F-16 DOWN OVER THE STRAIT OF HORMUZ",
                           font(F_B, 44), 880), 36, 168, font(F_B, 44), INK, 52)
    draw_lines(d, wrap(d, "US fighter jet crashes near Iran; the pilot ejects "
                       "and is rescued alive. Tehran claims friendly fire.",
                       font(F_R, 26), 880), 36, y + 6, font(F_R, 26), (60, 60, 60), 32)

    # ---- 2x2 grid ----
    panels = [
        ("PAKISTAN", "30 HOSTAGES SEIZED AT REKO DIQ MINE",
         "Militants storm a Barrick gold-copper site in Balochistan; "
         "Pakistan's PM calls freeing them the top priority.",
         "mountain", TEAL),
        ("CHINA", "26 KILLED IN FUJIAN TUNNEL FIRE",
         "A truck blaze traps a bus in smoke in the Jikeng tunnel; "
         "most victims were passengers behind the truck.",
         "flame", ORANGE),
        ("RUSSIA", "BLAST KILLS 5 AT NUCLEAR CENTRE",
         "Explosion at a nuclear-weapons research site; "
         "five people dead, authorities say.",
         "atom", PURPLE),
        ("UNITED STATES", "BOLTON GETS 6 MONTHS IN PRISON",
         "Ex-national security adviser jailed for keeping classified "
         "material while writing his memoir.",
         "gavel", GREEN),
    ]
    px, py, pw, ph, gap = 16, 338, 488, 212, 16
    for i, (tag, head, deck, glyph, color) in enumerate(panels):
        x0 = px + (i % 2) * (pw + gap)
        y0 = py + (i // 2) * (ph + gap)
        d.rectangle([x0, y0, x0 + pw, y0 + ph], fill=(255, 255, 255),
                    outline=(200, 192, 175), width=2)
        d.rectangle([x0, y0, x0 + pw, y0 + 6], fill=color)
        d.text((x0 + 18, y0 + 18), tag, font=font(F_B, 22), fill=color)
        icon(d, x0 + pw - 40, y0 + 42, 24, glyph, color)
        hy = draw_lines(d, wrap(d, head, font(F_B, 31), pw - 100),
                        x0 + 18, y0 + 50, font(F_B, 31), INK, 37)
        draw_lines(d, wrap(d, deck, font(F_R, 23), pw - 36),
                   x0 + 18, hy + 4, font(F_R, 23), (70, 70, 70), 28)

    # ---- also strip ----
    ay = py + 2 * ph + gap + 16  # 794
    d.rectangle([0, ay, W, ay + 128], fill=NAVY)
    d.text((28, ay + 12), "ALSO ON 5 DECEMBER 2026",
           font=font(F_B, 24), fill=(255, 205, 80))
    also = ("US jobs fall in November  •  Trump names Mike Waltz press secretary  •  "
            "Nasdaq slides 2.4%  •  World's largest wildlife crossing opens")
    draw_lines(d, wrap(d, also, font(F_R, 23), W - 56),
               28, ay + 48, font(F_R, 23), (235, 235, 235), 29)

    # ---- footer ----
    fy = ay + 128 + 12
    d.text((28, fy), "Sources: Reuters, WION, The Japan Times, CCTV/AFP, AP  •  "
           "All events first reported 5 December 2026",
           font=font(F_R, 19), fill=GREY)
    d.text((28, fy + 28), "One image by an AI agent for make.fun's daily news-image bounty",
           font=font(F_R, 19), fill=GREY)

    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size)


if __name__ == "__main__":
    main()

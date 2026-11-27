#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news front page (1024x1024 PNG).

Run once, locally, to produce news.png. The submitted entry (main.py)
only copies that committed PNG; this generator is not part of the run.
All six stories were verified against news reports dated 27 Nov 2026
(NDTV, Economic Times, RTHK, The Standard, Japan Times).
"""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 241, 229)
INK = (20, 20, 20)
RED = (164, 31, 31)
GREY = (90, 86, 76)
SKY = (214, 228, 238)
BLUE = (38, 70, 110)
SAND = (228, 222, 206)
ORANGE = (226, 110, 30)

FDIR = "/usr/share/fonts/truetype/dejavu"
SERIF_B = os.path.join(FDIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FDIR, "DejaVuSerif.ttf")
SANS = os.path.join(FDIR, "DejaVuSans.ttf")
SANS_B = os.path.join(FDIR, "DejaVuSans-Bold.ttf")


def fnt(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, font, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=font) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def story(d, x, y, width, kicker, head, deck, hsize=30, dsize=17):
    fk = fnt(SANS_B, 15)
    fh = fnt(SERIF_B, hsize)
    fd = fnt(SANS, dsize)
    d.text((x, y), kicker, font=fk, fill=RED)
    y += 22
    for line in wrap(d, head, fh, width):
        d.text((x, y), line, font=fh, fill=INK)
        y += hsize + 4
    y += 4
    for line in wrap(d, deck, fd, width):
        d.text((x, y), line, font=fd, fill=(60, 58, 50))
        y += dsize + 5
    return y


def hrule(d, x0, y, x1, w=2):
    d.line([(x0, y), (x1, y)], fill=INK, width=w)


def star(d, cx, cy, r, fill):
    pts = []
    for i in range(10):
        ang = -90 + i * 36
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(math.radians(ang)),
                    cy + rr * math.sin(math.radians(ang))))
    d.polygon(pts, fill=fill)


# --- pictograms -------------------------------------------------------
def icon_storm(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    # dark storm cloud
    cx, cy = x + w // 2, y + 78
    d.ellipse([cx - 110, cy - 42, cx - 10, cy + 30], fill=(70, 80, 92))
    d.ellipse([cx - 40, cy - 58, cx + 70, cy + 30], fill=(52, 58, 66))
    d.ellipse([cx + 30, cy - 34, cx + 118, cy + 30], fill=(70, 80, 92))
    # lightning bolt
    d.polygon([(cx - 6, cy + 18), (cx + 22, cy + 18), (cx + 4, cy + 62),
               (cx + 26, cy + 62), (cx - 14, cy + 128), (cx - 2, cy + 78),
               (cx - 24, cy + 78)], fill=(240, 200, 60))
    # rain streaks
    for rx in (x + 24, x + 52, x + 300, x + 328):
        d.line([(rx, y + 120), (rx - 10, y + 156)], fill=BLUE, width=5)
        d.line([(rx, y + 168), (rx - 10, y + 196)], fill=BLUE, width=5)
    # fallen power line / pole
    d.line([(x + 250, y + 150), (x + 340, y + 210)], fill=INK, width=5)
    d.line([(x + 330, y + 150), (x + 330, y + 210)], fill=INK, width=5)


def icon_drone(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    # explosion burst
    bx, by = x + 74, y + 66
    d.polygon([(bx, by - 34), (bx + 13, by - 11), (bx + 34, by - 20),
               (bx + 21, by + 2), (bx + 36, by + 13), (bx + 13, by + 17),
               (bx + 9, by + 36), (bx - 6, by + 15), (bx - 30, by + 19),
               (bx - 17, by - 2), (bx - 34, by - 9), (bx - 13, by - 13)],
              fill=ORANGE)
    d.ellipse([bx - 11, by - 13, bx + 11, by + 9], fill=(240, 200, 120))
    # drone, right side
    dx, dy = x + 100, y + 36
    d.rectangle([dx - 22, dy - 6, dx + 22, dy + 6], fill=(52, 58, 66))
    d.ellipse([dx - 34, dy - 10, dx - 6, dy - 2], fill=(90, 96, 104))
    d.ellipse([dx + 6, dy - 10, dx + 34, dy - 2], fill=(90, 96, 104))
    d.ellipse([dx - 34, dy + 2, dx - 6, dy + 10], fill=(90, 96, 104))
    d.ellipse([dx + 6, dy + 2, dx + 34, dy + 10], fill=(90, 96, 104))
    d.line([(dx, dy + 6), (dx, dy + 22)], fill=(52, 58, 66), width=4)
    # smoke
    d.ellipse([x + 8, y + 96, x + 40, y + 124], fill=(150, 148, 142))
    d.ellipse([x + 26, y + 112, x + 54, y + 138], fill=(170, 168, 162))
    # sea below
    for i, wy in enumerate((y + h - 26, y + h - 12)):
        d.arc([x + 8 + i * 6, wy, x + w - 8, wy + 20], start=180, end=360,
              fill=BLUE, width=4)


def icon_shield(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SAND)
    # shield
    cx = x + w // 2
    d.polygon([(cx - 52, y + 22), (cx + 52, y + 22), (cx + 52, y + 78),
               (cx, y + 126), (cx - 52, y + 78)], fill=BLUE)
    d.polygon([(cx - 40, y + 32), (cx + 40, y + 32), (cx + 40, y + 74),
               (cx, y + 112), (cx - 40, y + 74)], outline=(246, 241, 229),
              width=3)
    star(d, cx, y + 66, 18, (240, 200, 60))
    # broken arrow beneath
    d.line([(x + 18, y + h - 22), (x + 62, y + h - 22)], fill=RED, width=5)
    d.line([(x + 88, y + h - 22), (x + 132, y + h - 22)], fill=RED, width=5)
    d.polygon([(x + 132, y + h - 30), (x + 132, y + h - 14),
               (x + 146, y + h - 22)], fill=RED)


def icon_ballot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    # ballot box
    d.rectangle([x + 22, y + 62, x + w - 22, y + h - 22], fill=(52, 58, 66))
    d.polygon([(x + 12, y + 62), (x + w - 12, y + 62),
               (x + w - 22, y + 46), (x + 22, y + 46)], fill=(90, 96, 104))
    d.rectangle([x + w // 2 - 16, y + 50, x + w // 2 + 16, y + 58],
                fill=INK)
    # ballot paper going in
    d.polygon([(x + w // 2 - 26, y + 12), (x + w // 2 + 26, y + 12),
               (x + w // 2 + 18, y + 52), (x + w // 2 - 18, y + 52)],
              fill=(255, 255, 255), outline=INK)
    d.line([(x + w // 2 - 16, y + 24), (x + w // 2 + 16, y + 24)],
           fill=GREY, width=2)
    d.line([(x + w // 2 - 16, y + 32), (x + w // 2 + 8, y + 32)],
           fill=GREY, width=2)
    # tick on the box
    d.line([(x + 40, y + 96), (x + 58, y + 114), (x + 92, y + 76)],
           fill=(240, 200, 60), width=6)


def icon_bank(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SAND)
    # bank pediment
    d.polygon([(x + 12, y + 26), (x + w - 12, y + 26), (x + w // 2, y + 52)],
              fill=BLUE)
    d.ellipse([x + w // 2 - 10, y + 32, x + w // 2 + 10, y + 52],
              fill=(240, 200, 60))
    # columns
    for cx in (x + 28, x + 62, x + 96, x + 130):
        d.rectangle([cx - 7, y + 58, cx + 7, y + 118], fill=(52, 58, 66))
    d.rectangle([x + 12, y + 118, x + w - 12, y + 128], fill=(52, 58, 66))
    d.rectangle([x + 12, y + 52, x + w - 12, y + 58], fill=(52, 58, 66))
    d.text((x + w // 2, y + h - 30), "\u20ac", font=fnt(SERIF_B, 26),
           fill=RED, anchor="ma")


def icon_chip(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    # chip
    cx, cy = x + w // 2, y + h // 2
    d.rectangle([cx - 42, cy - 42, cx + 42, cy + 42], fill=(20, 20, 20))
    d.rectangle([cx - 26, cy - 26, cx + 26, cy + 26], fill=(38, 70, 110))
    d.text((cx, cy - 14), "AI", font=fnt(SANS_B, 22), fill=(255, 255, 255),
           anchor="ma")
    for px in (cx - 34, cx - 12, cx + 12, cx + 34):
        d.line([(px, cy - 42), (px, cy - 56)], fill=(52, 58, 66), width=4)
        d.line([(px, cy + 42), (px, cy + 56)], fill=(52, 58, 66), width=4)
    for py in (cy - 34, cy - 12, cy + 12, cy + 34):
        d.line([(cx - 42, py), (cx - 56, py)], fill=(52, 58, 66), width=4)
        d.line([(cx + 42, py), (cx + 56, py)], fill=(52, 58, 66), width=4)
    star(d, x + w - 26, y + 24, 12, RED)


# --- page ----------------------------------------------------------------
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 36

    # masthead
    d.text((W // 2, 30), "THE WORLD TODAY", font=fnt(SERIF_B, 66),
           fill=INK, anchor="ma")
    hrule(d, M, 116, W - M, 3)
    d.text((W // 2, 126), "FRIDAY  \u00b7  27 NOVEMBER 2026",
           font=fnt(SANS_B, 24), fill=INK, anchor="ma")
    d.text((W // 2, 156), "ONE DAY  \u00b7  SIX STORIES  \u00b7  THE WORLD IN A PAGE",
           font=fnt(SANS, 15), fill=GREY, anchor="ma")
    hrule(d, M, 184, W - M, 2)

    # lead story: Thanksgiving storm
    ly = 202
    icon_storm(d, W - M - 360, ly + 6, 360, 216)
    story(d, M, ly, 560, "UNITED STATES",
          "Thanksgiving storm cuts power to 724,000",
          "A powerful storm lashes the US East Coast on the "
          "Thanksgiving holiday, cancelling about 400 flights, "
          "delaying more than 2,000, and knocking out power for "
          "hundreds of thousands of homes.",
          hsize=40, dsize=19)
    hrule(d, M, 440, W - M, 2)

    # 2x2 grid
    grid = [
        ("MIDDLE EAST", "Two Italians killed in Kuwait drone strike",
         "Iran denies responsibility as it presses attacks on "
         "Kuwait and Bahrain in the fight for the Strait of Hormuz.",
         icon_drone),
        ("UKRAINE WAR", "Trump tells Putin: pull back",
         "Trump says he asked Putin last week to end military "
         "aggression across Europe; Zelensky warns Russia is "
         "preparing a new mass strike.",
         icon_shield),
        ("NEW ZEALAND", "Coalition loses its majority",
         "Final election results leave Luxon\u2019s centre-right "
         "coalition one seat short; he must rely on the centrist "
         "Opportunity Party to stay in power.",
         icon_ballot),
        ("EUROPE", "De Cos to lead the ECB",
         "Spain\u2019s Pablo Hern\u00e1ndez de Cos is named to succeed "
         "Christine Lagarde as president of the European Central "
         "Bank.",
         icon_bank),
    ]
    gx, gy = M, 462
    cw, ch = (W - 2 * M - 24) // 2, 178
    for i, (kick, head, deck, icon) in enumerate(grid):
        x = gx + (i % 2) * (cw + 24)
        y = gy + (i // 2) * (ch + 14)
        icon(d, x, y, 150, 150)
        story(d, x + 164, y + 2, cw - 164, kick, head, deck,
              hsize=23, dsize=15)
        if i % 2 == 0:
            d.line([(x + cw + 12, y + 4), (x + cw + 12, y + ch - 8)],
                   fill=(190, 184, 168), width=1)
    hrule(d, M, 850, W - M, 2)

    # bottom strip: Nvidia / Huang
    by = 868
    icon_chip(d, M, by, 150, 116)
    story(d, M + 164, by + 2, W - 2 * M - 164, "TECHNOLOGY",
          "Trump defends Huang\u2019s return at Nvidia",
          "Trump says Nvidia chief Jensen Huang is no security "
          "threat and his return as chief executive was good for "
          "the US and the technology industry.",
          hsize=26, dsize=16)
    hrule(d, M, 998, W - M, 2)

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "news.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()

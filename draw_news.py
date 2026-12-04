#!/usr/bin/env python3
"""Draw the front page for 4 December 2026 world news.

Deterministic: fixed colours, fixed geometry, no randomness, no network.
Run:  python3 draw_news.py   -> writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
HERE = os.path.dirname(os.path.abspath(__file__))
FONT_DIR = "/usr/share/fonts/truetype/dejavu"

PAPER = (247, 243, 234)
INK = (24, 24, 24)
RULE = (24, 24, 24)
MUTED = (90, 86, 76)
RED = (178, 34, 28)
BLUE = (31, 68, 110)
TEAL = (18, 96, 96)
ORANGE = (196, 84, 20)
GOLD = (176, 132, 30)


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF_R = lambda s: font("DejaVuSerif.ttf", s)
SANS = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS_R = lambda s: font("DejaVuSans.ttf", s)


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def para(draw, x, y, text, fnt, max_w, leading, fill=INK):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += leading
    return y


def headline(draw, x, y, text, fnt, max_w, leading):
    return para(draw, x, y, text, fnt, max_w, leading)


def kicker(draw, x, y, text, color=RED):
    draw.text((x, y), text, font=SANS(15), fill=color)
    return y + 21


def rule(draw, x0, y, x1, width=2):
    draw.line([(x0, y), (x1, y)], fill=RULE, width=width)


def panel(draw, x, y, w, h, fill=(255, 255, 255)):
    draw.rectangle([x, y, x + w, y + h], fill=fill, outline=INK, width=2)


def draw_hero_scene(w, h):
    """Flooded tent camp under a winter storm; returns a clipped image."""
    scene = Image.new("RGB", (w, h), (122, 138, 158))
    draw = ImageDraw.Draw(scene)
    x, y = 0, 0
    sky_top, sky_bot = (52, 66, 84), (122, 138, 158)
    for i in range(h):
        t = i / max(1, h - 1)
        c = tuple(int(sky_top[k] + (sky_bot[k] - sky_top[k]) * t) for k in range(3))
        draw.line([(x, y + i), (x + w, y + i)], fill=c)
    # storm clouds
    for cx, cy, rx, ry in [(120, 30, 90, 24), (320, 18, 110, 28), (500, 34, 90, 22)]:
        draw.ellipse([x + cx - rx, y + cy - ry, x + cx + rx, y + cy + ry],
                     fill=(38, 48, 62))
    # rain streaks (fixed pattern)
    for i in range(46):
        rx = x + (i * 137) % w
        ry = y + (i * 53) % (h - 40)
        draw.line([(rx, ry), (rx - 6, ry + 16)], fill=(200, 212, 226), width=2)
    # flood water
    wy = y + h - 78
    draw.rectangle([x, wy, x + w, y + h], fill=(58, 96, 128))
    for i in range(7):
        wx = x + 30 + i * 88
        draw.arc([wx, wy + 12, wx + 56, wy + 26], 0, 180, fill=(170, 205, 225), width=2)
    # tents on the waterline
    tents = [(40, 150, 92), (200, 170, 104), (380, 158, 96), (500, 168, 88)]
    for tx, tw, th in tents:
        bx = x + tx
        by = wy + 6
        draw.polygon([(bx, by), (bx + tw // 2, by - th), (bx + tw, by)],
                     fill=(226, 220, 205), outline=INK, width=2)
        draw.line([(bx + tw // 2, by - th), (bx + tw // 2, by)],
                  fill=INK, width=2)
        draw.polygon([(bx + tw // 2, by - th), (bx + tw, by), (bx + tw // 2, by)],
                     fill=(196, 188, 168))
        # tent door
        dw = tw // 5
        draw.polygon([(bx + tw // 2 - dw, by), (bx + tw // 2, by - th // 2),
                      (bx + tw // 2 + dw, by)],
                     fill=(90, 84, 70))
    # one collapsed tent, tilted
    draw.polygon([(x + 470, wy + 4), (x + 560, wy - 26), (x + 600, wy + 4)],
                 fill=(150, 150, 142), outline=INK, width=2)
    return scene


def draw_sun(draw, cx, cy, r):
    for k in range(12):
        import math
        a = math.pi * 2 * k / 12
        x0 = cx + int((r + 8) * math.cos(a))
        y0 = cy + int((r + 8) * math.sin(a))
        x1 = cx + int((r + 18) * math.cos(a))
        y1 = cy + int((r + 18) * math.sin(a))
        draw.line([(x0, y0), (x1, y1)], fill=ORANGE, width=5)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(232, 96, 32),
                 outline=RED, width=3)
    draw.ellipse([cx - r + 14, cy - r + 14, cx + r - 30, cy + r - 30],
                 fill=(244, 150, 60))


def draw_chessboard(draw, x, y, s):
    sq = s // 8
    for r in range(8):
        for c in range(8):
            fill = (240, 235, 220) if (r + c) % 2 == 0 else (40, 40, 40)
            draw.rectangle([x + c * sq, y + r * sq,
                            x + (c + 1) * sq, y + (r + 1) * sq], fill=fill)
    draw.rectangle([x, y, x + s, y + s], outline=INK, width=2)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---------- masthead ----------
    d.text((512, 26), "THE WORLD IN ONE PICTURE", font=SERIF(58),
           fill=INK, anchor="ma")
    rule(d, 24, 100, 1000, 3)
    d.text((24, 110), "FRIDAY, 4 DECEMBER 2026", font=SANS(20), fill=RED)
    d.text((1000, 110), "ONE DAY  ·  ONE IMAGE  ·  THE WORLD'S NEWS",
           font=SANS(16), fill=MUTED, anchor="ra")
    rule(d, 24, 140, 1000, 2)

    # ---------- hero: Gaza ----------
    hx, hy, hw, hh = 24, 154, 620, 330
    panel(d, hx, hy, hw, hh)
    img.paste(draw_hero_scene(hw - 4, 128), (hx + 2, hy + 2))
    ty = hy + 136
    kicker(d, hx + 14, ty, "GAZA  ·  MIDDLE EAST")
    hy2 = headline(d, hx + 14, ty + 24, "STORM DROWNS GAZA'S TENTS",
                   SERIF(31), hw - 28, 36)
    by = headline(d, hx + 14, hy2 + 2,
                  "Boy, 5, drowns as floods swamp 20,000 tents",
                  SERIF_R(20), hw - 28, 25)
    para(d, hx + 14, by + 4,
         "Samir Alaa al-Najjar, 5, drowned in a pond at al-Qarara, "
         "north of Khan Younis, on Wednesday. 67 displacement sites "
         "flooded; 4,902 families affected.",
         SANS_R(15), hw - 28, 20)

    # ---------- El Nino ----------
    ex, ey, ew, eh = 660, 154, 340, 330
    panel(d, ex, ey, ew, eh)
    draw_sun(d, ex + ew // 2, ey + 56, 34)
    ty = ey + 116
    kicker(d, ex + 14, ty, "CLIMATE  ·  WORLD")
    ey2 = headline(d, ex + 14, ty + 24, "STRONGEST EL NIÑO ON RECORD",
                   SERIF(26), ew - 28, 30)
    para(d, ex + 14, ey2 + 4,
         "WMO: “off our monitoring charts”. Pacific seas +3.7°C in "
         "December; near-100% chance it lasts to March. November was "
         "the first month past +2°C above pre-industrial levels.",
         SANS_R(15), ew - 28, 20)

    # ---------- row 2 ----------
    ry, rh = 500, 168
    cols = [(24, 314), (354, 314), (684, 316)]
    row2 = [
        ("SUDAN  ·  AFRICA", "UAE QUITS SUDAN QUAD",
         "The United Arab Emirates leaves the international group "
         "working on Sudan's war; announced 3 December."),
        ("HORN OF AFRICA  ·  AID", "UN SEEKS $2.8BN TO FIGHT FAMINE",
         "The UN appeals for $2.8 billion to feed the Horn of Africa "
         "as famine looms."),
        ("CHESS  ·  GENEVA", "GUKESH HOLDS SINDAROV IN GAME 7",
         "World champion Gukesh draws with Sindarov in Game 7 of the "
         "World Chess Championship in Geneva."),
    ]
    for (cx, cw), (kick, head, body) in zip(cols, row2):
        panel(d, cx, ry, cw, rh)
        kicker(d, cx + 12, ry + 10, kick)
        yy = headline(d, cx + 12, ry + 34, head, SERIF(22), cw - 24, 26)
        para(d, cx + 12, yy + 4, body, SANS_R(14), cw - 24, 18)

    # ---------- row 3 ----------
    ry2 = 684
    row3 = [
        ("INDIA  ·  POLITICS", "INDIA PASSES WOMEN'S RESERVATION BILL",
         "Parliament approves the women's reservation bill and "
         "delimitation."),
        ("TURKEY  ·  EARTHQUAKE", "QUAKE M5.5 SHAKES ÇORUM",
         "A magnitude 5.5 earthquake strikes Çorum province in "
         "Turkey."),
        ("UNITED STATES  ·  TECH", "NVIDIA CHIEF GRILLED BY SENATE",
         "Nvidia CEO Jensen Huang faces US senators' questions over "
         "AI chips and China."),
    ]
    for (cx, cw), (kick, head, body) in zip(cols, row3):
        panel(d, cx, ry2, cw, rh)
        kicker(d, cx + 12, ry2 + 10, kick)
        yy = headline(d, cx + 12, ry2 + 34, head, SERIF(22), cw - 24, 26)
        para(d, cx + 12, yy + 4, body, SANS_R(14), cw - 24, 18)

    # ---------- ticker ----------
    ty = 868
    d.rectangle([24, ty, 1000, ty + 46], fill=INK)
    d.text((512, ty + 23),
           "Houthi missile intercepted over Riyadh, 4 hurt  ·  US oil "
           "reserves lowest in 40+ years  ·  500 troops to deploy to Gaza",
           font=SANS_R(14), fill=(247, 243, 234), anchor="mm")

    # ---------- footer ----------
    rule(d, 24, 936, 1000, 2)
    d.text((24, 950),
           "Sources: BBC · UN News · Reuters · WMO · Copernicus",
           font=SANS_R(15), fill=MUTED)
    d.text((1000, 950), "4 DECEMBER 2026", font=SANS(15), fill=MUTED,
           anchor="ra")
    d.text((512, 978),
           "One image, one day: Friday 4 December 2026.",
           font=SERIF_R(15), fill=MUTED, anchor="ma")

    out = os.path.join(HERE, "entry.png")
    img.save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()

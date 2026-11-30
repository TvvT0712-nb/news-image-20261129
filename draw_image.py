#!/usr/bin/env python3
"""Draw the news-image entry for Sunday 29 November 2026.

Own work: every pixel is drawn here with Pillow primitives (shapes + text).
No photos, no copied artwork. Output: entry.png, 1024x1024, well under 1 MiB.
Run: python3 draw_image.py
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

NAVY = (20, 33, 61)
GOLD = (244, 169, 0)
PAPER = (247, 244, 236)
INK = (24, 24, 24)
MUTED = (90, 90, 90)
WHITE = (255, 255, 255)
CARD_BORDER = (205, 200, 188)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning list of lines that fit `width` px."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


# ---------------- header ----------------
d.rectangle([0, 0, W, 150], fill=NAVY)
d.rectangle([0, 150, W, 154], fill=GOLD)
f_title = font(BOLD, 34)
f_date = font(BOLD, 54)
f_sub = font(REG, 20)
d.text((W / 2, 16), "THE WORLD IN ONE DAY", font=f_title, fill=WHITE, anchor="ma")
d.text((W / 2, 58), "SUNDAY 29 NOVEMBER 2026", font=f_date, fill=GOLD, anchor="ma")
d.text(
    (W / 2, 124),
    "Six stories that defined the day  \u2014  all reported on 29 November 2026",
    font=f_sub,
    fill=(200, 205, 220),
    anchor="ma",
)

# ---------------- pictograms ----------------
def icon_ballot(d, cx, cy, s, col):
    # ballot box with a checked paper slip
    d.rounded_rectangle([cx - 34, cy - 8, cx + 34, cy + 34], 6, fill=col)
    d.rectangle([cx - 34, cy - 8, cx + 34, cy + 4], fill=(255, 255, 255))
    d.rectangle([cx - 14, cy - 6, cx + 14, cy - 2], fill=col)
    d.rounded_rectangle([cx - 16, cy - 44, cx + 16, cy - 6], 4, fill=WHITE, outline=col, width=3)
    d.line([(cx - 9, cy - 26), (cx - 2, cy - 18), (cx + 10, cy - 34)], fill=col, width=4)


def icon_tanker(d, cx, cy, s, col):
    # oil tanker on waves
    d.polygon([(cx - 44, cy + 6), (cx + 44, cy + 6), (cx + 34, cy + 26), (cx - 34, cy + 26)], fill=col)
    d.rectangle([cx - 26, cy - 16, cx + 6, cy + 6], fill=col)
    d.rectangle([cx + 12, cy - 26, cx + 26, cy + 6], fill=col)
    d.rectangle([cx + 28, cy - 34, cx + 34, cy - 26], fill=(180, 40, 40))
    for i, x0 in enumerate((-44, -14, 16)):
        d.arc([cx + x0, cy + 30, cx + x0 + 26, cy + 46], 0, 180, fill=col, width=3)


def icon_dove(d, cx, cy, s, col):
    # dove with olive branch (peace / stabilisation force)
    d.ellipse([cx - 30, cy - 6, cx + 22, cy + 22], fill=col)          # body
    d.ellipse([cx + 12, cy - 26, cx + 34, cy - 4], fill=col)          # head
    d.polygon([(cx + 32, cy - 18), (cx + 44, cy - 13), (cx + 32, cy - 10)], fill=GOLD)
    d.arc([cx - 34, cy - 30, cx + 6, cy + 6], 200, 340, fill=col, width=5)  # wing
    d.line([(cx - 40, cy + 26), (cx - 8, cy + 14)], fill=(60, 140, 60), width=4)
    d.ellipse([cx - 26, cy + 18, cx - 18, cy + 26], fill=(60, 140, 60))
    d.ellipse([cx - 14, cy + 20, cx - 6, cy + 28], fill=(60, 140, 60))


def icon_drone(d, cx, cy, s, col):
    # quadcopter drone
    d.rounded_rectangle([cx - 16, cy - 10, cx + 16, cy + 10], 5, fill=col)
    for sx, sy in ((-1, -1), (1, -1), (-1, 1), (1, 1)):
        d.line([(cx + sx * 14, cy + sy * 8), (cx + sx * 36, cy + sy * 26)], fill=col, width=4)
        d.ellipse([cx + sx * 36 - 12, cy + sy * 26 - 5, cx + sx * 36 + 12, cy + sy * 26 + 5], outline=col, width=3)
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=WHITE)


def icon_quake(d, cx, cy, s, col):
    # seismograph zigzag + ground crack
    pts = [(cx - 44, cy + 4), (cx - 30, cy + 4), (cx - 24, cy - 18), (cx - 16, cy + 22),
           (cx - 8, cy - 26), (cx, cy + 14), (cx + 10, cy - 8), (cx + 18, cy + 4),
           (cx + 44, cy + 4)]
    d.line(pts, fill=col, width=4, joint="curve")
    d.line([(cx - 40, cy + 34), (cx - 10, cy + 30), (cx + 4, cy + 38), (cx + 40, cy + 32)], fill=col, width=3)


def icon_virus(d, cx, cy, s, col):
    # virus: spiked circle
    for ang in range(0, 360, 30):
        import math
        a = math.radians(ang)
        x1, y1 = cx + 20 * math.cos(a), cy + 20 * math.sin(a)
        x2, y2 = cx + 32 * math.cos(a), cy + 32 * math.sin(a)
        d.line([(x1, y1), (x2, y2)], fill=col, width=4)
        d.ellipse([x2 - 4, y2 - 4, x2 + 4, y2 + 4], fill=col)
    d.ellipse([cx - 20, cy - 20, cx + 20, cy + 20], fill=col)
    d.ellipse([cx - 8, cy - 10, cx + 2, cy + 0], fill=WHITE)
    d.ellipse([cx + 4, cy + 4, cx + 12, cy + 12], fill=WHITE)


STORIES = [
    dict(kicker="SPAIN  \u00b7  ELECTION", accent=(178, 34, 34),
         tint=(248, 232, 232), icon=icon_ballot,
         headline="Spain swings right",
         body="People's Party wins 133 seats; with Vox (52) it clears a majority. S\u00e1nchez concedes after 8 years."),
    dict(kicker="STRAIT OF HORMUZ", accent=(0, 110, 120),
         tint=(224, 240, 241), icon=icon_tanker,
         headline="Tankers hit by mines",
         body="Iran says three oil tankers struck mines in the Strait of Hormuz, a key oil route, as Gulf tensions rise."),
    dict(kicker="GAZA", accent=(46, 125, 50),
         tint=(230, 242, 230), icon=icon_dove,
         headline="Gaza force approved",
         body="Israel's cabinet backs a pilot deployment of an international force to disarm Hamas."),
    dict(kicker="UKRAINE", accent=(70, 70, 90),
         tint=(232, 232, 240), icon=icon_drone,
         headline="Drone war grinds on",
         body="Russia says it downed 1,000+ Ukrainian drones for a second night; strikes killed at least six people."),
    dict(kicker="CALIFORNIA, USA", accent=(190, 110, 0),
         tint=(250, 238, 214), icon=icon_quake,
         headline="Quake shakes Los Angeles",
         body="A magnitude 5.0 quake off Manhattan Beach triggers 90+ aftershocks; no major damage reported."),
    dict(kicker="DR CONGO  \u00b7  HEALTH", accent=(120, 40, 120),
         tint=(242, 230, 246), icon=icon_virus,
         headline="Ebola toll passes 6,000",
         body="Deaths reach 6,025 in DR Congo's worst Ebola outbreak, with 12,254 cases recorded."),
]

# ---------------- grid of six stories ----------------
GX, GY, GW, GH, GAP = 16, 166, 490, 250, 12
f_kick = font(BOLD, 19)
f_head = font(BOLD, 30)
f_body = font(REG, 21)

for i, st in enumerate(STORIES):
    x = GX + (i % 2) * (GW + GAP)
    y = GY + (i // 2) * (GH + GAP)
    accent = st["accent"]
    d.rounded_rectangle([x, y, x + GW, y + GH], 10, fill=WHITE, outline=CARD_BORDER, width=2)
    d.rounded_rectangle([x, y, x + GW, y + 8], 4, fill=accent)
    # icon tile
    ix, iy = x + 18, y + 44
    d.rounded_rectangle([ix, iy, ix + 118, iy + 118], 12, fill=st["tint"])
    st["icon"](d, ix + 59, iy + 59, 1, accent)
    # text
    tx = x + 152
    tw = GW - 152 - 16
    d.text((tx, y + 24), st["kicker"], font=f_kick, fill=accent)
    hl = wrap(d, st["headline"], f_head, tw)
    hy = y + 52
    for ln in hl[:2]:
        d.text((tx, hy), ln, font=f_head, fill=INK)
        hy += 36
    by = hy + 6
    for ln in wrap(d, st["body"], f_body, tw)[:4]:
        d.text((tx, by), ln, font=f_body, fill=(60, 60, 60))
        by += 27

# ---------------- footer ----------------
d.rectangle([0, 950, W, H], fill=NAVY)
f_foot = font(REG, 20)
f_foot_b = font(BOLD, 20)
d.text((W / 2, 960), "ALSO ON THE DAY", font=f_foot_b, fill=GOLD, anchor="ma")
d.text((W / 2, 988),
       "Beach Boys co-founder Mike Love dies at 85  \u00b7  Black Friday online sales hit $13.1bn",
       font=f_foot, fill=(220, 224, 232), anchor="ma")

img.save("entry.png", optimize=True)
print("saved entry.png")

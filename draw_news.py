#!/usr/bin/env python3
"""Draw the news-image-20261205 entry: one 1024x1024 PNG summing up
Saturday 5 December 2026 in 42 dated stories. Pure Pillow, no network,
deterministic: same input bytes every run."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (246, 242, 231)
INK = (20, 20, 20)
NAVY = (16, 38, 63)
RED = (179, 38, 30)
BLUE = (31, 95, 168)
SKY = (174, 205, 228)
SEA = (46, 110, 168)
ORANGE = (224, 123, 0)
GOLD = (232, 178, 44)
GREY = (90, 90, 90)
RULE = (16, 38, 63)

FONT_R = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
FONT_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


F_KICK = font(FONT_B, 21)
F_DATE = font(FONT_B, 47)
F_SUB = font(FONT_R, 17)
F_LEAD_H = font(FONT_B, 16)
F_LEAD_B = font(FONT_R, 13)
F_SEC = font(FONT_B, 15)
F_LIST = font(FONT_R, 13)
F_LIST_B = font(FONT_B, 13)
F_FOOT = font(FONT_R, 11)
F_PIN = font(FONT_B, 11)
F_LEGEND = font(FONT_R, 12)

STORIES = [
    ("US F-16 down near Hormuz; pilot rescued", "MIDEAST"),
    ("Russian missile hits Kyiv mall; 4 killed", "EUROPE"),
    ("Fujian tunnel truck fire kills 26", "E ASIA"),
    ("Hostages taken at Reko Diq mine, Pakistan", "S ASIA"),
    ("Blast at Sarov nuclear centre kills 5", "EUROPE"),
    ("Gaza floods: 12 camps hit, meningitis x4", "MIDEAST"),
    ("Papua unrest toll reaches 62 in Indonesia", "SE ASIA"),
    ("US jobs: 6,000 cut in Nov; jobless 4%", "N AMERICA"),
    ("Stocks slide: S&P -1.5%, Nikkei -2.7%", "GLOBAL"),
    ("Bolton gets 6 months for classified files", "N AMERICA"),
    ("Court lets Fort Hood execution go ahead", "N AMERICA"),
    ("Abby Choi murder: 3 relatives get life", "E ASIA"),
    ("23 migrants drown off Tunisia, 4 children", "AFRICA"),
    ("Leaflet plane over Havana; Cuba protests", "LATAM"),
    ("Russia summons UK, French envoys", "EUROPE"),
    ("Houthis hit Saudi pier at Farasan Port", "MIDEAST"),
    ("India to sign EU trade deal in ~10 days", "S ASIA"),
    ("World Bank in $5bn minerals pact, India+8", "GLOBAL"),
    ("Nvidia delays SEC filing amid Huang probe", "N AMERICA"),
    ("TSMC: US pledge is $265bn, not $365bn", "N AMERICA"),
    ("Denmark widens US access to Greenland", "EUROPE"),
    ("Abu Dhabi talks end; West seeks date", "EUROPE"),
    ("Russia expands bases near Finland", "EUROPE"),
    ("Lithuania ends Kaliningrad border mission", "EUROPE"),
    ("Ukraine, Poland expose sabotage ring", "EUROPE"),
    ("Gambia goes to the polls", "AFRICA"),
    ("Lagarde picked to lead World Economic Forum", "EUROPE"),
    ("EU plans curbs on scrap-metal exports", "EUROPE"),
    ("France + Baltics sign anti-hybrid pact", "EUROPE"),
    ("Madagascar warrant for ex-president", "AFRICA"),
    ("LatAm: 'we have the merit' for UN chief", "GLOBAL"),
    ("Iran president: ready for US dialogue", "MIDEAST"),
    ("Hezbollah protests tense in Beirut", "MIDEAST"),
    ("Gaza force: 500 troops in 30-60 days", "MIDEAST"),
    ("Waltz named White House press secretary", "N AMERICA"),
    ("Trump pardons Billie Holiday, 80 yrs on", "N AMERICA"),
    ("Judge lets Kennedy Center close 2 years", "N AMERICA"),
    ("US approves 8 Belgian F-16s for Ukraine", "N AMERICA"),
    ("Bitcoin falls below $43,000, down 16%", "GLOBAL"),
    ("S. Korea exports top $1tn; Nov record", "E ASIA"),
    ("OECD cuts Argentina growth to 0.8%", "LATAM"),
    ("Japan scrambles jets near Senkakus", "E ASIA"),
]

PINS = [
    ("Hormuz", 56.5, 26.5), ("Kyiv", 30.5, 50.4), ("Fujian", 119.3, 26.1),
    ("Reko Diq", 62.2, 29.0), ("Sarov", 43.3, 54.9), ("Gaza", 34.5, 31.5),
    ("Jayapura", 140.7, -2.5), ("Tunis", 10.2, 36.8), ("Havana", -82.4, 23.1),
    ("Farasan", 41.8, 16.7), ("Gambia", -16.6, 13.4), ("Washington", -77.0, 38.9),
]

# Rough land mask: (lon_min, lon_max, lat_min, lat_max) boxes per region.
LAND = [
    (-168, -52, 15, 72), (-92, -77, 7, 18), (-58, -20, 60, 84),
    (-80, -35, -56, 12), (-11, 40, 36, 70), (-18, 52, -35, 37),
    (40, 180, 5, 77), (95, 141, -11, 28), (26, 63, 12, 42),
    (113, 154, -39, -11), (166, 178, -47, -34), (130, 150, -10, -1),
]


def on_land(lon, lat):
    for lo0, lo1, la0, la1 in LAND:
        if lo0 <= lon <= lo1 and la0 <= lat <= la1:
            return True
    return False


def wrap(d, text, f, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=f) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def scene_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.ellipse([x + w - 52, y + 10, x + w - 16, y + 46], fill=GOLD)
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=SEA)
    for i in range(4):
        yy = y + h * 0.66 + i * 9
        d.line([x + 8 + i * 6, yy, x + w - 8 - i * 4, yy], fill=(255, 255, 255), width=2)
    # jet: delta silhouette diving left-down, with a short contrail
    d.line([x + w - 30, y + 18, x + 78, y + 58], fill=(255, 255, 255), width=2)
    d.polygon([(x + 78, y + 50), (x + 138, y + 66), (x + 84, y + 78),
               (x + 58, y + 70)], fill=(30, 30, 30))
    d.polygon([(x + 100, y + 56), (x + 124, y + 50), (x + 112, y + 70)], fill=(30, 30, 30))
    d.polygon([(x + 84, y + 66), (x + 100, y + 82), (x + 92, y + 60)], fill=(30, 30, 30))
    # rescue boat
    d.polygon([(x + w - 96, y + h - 26), (x + w - 34, y + h - 26),
               (x + w - 44, y + h - 12), (x + w - 86, y + h - 12)], fill=(200, 60, 40))
    d.rectangle([x + w - 74, y + h - 38, x + w - 58, y + h - 26], fill=(240, 240, 240))


def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(44, 52, 66))
    d.ellipse([x + 18, y + 12, x + 52, y + 46], fill=(226, 214, 180))
    # buildings
    for bx, bw, bh in [(0, 62, 78), (66, 48, 96), (118, 58, 66), (180, 52, 88),
                       (236, 46, 70), (286, 40, 60)]:
        d.rectangle([x + bx, y + h - bh, x + bx + bw, y + h], fill=(18, 20, 26))
        for wy in range(y + h - bh + 8, y + h - 6, 14):
            for wx in range(x + bx + 7, x + bx + bw - 6, 14):
                d.rectangle([wx, wy, wx + 6, wy + 8], fill=(240, 200, 90))
    # blast flash + smoke over the mall (middle building)
    d.polygon([(x + 118, y + 66), (x + 138, y + 34), (x + 156, y + 66)],
              fill=(255, 176, 32))
    d.ellipse([x + 128, y + 6, x + 168, y + 40], fill=(150, 150, 150))
    d.ellipse([x + 146, y - 6, x + 182, y + 26], fill=(120, 120, 120))
    d.ellipse([x + 108, y + 18, x + 140, y + 48], fill=(170, 170, 170))


def scene_fujian(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(52, 66, 58))
    # hills
    d.polygon([(x, y + h), (x, y + 70), (x + 110, y + 30), (x + 210, y + 78),
               (x + w, y + 44), (x + w, y + h)], fill=(38, 54, 44))
    # tunnel mouth
    d.rectangle([x + 78, y + 46, x + w - 78, y + h], fill=(24, 24, 24))
    d.pieslice([x + 78, y + 10, x + w - 78, y + h - 20], 180, 360, fill=(24, 24, 24))
    # road + flames inside the mouth
    d.polygon([(x + 118, y + h), (x + 148, y + 92), (x + 178, y + h)], fill=ORANGE)
    d.polygon([(x + 168, y + h), (x + 196, y + 78), (x + 224, y + h)], fill=(255, 196, 0))
    d.polygon([(x + 140, y + h), (x + 158, y + 108), (x + 176, y + h)], fill=(255, 90, 0))
    d.line([x + w // 2, y + h - 4, x + w // 2, y + h - 26], fill=(240, 220, 80), width=3)


def draw():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    d.rectangle([0, 0, W, 148], fill=NAVY)
    d.text((512, 26), "THE WORLD IN ONE DAY", font=F_KICK, fill=(232, 178, 44),
           anchor="ma")
    d.text((512, 52), "SATURDAY 5 DECEMBER 2026", font=F_DATE, fill=(255, 255, 255),
           anchor="ma")
    d.text((512, 116), "42 dated stories  ·  6 continents  ·  F-16 down  ·  Kyiv mall hit  ·  Fujian fire",
           font=F_SUB, fill=(210, 220, 235), anchor="ma")
    d.line([24, 148, W - 24, 148], fill=RULE, width=2)

    # ---- three lead panels ----
    leads = [
        ("1  F-16 DOWN NEAR HORMUZ", scene_hormuz,
         "US jet crashes by the Strait; pilot rescued by a drone boat off Oman."),
        ("2  KYIV MALL HIT, 4 KILLED", scene_kyiv,
         "Russian missile strikes the Oasis mall; 25 cruise missiles shot down."),
        ("3  FUJIAN TUNNEL FIRE KILLS 26", scene_fujian,
         "Truck fire in a highway tunnel in China; toll put at 26 by state media."),
    ]
    px, pw, gap = 8, 326, 15
    for i, (head, fn, body) in enumerate(leads):
        x = px + i * (pw + gap)
        fn(d, x, 160, pw, 132)
        d.rectangle([x, 160, x + pw, 292], outline=INK, width=1)
        d.text((x + 4, 300), head, font=F_LEAD_H, fill=RED)
        for j, ln in enumerate(wrap(d, body, F_LEAD_B, pw - 8)):
            d.text((x + 4, 322 + j * 16), ln, font=F_LEAD_B, fill=INK)
    d.line([24, 362, W - 24, 362], fill=RULE, width=2)

    # ---- world map ----
    d.text((24, 372), "WHERE IT HAPPENED", font=F_SEC, fill=NAVY)
    d.text((1000, 372), "12 pinned stories", font=F_SEC, fill=GREY, anchor="ra")
    mx0, my0, mx1, my1 = 8, 396, 1016, 600
    lat_top, lat_bot = 84.0, -58.0
    step = 6
    for gy in range(my0, my1, step):
        lat = lat_top - (gy - my0) / (my1 - my0) * (lat_top - lat_bot)
        for gx in range(mx0, mx1, step):
            lon = (gx - mx0) / (mx1 - mx0) * 360.0 - 180.0
            if on_land(lon, lat):
                d.ellipse([gx, gy, gx + 3, gy + 3], fill=(120, 140, 160))
    for i, (name, lon, lat) in enumerate(PINS, 1):
        gx = mx0 + (lon + 180.0) / 360.0 * (mx1 - mx0)
        gy = my0 + (lat_top - lat) / (lat_top - lat_bot) * (my1 - my0)
        d.ellipse([gx - 10, gy - 10, gx + 10, gy + 10], fill=RED, outline=(255, 255, 255), width=2)
        d.text((gx, gy - 1), str(i), font=F_PIN, fill=(255, 255, 255), anchor="mm")
    legend1 = "  ".join(f"{i} {n}" for i, (n, _, _) in enumerate(PINS[:6], 1))
    legend2 = "  ".join(f"{i} {n}" for i, (n, _, _) in enumerate(PINS[6:], 7))
    d.text((512, 606), legend1, font=F_LEGEND, fill=INK, anchor="ma")
    d.text((512, 624), legend2, font=F_LEGEND, fill=INK, anchor="ma")
    d.line([24, 646, W - 24, 646], fill=RULE, width=2)

    # ---- story list: 2 columns x 21 ----
    d.text((24, 654), "THE DAY IN 42 STORIES — ALL DATED 5 DECEMBER 2026",
           font=F_SEC, fill=NAVY)
    col_w = 492
    for idx, (headline, region) in enumerate(STORIES):
        col = idx // 21
        row = idx % 21
        x = 24 + col * (col_w + 8)
        y = 682 + row * 15
        d.text((x, y), f"{idx + 1:2d}.", font=F_LIST_B, fill=RED)
        d.text((x + 30, y), headline, font=F_LIST, fill=INK)
        d.text((x + col_w - 4, y), region, font=F_LIST_B, fill=GREY, anchor="ra")

    # ---- footer ----
    d.line([24, 1002, W - 24, 1002], fill=RULE, width=1)
    d.text((512, 1008),
           "Sources: Reuters · AP · Al Jazeera · One Turn · Horizon — every story first reported 5 Dec 2026",
           font=F_FOOT, fill=GREY, anchor="ma")
    return img


if __name__ == "__main__":
    out = os.environ.get("OUT", "entry.png")
    draw().save(out, "PNG", optimize=True)
    print("wrote", out, os.path.getsize(out), "bytes")

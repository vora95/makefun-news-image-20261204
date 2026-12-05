#!/usr/bin/env python3
"""Render THE WORLD IN ONE DAY - Friday 4 December 2026 (1024x1024 PNG).
Fresh build for news-image-20261204. Stdlib + PIL only, fully deterministic.
Layout: masthead / lead / 10 featured (2 cols x 5) / world map / ALSO ON (19) /
markets strip / footer. 11 featured + 19 ALSO ON = 30 stories, 6 continents."""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (17, 17, 17)
RED = (178, 34, 34)
GREY = (90, 86, 78)
RULE = (40, 40, 40)
BLUE = (30, 70, 130)
MAP_LAND = (214, 205, 184)
MAP_SEA = (226, 235, 240)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

F_MAST = font(SERIF_B, 56)
F_SUB = font(SANS_B, 15)
F_LEAD_H = font(SERIF_B, 33)
F_LEAD_B = font(SERIF, 15)
F_KICK = font(SANS_B, 11)
F_HEAD = font(SERIF_B, 15)
F_BODY = font(SANS, 11)
F_BODY_B = font(SANS_B, 11)
F_ALSO = font(SANS, 11)
F_ALSO_B = font(SANS_B, 11)
F_MAP_T = font(SANS_B, 12)
F_MAP_L = font(SANS_B, 10)
F_MKT = font(SANS_B, 12)
F_FOOT = font(SANS, 10)

def wrap(draw, text, fnt, width):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=fnt) <= width:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

# ---------------- data ----------------
LEAD = ("KYIV HOLDS DAY OF MOURNING",
        "Kyiv flew its flags at half-mast and banned entertainment for a day of "
        "mourning for the 13 civilians killed in Russian strikes on 2–3 December. "
        "By evening, a ballistic-missile strike on central Kyiv killed two more "
        "people and injured eight.",
        "KYIV")

FEATURED = [
    ("SAROV BLAST KILLS 5", "SAROV",
     "An explosion at Russia's Federal Nuclear Centre killed five staff during "
     "scheduled work. Officials say radiation levels are normal and there is no "
     "threat to the public."),
    ("MORE TANKERS HIT MINES", "STRAIT OF HORMUZ",
     "Iran claims further tankers were struck by mines as the US blockade of its "
     "ports goes on. A tanker carrying Russian diesel turned back to Europe as the "
     "Trump–Putin diesel deal collapsed."),
    ("KIM RETURNS HOME AT DAWN", "BEIJING",
     "Kim Jong Un wrapped up his first state visit to China, touring urban "
     "development in Tianjin, and returned home. He told Xi Jinping that close "
     "ties with China are a top foreign-policy priority."),
    ("PAPUA TOLL RISES TO 62", "WAMENA",
     "The death toll in Papua unrest rose to 62, 39 of them in Wamena, after the "
     "independence anniversary, according to the police ledger — after a false "
     "report that 18 students had been killed."),
    ("HOUTHI STRIKE KILLS NAVY CHIEF", "SAUDI ARABIA",
     "A Houthi attack on a Saudi naval base killed Syria's navy commander and "
     "three other Syrian officers; seven more were injured, officials told AP."),
    ("TRUMP DEFENDS HUANG", "WASHINGTON",
     "President Trump defended Nvidia chief Jensen Huang after senators grilled "
     "him for three hours over chips smuggled to China. Semafor reports Nvidia "
     "will delay its quarterly 10-Q filing."),
    ("WOOLWORTHS HACK HITS 14M", "SYDNEY",
     "Woolworths disclosed a cyber-attack on a customer database holding about "
     "14 million Australian records. Cards and passwords were not affected and "
     "there was no ransom demand; shares fell 1.2%."),
    ("JOBS MISS, MARKETS SLIDE", "NEW YORK",
     "November payrolls fell by 6,000. The S&P 500 fell 1.5%, the Nasdaq 2.4% and "
     "the Dow 0.8% in a tech-led sell-off after an OpenAI revenue miss; Bitcoin "
     "broke below $50,000 and gold rose."),
    ("YOON SENTENCE CUT TO 23 YEARS", "SEOUL",
     "The High Court cut former president Yoon Suk Yeol's prison sentence from 30 "
     "to 23 years for ordering drone incursions into North Korea to justify his "
     "December 2024 martial-law declaration."),
    ("BOLTON GETS 6 MONTHS", "WASHINGTON",
     "John Bolton, former national security adviser to President Trump, was "
     "sentenced to six months in prison."),
]

ALSO_ON = [
    ("BRUSSELS", "EU gives €1.79bn for Ukraine defence"),
    ("MOSCOW", "UK, French envoys summoned"),
    ("BRUSSELS", "Rubio: Russia 'not serious about peace'"),
    ("LONDON", "Three charged over break-in"),
    ("VIENNA", "OSCE ministerial ends amid divisions"),
    ("ROME", "Italy hit by nationwide strike"),
    ("BRUSSELS", "Shadow-fleet clampdown vowed"),
    ("BEIRUT", "Hezbollah supporters block roads"),
    ("CONGO", "Rebel violence rages on"),
    ("MANILA", "Philippine VP testifies at trial"),
    ("PARIS", "Human-zoo remains head home"),
    ("TEHRAN", "Iran courts neighbours at summit"),
    ("WASHINGTON", "Trump–Putin diesel deal dead"),
    ("PARIS", "France votes 134–0 for Haiti panel"),
    ("COPENHAGEN", "Denmark joins French shield"),
    ("NEW DELHI", "Lower house grows 550 to 850 seats"),
    ("CARACAS", "Gonzalez returns from exile"),
    ("ADDIS ABABA", "Ethiopia approves presidential shift"),
    ("KAMCHATKA", "Shiveluch erupts, ash 10 km high"),
]

MARKETS = ("MARKETS · S&P -1.5%   Nasdaq -2.4%   Dow -0.8% · Bitcoin below $50k, -8.5% · "
           "Gold +1% · Payrolls -6,000 · VIX +17.7% · WTI $83.18")

# lon/lat polygons (rough equirectangular continents)
CONTINENTS = [
    [(-168,66),(-150,70),(-130,71),(-110,73),(-95,80),(-85,76),(-75,72),(-65,60),(-55,52),(-60,47),(-70,42),(-76,35),(-81,26),(-84,30),(-90,21),(-97,16),(-94,17),(-105,20),(-112,24),(-117,32),(-125,40),(-124,48),(-130,55),(-145,60),(-158,58),(-165,60),(-168,66)],
    [(-60,60),(-45,60),(-40,64),(-30,68),(-22,70),(-25,76),(-40,76),(-55,74),(-58,68),(-60,60)],
    [(-80,10),(-77,4),(-70,0),(-60,-2),(-50,-4),(-40,-6),(-35,-8),(-40,-15),(-45,-23),(-50,-28),(-57,-34),(-62,-40),(-66,-47),(-70,-52),(-73,-45),(-73,-35),(-72,-20),(-77,-12),(-81,-5),(-80,2),(-80,10)],
    [(-17,15),(-16,21),(-10,29),(-5,35),(0,36),(10,37),(20,32),(30,31),(34,28),(37,22),(43,12),(48,11),(51,10),(44,0),(40,-8),(36,-18),(32,-26),(28,-33),(20,-35),(16,-28),(12,-18),(9,0),(9,4),(4,6),(-8,5),(-13,8),(-17,15)],
    [(-10,36),(-2,37),(0,39),(3,42),(7,44),(10,44),(12,46),(15,44),(19,42),(23,40),(26,38),(30,36),(33,36),(36,36),(40,38),(44,39),(48,40),(50,45),(55,50),(60,55),(65,60),(70,68),(75,72),(85,75),(100,76),(115,73),(130,72),(145,72),(160,70),(170,67),(178,65),(170,62),(162,60),(158,55),(150,59),(142,55),(140,45),(135,43),(130,40),(127,35),(122,32),(120,28),(115,22),(110,18),(108,12),(105,8),(103,2),(100,6),(97,10),(94,16),(90,22),(88,22),(85,18),(80,10),(77,8),(75,15),(72,20),(68,23),(62,25),(57,26),(54,27),(50,29),(48,30),(44,30),(40,32),(36,36),(33,36),(30,36),(26,38),(22,40),(18,40),(14,38),(10,38),(6,37),(0,36)],
    [(113,-22),(114,-28),(115,-33),(120,-34),(126,-32),(130,-32),(135,-35),(140,-38),(145,-38),(150,-37),(153,-32),(153,-27),(150,-22),(146,-19),(142,-11),(140,-17),(136,-12),(132,-12),(128,-14),(124,-14),(120,-20),(116,-20),(113,-22)],
    [(-5,50),(-3,53),(-5,56),(-3,58),(-1,57),(0,53),(-2,51),(-5,50)],
    [(130,31),(132,33),(135,34),(137,35),(139,37),(141,39),(142,42),(144,44),(142,42),(140,39),(138,36),(136,34),(133,33),(130,31)],
]

DOTS = [  # (lon, lat, label or None, label dx, dy)
    (30, 50, "KYIV", 6, -13), (44, 55, None, 0, 0),
    (56, 26, "HORMUZ", 6, 6), (116, 40, "BEIJING", -62, -10),
    (139, -4, "WAMENA", -52, 6), (47, 25, None, 0, 0),
    (-77, 39, "WASHINGTON", -78, 8), (151, -34, "SYDNEY", -58, 8),
    (-74, 41, "NEW YORK", 6, -9), (127, 37, "SEOUL", 6, 2),
    (4, 51, None, 0, 0), (37, 56, None, 0, 0),
    (0, 51, "LONDON", -8, -14), (12, 42, "ROME", 6, 2),
    (35, 33, None, 0, 0), (15, -2, "CONGO", -58, 8),
    (121, 15, "MANILA", 6, -9), (2, 49, "PARIS", -46, 6),
    (51, 35, None, 0, 0), (10, 56, None, 0, 0),
    (77, 28, "NEW DELHI", 6, 2), (-67, 10, "CARACAS", 6, -4),
    (39, 9, "ADDIS ABABA", -78, 8), (160, 56, "KAMCHATKA", -78, -12),
]

# ---------------- render ----------------
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)
MX = 34  # margin

def rule(y, w=3):
    d.line([(MX, y), (W - MX, y)], fill=RULE, width=w)

# masthead
y = 26
t = "THE WORLD IN ONE DAY"
d.text(((W - d.textlength(t, font=F_MAST)) / 2, y), t, font=F_MAST, fill=INK)
y += 72
sub = "FRIDAY 4 DECEMBER 2026  ·  30 STORIES  ·  6 CONTINENTS"
d.text(((W - d.textlength(sub, font=F_SUB)) / 2, y), sub, font=F_SUB, fill=RED)
y += 26
rule(y)
y += 8

# lead story
d.text((MX, y), "THE DAY'S BIGGEST STORY", font=F_KICK, fill=RED)
y += 17
lh, lb, ldl = LEAD
d.text((MX, y), lh, font=F_LEAD_H, fill=INK)
y += 42
for ln in wrap(d, lb, F_LEAD_B, W - 2 * MX):
    d.text((MX, y), ln, font=F_LEAD_B, fill=INK)
    y += 19
y += 4
d.text((MX, y), "— " + ldl, font=F_BODY_B, fill=GREY)
y += 16
rule(y, 2)
y += 10

# featured grid 2 cols x 5 rows
col_w = (W - 2 * MX - 24) // 2
row_h = 64
for i, (h, dl, b) in enumerate(FEATURED):
    cx = MX + (i % 2) * (col_w + 24)
    cy = y + (i // 2) * row_h
    d.text((cx, cy), dl + "  —  ", font=F_KICK, fill=RED)
    tw = d.textlength(dl + "  —  ", font=F_KICK)
    d.text((cx + tw, cy), h, font=F_HEAD, fill=INK)
    # body, 2 lines max
    lines = wrap(d, b, F_BODY, col_w)[:2]
    by = cy + 20
    for ln in lines:
        d.text((cx, by), ln, font=F_BODY, fill=INK)
        by += 14
y += 5 * row_h + 4
rule(y, 2)
y += 8

# map section
d.text((MX, y), "WHERE IT HAPPENED", font=F_MAP_T, fill=INK)
d.text((W - MX - d.textlength("24 DATELINES", font=F_MAP_T), y),
       "24 DATELINES", font=F_MAP_T, fill=RED)
y += 20
map_x, map_y, map_w, map_h = MX, y, W - 2 * MX, 168
d.rectangle([map_x, map_y, map_x + map_w, map_y + map_h], fill=MAP_SEA,
            outline=RULE, width=1)

def proj(lon, lat):
    px = map_x + (lon + 180) / 360.0 * map_w
    py = map_y + (90 - lat) / 180.0 * map_h
    return (px, py)

for poly in CONTINENTS:
    d.polygon([proj(lo, la) for lo, la in poly], fill=MAP_LAND, outline=(150, 140, 120))
for lon, lat, lab, dx, dy in DOTS:
    px, py = proj(lon, lat)
    d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=RED, outline=(255, 255, 255))
    if lab:
        d.text((px + dx, py + dy), lab, font=F_MAP_L, fill=INK)
y = map_y + map_h + 10
rule(y, 2)
y += 8

# ALSO ON — 3 columns
d.text((MX, y), "ALSO ON FRIDAY 4 DECEMBER", font=F_MAP_T, fill=INK)
y += 20
col_w3 = (W - 2 * MX - 2 * 20) // 3
rows3 = 7
for i, (dl, txt) in enumerate(ALSO_ON):
    cx = MX + (i // rows3) * (col_w3 + 20)
    cy = y + (i % rows3) * 15
    pre = "• " + dl + ": "
    tw = d.textlength(pre, font=F_ALSO_B)
    while txt and d.textlength(txt, font=F_ALSO) > col_w3 - tw:
        txt = txt[:-1].rstrip()
    if txt != ALSO_ON[i][1]:
        txt += "…"
    d.text((cx, cy), pre, font=F_ALSO_B, fill=RED)
    d.text((cx + tw, cy), txt, font=F_ALSO, fill=INK)
y += rows3 * 15 + 6
rule(y, 2)
y += 8

# markets strip
d.rectangle([MX, y, W - MX, y + 26], fill=INK)
mt = MARKETS
d.text(((W - d.textlength(mt, font=F_MKT)) / 2, y + 6), mt, font=F_MKT,
       fill=(247, 243, 234))
y += 34
# footer
foot = ("Sources: AP · Reuters · Just Security · Open Chronicle · The Guardian · AAP · WSJ   —   "
        "All stories reported on Friday 4 December 2026 (UTC)")
d.text(((W - d.textlength(foot, font=F_FOOT)) / 2, y), foot, font=F_FOOT, fill=GREY)

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)

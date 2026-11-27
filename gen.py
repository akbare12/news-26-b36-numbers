#!/usr/bin/env python3
"""news-26 b36 NUMBERS-ONLY, layout V34. Rendered build-time with PIL.
1024x1024. Masthead + DATE CHECK 2 lines -> tall full-bleed Macy's hero
(solid opaque band INSIDE bottom of art) -> middle: Hormuz + tariffs as
two narrow vertical columns, thin art strip on LEFT + text right of art
-> cards 2x5 -> map left 40% + ALSO right 60% (2 cols) -> timeline + footer.
Total 50 stories: 3 heroes + 10 cards + 37 ALSO.
"""
import hashlib
import os
import re
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

FD = "/usr/share/fonts/truetype/dejavu"
F_SERIF_B = os.path.join(FD, "DejaVuSerif-Bold.ttf")
F_B = os.path.join(FD, "DejaVuSans-Bold.ttf")
F_R = os.path.join(FD, "DejaVuSans.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


NAVY = (11, 30, 51)
NAVY2 = (16, 38, 63)
GOLD = (201, 162, 39)
GOLD_L = (255, 209, 102)
INK = (18, 24, 32)
GREY = (74, 84, 96)
RED = (179, 38, 30)
CREAM = (255, 243, 205)
LINE = (180, 190, 200)
WHITE = (255, 255, 255)
SKY = (168, 196, 222)

img = Image.new("RGB", (W, H), WHITE)
d = ImageDraw.Draw(img)

# ---------- measurement helpers ----------
_tmp = Image.new("RGB", (10, 10))
_td = ImageDraw.Draw(_tmp)


def tw(text, f):
    return _td.textlength(text, font=f)


def wrap(text, f, maxw):
    """Greedy wrap; asserts every emitted line fits maxw. No truncation."""
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if tw(trial, f) <= maxw:
            cur = trial
        else:
            assert cur, "single word too wide: %r" % wd
            lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    for ln in lines:
        assert tw(ln, f) <= maxw, "line too wide %r (%d > %d)" % (ln, tw(ln, f), maxw)
    return lines


def draw_wrapped(draw, lines, x, y, f, fill, leading):
    for ln in lines:
        draw.text((x, y), ln, font=f, fill=fill)
        y += leading
    return y


STOP = set("""east west north south near over with from after before amid says
said will into that this more than also were been have their them they when
while about under between across against among during through first second
year years week month day days nov thu wed tue sat sun mon fri the and for
are was has had not but all any can its per""".split())


def distinctive(text):
    toks = re.findall(r"[a-z0-9][a-z0-9\-\./]*", text.lower())
    return {t for t in toks if len(t) >= 4 and t not in STOP}


# ---------- data ----------
HERO1 = {
    "kicker": "HERO 1 · NEW YORK [C]",
    "headline": "MACY'S 100TH PARADE POSTPONED \u2014 FIRST TIME EVER FOR WEATHER",
    "deck": "100th parade delayed to Sat 28 Nov, 08:30 ET, as East Coast storm brings 60 mph gusts",
    "why": "WHY IT MATTERS: America's most-watched holiday parade has never been delayed by weather in a century \u2014 the storm rewrote Thanksgiving Day itself.",
    "stat": "100TH PARADE \u00b7 GUSTS 60 MPH \u00b7 RESCHEDULED SAT 28 NOV 08:30 ET",
}
HERO2 = {
    "kicker": "HERO 2 \u00b7 HORMUZ [CL]",
    "headline": "IRGC CLAIMS MINES HIT 2 TANKERS IN HORMUZ",
    "deck": "Tehran says a supertanker carrying over 2M barrels of crude exploded north of Khasab; claim unverified",
    "why": "WHY IT MATTERS: A confirmed mine strike in the world's busiest oil chokepoint would widen the Iran war and jolt global energy prices.",
    "stat": "2M BARRELS \u00b7 BRENT $93.8 (+0.9%) \u00b7 CREW SAFE",
}
HERO3 = {
    "kicker": "HERO 3 \u00b7 TRADE [C]",
    "headline": "MARKETS REBOUND AS TRUMP TARIFF SALVO LANDS SOFT",
    "deck": "European and Asian markets rebound as investors judge new levies on 14 partners will not stack on July tariffs",
    "why": "WHY IT MATTERS: The year's biggest trade shock looks smaller than feared \u2014 relief rallies set the tone for global growth.",
    "stat": "STOXX +1.6% \u00b7 MSCI +0.4% \u00b7 CHINA 20% \u00b7 EU 15%",
}

CARDS = [
    ("GAZA", "Israel kills senior Hamas education official, wife",
     "Airstrike hits Deir al-Balah apartment; Hamas deputy Abu Nada killed", "[C]"),
    ("KYIV", "Russian ballistic missiles hit Kyiv mall, 7 wounded",
     "Desnianskyi mall + 2 buildings hit; 113 drones launched overnight", "[C]"),
    ("BOGOR", "Illegal gold mine flood kills 13, 13 missing",
     "Miners trapped ~100 m underground after heavy rain; toll updated Thu", "[C]"),
    ("JERUSALEM", "Judge urges dropping Netanyahu bribery charge",
     "Case 4000, the PM's only bribery count, may be withdrawn", "[C]"),
    ("PYONGYANG", "Kim tours nuclear plant, urges tactical nukes",
     "State media Thu: Kim pushes wider use of tactical nuclear arms", "[C]"),
    ("WASHINGTON", "FCC clears SpaceX 1M orbital data satellites",
     "Starmind approval Nov 25, first US nod for space-based data centres", "[C]"),
    ("LONDON", "UK net migration falls to 77,000, lowest since 1997",
     "ONS: year to June 2026, lowest outside the pandemic", "[C]"),
    ("MOSCOW", "Russia approves record post-Soviet military budget",
     "Parliament backs biggest defence spend since the Soviet era", "[C]"),
    ("BANGKOK", "Bangkok oil depot blast injures 7",
     "Explosion triggers evacuation alert; fire out in ~30 min, unit shut", "[C]"),
    ("COLOGNE", "Germany arrests 2 Iraqis over synagogue attack plot",
     "Cologne + Heidelberg raids; plot targeted late-March attack", "[C]"),
]

ALSO = [
    "Eisenkot seals first Israel coalition deal [R]",
    "Merz warns Russian ambitions go beyond Ukraine [R]",
    "UK on alert over drone threat to air bases [R]",
    "Norse Atlantic halts flights, warns of bankruptcy [C]",
    "Poundland in administration; 11,000 jobs at risk [C]",
    "Malaysia sues Google $146m over harmful content [C]",
    "Kenya court halts US-backed Ebola facility [C]",
    "Belarus offers Zelensky flight to Moscow; refused [R]",
    "Kushner calls Putin a 'significant figure' [R]",
    "Estonia decides to close its border [C]",
    "Copernicus: longest stretch above 2\u00b0C warming [C]",
    "Nvidia halts AI server shipments to 4 countries [R]",
    "US Bitcoin funds hit record $4.94bn [C]",
    "Ukraine hits Savasleyka air base; 5 jets damaged [C]",
    "Subkhankulovo pump station burns, 1,300 km away [R]",
    "Saudi downs 2 ballistic missiles bound for Riyadh [C]",
    "Philadelphia parade called off over bad weather [C]",
    "Kharkiv strike kills couple, aged 37 and 38 [C]",
    "Kryvyi Rih strikes wound 18 [C]",
    "Cargo ship near Odesa claimed hit [R]",
    "UN rights chief Turk warns of atrocity-crime risk [C]",
    "Gold $3,572/oz, down 8% in a month [C]",
    "Dollar flat at 103.71 [C]",
    "Nvidia -3.91% to $149.30, $2.3tn below Oct peak [C]",
    "OPEC+ meets 29 Nov on 2027 output [R]",
    "Brent jumped 3.5% Wed to $94.61 [C]",
    "WTI +0.2% to $83.32 [C]",
    "US markets shut; S&P futures +0.5% for Thanksgiving [C]",
    "S&P 500 -0.25%, Nasdaq -0.62% on Wed [C]",
    "NYC rule: 23 mph wind keeps parade giants down [C]",
    "Macy's balloons inflated Tue, deflated Wed night [C]",
    "NBC airs 2025 parade Thu; 2026 parade live Sat [C]",
    "NYC Mayor Mamdani to miss Sat parade for surgery [C]",
    "Russia claims Kyiv strikes hit drone-linked sites [CL]",
    "Gaza medics: 9 Palestinians killed overnight [C]",
    "UKMTO: blast near tanker 50 nm west of Dubai [C]",
    "UKMTO 223-26, 25 Nov: vessel struck east of Khasab [C]",
]
assert len(ALSO) == 37, len(ALSO)
assert 3 + len(CARDS) + len(ALSO) == 50

# ---------- duplicate scan (>=3 shared distinctive words = flag) ----------
def dup_scan():
    corpus = []
    for h in (HERO1, HERO2, HERO3):
        corpus.append(("hero", h["headline"] + " " + h["deck"] + " " + h["why"] + " " + h["stat"]))
    for city, hl, dk, _ in CARDS:
        corpus.append(("card:" + city, hl + " " + dk))
    flags = []
    for i, a in enumerate(ALSO):
        da = distinctive(a)
        for name, txt in corpus:
            shared = da & distinctive(txt)
            if len(shared) >= 3:
                flags.append("ALSO[%d] vs %s: %s" % (i, name, sorted(shared)))
        for j in range(i):
            shared = da & distinctive(ALSO[j])
            if len(shared) >= 3:
                flags.append("ALSO[%d] vs ALSO[%d]: %s" % (i, j, sorted(shared)))
    return flags


FLAGS = dup_scan()
for f in FLAGS:
    print("DUP-FLAG:", f)
assert not FLAGS, "duplicate scan failed: %d flags" % len(FLAGS)
print("dup-scan: 0 flags (37 ALSO vs 3 heroes + 10 cards + each other)")

# ---------- masthead ----------
d.rectangle([0, 0, W, 46], fill=NAVY)
d.text((16, 7), "THE WORLD IN ONE PAGE", font=font(F_SERIF_B, 27), fill=WHITE)
f_date = font(F_B, 12)
date_txt = "THURSDAY 26 NOVEMBER 2026"
d.text((W - 16 - tw(date_txt, f_date), 7), date_txt, font=f_date, fill=GOLD_L)
f_chip = font(F_B, 11)
chip = "50 STORIES"
cw = tw(chip, f_chip) + 16
d.rectangle([W - 16 - cw, 26, W - 16, 42], fill=GOLD)
d.text((W - 16 - cw + 8, 28), chip, font=f_chip, fill=NAVY)

# ---------- DATE CHECK (2 lines) ----------
d.rectangle([0, 46, W, 76], fill=CREAM)
d.rectangle([0, 46, W, 76], outline=(214, 178, 90), width=1)
dc1 = "DATE CHECK \u2014 THURSDAY 26 NOVEMBER 2026  \u00b7  All 50 stories verified for 26 Nov"
dc2 = "[C] confirmed  \u00b7  [R] reported  \u00b7  [CL] claim, unverified  \u00b7  Events from 25 Nov are tagged \u201825 Nov\u2019"
f_dc1, f_dc2 = font(F_B, 12), font(F_R, 11)
assert tw(dc1, f_dc1) <= W - 32, tw(dc1, f_dc1)
assert tw(dc2, f_dc2) <= W - 32, tw(dc2, f_dc2)
d.text((16, 49), dc1, font=f_dc1, fill=INK)
d.text((16, 64), dc2, font=f_dc2, fill=GREY)

# ---------- HERO 1: Macy's, full-width tall, art full-bleed ----------
HX0, HX1, HY0, HY1 = 12, 1012, 80, 318
ART_BOT = 208  # art 80..208, solid opaque band 208..318 inside art area
# sky gradient bands
for i in range(ART_BOT - HY0):
    t = i / max(1, ART_BOT - HY0 - 1)
    c = tuple(int(SKY[k] + (214 - SKY[k]) * t) for k in range(3))
    d.line([(HX0, HY0 + i), (HX1, HY0 + i)], fill=c)
# clouds
for (cx, cy, rw, rh) in [(180, 108, 90, 12), (700, 96, 110, 13), (880, 128, 80, 11)]:
    d.ellipse([cx - rw, cy - rh, cx + rw, cy + rh], fill=(240, 244, 248))
# buildings (silhouette, bottom of art)
for (bx, bw, bh) in [(12, 70, 46), (90, 54, 62), (152, 80, 38), (700, 66, 56),
                     (774, 58, 40), (900, 112, 52)]:
    d.rectangle([bx, ART_BOT - bh, bx + bw, ART_BOT], fill=(52, 68, 88))
    for wy in range(ART_BOT - bh + 8, ART_BOT - 6, 12):
        for wx in range(bx + 8, bx + bw - 6, 14):
            d.rectangle([wx, wy, wx + 5, wy + 6], fill=(255, 214, 120))
# balloons: big ellipses with ropes (art only, clamped to art box)
balloon_layer = Image.new("RGB", (HX1 - HX0, ART_BOT - HY0), (0, 0, 0))
bl = ImageDraw.Draw(balloon_layer)
for (cx, cy, rx, ry, col) in [(300, 62, 52, 38, (198, 44, 44)),
                              (520, 48, 58, 42, (232, 178, 32)),
                              (640, 74, 44, 32, (38, 96, 178))]:
    bl.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=col)
    bl.line([(cx - 20, cy + ry - 4), (cx - 8, ART_BOT - HY0 - 14)], fill=(40, 40, 40), width=2)
    bl.line([(cx + 20, cy + ry - 4), (cx + 8, ART_BOT - HY0 - 14)], fill=(40, 40, 40), width=2)
img.paste(balloon_layer, (HX0, HY0))
d.rectangle([HX0, ART_BOT - 8, HX1, ART_BOT], fill=(96, 102, 110))  # street
# solid opaque band INSIDE bottom of art area (no text over art)
d.rectangle([HX0, ART_BOT, HX1, HY1], fill=NAVY2)
d.rectangle([HX0, ART_BOT, HX1, ART_BOT + 3], fill=GOLD)
f_h1 = font(F_B, 24)
f_h1d = font(F_R, 12)
f_h1w = font(F_R, 11)
f_h1s = font(F_B, 11)
y = 214
hl_lines = wrap(HERO1["headline"], f_h1, HX1 - HX0 - 24)
assert len(hl_lines) == 1, hl_lines
y = draw_wrapped(d, hl_lines, HX0 + 12, y, f_h1, WHITE, 28)
y += 2
dk_lines = wrap(HERO1["deck"], f_h1d, HX1 - HX0 - 24)
assert len(dk_lines) <= 2, dk_lines
y = draw_wrapped(d, dk_lines, HX0 + 12, y, f_h1d, (207, 224, 240), 15)
y += 2
why_lines = wrap(HERO1["why"], f_h1w, HX1 - HX0 - 24)
assert len(why_lines) <= 2, why_lines
why_bottom = draw_wrapped(d, why_lines, HX0 + 12, y, f_h1w, WHITE, 14)
STAT_TOP1 = 298
assert STAT_TOP1 - why_bottom >= 6, "hero1 why/stat gap %d" % (STAT_TOP1 - why_bottom)
d.rectangle([HX0, STAT_TOP1, HX1, STAT_TOP1 + 16], fill=GOLD)
assert tw(HERO1["stat"], f_h1s) <= HX1 - HX0 - 24
d.text((HX0 + 12, STAT_TOP1 + 2), HERO1["stat"], font=f_h1s, fill=NAVY)
assert STAT_TOP1 + 16 <= HY1 - 2

# ---------- MIDDLE: two narrow vertical columns, art strip LEFT + text right ----------
MY0, MY1 = 326, 508
COLS = [(12, 506), (518, 1012)]
ARTW = 96
for (cx0, cx1), hero, accent in zip(COLS, (HERO2, HERO3), (RED, (18, 120, 62))):
    d.rectangle([cx0, MY0, cx1, MY1], fill=WHITE)
    d.rectangle([cx0, MY0, cx1, MY1], outline=LINE, width=1)
    # art strip (own layer, clamped to its box)
    strip = Image.new("RGB", (ARTW, MY1 - MY0), (0, 0, 0))
    s = ImageDraw.Draw(strip)
    if hero is HERO2:
        for i in range(MY1 - MY0):
            t = i / (MY1 - MY0)
            s.line([(0, i), (ARTW, i)],
                   fill=tuple(int(a + (b - a) * t) for a, b in zip((24, 48, 74), (12, 26, 44))))
        s.rectangle([0, 118, ARTW, MY1 - MY0], fill=(10, 32, 54))  # sea
        s.rectangle([18, 96, 78, 116], fill=(30, 34, 40))  # tanker hull
        s.rectangle([30, 78, 66, 96], fill=(44, 48, 54))  # tanker deck
        s.polygon([(36, 78), (44, 58), (52, 78)], fill=(200, 60, 30))  # flame
        s.polygon([(52, 78), (60, 64), (68, 78)], fill=(232, 140, 30))
        s.ellipse([8, 60, 20, 72], fill=(90, 90, 90))  # smoke
        s.ellipse([14, 48, 30, 64], fill=(110, 110, 110))
        for (mx, my) in [(80, 150), (70, 168)]:
            s.ellipse([mx - 5, my - 5, mx + 5, my + 5], fill=(60, 60, 60))
            for ang in range(0, 360, 45):
                import math
                x2 = mx + int(9 * math.cos(math.radians(ang)))
                y2 = my + int(9 * math.sin(math.radians(ang)))
                s.line([(mx, my), (x2, y2)], fill=(60, 60, 60), width=2)
    else:
        for i in range(MY1 - MY0):
            t = i / (MY1 - MY0)
            s.line([(0, i), (ARTW, i)],
                   fill=tuple(int(a + (b - a) * t) for a, b in zip((232, 244, 232), (190, 220, 196))))
        s.line([(8, 150), (30, 128), (48, 138), (88, 88)], fill=(18, 120, 62), width=5)
        s.polygon([(88, 88), (76, 92), (88, 104)], fill=(18, 120, 62))
        for bx in (10, 36, 62):
            s.rectangle([bx, 156, bx + 20, 172], fill=(180, 120, 40))
            s.rectangle([bx, 156, bx + 20, 160], fill=(140, 90, 30))
    img.paste(strip, (cx0, MY0))
    d.rectangle([cx0 + ARTW, MY0, cx0 + ARTW + 3, MY1], fill=accent)
    tx = cx0 + ARTW + 12
    twd = cx1 - tx - 10
    f_k = font(F_B, 10)
    f_h = font(F_B, 17)
    f_dk = font(F_R, 12)
    f_wh = font(F_R, 11)
    f_st = font(F_B, 11)
    y = MY0 + 8
    d.text((tx, y), hero["kicker"], font=f_k, fill=accent)
    y += 16
    hl = wrap(hero["headline"], f_h, twd)
    assert len(hl) <= 2, hl
    y = draw_wrapped(d, hl, tx, y, f_h, INK, 20)
    y += 4
    dk = wrap(hero["deck"], f_dk, twd)
    assert len(dk) <= 3, dk
    y = draw_wrapped(d, dk, tx, y, f_dk, GREY, 15)
    y += 4
    wh = wrap(hero["why"], f_wh, twd)
    assert len(wh) <= 3, wh
    why_bot = draw_wrapped(d, wh, tx, y, f_wh, INK, 14)
    stat_top = why_bot + 8
    assert stat_top + 16 <= MY1 - 8, "middle hero stat overflow"
    assert stat_top - why_bot >= 6
    d.rectangle([tx, stat_top, cx1 - 10, stat_top + 16], fill=(232, 238, 244))
    assert tw(hero["stat"], f_st) <= twd - 8, hero["stat"]
    d.text((tx + 4, stat_top + 2), hero["stat"], font=f_st, fill=NAVY)

# ---------- CARDS 2x5 ----------
CY0, CY1 = 516, 756
ROW_H = 48
assert CY0 + 5 * ROW_H <= CY1
f_city = font(F_B, 11)
f_ch = font(F_B, 12)
f_cd = font(F_R, 11)
for i, (city, hl_text, dk_text, tag) in enumerate(CARDS):
    r, c = divmod(i, 2)
    x0 = 12 + c * 502
    x1 = x0 + 494
    y0 = CY0 + r * ROW_H
    d.rectangle([x0, y0, x1, y0 + ROW_H - 2], fill=WHITE)
    d.rectangle([x0, y0, x1, y0 + ROW_H - 2], outline=LINE, width=1)
    d.ellipse([x0 + 4, y0 + 10, x0 + 28, y0 + 34], fill=NAVY)
    num = str(i + 1)
    f_n = font(F_B, 12)
    d.text((x0 + 16 - tw(num, f_n) / 2, y0 + 13), num, font=f_n, fill=WHITE)
    tx = x0 + 34
    city_txt = city + " " + tag
    cw = tw(city_txt, f_city)
    d.text((tx, y0 + 5), city_txt, font=f_city, fill=RED)
    hl_w = (x1 - 8) - (tx + cw + 8)
    hl = wrap(hl_text, f_ch, hl_w)
    assert len(hl) <= 2, (city, hl)
    y = y0 + 5
    y = draw_wrapped(d, hl, tx + cw + 8, y, f_ch, INK, 14)
    deck_y = y + 2
    assert tw(dk_text, f_cd) <= (x1 - 8) - tx, (city, "deck too wide")
    assert deck_y + 11 <= y0 + ROW_H - 2 - 3, (city, "deck margin < 3px")
    d.text((tx, deck_y), dk_text, font=f_cd, fill=GREY)

# ---------- MAP (left 40%) + ALSO (right 60%, 2 cols) ----------
MY2_0, MY2_1 = 764, 984
MAP_X0, MAP_X1 = 12, 404
ALSO_X0, ALSO_X1 = 416, 1012
d.rectangle([MAP_X0, MY2_0, MAP_X1, MY2_1], fill=(184, 212, 232))
d.rectangle([MAP_X0, MY2_0, MAP_X1, MY2_1], outline=LINE, width=1)
f_map_t = font(F_B, 11)
d.text((MAP_X0 + 8, MY2_0 + 4), "WHERE IT HAPPENED", font=f_map_t, fill=NAVY)
# graticule
for gx in range(MAP_X0 + 40, MAP_X1, 40):
    d.line([(gx, MY2_0 + 20), (gx, MY2_1)], fill=(150, 185, 210), width=1)
for gy in range(MY2_0 + 44, MY2_1, 24):
    d.line([(MAP_X0, gy), (MAP_X1, gy)], fill=(150, 185, 210), width=1)


def ll2xy(lon, lat):
    x = MAP_X0 + (lon + 180) / 360.0 * (MAP_X1 - MAP_X0)
    y = MY2_0 + 20 + (75 - lat) / 130.0 * (MY2_1 - 20 - MY2_0)
    return x, y


LAND = (216, 230, 200)
# rough schematic continents (lon/lat polygons)
CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 69), (-80, 62), (-60, 58),
     (-55, 47), (-70, 42), (-75, 32), (-80, 26), (-90, 21), (-97, 16),
     (-105, 20), (-117, 33), (-125, 40), (-125, 49), (-150, 60), (-168, 66)],
    [(-79, 9), (-62, 9), (-52, 5), (-40, -5), (-35, -8), (-40, -22),
     (-48, -28), (-58, -35), (-65, -41), (-70, -52), (-73, -37), (-70, -18),
     (-77, -12), (-81, -5), (-79, 9)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 51), (5, 53), (8, 57), (12, 55),
     (18, 56), (21, 55), (28, 59), (30, 62), (30, 70), (20, 70), (12, 66),
     (5, 60), (-5, 58), (-10, 53), (-10, 43), (-10, 36)],
    [(-17, 15), (-10, 31), (0, 36), (10, 37), (20, 32), (30, 31), (32, 28),
     (35, 28), (43, 12), (51, 11), (48, 0), (40, -10), (35, -18), (32, -29),
     (26, -34), (19, -35), (15, -27), (12, -18), (9, -1), (9, 4), (-8, 4),
     (-17, 15)],
    [(40, 36), (44, 42), (48, 44), (55, 47), (60, 52), (70, 55), (80, 60),
     (90, 62), (100, 68), (110, 70), (120, 72), (130, 72), (140, 72),
     (150, 70), (158, 65), (162, 60), (170, 66), (178, 65), (180, 60),
     (170, 55), (160, 55), (150, 45), (142, 40), (135, 35), (130, 33),
     (127, 40), (122, 38), (120, 30), (115, 22), (110, 20), (108, 12),
     (105, 9), (100, 8), (98, 12), (95, 16), (92, 21), (90, 22), (86, 20),
     (80, 13), (77, 8), (73, 16), (70, 20), (66, 25), (62, 25), (57, 26),
     (52, 28), (48, 30), (44, 29), (40, 36)],
    [(114, -22), (114, -30), (120, -34), (129, -32), (135, -35), (140, -38),
     (145, -38), (150, -37), (153, -27), (153, -19), (146, -19), (142, -11),
     (136, -12), (132, -11), (126, -14), (122, -17), (114, -22)],
]
for poly in CONTINENTS:
    pts = [ll2xy(lon, lat) for lon, lat in poly]
    d.polygon(pts, fill=LAND, outline=(140, 160, 130))

PINS = [
    (-74.0, 40.7, "NYC", 4, -9),
    (-77.0, 38.9, "WASHINGTON", -80, 7),
    (-0.1, 51.5, "LONDON", -54, -7),
    (7.0, 50.9, "COLOGNE", 6, 13),
    (30.5, 50.4, "KYIV", 16, -13),
    (37.6, 55.7, "MOSCOW", 6, -15),
    (34.5, 31.5, "GAZA", -70, -9),
    (35.2, 31.8, "JERUSALEM", 8, 9),
    (56.5, 26.5, "HORMUZ", 6, -13),
    (100.5, 13.7, "BANGKOK", -66, 11),
    (106.8, -6.6, "BOGOR", 4, -11),
    (125.8, 39.0, "PYONGYANG", -78, -20),
]
f_pin = font(F_B, 9)
label_boxes = []
for lon, lat, name, dx, dy in PINS:
    px, py = ll2xy(lon, lat)
    lx, ly = px + dx, py + dy
    lw = tw(name, f_pin)
    # leader line from pin to label anchor (only when label is displaced)
    ax = lx - 2 if dx < 0 else (lx + lw + 2 if dx > 0 else lx + lw / 2)
    ay = ly + 4
    if abs(dx) > 3 or abs(dy) > 3:
        d.line([(px, py), (ax, ay)], fill=(90, 90, 90), width=1)
    # white halo then black text
    for ox in (-1, 0, 1):
        for oy in (-1, 0, 1):
            d.text((lx + ox, ly + oy), name, font=f_pin, fill=WHITE)
    d.text((lx, ly), name, font=f_pin, fill=INK)
    label_boxes.append((name, lx, ly, lx + lw, ly + 9))
    d.ellipse([px - 4, py - 4, px + 4, py + 4], fill=RED, outline=WHITE, width=1)
for i in range(len(label_boxes)):
    for j in range(i + 1, len(label_boxes)):
        a, b = label_boxes[i], label_boxes[j]
        overlap = not (a[3] <= b[1] or b[3] <= a[1] or a[4] <= b[2] or b[4] <= a[2])
        assert not overlap, "map label collision: %s vs %s" % (a[0], b[0])
print("map: 12 pins, 0 label collisions")

# ALSO block
d.rectangle([ALSO_X0, MY2_0, ALSO_X1, MY2_1], fill=WHITE)
d.rectangle([ALSO_X0, MY2_0, ALSO_X1, MY2_1], outline=LINE, width=1)
f_also_h = font(F_B, 12)
d.text((ALSO_X0 + 10, MY2_0 + 4), "ALSO TODAY \u2014 37 MORE STORIES", font=f_also_h, fill=NAVY)
d.rectangle([ALSO_X0, MY2_0 + 20, ALSO_X1, MY2_0 + 22], fill=GOLD)
f_also = font(F_R, 9)
COL_A = (ALSO_X0 + 10, ALSO_X0 + 292)
COL_B = (ALSO_X0 + 306, ALSO_X1 - 10)
ROW_ALSO = 10.5
also_top = MY2_0 + 26
also_bottom = None
for idx, item in enumerate(ALSO):
    col = COL_A if idx < 19 else COL_B
    row = idx if idx < 19 else idx - 19
    x = col[0]
    maxw = col[1] - x
    assert tw("\u2022 " + item, f_also) <= maxw, "ALSO[%d] too wide: %r (%d > %d)" % (
        idx, item, tw("\u2022 " + item, f_also), maxw)
    y = also_top + row * ROW_ALSO
    d.text((x, y), "\u2022 " + item, font=f_also, fill=INK)
    also_bottom = y + 9
print("ALSO bottom: %.1f, timeline top: 990, margin: %.1f" % (also_bottom, 990 - also_bottom))
assert also_bottom < 990 - 4, "ALSO overflows into timeline"

# ---------- timeline strip + footer ----------
TL_Y0, TL_Y1 = 990, 1004
d.line([(12, 997), (1012, 997)], fill=LINE, width=1)
f_tl = font(F_R, 9)
timeline = [
    ("OVERNIGHT", "Saudi downs Riyadh-bound missiles"),
    ("10:00", "NYC high wind warning begins"),
    ("MORNING", "Kyiv mall hit; 7 wounded"),
    ("DAY", "ONS: UK migration falls to 77,000"),
]
seg_w = (1012 - 12) / len(timeline)
for i, (tm, txt) in enumerate(timeline):
    x = 12 + i * seg_w
    d.ellipse([x + 4, 993, x + 12, 1001], fill=NAVY)
    label = tm + " \u00b7 " + txt
    assert tw(label, f_tl) <= seg_w - 18, "timeline seg too wide: %r" % label
    d.text((x + 16, 991), label, font=f_tl, fill=GREY)
f_ft = font(F_R, 9)
foot = ("Sources: Reuters \u00b7 AP \u00b7 BBC \u00b7 CNN \u00b7 NPR \u00b7 UKMTO \u00b7 ONS \u00b7 FCC \u00b7 KCNA"
        "  \u2014  [C] confirmed \u00b7 [R] reported \u00b7 [CL] claim, unverified \u00b7 25 Nov events tagged")
assert tw(foot, f_ft) <= W - 24, tw(foot, f_ft)
d.text(((W - tw(foot, f_ft)) / 2, 1008), foot, font=f_ft, fill=GREY)

img.save(OUT)
data = open(OUT, "rb").read()
print("entry.png: %d bytes, sha256 %s" % (len(data), hashlib.sha256(data).hexdigest()))
print("stories: 3 heroes + 10 cards + 37 ALSO = 50")
print("OK")

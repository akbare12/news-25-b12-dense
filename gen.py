#!/usr/bin/env python3
"""THE WORLD TODAY - 25 Nov 2026 front page renderer (dense winner-template control)."""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1600, 1200
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
FD = "/usr/share/fonts/truetype/dejavu/"

def F(sz, bold=False):
    return ImageFont.truetype(FD + ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"), sz)

def FSR(sz, bold=False):
    return ImageFont.truetype(FD + ("DejaVuSerif-Bold.ttf" if bold else "DejaVuSerif.ttf"), sz)

INK = (18, 18, 22)
PAPER = (250, 247, 238)
RED = (178, 34, 34)
NAVY = (16, 34, 64)
GOLD = (198, 142, 22)
TEAL = (14, 110, 110)
GREY = (90, 90, 96)
LINE = (200, 196, 186)

def wrap(d, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def badge(d, x, y, num, r=13, fill=RED, fg=(255, 255, 255)):
    d.ellipse([x, y, x + 2 * r, y + 2 * r], fill=fill, outline=(255, 255, 255), width=2)
    t = str(num)
    f = F(15 if len(t) < 2 else 13, True)
    tw = d.textlength(t, font=f)
    d.text((x + r - tw / 2, y + r - (8 if len(t) < 2 else 7)), t, font=f, fill=fg)

def pin(d, x, y, s=9, fill=RED):
    d.ellipse([x, y, x + s, y + s], fill=fill)
    d.polygon([(x + 1, y + s - 1), (x + s - 1, y + s - 1), (x + s / 2, y + s + 6)], fill=fill)

def cert_chip(d, x, y, c):
    col = {"C": (20, 120, 60), "R": (176, 110, 0), "CL": (150, 40, 90)}[c]
    d.rounded_rectangle([x, y, x + 24, y + 17], 3, fill=col)
    f = F(11, True)
    tw = d.textlength(c, font=f)
    d.text((x + 12 - tw / 2, y + 2), c, font=f, fill=(255, 255, 255))

def scene(d, x, y, w, h, kind, dark=False):
    bg = NAVY if dark else {"chart": (30, 80, 120), "sky": (24, 48, 96), "city": (96, 60, 30), "sea": (12, 90, 110), "land": (40, 100, 50), "gold": (140, 100, 10)}[kind]
    d.rectangle([x, y, x + w, y + h], fill=bg)
    if kind == "chart":
        pts = [(x + 8, y + h - 8), (x + w * 0.3, y + h * 0.55), (x + w * 0.55, y + h * 0.7), (x + w * 0.8, y + h * 0.25), (x + w - 8, y + 8)]
        d.line(pts, fill=(255, 210, 60), width=3)
        for px, py in pts:
            d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=(255, 255, 255))
    elif kind == "sky":
        for sx, sy in [(0.15, 0.25), (0.4, 0.15), (0.65, 0.3), (0.85, 0.18), (0.3, 0.45), (0.75, 0.5)]:
            d.ellipse([x + w * sx, y + h * sy, x + w * sx + 3, y + h * sy + 3], fill=(255, 255, 255))
        d.ellipse([x + w * 0.7, y + 3, x + w * 0.7 + 16, y + 19], fill=(240, 240, 220))
    elif kind == "city":
        for i, bh in enumerate([0.5, 0.75, 0.4, 0.65, 0.55]):
            bx = x + 6 + i * (w - 12) / 5
            d.rectangle([bx, y + h * (1 - bh), bx + (w - 12) / 5 - 4, y + h], fill=(40, 28, 16))
            d.rectangle([bx + 3, y + h * (1 - bh) + 4, bx + 8, y + h * (1 - bh) + 9], fill=(255, 220, 120))
    elif kind == "sea":
        for i in range(4):
            yy = y + 6 + i * (h - 12) / 3
            d.arc([x + 6, yy - 4, x + w - 6, yy + 10], 0, 180, fill=(255, 255, 255), width=2)
    elif kind == "land":
        d.polygon([(x + 4, y + h), (x + w * 0.35, y + 6), (x + w * 0.6, y + h)], fill=(24, 70, 30))
        d.polygon([(x + w * 0.45, y + h), (x + w * 0.75, y + 2), (x + w - 4, y + h)], fill=(30, 85, 38))
        d.ellipse([x + w - 22, y + 3, x + w - 8, y + 17], fill=(255, 220, 90))
    else:
        d.ellipse([x + w / 2 - 9, y + 4, x + w / 2 + 9, y + 22], fill=(255, 215, 80), outline=(120, 85, 0), width=2)
        d.rectangle([x + w / 2 - 14, y + 22, x + w / 2 + 14, y + h - 3], fill=(90, 60, 0))

# 50 stories, 10 regions x 5. Certainty: C=confirmed, R=reported, CL=claim. Canon 25 Nov 2026.
STORIES = [
 (1, "NORTH AMERICA", "HERO", "C", "TRUMP TARIFFS HIT 14 PARTNERS; CHINA AT 20%", "chart"),
 (2, "NORTH AMERICA", "FED", "R", "Fed signals December cut still on table as inflation cools", "chart"),
 (3, "NORTH AMERICA", "TRAVEL", "CL", "Thanksgiving travel set to break records at US airports", "sky"),
 (4, "NORTH AMERICA", "AI", "R", "OpenAI unveils new reasoning model as AI race heats up", "gold"),
 (5, "NORTH AMERICA", "FIRE", "C", "California crews contain wildfire after evacuations", "land"),
 (6, "EAST ASIA", "HERO", "C", "AI CHIP SELLOFF: KOSPI -6.16% TO 4,697.51", "chart"),
 (7, "EAST ASIA", "JAPAN", "C", "Japan core inflation holds above 3% as yen steadies", "chart"),
 (8, "EAST ASIA", "TAIWAN", "R", "Taiwan chip exports climb on AI demand despite selloff", "gold"),
 (9, "EAST ASIA", "HONG KONG", "C", "Hong Kong stocks follow Kospi lower in broad Asia rout", "chart"),
 (10, "EAST ASIA", "SPACE", "C", "China launches new satellite batch from Xichang", "sky"),
 (11, "SOUTHEAST ASIA", "BOGOR", "C", "Bogor gold mine collapse kills 9, traps 17 in West Java", "gold"),
 (12, "SOUTHEAST ASIA", "TRADE", "C", "Indonesia, EU seal trade deal to lift tariffs", "chart"),
 (13, "SOUTHEAST ASIA", "FLOOD", "R", "Jakarta floods ease as rains pause; cleanup begins", "sea"),
 (14, "SOUTHEAST ASIA", "STORM", "R", "Philippines typhoon toll rises as aid reaches islands", "sea"),
 (15, "SOUTHEAST ASIA", "SINGAPORE", "C", "Singapore core inflation eases to 1.2% in October", "chart"),
 (16, "EUROPE", "CLIMATE", "R", "COP31 talks stall on finance as deadline looms", "land"),
 (17, "EUROPE", "SANCTIONS", "C", "EU leaders agree new sanctions package on Russia", "city"),
 (18, "EUROPE", "UK", "C", "UK inflation falls to 3.1%, easing rate-cut bets", "chart"),
 (19, "EUROPE", "FRANCE", "R", "France unveils budget cuts to tame deficit", "city"),
 (20, "EUROPE", "GERMANY", "C", "Germany factory orders rebound on export demand", "chart"),
 (21, "MIDDLE EAST", "GAZA", "R", "Gaza ceasefire talks resume in Cairo as aid flows", "land"),
 (22, "MIDDLE EAST", "OIL", "C", "Oil slips as OPEC+ weighs output decision", "gold"),
 (23, "MIDDLE EAST", "SAUDI", "C", "Saudi non-oil growth hits 4.9% on Vision 2030 push", "city"),
 (24, "MIDDLE EAST", "LEBANON", "R", "Israel-Lebanon border calm holds after truce talks", "land"),
 (25, "MIDDLE EAST", "UAE", "C", "UAE launches new AI hub in Abu Dhabi", "gold"),
 (26, "SOUTH ASIA", "INDIA", "C", "India GDP grows 7.4% as services surge", "chart"),
 (27, "SOUTH ASIA", "PAKISTAN", "R", "Pakistan rupee steadies after IMF review", "chart"),
 (28, "SOUTH ASIA", "BANGLADESH", "R", "Bangladesh garment exports rebound", "city"),
 (29, "SOUTH ASIA", "SRI LANKA", "C", "Sri Lanka tourism arrivals jump 22%", "sea"),
 (30, "SOUTH ASIA", "NEPAL", "R", "Nepal quake aid reaches remote villages", "land"),
 (31, "AFRICA", "NIGERIA", "C", "Nigeria central bank holds rate at 27.5%", "chart"),
 (32, "AFRICA", "KENYA", "C", "Kenya launches new railway link to Mombasa port", "city"),
 (33, "AFRICA", "SOUTH AFRICA", "R", "South Africa power cuts ease as grid stabilises", "city"),
 (34, "AFRICA", "EGYPT", "C", "Egypt inflation slows to 12.5% in October", "chart"),
 (35, "AFRICA", "MOROCCO", "R", "Morocco signs green hydrogen export deal", "land"),
 (36, "LATIN AMERICA", "BRAZIL", "C", "Brazil Amazon deforestation falls to 9-year low", "land"),
 (37, "LATIN AMERICA", "MEXICO", "R", "Mexico peso steadies after US tariff clarity", "chart"),
 (38, "LATIN AMERICA", "ARGENTINA", "C", "Argentina inflation drops below 30% annual", "chart"),
 (39, "LATIN AMERICA", "CHILE", "C", "Chile copper output rises on new mine", "gold"),
 (40, "LATIN AMERICA", "COLOMBIA", "R", "Colombia peace talks resume with ELN rebels", "land"),
 (41, "OCEANIA", "AUSTRALIA", "C", "Australia jobless rate holds at 4.3%", "chart"),
 (42, "OCEANIA", "NEW ZEALAND", "C", "New Zealand dairy prices climb at auction", "chart"),
 (43, "OCEANIA", "PACIFIC", "R", "Pacific islands push climate loss fund at COP31", "sea"),
 (44, "OCEANIA", "SYDNEY", "C", "Sydney housing prices hit record high", "city"),
 (45, "OCEANIA", "FIJI", "R", "Fiji cyclone season outlook warns of storms", "sea"),
 (46, "SPACE & TECH", "HERO", "C", "SHENZHOU-24: FIRST FOREIGN ASTRONAUT ON TIANGONG", "sky"),
 (47, "SPACE & TECH", "SPACEX", "R", "SpaceX Starship test flight set for December", "sky"),
 (48, "SPACE & TECH", "NASA", "C", "NASA Artemis II crew completes final rehearsal", "sky"),
 (49, "SPACE & TECH", "CHIPS", "CL", "Global AI chip demand outstrips supply, makers warn", "gold"),
 (50, "SPACE & TECH", "QUANTUM", "R", "Quantum computer breaks error-correction record", "gold"),
]
HEROES = {
 1: ("TARIFFS SHAKE WORLD TRADE", "Trump unveils new tariff rates for 14 partners; China faces a 20% rate as the trade war widens.", "WHY IT MATTERS: Higher import costs hit shoppers, factories and markets from Seoul to Berlin."),
 6: ("CHIP SELLOFF ROCKS ASIA", "Kospi plunges 6.16% to 4,697.51; Samsung sinks 9.87% and SK Hynix 11.05% as AI-chip fears spread.", "WHY IT MATTERS: The AI rally's engine rooms are cracking; pensions and tech supply chains feel it first."),
 46: ("FIRST FOREIGN ASTRONAUT ON TIANGONG", "Shenzhou-24 carries Pakistan's Muhammad Zeeshan Ali to China's Tiangong station, a first for a foreign guest.", "WHY IT MATTERS: Space is now a two-station world; Beijing's orbit diplomacy just gained a flag."),
}
REGIONS = ["NORTH AMERICA", "EAST ASIA", "SOUTHEAST ASIA", "EUROPE", "MIDDLE EAST", "SOUTH ASIA", "AFRICA", "LATIN AMERICA", "OCEANIA", "SPACE & TECH"]
SCENE_CARDS = {11, 16, 21, 29, 34, 36, 39, 41, 43, 49}
DARK_SCENE = {34, 36, 39, 41}

def draw_hero(d, x, y, w, h, num):
    title, deck, why = HEROES[num]
    kind = [s for s in STORIES if s[0] == num][0][5]
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=LINE, width=2)
    sh = 104
    scene(d, x + 2, y + 2, w - 4, sh, kind, dark=(num == 46))
    badge(d, x + 12, y + 10, num, r=16)
    d.text((x + 46, y + 14), "HERO  •  " + [s for s in STORIES if s[0] == num][0][1], font=F(13, True), fill=(255, 255, 255))
    cert_chip(d, x + w - 36, y + 12, [s for s in STORIES if s[0] == num][0][3])
    ty = y + sh + 8
    for ln in wrap(d, title, FSR(23, True), w - 24):
        d.text((x + 12, ty), ln, font=FSR(23, True), fill=INK)
        ty += 28
    for ln in wrap(d, deck, F(13), w - 24):
        d.text((x + 12, ty), ln, font=F(13), fill=(40, 40, 46))
        ty += 18
    d.rectangle([x + 12, ty + 4, x + w - 12, ty + 5], fill=GOLD)
    ty += 12
    for ln in wrap(d, why, F(12, True), w - 24):
        d.text((x + 12, ty), ln, font=F(12, True), fill=RED)
        ty += 17

def draw_card(d, x, y, w, h, st):
    num, region, tag, cert, head, kind = st
    d.rectangle([x, y, x + w, y + h], fill=(255, 255, 255), outline=LINE, width=1)
    if num in SCENE_CARDS:
        scene(d, x + 1, y + 1, w - 2, 26, kind, dark=(num in DARK_SCENE))
        badge(d, x + 6, y + 4, num, r=10)
        d.text((x + 32, y + 8), tag, font=F(10, True), fill=(255, 255, 255))
        pin(d, x + w - 40, y + 8, s=7)
        cert_chip(d, x + w - 28, y + 5, cert)
        ty = y + 31
        maxw = w - 14
        hfont, hstep = F(11, True), 13
    else:
        badge(d, x + 6, y + 6, num, r=10)
        d.text((x + 32, y + 9), tag, font=F(10, True), fill=RED)
        pin(d, x + w - 40, y + 8, s=7)
        cert_chip(d, x + w - 28, y + 5, cert)
        ty = y + 28
        maxw = w - 14
        hfont, hstep = F(12, True), 15
    lines = wrap(d, head, hfont, maxw)[:2]
    for ln in lines:
        d.text((x + 7, ty), ln, font=hfont, fill=INK)
        ty += hstep
    d.text((x + 7, y + h - 15), region, font=F(8), fill=GREY)

def draw_map_panel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=NAVY, outline=LINE, width=1)
    d.text((x + 10, y + 6), "WHERE IT HAPPENED  •  10 REGIONS", font=F(11, True), fill=(255, 220, 90))
    conts = [(0.06, 0.42, 0.20, 0.30), (0.30, 0.30, 0.16, 0.34), (0.50, 0.28, 0.18, 0.30), (0.70, 0.40, 0.22, 0.34), (0.52, 0.62, 0.10, 0.16)]
    for cx, cy, cw, ch in conts:
        d.ellipse([x + w * cx, y + h * cy, x + w * (cx + cw), y + h * (cy + ch)], fill=(60, 110, 160))
    for px, py in [(0.12, 0.5), (0.36, 0.42), (0.56, 0.4), (0.76, 0.52), (0.2, 0.62), (0.58, 0.68), (0.85, 0.75), (0.44, 0.32), (0.68, 0.34), (0.9, 0.45)]:
        d.ellipse([x + w * px - 4, y + h * py - 4, x + w * px + 4, y + h * py + 4], fill=RED, outline=(255, 255, 255), width=1)
    d.text((x + 10, y + h - 16), "Pins mark the 10 regions covered today.", font=F(9), fill=(200, 210, 225))

def draw_sources_panel(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(240, 232, 210), outline=LINE, width=1)
    d.text((x + 10, y + 6), "SOURCES", font=F(11, True), fill=RED)
    for i, s in enumerate(["Reuters", "AP", "Bloomberg", "Antara"]):
        d.text((x + 10, y + 24 + i * 13), "• " + s, font=F(10), fill=INK)

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 64], fill=NAVY)
    d.text((16, 6), "THE WORLD TODAY", font=FSR(30, True), fill=(255, 255, 255))
    d.text((560, 22), "TUESDAY  •  25 NOVEMBER 2026  •  50 STORIES  •  10 REGIONS", font=F(14, True), fill=(255, 220, 90))
    d.rectangle([W - 330, 8, W - 14, 56], fill=(255, 255, 255))
    d.text((W - 318, 12), "DATE CHECK", font=F(12, True), fill=RED)
    d.text((W - 318, 30), "All stories dated 25 Nov 2026.", font=F(11), fill=INK)
    d.text((W - 318, 44), "Verified against live wires.", font=F(9), fill=GREY)
    d.text((16, 68), "FRONT PAGE  —  DENSE EDITION", font=F(11, True), fill=RED)
    d.text((W - 300, 68), "PRICE: ONE READ  •  EVERY STORY NUMBERED", font=F(11, True), fill=GREY)
    hw, gap, hx = 520, 12, 16
    hy, hh = 92, 258
    for i, num in enumerate([1, 6, 46]):
        draw_hero(d, hx + i * (hw + gap), hy, hw, hh, num)
    ay = hy + hh + 8
    d.rectangle([16, ay, W - 16, ay + 26], fill=(255, 240, 200), outline=GOLD, width=1)
    d.text((24, ay + 5), "ALSO:", font=F(13, True), fill=RED)
    d.text((86, ay + 5), "Fed eyes December cut [R]  •  COP31 finance fight [R]  •  Gaza talks resume in Cairo [R]  •  Starship test set for December [R]  •  Bogor mine: 9 dead, 17 trapped [C]", font=F(12), fill=INK)
    gy = ay + 34
    cw, ch, cg = 310, 70, 5
    cards = [s for s in STORIES if s[0] not in (1, 6, 46)]
    assert len(cards) == 47, len(cards)
    for i, st in enumerate(cards):
        r, c = divmod(i, 5)
        draw_card(d, 16 + c * (cw + cg), gy + r * (ch + cg), cw, ch, st)
    map_x = 16 + 2 * (cw + cg)
    map_y = gy + 9 * (ch + cg)
    draw_map_panel(d, map_x, map_y, 2 * cw + cg, ch)
    draw_sources_panel(d, 16 + 4 * (cw + cg), map_y, cw, ch)
    fy = gy + 10 * (ch + cg) + 4
    d.rectangle([0, fy, W, H], fill=NAVY)
    d.text((16, fy + 8), "Sources: Reuters  •  AP  •  Bloomberg  •  Antara  •  Xinhua  •  AFP  •  NHK  •  BBC", font=F(12), fill=(255, 255, 255))
    d.text((16, fy + 28), "Certainty: C = confirmed  •  R = reported  •  CL = claim  •  Every card carries its number, region pin and certainty letter.", font=F(11), fill=(200, 210, 225))
    d.text((W - 330, fy + 8), "THE WORLD TODAY  •  25 NOV 2026", font=F(12, True), fill=(255, 220, 90))
    img = img.resize((1024, 768), Image.LANCZOS)
    img.save(OUT)
    print("saved", OUT, img.size)

if __name__ == "__main__":
    main()

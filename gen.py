#!/usr/bin/env python3
"""NEWS5 b261 - Family C: 24 stories, 13 pictured, large type. 1024x1024."""
from PIL import Image, ImageDraw, ImageFont
import math, os, random

W = H = 1024
NAVY = (13, 32, 64); NAVY2 = (20, 48, 92); GOLD = (212, 160, 32)
CREAM = (246, 241, 228); PAPER = (255, 252, 244); INK = (24, 26, 34)
RED = (178, 34, 40); TEAL = (14, 116, 118); MUT = (96, 96, 104)
FD = "/usr/share/fonts/truetype/dejavu/"
def F(name, size): return ImageFont.truetype(FD + name, size)
SERIF = "DejaVuSerif-Bold.ttf"; SANSB = "DejaVuSans-Bold.ttf"; SANS = "DejaVuSans.ttf"
img = Image.new("RGB", (W, H), CREAM); d = ImageDraw.Draw(img)
random.seed(261)

def wrap(text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= maxw: cur = t
        else:
            if cur: lines.append(cur)
            cur = w
    if cur: lines.append(cur)
    return lines

def text(x, y, s, font, fill=INK, anchor="la"):
    d.text((x, y), s, font=font, fill=fill, anchor=anchor)

def pill(x, y, s, bg, fg=(255, 255, 255)):
    f = F(SANSB, 10); w = d.textlength(s, font=f) + 14
    d.rounded_rectangle([x, y, x + w, y + 17], 8, fill=bg)
    text(x + w / 2, y + 9, s, f, fg, "mm"); return w

def num_badge(x, y, n, bg=RED):
    d.ellipse([x, y, x + 30, y + 30], fill=bg, outline=(255,255,255), width=2)
    text(x + 15, y + 15, str(n), F(SANSB, 15), (255,255,255), "mm")
def scene(x, y, w, h, kind):
    """Simple bold vector scene strip, distinct luminance per kind."""
    skies = {"kyiv":(38,44,78),"gambia":(250,196,92),"fujian":(70,52,48),
      "hood":(196,210,226),"riyadh":(24,30,58),"hormuz":(96,168,196),
      "reko":(214,176,120),"btc":(28,28,40),"power":(52,56,72),
      "doha":(168,206,220),"tanker":(70,140,176),"sarov":(120,128,140),
      "farasan":(84,160,188)}
    d.rectangle([x, y, x+w, y+h], fill=skies.get(kind, (160,180,200)))
    # sun / moon disc offset varies
    sx = x + w*(0.18 + (hash(kind) % 50)/100)
    d.ellipse([sx, y+8, sx+26, y+34], fill=(255,224,130))
    gy = y + h - 14
    if kind in ("kyiv","riyadh","power"):
        for i in range(7):
            bx = x + 6 + i*(w-12)/7; bh = 22 + (i*13) % 34
            d.rectangle([bx, gy-bh, bx+(w-12)/7-4, gy], fill=(18,20,32))
            for wy in range(int(gy-bh)+5, int(gy)-4, 9):
                d.rectangle([bx+4, wy, bx+8, wy+4], fill=(255,214,110))
        for i in range(4):  # drones / missiles
            dx, dy = x+18+i*w/4.2, y+14+(i%2)*16
            d.line([dx,dy,dx+16,dy+6], fill=(255,120,80), width=3)
            d.ellipse([dx+14,dy+2,dx+22,dy+10], fill=(255,180,90))
    elif kind == "gambia":
        d.rectangle([x, gy-6, x+w, y+h], fill=(146,96,52))
        for i, c in enumerate([(200,40,40),(40,110,200),(40,160,80),(240,200,40),(150,60,180)]):
            cx = x + 24 + i*(w-48)/4
            d.ellipse([cx-13, gy-34, cx+13, gy-8], fill=c, outline=(255,255,255), width=2)
        d.rectangle([x+w/2-26, gy-58, x+w/2+26, gy-36], fill=(250,250,246), outline=INK, width=2)
    elif kind == "fujian":
        d.rectangle([x, y+16, x+w, y+h], fill=(96,88,84))
        d.pieslice([x+w*0.22, y+8, x+w*0.78, y+h+34], 180, 360, fill=(16,14,14))
        d.rectangle([x+w*0.30, gy-22, x+w*0.70, gy], fill=(190,60,40))
        for i in range(6):
            fx = x + w*0.36 + i*w*0.05
            d.polygon([(fx,gy-20),(fx+9,gy-20),(fx+4,gy-44-(i%3)*10)], fill=(255,140,30))
    elif kind in ("hormuz","tanker","farasan"):
        d.rectangle([x, gy-18, x+w, y+h], fill=(24,96,140))
        for i in range(5):
            d.arc([x+8+i*w/5, gy-14, x+34+i*w/5, gy-2], 180, 360, fill=(190,230,245), width=2)
        hx = x + w*0.22
        d.polygon([(hx,gy-20),(hx+w*0.52,gy-20),(hx+w*0.44,gy-6),(hx+w*0.08,gy-6)], fill=(40,44,56))
        d.rectangle([hx+w*0.18, gy-38, hx+w*0.34, gy-20], fill=(220,224,228))
        if kind == "hormuz":
            d.polygon([(x+w*0.62,y+18),(x+w*0.86,y+30),(x+w*0.64,y+36),(x+w*0.58,y+28)], fill=(230,234,238))
    elif kind in ("reko","sarov","hood","doha"):
        for i in range(4):
            px = x + i*w/3.4
            d.polygon([(px,gy),(px+w*0.20,gy-44-(i%2)*14),(px+w*0.40,gy)], fill=(110,92,74) if kind=="reko" else (90,98,112))
        d.rectangle([x, gy, x+w, y+h], fill=(70,62,54))
        if kind == "doha":
            d.pieslice([x+w*0.34, gy-64, x+w*0.66, gy-6], 180, 360, fill=(240,244,246), outline=NAVY, width=2)
            d.rectangle([x+w*0.34, gy-36, x+w*0.66, gy], fill=(240,244,246))
        if kind == "sarov":
            for i in range(5):
                fx = x + w*0.42 + i*7
                d.polygon([(fx,gy-30),(fx+8,gy-30),(fx+4,gy-58-(i%3)*9)], fill=(255,150,40))
    elif kind == "btc":
        pts = [(x+10+i*(w-20)/7, y+h-18-((i*i*7) % 44)) for i in range(8)]
        d.line(pts, fill=(247,147,26), width=4)
        d.ellipse([x+w/2-21, y+10, x+w/2+21, y+52], fill=(247,147,26))
        text(x+w/2, y+31, "B", F(SANSB, 30), (255,255,255), "mm")
    d.rectangle([x, y, x+w, y+h], outline=(0,0,0), width=1)
# ---- Masthead navy ----
d.rectangle([0, 0, W, 96], fill=NAVY)
d.rectangle([0, 96, W, 100], fill=GOLD)
text(20, 12, "THE WORLD IN A DAY", F(SERIF, 34), (255,255,255))
text(22, 56, "24 STORIES  •  13 PICTURED  •  ONE PAGE", F(SANSB, 13), (250,214,120))
text(1004, 14, "Saturday", F(SERIF, 30), (255,255,255), "ra")
text(1004, 50, "5 December 2026", F(SERIF, 27), (250,214,120), "ra")
# ---- Ticker gold ----
d.rectangle([0, 100, W, 130], fill=GOLD)
text(16, 106, "LIVE  •  Kyiv barrage  •  Gambia votes  •  Fujian fire  •  Hormuz claim  •  Bitcoin $41–45k", F(SANSB, 15), (30,24,8))
# ---- KPI 6 ----
kpis = [("1.15M","Gambia voters"),("4","killed Kyiv/Kaniv"),("123","drones overnight"),
        ("26","dead Fujian tunnel"),("5 + ~30","Reko Diq toll/hostages"),("1961","last US military execution")]
kw = (W - 32) / 6
for i, (v, lab) in enumerate(kpis):
    x = 16 + i*kw
    bg = NAVY if i % 2 == 0 else (250, 226, 170)
    d.rectangle([x, 138, x+kw-6, 182], fill=bg, outline=(210,200,175), width=1)
    text(x+kw/2-3, 142, v, F(SANSB, 21), (255,255,255) if i % 2 == 0 else RED, "ma")
    for j, ln in enumerate(wrap(lab, F(SANS, 10), kw-14)):
        text(x+kw/2-3, 166+j*11, ln, F(SANS, 10), (210,222,240) if i % 2 == 0 else MUT, "ma")

HEROES = [
 (1,"EUROPE • WAR","kyiv","Kyiv–Kaniv barrage: 123 drones, 25 cruise missiles, 4 killed",
  "WHY: Russia's overnight strike hit the capital region; Kaniv dam damage is a CLAIM, traffic closed.",
  "Wire reports","CONFIRMED",RED),
 (2,"AFRICA • VOTE","gambia","Gambia votes: Barrow seeks a 3rd term, 1.15M voters, marble ballots",
  "WHY: Seven candidates; voters drop a marble for their choice in a rare, closely watched system.",
  "Wire reports","CONFIRMED",TEAL),
 (3,"ASIA • DISASTER","fujian","Fujian tunnel truck fire kills 26",
  "WHY: One of the day's deadliest single incidents; the blaze trapped vehicles inside the tunnel.",
  "Wire reports","CONFIRMED",RED),
]
for i, (n, kick, kind, head, why, src, status, col) in enumerate(HEROES):
    x = 16 + i*334; y = 190; w = 324; h = 248
    dark = (i == 1)
    d.rectangle([x, y, x+w, y+h], fill=NAVY if dark else PAPER, outline=(190,180,155), width=1)
    scene(x+6, y+6, w-12, 96, kind); num_badge(x+12, y+12, n, col)
    text(x+12, y+108, kick, F(SANSB, 11), (250,214,120) if dark else col)
    yy = y + 124
    for ln in wrap(head, F(SERIF, 19), w-24)[:3]:
        text(x+12, yy, ln, F(SERIF, 19), (255,255,255) if dark else INK); yy += 23
    for ln in wrap(why, F(SANS, 11), w-24)[:3]:
        text(x+12, yy+2, ln, F(SANS, 11), (205,218,238) if dark else (52,54,62)); yy += 14
    text(x+12, y+h-22, src, F(SANSB, 10), (190,205,230) if dark else MUT)
    pill(x+w-108, y+h-24, status, col)
# ---- Map pin left-middle ----
mx, my, mw, mh = 16, 448, 318, 196
d.rectangle([mx, my, mx+mw, my+mh], fill=(18,58,86), outline=NAVY, width=2)
text(mx+10, my+6, "WHERE IT HAPPENED", F(SANSB, 12), (250,214,120))
# continents as filled polygons (stylised world map)
continents = [
 [(28,44),(78,34),(112,48),(104,74),(76,84),(58,104),(40,82),(26,64)],      # N America
 [(70,108),(96,104),(104,128),(88,164),(76,168),(66,132)],                  # S America
 [(140,42),(176,36),(186,56),(164,70),(146,62)],                            # Europe
 [(146,76),(188,72),(200,104),(182,150),(162,152),(148,112)],               # Africa
 [(188,40),(262,34),(300,52),(286,84),(244,92),(222,76),(196,64)],          # Asia
 [(252,124),(292,120),(300,142),(266,150),(250,140)],                       # Australia
]
for poly in continents:
    d.polygon([(mx+px, my+py) for px, py in poly], fill=(150,186,138), outline=(96,138,92))
pins = [(1,196,52),(2,152,96),(3,272,74),(4,58,66),(5,202,88),(6,224,92),
        (7,236,78),(8,96,44),(9,188,60),(10,214,104),(11,232,106),(12,218,44),(13,196,114)]
for n, px, py in pins:
    d.ellipse([mx+px-9, my+py-9, mx+px+9, my+py+9], fill=RED, outline=(255,255,255), width=1)
    text(mx+px, my+py, str(n), F(SANSB, 10), (255,255,255), "mm")
text(mx+10, my+mh-20, "Pins match story numbers 1–13", F(SANSB, 10), (255,255,255))
# DATE CHECK under map (2 lines)
dy = my + mh + 8
d.rectangle([mx, dy, mx+mw, dy+58], fill=(255,244,214), outline=GOLD, width=2)
text(mx+10, dy+5, "DATE CHECK", F(SANSB, 12), (146,102,0))
text(mx+10, dy+23, "Bolton, US jobs, Tunisia = 4 Dec finals,", F(SANS, 11.5 if False else 11))
text(mx+10, dy+38, "kept out of today's leads. Hormuz + Kaniv = CLAIM.", F(SANS, 11))

SMALL = [
 (4,"AMERICAS • JUSTICE","hood","Fort Hood: Hasan firing squad 1pm CST, scheduled","Wire","SCHEDULED",NAVY2),
 (5,"MIDDLE EAST • AIR DEFENCE","riyadh","Houthi missile downed over Riyadh, 3rd night","Wire","REPORTED",RED),
 (6,"HORMUZ • CAUSE DISPUTED","hormuz","US F-16 down off Oman; pilot rescued by drone boat","Wire","CLAIM",RED),
 (7,"ASIA • ATTACK","reko","Reko Diq: 5 killed, ~24–30 hostages, 950+ secured","Wire","REPORTED",RED),
 (8,"MARKETS • CRYPTO","btc","Bitcoin below $50k, ~$41–45k range intraday","Markets","REPORTED",TEAL),
 (9,"EUROPE • ENERGY","power","Ukraine: all-day power cuts after grid strikes","Wire","CONFIRMED",NAVY2),
 (10,"MIDDLE EAST • DIPLOMACY","doha","Doha Forum opens; Iran/US stalemate","Wire","REPORTED",TEAL),
 (11,"MIDDLE EAST • SHIPPING","tanker","Tankers hit / on fire off Fujairah, UAE, near Hormuz","Wire","REPORTED",RED),
 (12,"EUROPE • INCIDENT","sarov","Sarov explosion: 5 dead, radiation reported normal","Wire","REPORTED",NAVY2),
 (13,"MIDDLE EAST • RED SEA","farasan","Farasan pier hit, limited damage reported","Wire","REPORTED",TEAL),
]
for i, (n, kick, kind, head, src, status, col) in enumerate(SMALL):
    col_i, row = i % 2, i // 2
    x = 346 + col_i*336; y = 448 + row*64; w = 328; h = 58
    d.rectangle([x, y, x+w, y+h], fill=PAPER if col_i == 0 else (222,234,240), outline=(205,196,172), width=1)
    scene(x+5, y+5, 74, 48, kind); num_badge(x+8, y+8, n, col)
    text(x+86, y+4, kick, F(SANSB, 9), col)
    yy = y + 16
    for ln in wrap(head, F(SANSB, 12), w-96)[:2]:
        text(x+86, yy, ln, F(SANSB, 12)); yy += 15
    text(x+86, y+h-15, src, F(SANS, 9), MUT)
    pill(x+w-92, y+h-18, status, col)
# legend strip left, under DATE CHECK
ly = 718
d.rectangle([16, ly, 334, ly+50], fill=PAPER, outline=(205,196,172), width=1)
text(26, ly+6, "READ THE PILLS", F(SANSB, 11), NAVY)
text(26, ly+24, "CONFIRMED = established  •  REPORTED = wire reports", F(SANS, 10), MUT)
text(26, ly+37, "CLAIM = disputed / unverified  •  SCHEDULED = not yet done", F(SANS, 10), MUT)

TEXTS = [
 (14,"AMERICAS • POLITICS","Waltz named White House press secretary","REPORTED"),
 (15,"MIDDLE EAST • POLITICS","Hezbollah's Qassem launches protest campaign","REPORTED"),
 (16,"ASIA • CYBER","China-linked hackers: Artex claim; China denies it","CLAIM"),
 (17,"EUROPE • KANIV","Kaniv dam hit claim; traffic closed — not confirmed","CLAIM"),
 (18,"MIDDLE EAST • DOHA","Araghchi at Doha as Iran/US talks stay stuck","REPORTED"),
 (19,"ASIA • REKO DIQ","950+ secured at Reko Diq as hostage count firms up","REPORTED"),
]
for i, (n, kick, head, status) in enumerate(TEXTS):
    col_i, row = i % 2, i // 2
    x = 16 + col_i*330; y = 776 + row*66; w = 322; h = 60
    d.rectangle([x, y, x+w, y+h], fill=(250,232,190) if (row+col_i) % 2 else (255,252,244), outline=(205,196,172), width=1)
    num_badge(x+8, y+8, n, NAVY2)
    text(x+46, y+6, kick, F(SANSB, 9), TEAL)
    yy = y + 19
    for ln in wrap(head, F(SANSB, 13), w-56)[:2]:
        text(x+46, yy, ln, F(SANSB, 13)); yy += 16
    pill(x+w-92, y+h-20, status, RED if status=="CLAIM" else NAVY2)

# ALSO dark right-bottom
ax, ay, aw, ah = 680, 776, 328, 196
d.rectangle([ax, ay, ax+aw, ay+ah], fill=NAVY)
text(ax+14, ay+10, "ALSO TODAY", F(SERIF, 19), (250,214,120))
also = [
 (20,"Bolton 6 months — 4 Dec final","DATE"),
 (21,"US jobs −6,000 Nov — 4 Dec","DATE"),
 (22,"Tunisia migrants 23 dead — 4 Dec","DATE"),
 (23,"Bitcoin: quantum/AI encryption fear","REPORTED"),
 (24,"Gambia: 7 candidates, marbles decide","CONFIRMED"),
]
for i, (n, s, status) in enumerate(also):
    yy = ay + 40 + i*30
    d.ellipse([ax+14, yy, ax+38, yy+24], fill=GOLD)
    text(ax+26, yy+12, str(n), F(SANSB, 12), NAVY, "mm")
    ly2 = yy + 1
    for ln in wrap(s, F(SANSB, 11), aw-122)[:2]:
        text(ax+46, ly2, ln, F(SANSB, 11), (255,255,255)); ly2 += 13
    pill(ax+aw-84, yy+3, status, RED if status=="DATE" else TEAL)

# ---- Footer ----
d.rectangle([0, 980, W, H], fill=NAVY)
text(16, 990, "Sources: wire / aggregator pool, cross-checked  •  Numbers = story order  •  CLAIM ≠ confirmed  •  Saturday 5 December 2026", F(SANSB, 11), (255,255,255))
text(16, 1008, "Fort Hood execution is scheduled, not yet carried out  •  Bitcoin shown as a range  •  24 stories, 13 pictured", F(SANS, 10), (190,205,230))

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
img.save(out)
print(out, img.size)





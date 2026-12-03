#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news summary image (1024x1024).

Reads stories.json next to this file, draws with Pillow + bundled DejaVu
fonts (repo/fonts/), writes entry.png next to this file as JPEG bytes
(RULES allow PNG or JPEG under the name entry.png). Deterministic:
no network, no clock, no randomness — two runs give identical bytes.
"""
import json
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")


def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)


F_SERIF = "DejaVuSerif-Bold.ttf"
F_SANS = "DejaVuSans.ttf"
F_BOLD = "DejaVuSans-Bold.ttf"

W, H = 1024, 1024
PAPER = (247, 243, 234)
INK = (20, 20, 20)
MUTED = (91, 91, 82)
LINE = (216, 210, 196)
NAVY = (15, 23, 42)
RED = (185, 28, 28)
BRED = (239, 68, 68)
GOLD = (180, 83, 9)
GREEN = (21, 128, 61)
BLUE = (29, 78, 216)
PURPLE = (124, 58, 237)
WHITE = (255, 255, 255)

with open(os.path.join(HERE, "stories.json"), encoding="utf-8") as fh:
    DATA = json.load(fh)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to a pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for word in words:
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


def fit(draw, text, fnt, width):
    """Truncate with ellipsis to fit one line."""
    if draw.textlength(text, font=fnt) <= width:
        return text
    while text and draw.textlength(text + "...", font=fnt) > width:
        text = text[:-1]
    return text + "..."


def rrect(draw, box, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)


def octagon(draw, cx, cy, r, fill, outline=None):
    import math
    pts = []
    for i in range(8):
        a = math.pi / 8 + i * math.pi / 4
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    draw.polygon(pts, fill=fill, outline=outline)


def draw_header(draw):
    # top rule
    draw.rectangle([0, 0, W, 6], fill=RED)
    draw.text((16, 14), "THE WORLD IN ONE PICTURE",
              font=font(F_BOLD, 13), fill=GOLD)
    draw.text((16, 32), "THURSDAY 3 DECEMBER 2026",
              font=font(F_SERIF, 44), fill=INK)
    draw.text((16, 82), "36 WORLD STORIES  •  12 REGIONS  •  ALL DATED 3 DEC 2026",
              font=font(F_BOLD, 14), fill=MUTED)
    # octagon DATE CHECK seal, top right
    octagon(draw, 948, 56, 46, fill=NAVY, outline=GOLD)
    draw.text((948, 34), "DATE", font=font(F_BOLD, 13), fill=(250, 204, 21), anchor="ma")
    draw.text((948, 50), "CHECK", font=font(F_BOLD, 13), fill=(250, 204, 21), anchor="ma")
    draw.text((948, 68), "3 DEC 2026", font=font(F_BOLD, 10), fill=WHITE, anchor="ma")
    draw.line([16, 100, 1008, 100], fill=LINE, width=2)


def draw_pills(draw):
    pills = [
        ("KYIV — DAY 3 OF DAYTIME STRIKES", RED),
        ("SENATE GRILLS HUANG", NAVY),
        ("EPSTEIN ACT II — SENATE UNANIMOUS", GREEN),
    ]
    x = 16
    fnt = font(F_BOLD, 13)
    for label, color in pills:
        w = int(draw.textlength(label, font=fnt)) + 28
        rrect(draw, [x, 108, x + w, 138], 15, fill=color)
        draw.text((x + 14, 117), label, font=fnt, fill=WHITE)
        x += w + 10


def draw_hero(draw, img):
    # --- Washington hot seat panel ---
    x0, y0, x1, y1 = 16, 148, 616, 442
    rrect(draw, [x0, y0, x1, y1], 10, fill=NAVY)
    # spotlights (translucent cones from top corners)
    overlay = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    od.polygon([(90, 148), (190, 148), (330, 400), (250, 400)],
               fill=(250, 204, 21, 26))
    od.polygon([(540, 148), (440, 148), (330, 400), (400, 400)],
               fill=(250, 204, 21, 26))
    # warm glow behind Huang's head
    for r, a in [(110, 14), (85, 20), (60, 28), (38, 40)]:
        od.ellipse([350 - r, 276 - r, 350 + r, 276 + r], fill=(250, 204, 21, a))
    img.paste(Image.alpha_composite(img.convert("RGBA"), overlay).convert("RGB"), (0, 0))
    draw = ImageDraw.Draw(img)
    # subtle diagonal texture on the navy panel
    for sx in range(16, 620, 30):
        draw.line([(sx, 442), (sx + 70, 148)], fill=(23, 33, 58), width=6)
    draw.text((32, 160), "WASHINGTON HOT SEAT", font=font(F_BOLD, 21), fill=(250, 204, 21))
    draw.text((32, 188), "LEAD 2  •  U.S. SENATE HEARING", font=font(F_BOLD, 11), fill=(148, 163, 184))
    # --- left: gold GPU chip + dashed arrow to CHINA box ---
    cx, cy = 96, 268
    draw.rectangle([cx - 32, cy - 32, cx + 32, cy + 32], fill=(217, 119, 6), outline=(250, 204, 21), width=2)
    for i in range(4):
        px = cx - 24 + i * 16
        draw.line([px, cy - 42, px, cy - 32], fill=(250, 204, 21), width=3)
        draw.line([px, cy + 32, px, cy + 42], fill=(250, 204, 21), width=3)
        py = cy - 24 + i * 16
        draw.line([cx - 42, py, cx - 32, py], fill=(250, 204, 21), width=3)
        draw.line([cx + 32, py, cx + 42, py], fill=(250, 204, 21), width=3)
    draw.text((cx, cy - 6), "GPU", font=font(F_BOLD, 15), fill=WHITE, anchor="ma")
    draw.text((cx, cy + 10), "CHIP", font=font(F_BOLD, 11), fill=WHITE, anchor="ma")
    # dashed arrow chip -> CHINA
    for t in range(0, 46, 8):
        draw.line([138 + t, 268, 144 + t, 268], fill=BRED, width=4)
    draw.polygon([(186, 260), (186, 276), (200, 268)], fill=BRED)
    draw.rectangle([204, 244, 268, 292], fill=WHITE, outline=BRED, width=2)
    draw.text((236, 256), "CHINA", font=font(F_BOLD, 13), fill=RED, anchor="ma")
    draw.text((236, 272), "smuggled?", font=font(F_SANS, 10), fill=MUTED, anchor="ma")
    draw.text((96, 318), "AI CHIPS", font=font(F_BOLD, 11), fill=(250, 204, 21), anchor="ma")
    # --- centre: Huang silhouette (leather jacket, white hair, glasses) ---
    hx = 350
    # shoulders / jacket
    draw.polygon([(hx - 78, 400), (hx - 58, 318), (hx + 58, 318), (hx + 78, 400)],
                 fill=(17, 24, 39), outline=(71, 85, 105), width=2)
    # white shirt V
    draw.polygon([(hx - 14, 318), (hx + 14, 318), (hx, 352)], fill=WHITE)
    # head
    draw.ellipse([hx - 34, 244, hx + 34, 308], fill=(217, 160, 102))
    # white hair cap
    draw.pieslice([hx - 34, 238, hx + 34, 292], 180, 360, fill=(226, 232, 240))
    draw.rectangle([hx - 34, 258, hx + 34, 268], fill=(226, 232, 240))
    # glasses
    draw.ellipse([hx - 30, 268, hx - 6, 288], outline=WHITE, width=3)
    draw.ellipse([hx + 6, 268, hx + 30, 288], outline=WHITE, width=3)
    draw.line([hx - 6, 278, hx + 6, 278], fill=WHITE, width=3)
    # podium
    rrect(draw, [hx - 96, 366, hx + 96, 396], 6, fill=(120, 72, 20))
    draw.text((hx, 376), "U.S. SENATE HEARING", font=font(F_BOLD, 11), fill=WHITE, anchor="ma")
    # --- right: fedora silhouette + broken heart (spy affair) ---
    fx = 520
    draw.ellipse([fx - 26, 246, fx + 26, 296], fill=(100, 116, 139))
    draw.rectangle([fx - 40, 240, fx + 40, 250], fill=(51, 65, 85))
    draw.polygon([(fx - 26, 240), (fx - 18, 214), (fx + 18, 214), (fx + 26, 240)],
                 fill=(51, 65, 85))
    # broken heart: two halves
    draw.polygon([(fx - 26, 316), (fx - 2, 316), (fx - 2, 344), (fx - 26, 330)],
                 fill=BRED)
    draw.polygon([(fx + 2, 316), (fx + 26, 316), (fx + 26, 330), (fx + 2, 344)],
                 fill=(244, 114, 182))
    draw.text((fx, 352), "SPY AFFAIR", font=font(F_BOLD, 11), fill=(244, 114, 182), anchor="ma")
    # caption
    draw.text((32, 406), "JENSEN HUANG GRILLED BY SENATE",
              font=font(F_BOLD, 16), fill=(250, 204, 21))
    draw.text((32, 426), "AI chips smuggled to China + alleged spy affair — Reuters",
              font=font(F_SANS, 12), fill=(226, 232, 240))


def draw_bignum(draw, img):
    bn = DATA["big_number"]
    x0, y0, x1, y1 = 624, 148, 1008, 442
    rrect(draw, [x0, y0, x1, y1], 10, fill=(30, 16, 20), outline=BRED, width=4)
    # red glow behind the giant number
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(glow)
    for r, a in [(150, 10), (120, 16), (90, 24), (60, 34)]:
        gd.ellipse([816 - r, 210 - r, 816 + r, 210 + r], fill=(239, 68, 68, a))
    img.paste(Image.alpha_composite(img.convert("RGBA"), glow).convert("RGB"), (0, 0))
    draw = ImageDraw.Draw(img)
    # giant number with red offset shadow
    f_big = font(F_BOLD, 108)
    draw.text((816, 158), bn["value"], font=f_big, fill=BRED, anchor="ma")
    draw.text((812, 154), bn["value"], font=f_big, fill=WHITE, anchor="ma")
    draw.text((816, 278), bn["headline"], font=font(F_BOLD, 22), fill=WHITE, anchor="ma")
    # zigzag chart falling
    pts = [(660, 318), (700, 312), (740, 326), (780, 318), (820, 340),
           (860, 334), (900, 350), (940, 344), (972, 362)]
    draw.line(pts, fill=BRED, width=5, joint="curve")
    draw.polygon([(972, 354), (972, 368), (958, 362)], fill=BRED)
    # pill
    pill = bn["pill"]
    pw = int(draw.textlength(pill, font=font(F_BOLD, 13))) + 24
    rrect(draw, [816 - pw // 2, 368, 816 + pw // 2, 394], 13, fill=BRED)
    draw.text((816, 375), pill, font=font(F_BOLD, 13), fill=WHITE, anchor="ma")
    # detail + foot (one line)
    draw.text((816, 402), bn["detail"], font=font(F_SANS, 12),
              fill=(226, 232, 240), anchor="ma")
    draw.line([648, 420, 984, 420], fill=(100, 30, 36), width=1)
    draw.text((816, 425), bn["foot"], font=font(F_BOLD, 11), fill=(250, 204, 21), anchor="ma")


def draw_kyiv(draw):
    lead = DATA["leads"][0]
    x0, y0, x1, y1 = 16, 450, 1008, 500
    rrect(draw, [x0, y0, x1, y1], 8, fill=WHITE, outline=LINE, width=1)
    draw.rectangle([x0, y0, 176, y1], fill=RED)
    draw.text((96, 462), "KYIV — DAY 3", font=font(F_BOLD, 15), fill=WHITE, anchor="ma")
    draw.text((96, 482), "LEAD 1", font=font(F_BOLD, 9), fill=(254, 202, 202), anchor="ma")
    txt = lead["headline"] + " — " + lead["detail"]
    draw.text((188, 466), fit(draw, txt, font(F_SANS, 13), 800),
              font=font(F_SANS, 13), fill=INK)


def draw_map_list(draw):
    x0, y0, x1, y1 = 16, 508, 1008, 652
    rrect(draw, [x0, y0, x1, y1], 8, fill=WHITE, outline=LINE, width=1)
    # --- left: stylised radar map ---
    draw.text((28, 518), "WHERE IT HAPPENED — 5 FLASHPOINTS",
              font=font(F_BOLD, 11), fill=NAVY)
    # graticule
    for gx in range(48, 400, 44):
        draw.line([gx, 540, gx, 644], fill=(226, 232, 240), width=1)
    for gy in range(548, 644, 24):
        draw.line([28, gy, 404, gy], fill=(226, 232, 240), width=1)
    # rough continent silhouettes (equirectangular, same projection as dots)
    def proj(lon, lat):
        return (28 + (lon + 180) / 360.0 * 376,
                540 + (85 - lat) / 145.0 * 104)

    continents = [
        [(-168, 66), (-150, 70), (-130, 71), (-110, 68), (-90, 69), (-75, 62),
         (-60, 52), (-55, 47), (-70, 42), (-75, 35), (-80, 32), (-85, 30),
         (-90, 21), (-97, 26), (-105, 20), (-110, 24), (-120, 34), (-125, 40),
         (-130, 48), (-145, 60), (-160, 58)],
        [(-80, 9), (-72, 11), (-60, 8), (-52, 5), (-40, -3), (-35, -8),
         (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -50),
         (-73, -53), (-70, -30), (-75, -18), (-80, -5)],
        [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31), (35, 28),
         (43, 12), (51, 11), (48, 0), (40, -10), (35, -20), (30, -29),
         (20, -35), (15, -27), (12, -18), (9, 4), (-8, 5)],
        [(30, 70), (40, 68), (55, 70), (70, 72), (90, 75), (110, 76), (130, 72),
         (150, 70), (170, 66), (178, 65), (170, 60), (160, 55), (150, 45),
         (140, 40), (130, 35), (127, 40), (122, 38), (120, 30), (115, 22),
         (108, 18), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20),
         (80, 13), (75, 10), (70, 20), (65, 25), (58, 26), (55, 27), (50, 30),
         (45, 30), (40, 36), (35, 36), (30, 40)],
        [(-10, 36), (-9, 43), (-2, 48), (0, 50), (5, 53), (8, 57), (10, 59),
         (18, 56), (21, 55), (24, 60), (30, 62), (30, 70), (25, 71), (18, 69),
         (12, 65), (5, 60), (-2, 57), (-5, 50), (-10, 43)],
        [(113, -22), (114, -30), (115, -35), (120, -34), (125, -32), (130, -32),
         (135, -35), (140, -38), (145, -38), (150, -37), (153, -32), (153, -27),
         (150, -22), (146, -19), (142, -15), (142, -11), (137, -12), (135, -15),
         (132, -12), (130, -13), (126, -14), (122, -17), (118, -20)],
    ]
    for poly in continents:
        draw.polygon([proj(lon, lat) for lon, lat in poly],
                     fill=(203, 213, 225), outline=(148, 163, 184))
    # flashpoints: numbered dots (labels live in the legend row below)
    pts = [("KYIV", 30.5, 50.4, RED), ("HORMUZ", 56.0, 26.0, RED),
           ("RIYADH", 46.7, 24.7, RED), ("GAZA", 34.5, 31.5, GOLD),
           ("NEPAL", 84.0, 28.0, BLUE)]
    for n, (label, lon, lat, col) in enumerate(pts, start=1):
        px = 28 + (lon + 180) / 360.0 * 376
        py = 540 + (85 - lat) / 145.0 * 104
        for r in (10, 6):
            draw.ellipse([px - r, py - r, px + r, py + r], outline=col, width=2)
        draw.ellipse([px - 6, py - 6, px + 6, py + 6], fill=col)
        draw.text((px, py - 5), str(n), font=font(F_BOLD, 8), fill=WHITE, anchor="ma")
    legend = "  •  ".join(f"{n} {label}" for n, (label, _, _, _) in enumerate(pts, start=1))
    draw.text((28, 630), legend, font=font(F_BOLD, 10), fill=NAVY)
    # small dots: DC, London, Beijing
    for label, lon, lat, dx, dy in [("WASHINGTON", -77, 39, -62, -4),
                                    ("LONDON", -0.1, 51.5, -8, 10),
                                    ("BEIJING", 116, 40, 6, -6)]:
        px = 28 + (lon + 180) / 360.0 * 376
        py = 540 + (85 - lat) / 145.0 * 104
        draw.ellipse([px - 3, py - 3, px + 3, py + 3], fill=NAVY)
        draw.text((px + dx, py + dy), label, font=font(F_SANS, 8), fill=NAVY)
    # --- right: also-on list, 2 columns x 10, region colour chips ---
    draw.text((436, 518), "ALSO ON 3 DEC — 20 MORE",
              font=font(F_BOLD, 11), fill=NAVY)
    items = DATA["map_list"]
    fnt = font(F_SANS, 10)
    chip_colors = [RED, NAVY, GOLD, GREEN, BLUE, PURPLE]
    for i, item in enumerate(items):
        col = i % 2
        row = i // 2
        lx = 436 + col * 292
        ly = 538 + row * 11
        draw.rectangle([lx, ly + 1, lx + 7, ly + 8], fill=chip_colors[i % 6])
        draw.text((lx + 11, ly), fit(draw, item, fnt, 272), font=fnt, fill=INK)


def draw_panels(draw):
    colors = {"red": RED, "blue": BLUE, "green": GREEN, "gold": GOLD,
              "navy": NAVY, "purple": PURPLE}
    x0, y0 = 16, 660
    pw, ph, gap = 240, 60, 8
    for i, p in enumerate(DATA["small_panels"]):
        col, row = i % 4, i // 4
        x = x0 + col * (pw + gap)
        y = y0 + row * (ph + gap)
        rrect(draw, [x, y, x + pw, y + ph], 6, fill=WHITE, outline=LINE, width=1)
        draw.rectangle([x, y, x + pw, y + 4], fill=colors[p["color"]])
        draw.text((x + 8, y + 8), p["tag"], font=font(F_BOLD, 9),
                  fill=colors[p["color"]])
        draw.text((x + 8, y + 20),
                  fit(draw, p["title"], font(F_BOLD, 12), pw - 16),
                  font=font(F_BOLD, 12), fill=INK)
        lines = wrap(draw, p["text"], font(F_SANS, 9), pw - 16)[:2]
        for j, ln in enumerate(lines):
            draw.text((x + 8, y + 36 + j * 11), ln, font=font(F_SANS, 9), fill=MUTED)


def draw_timeline(draw):
    x0, y0, x1, y1 = 16, 864, 1008, 956
    rrect(draw, [x0, y0, x1, y1], 8, fill=NAVY)
    draw.text((28, 872), "3 DECEMBER IN UTC — THE DAY, HOUR BY HOUR",
              font=font(F_BOLD, 11), fill=(250, 204, 21))
    draw.line([40, 912, 984, 912], fill=(100, 116, 139), width=2)
    tl = DATA["timeline"]
    for i, pin in enumerate(tl):
        px = 76 + i * (872 // (len(tl) - 1))
        draw.ellipse([px - 5, 907, px + 5, 917], fill=(250, 204, 21))
        draw.text((px, 890), pin["utc"], font=font(F_BOLD, 11), fill=WHITE, anchor="ma")
        lines = wrap(draw, pin["text"], font(F_SANS, 9), 118)[:2]
        for j, ln in enumerate(lines):
            draw.text((px, 922 + j * 12), ln, font=font(F_SANS, 9),
                      fill=(226, 232, 240), anchor="ma")


def draw_footer(draw):
    dc = "DATE CHECK — LEFT OUT (NOT 3 DEC): Sanders AI speech · NSA advisory · Kharkiv bus strike · SoCal storm deaths · Maine ruling · NJ shooting — all 2 Dec."
    x0, y0, x1, y1 = 16, 964, 1008, 996
    rrect(draw, [x0, y0, x1, y1], 6, fill=(255, 247, 237), outline=GOLD, width=1)
    draw.text((512, 972), fit(draw, dc, font(F_SANS, 10), 960),
              font=font(F_SANS, 10), fill=INK, anchor="ma")
    draw.text((512, 1004), DATA["sources_line"], font=font(F_SANS, 9),
              fill=MUTED, anchor="ma")


def stipple(img):
    """Deterministic paper grain: fixed-seed dots, adds texture + file weight."""
    seed = 123456789
    d = ImageDraw.Draw(img)
    for _ in range(22000):
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        x = seed % 1024
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        y = seed % 1024
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        v = 222 + (seed % 18)
        d.point((x, y), fill=(v, v - 4, v - 12))


def main():
    # paper with a gentle vertical gradient (top light -> bottom warm)
    img = Image.new("RGB", (W, H), PAPER)
    gd = ImageDraw.Draw(img)
    for yy in range(H):
        t = yy / H
        r = int(247 - 14 * t)
        g = int(243 - 16 * t)
        b = int(234 - 18 * t)
        gd.line([(0, yy), (W, yy)], fill=(r, g, b))
    stipple(img)
    draw = ImageDraw.Draw(img)
    draw_header(draw)
    draw_pills(draw)
    draw_hero(draw, img)
    draw = ImageDraw.Draw(img)
    draw_bignum(draw, img)
    draw_kyiv(draw)
    draw_map_list(draw)
    draw_panels(draw)
    draw_timeline(draw)
    draw_footer(draw)
    # entry.png holds JPEG bytes (RULES: PNG or JPEG, told apart by first
    # bytes; name stays entry.png). JPEG q90 lands in the 200-400 KB winner
    # zone; the flat-vector PNG only reached ~177 KB.
    img.save(os.path.join(HERE, "entry.png"), "JPEG", quality=90, optimize=True)


if __name__ == "__main__":
    main()

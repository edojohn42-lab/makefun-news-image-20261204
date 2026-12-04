#!/usr/bin/env python3
"""Draw the entry image for make.fun's news-image-20261204 contest.

A one-page newspaper front page summing up the world news of Friday
4 December 2026, drawn in flat vector style with PIL so every letter is
crisp: a masthead, a bold date band, a wide lead story (Venezuela), four
story panels (Kyiv, Gaza, Nvidia, El Nino), an ALSO TODAY science line
and a markets ticker. Output: entry.png beside this file, 1024x1024.
"""

from PIL import Image, ImageDraw, ImageFont

W = 1024
PAPER = (248, 244, 233)
INK = (18, 28, 38)
RED = (178, 34, 44)
GREY = (92, 100, 108)
RULE = (18, 28, 38)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def F(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, font, fill, width, leading=1.18):
    x, y = xy
    for line in wrap(draw, text, font, width):
        draw.text((x, y), line, font=font, fill=fill)
        y += int(font.size * leading)
    return y


def fit_font(draw, text, path, size, max_width):
    while size > 10 and draw.textlength(text, font=F(path, size)) > max_width:
        size -= 2
    return F(path, size)


# ---------------------------------------------------------------- scenes

def scene_venezuela(d, box):
    x0, y0, x1, y1 = box
    bands = [(255, 183, 77), (255, 138, 101), (239, 154, 154), (179, 205, 224)]
    bh = (y1 - y0) // len(bands)
    for i, c in enumerate(bands):
        d.rectangle([x0, y0 + i * bh, x1, y0 + (i + 1) * bh + 2], fill=c)
    # sun
    d.ellipse([x0 + 168, y0 + 22, x0 + 240, y0 + 94], fill=(255, 241, 170))
    # plane silhouette descending left-to-right
    px, py = x0 + 30, y0 + 30
    d.polygon([(px, py + 18), (px + 92, py + 30), (px + 130, py + 52),
               (px + 96, py + 54), (px + 40, py + 44), (px + 8, py + 58),
               (px + 2, py + 40)], fill=INK)
    d.polygon([(px + 58, py + 30), (px + 84, py + 4), (px + 100, py + 4),
               (px + 92, py + 32)], fill=INK)
    # flag pole + Venezuelan tricolour, kept inside the box
    fx, fy = x0 + 282, y0 + 26
    d.rectangle([fx, fy, fx + 5, fy + 108], fill=INK)
    fw, fh = 62, 15
    for i, c in enumerate([(255, 204, 0), (0, 56, 147), (206, 17, 38)]):
        d.rectangle([fx + 5, fy + i * fh, fx + 5 + fw, fy + (i + 1) * fh], fill=c)
    for sx in range(4):
        for sy in range(2):
            cx, cy = fx + 20 + sx * 11, fy + 19 + sy * 9
            d.ellipse([cx - 2, cy - 2, cx + 2, cy + 2], fill=(255, 255, 255))
    # crowd: heads and raised arms along the bottom
    base = y1 - 6
    for i in range(10):
        cx = x0 + 24 + i * 34
        cy = base - 24 - (8 if i % 2 else 0)
        d.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=INK)
        d.line([cx - 4, cy + 8, cx - 16, cy - 14], fill=INK, width=5)
        d.line([cx + 4, cy + 8, cx + 16, cy - 16], fill=INK, width=5)
    d.rectangle([x0, base - 4, x1, y1], fill=INK)


def scene_kyiv(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(38, 58, 92))
    bx0, by0, bx1, by1 = x0 + 14, y0 + 56, x0 + 88, y1 - 16
    d.rectangle([bx0, by0, bx1, by1], fill=(214, 205, 188))
    d.rectangle([bx0 - 4, by0 - 8, bx1 + 4, by0], fill=INK)
    for r in range(3):
        for c in range(2):
            wx, wy = bx0 + 10 + c * 32, by0 + 14 + r * 32
            d.rectangle([wx, wy, wx + 20, wy + 18], fill=(90, 110, 130))
    d.polygon([(bx1 - 24, by0), (bx1, by0), (bx1, by0 + 28), (bx1 - 11, by0 + 17),
               (bx1 - 20, by0 + 32)], fill=(60, 55, 50))
    for sx, sy, sr in [(bx1 - 4, by0 - 14, 9), (bx1 + 6, by0 - 27, 12),
                       (bx1 + 17, by0 - 40, 15)]:
        d.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(150, 150, 150))
    # drone silhouette
    dx, dy = x0 + 124, y0 + 24
    d.ellipse([dx - 7, dy - 4, dx + 7, dy + 4], fill=(230, 230, 230))
    for ox, oy in [(-14, -9), (14, -9), (-14, 9), (14, 9)]:
        d.line([dx, dy, dx + ox, dy + oy], fill=(230, 230, 230), width=3)
        d.ellipse([dx + ox - 4, dy + oy - 4, dx + ox + 4, dy + oy + 4],
                  outline=(230, 230, 230), width=2)
    # air-defence streaks arcing up
    d.arc([x0 + 52, y0 + 52, x0 + 158, y0 + 178], start=200, end=320,
          fill=(255, 209, 102), width=4)
    d.arc([x0 + 72, y0 + 72, x0 + 162, y0 + 182], start=210, end=315,
          fill=(255, 209, 102), width=3)
    # Ukraine ribbon
    d.rectangle([x0, y1 - 12, x1, y1 - 6], fill=(0, 91, 187))
    d.rectangle([x0, y1 - 6, x1, y1], fill=(255, 213, 0))


def scene_gaza(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(0, 91, 172))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2
    d.polygon([(cx - 46, y0 + 18), (cx + 46, y0 + 18), (cx + 46, cy + 16),
               (cx, y1 - 16), (cx - 46, cy + 16)], outline=(255, 255, 255), width=5)
    d.ellipse([cx - 30, cy - 10, cx + 23, cy + 20], fill=(255, 255, 255))
    d.ellipse([cx + 14, cy - 27, cx + 36, cy - 5], fill=(255, 255, 255))
    d.polygon([(cx - 5, cy - 7), (cx - 30, cy - 36), (cx + 7, cy - 23)],
              fill=(255, 255, 255))
    d.polygon([(cx - 28, cy + 4), (cx - 52, cy - 7), (cx - 48, cy + 16),
               (cx - 26, cy + 16)], fill=(255, 255, 255))
    d.polygon([(cx + 34, cy - 14), (cx + 47, cy - 10), (cx + 34, cy - 6)],
              fill=(255, 170, 60))
    d.line([cx + 36, cy - 5, cx + 56, cy + 7], fill=(120, 200, 120), width=4)
    for i in range(3):
        lx, ly = cx + 42 + i * 6, cy + 0 + i * 4
        d.ellipse([lx - 3, ly - 7, lx + 5, ly + 1], fill=(120, 200, 120))


def scene_nvidia(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(24, 34, 30))
    chx0, chy0, chx1, chy1 = x0 + 20, y0 + 36, x0 + 100, y0 + 116
    for i in range(4):
        px = chx0 + 11 + i * 19
        d.rectangle([px, chy0 - 13, px + 6, chy0], fill=(200, 210, 200))
        d.rectangle([px, chy1, px + 6, chy1 + 13], fill=(200, 210, 200))
        py = chy0 + 11 + i * 19
        d.rectangle([chx0 - 13, py, chx0, py + 6], fill=(200, 210, 200))
        d.rectangle([chx1, py, chx1 + 13, py + 6], fill=(200, 210, 200))
    d.rectangle([chx0, chy0, chx1, chy1], fill=(118, 185, 0))
    d.rectangle([chx0 + 9, chy0 + 9, chx1 - 9, chy1 - 9], fill=(24, 34, 30))
    f = F(SANS_B, 28)
    tw = d.textlength("AI", font=f)
    d.text(((chx0 + chx1 - tw) / 2, (chy0 + chy1) / 2 - 17), "AI", font=f,
           fill=(255, 255, 255))
    # capitol dome
    bx = x0 + 136
    d.rectangle([bx - 26, y1 - 30, bx + 26, y1 - 23], fill=(235, 235, 235))
    for i in range(4):
        d.rectangle([bx - 21 + i * 12, y1 - 50, bx - 16 + i * 12, y1 - 30],
                    fill=(235, 235, 235))
    d.rectangle([bx - 27, y1 - 56, bx + 27, y1 - 50], fill=(235, 235, 235))
    d.pieslice([bx - 23, y1 - 94, bx + 23, y1 - 42], start=180, end=360,
               fill=(235, 235, 235))
    d.rectangle([bx - 2, y1 - 101, bx + 2, y1 - 90], fill=(235, 235, 235))


def scene_elnino(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(16, 44, 74))
    cx, cy, r = x0 + 62, (y0 + y1) // 2, 48
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(66, 135, 200))
    for pts in [[(cx - 30, cy - 26), (cx - 6, cy - 33), (cx - 1, cy - 12),
                 (cx - 14, cy + 2), (cx - 30, cy - 7)],
                [(cx + 5, cy + 7), (cx + 30, cy + 1), (cx + 35, cy + 21),
                 (cx + 16, cy + 30), (cx + 3, cy + 21)],
                [(cx + 14, cy - 30), (cx + 33, cy - 23), (cx + 26, cy - 7),
                 (cx + 12, cy - 14)]]:
        d.polygon(pts, fill=(96, 170, 96))
    for rr, st in [(58, 300), (66, 320), (74, 340)]:
        d.arc([cx - rr, cy - rr, cx + rr, cy + rr], start=st, end=st + 110,
              fill=(255, 120, 60), width=5)
    # thermometer
    tx = x0 + 140
    d.rectangle([tx - 6, y0 + 24, tx + 6, y1 - 42], fill=(235, 235, 235))
    d.rectangle([tx - 3, y0 + 48, tx + 3, y1 - 42], fill=(230, 60, 50))
    d.ellipse([tx - 13, y1 - 58, tx + 13, y1 - 32], fill=(230, 60, 50))
    for i in range(3):
        d.line([tx + 8, y0 + 36 + i * 20, tx + 16, y0 + 36 + i * 20],
               fill=(235, 235, 235), width=3)


def scene_gaia(d, box):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=(12, 16, 44))
    import random
    rng = random.Random(42)
    for _ in range(28):
        sx = rng.randint(x0 + 4, x1 - 4)
        sy = rng.randint(y0 + 4, y1 - 4)
        d.ellipse([sx - 1, sy - 1, sx + 1, sy + 1], fill=(255, 255, 240))
    cx, cy = (x0 + x1) // 2, (y0 + y1) // 2 + 6
    d.polygon([(cx - 30, cy - 13), (cx + 23, cy - 29), (cx + 28, cy - 19),
               (cx - 25, cy - 3)], fill=(220, 224, 235))
    d.polygon([(cx + 23, cy - 29), (cx + 34, cy - 34), (cx + 39, cy - 25),
               (cx + 28, cy - 19)], fill=(150, 160, 190))
    d.line([cx - 5, cy - 6, cx - 14, cy + 21], fill=(220, 224, 235), width=5)
    d.line([cx - 5, cy - 6, cx + 7, cy + 21], fill=(220, 224, 235), width=5)
    d.line([cx - 19, cy + 21, cx + 12, cy + 21], fill=(220, 224, 235), width=4)


# ---------------------------------------------------------------- layout

MX = 46                      # page margin
RIGHT = W - MX
CHIP_W = 160


def kicker(d, xy, text):
    d.text(xy, text, font=F(SANS_B, 18), fill=RED)


def panel(d, box, scene, kick, head, cap):
    x0, y0, x1, y1 = box
    scene(d, (x0, y0, x0 + CHIP_W, y1))
    tx = x0 + CHIP_W + 16
    kicker(d, (tx, y0 + 1), kick)
    y = text_block(d, (tx, y0 + 24), head, F(SERIF_B, 28), INK, x1 - tx, 1.07)
    text_block(d, (tx, y + 5), cap, F(SANS, 19), (40, 48, 56), x1 - tx, 1.21)


def main():
    img = Image.new("RGB", (W, W), PAPER)
    d = ImageDraw.Draw(img)

    # page frame: double rule
    d.rectangle([16, 16, W - 16, W - 16], outline=RULE, width=3)
    d.rectangle([24, 24, W - 24, W - 24], outline=RULE, width=1)

    # masthead (auto-fit to the measure)
    f_title = fit_font(d, "THE WORLD TODAY", SERIF_B, 92, RIGHT - MX)
    tw = d.textlength("THE WORLD TODAY", font=f_title)
    d.text(((W - tw) / 2, 30), "THE WORLD TODAY", font=f_title, fill=INK)
    d.line([MX, 122, RIGHT, 122], fill=RULE, width=3)
    d.line([MX, 128, RIGHT, 128], fill=RULE, width=1)

    # date band
    d.rectangle([MX, 140, RIGHT, 196], fill=INK)
    f_date = F(SANS_B, 41)
    date = "FRIDAY · 4 DECEMBER 2026"
    tw = d.textlength(date, font=f_date)
    d.text(((W - tw) / 2, 147), date, font=f_date, fill=(255, 255, 255))
    f_sub = F(SANS_B, 19)
    sub = "ONE PICTURE · THE WHOLE DAY'S WORLD NEWS"
    tw = d.textlength(sub, font=f_sub)
    d.text(((W - tw) / 2, 204), sub, font=f_sub, fill=GREY)

    # ---- lead story: Venezuela
    ly0, ly1 = 234, 476
    scene_venezuela(d, (MX, ly0, MX + 360, ly1))
    tx = MX + 384
    kicker(d, (tx, ly0 + 2), "VENEZUELA — THE TOP STORY")
    y = text_block(d, (tx, ly0 + 27), "GONZÁLEZ COMES HOME", F(SERIF_B, 48),
                   INK, RIGHT - tx, 1.06)
    text_block(d, (tx, y + 7),
               "The exiled winner of Venezuela's 2024 election ends two "
               "years in Spain and lands in Caracas to cheering crowds. "
               "With Maduro jailed in New York, the opposition presses "
               "for fresh elections.",
               F(SANS, 22), (40, 48, 56), RIGHT - tx, 1.24)
    d.line([MX, ly1 + 14, RIGHT, ly1 + 14], fill=RULE, width=2)

    # ---- four story panels, 2 x 2
    gy0 = ly1 + 28
    row_h, gap = 168, 12
    col_w = (RIGHT - MX - gap) // 2
    stories = [
        (scene_kyiv, "UKRAINE · EUROPE", "EMBASSY HIT IN KYIV",
         "Russian drone damages Germany's embassy; Berlin summons "
         "envoy, pledges missiles."),
        (scene_gaza, "GAZA · MIDDLE EAST", "PEACE FORCE FOR GAZA",
         "A 500-strong international stabilisation force is to "
         "deploy to Gaza within two months."),
        (scene_nvidia, "TECH · UNITED STATES", "NVIDIA CHIEF GRILLED",
         "Jensen Huang faces a televised Senate hearing over AI "
         "chips reaching China."),
        (scene_elnino, "CLIMATE · WORLDWIDE", "SUPER EL NIÑO AHEAD",
         "The WMO warns a supersized El Niño will persist into "
         "2027, fuelling extreme weather."),
    ]
    for i, (scene, kick, head, cap) in enumerate(stories):
        r, c = divmod(i, 2)
        bx = MX + c * (col_w + gap)
        by = gy0 + r * (row_h + gap)
        panel(d, (bx, by, bx + col_w, by + row_h), scene, kick, head, cap)
    gy1 = gy0 + 2 * row_h + gap

    # ---- also today: Gaia
    ay0 = gy1 + 10
    d.line([MX, ay0, RIGHT, ay0], fill=RULE, width=2)
    scene_gaia(d, (MX, ay0 + 10, MX + 120, ay0 + 68))
    tx = MX + 138
    kicker(d, (tx, ay0 + 12), "ALSO TODAY · SCIENCE")
    text_block(d, (tx, ay0 + 35),
               "Gaia telescope unveils its richest Milky Way map yet — "
               "thousands of exoplanet candidates and 23 dormant black holes.",
               F(SANS, 20), (40, 48, 56), RIGHT - tx, 1.22)

    # ---- markets ticker
    ty0 = ay0 + 90
    d.rectangle([MX, ty0, RIGHT, W - 28], fill=INK)
    f_tick = F(SANS_B, 17)
    tick = ("MARKETS: OIL −3% ON A SUPPLY GLUT · BITCOIN'S WORST ROUT IN "
            "FOUR YEARS · EU AGREES SMALLER MIGRATION POOL · SERBIA'S "
            "RULING PARTY TO BOYCOTT VOTE")
    lines = wrap(d, tick, f_tick, RIGHT - MX - 28)
    ty = ty0 + 5
    for line in lines[:2]:
        tw = d.textlength(line, font=f_tick)
        d.text(((W - tw) / 2, ty), line, font=f_tick, fill=(255, 255, 255))
        ty += 20

    img.save("entry.png", optimize=True)
    print("wrote entry.png", img.size)


if __name__ == "__main__":
    main()

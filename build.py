#!/usr/bin/env python3
"""Draw the 3 December 2026 world-news front page.

Renders one 1024x1024 PNG newspaper front page from the stories listed
in STORIES below. No network, fully deterministic: the same code always
writes the same bytes (Pillow's PNG encoder output is deterministic for
a fixed image, and no timestamps are embedded).
"""
import math
import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
CW = W - 2 * MARGIN  # 952

CREAM = (247, 241, 227)
INK = (26, 26, 30)
NAVY = (24, 42, 74)
NAVY_LIGHT = (38, 64, 108)
RED = (178, 34, 34)
RED_DARK = (140, 22, 22)
GOLD = (212, 175, 55)
GREY = (90, 86, 78)
RULE = (60, 58, 52)
CARD_BG = (255, 252, 244)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_BOLD = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_ITALIC = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except OSError:
        return ImageFont.truetype(SANS, size)


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    lines = []
    for paragraph in text.split("\n"):
        words = paragraph.split()
        if not words:
            lines.append("")
            continue
        cur = words[0]
        for word in words[1:]:
            trial = cur + " " + word
            if draw.textlength(trial, font=fnt) <= max_width:
                cur = trial
            else:
                lines.append(cur)
                cur = word
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, max_width, fill, leading=None):
    """Draw wrapped text; returns the y just below the last line."""
    if leading is None:
        leading = int(fnt.size * 1.28)
    for line in wrap(draw, text, fnt, max_width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centre(draw, y, text, fnt, fill, cx=W // 2):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return y + int(fnt.size * 1.28)


def star_points(cx, cy, r_outer, r_inner, points=5, rot=-90):
    pts = []
    for i in range(points * 2):
        r = r_outer if i % 2 == 0 else r_inner
        a = math.radians(rot + i * 180.0 / points)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def draw_chart(draw, x0, y0, x1, y1):
    """Gold line chart rising across the panel, with a soft grid."""
    # grid
    for i in range(1, 4):
        gy = y0 + (y1 - y0) * i / 4.0
        draw.line([x0, gy, x1, gy], fill=(52, 74, 116), width=1)
    # the line: a long climb with small dips, like six decades of growth
    rel = [(0.00, 0.88), (0.08, 0.84), (0.16, 0.86), (0.24, 0.78),
           (0.32, 0.80), (0.40, 0.68), (0.48, 0.70), (0.56, 0.58),
           (0.64, 0.60), (0.72, 0.46), (0.80, 0.48), (0.88, 0.30),
           (0.94, 0.32), (1.00, 0.14)]
    pts = [(x0 + fx * (x1 - x0), y0 + fy * (y1 - y0)) for fx, fy in rel]
    draw.line(pts, fill=GOLD, width=5, joint="curve")
    # end dot + arrowhead
    ex, ey = pts[-1]
    draw.ellipse([ex - 7, ey - 7, ex + 7, ey + 7], fill=GOLD)
    draw.polygon([(ex + 2, ey - 12), (ex + 20, ey - 2), (ex + 2, ey + 8)],
                 fill=GOLD)
    # year labels
    yf = font(SANS_BOLD, 15)
    draw.text((x0, y1 + 6), "1965", font=yf, fill=(180, 186, 200))
    txt = "2026"
    tw = draw.textlength(txt, font=yf)
    draw.text((x1 - tw, y1 + 6), txt, font=yf, fill=(180, 186, 200))


def draw_icon(draw, cx, cy, kind):
    """Small flat icon inside a gold-ringed navy disc."""
    r = 26
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=NAVY)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=2)
    if kind == "star":  # gold star on red disc (China)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RED)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=GOLD, width=2)
        draw.polygon(star_points(cx, cy, 15, 6), fill=GOLD)
    elif kind == "film":  # film strip
        draw.rectangle([cx - 13, cy - 12, cx + 13, cy + 12],
                       fill=(255, 255, 255))
        for yy in (-8, 0, 8):
            draw.rectangle([cx - 10, cy + yy - 2, cx - 4, cy + yy + 2],
                           fill=NAVY)
            draw.rectangle([cx + 4, cy + yy - 2, cx + 10, cy + yy + 2],
                           fill=NAVY)
    elif kind == "shield":  # shield with check
        draw.polygon([(cx, cy - 14), (cx + 12, cy - 8), (cx + 12, cy + 2),
                      (cx, cy + 14), (cx - 12, cy + 2), (cx - 12, cy - 8)],
                     fill=(255, 255, 255))
        draw.line([cx - 5, cy, cx - 1, cy + 5, cx + 6, cy - 5],
                  fill=NAVY, width=3)
    elif kind == "quake":  # cracked ground
        draw.line([cx - 14, cy + 10, cx - 4, cy - 2, cx + 2, cy + 6,
                   cx + 12, cy - 8], fill=(255, 255, 255), width=3)
        draw.line([cx - 14, cy + 12, cx + 14, cy + 12], fill=GOLD, width=3)


def build():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # --- top red bar -------------------------------------------------
    d.rectangle([0, 0, W, 14], fill=RED)

    # --- masthead ----------------------------------------------------
    y = 24
    centre(d, y, "THE WORLD", font(SERIF_BOLD, 92), NAVY)
    y = 128
    date_text = "THURSDAY  3  DECEMBER  2026"
    df = font(SANS_BOLD, 21)
    dw = d.textlength(date_text, font=df)
    gap = 18
    rule_y = y + 13
    d.line([MARGIN, rule_y, W // 2 - dw / 2 - gap, rule_y], fill=RED, width=3)
    d.line([W // 2 + dw / 2 + gap, rule_y, W - MARGIN, rule_y], fill=RED,
           width=3)
    d.text((W // 2 - dw / 2, y), date_text, font=df, fill=RED_DARK)
    y = 168
    d.line([MARGIN, y, W - MARGIN, y], fill=INK, width=3)
    d.line([MARGIN, y + 5, W - MARGIN, y + 5], fill=INK, width=1)

    # --- lead story: Warren Buffett -----------------------------------
    y = 188
    d.text((MARGIN, y), "UNITED STATES  \u00b7  LEAD STORY",
           font=font(SANS_BOLD, 17), fill=RED)
    y = 212
    y = draw_wrapped(d, MARGIN, y,
                     "Warren Buffett, the Oracle\nof Omaha, Dies at 96",
                     font(SERIF_BOLD, 44), CW, INK, leading=50)
    y += 4
    deck = ("Berkshire Hathaway announced on Tuesday that Warren E. Buffett, "
            "its chairman emeritus, died peacefully at 96. Tributes poured in "
            "from presidents to fellow investors for the man who built a "
            "$1.2 trillion company from a failing textile mill.")
    y = draw_wrapped(d, MARGIN, y, deck, font(SERIF, 20), CW, INK,
                     leading=26)
    y += 8

    # --- lead illustration panel --------------------------------------
    panel_y0 = y
    panel_y1 = y + 132
    d.rectangle([MARGIN, panel_y0, W - MARGIN, panel_y1], fill=NAVY)
    d.rectangle([MARGIN, panel_y0, W - MARGIN, panel_y0 + 4], fill=GOLD)
    draw_chart(d, MARGIN + 36, panel_y0 + 16, W - MARGIN - 36,
               panel_y1 - 44)
    cap = "The Oracle of Omaha, 1930\u20132026"
    cf = font(SERIF_ITALIC, 17)
    cw = d.textlength(cap, font=cf)
    d.text((W // 2 - cw / 2, panel_y1 - 32), cap, font=cf,
           fill=(220, 224, 235))
    y = panel_y1 + 12
    d.line([MARGIN, y, W - MARGIN, y], fill=RULE, width=2)

    # --- four story cards, 2 x 2 --------------------------------------
    y += 12
    cards = [
        ("CHINA", "star",
         "Kim's First State Visit to Beijing",
         "Kim Jong Un arrived by armoured train for his first state visit "
         "to China, the first by a North Korean leader since 1982. Xi "
         "Jinping gave him a 21-gun salute and pledged closer ties."),
        ("CULTURE", "film",
         "Michael Caine Dies at 93",
         "The two-time Oscar winner died peacefully at home in London on "
         "Tuesday, his family said. His 70-year career ran from Alfie to "
         "The Dark Knight."),
        ("UKRAINE", "shield",
         "Russian Strikes Kill 24; Kyiv Embassy Hit",
         "Russian drone and missile attacks killed 24 people across "
         "Ukraine, officials said. The German embassy in Kyiv was damaged "
         "in the barrage."),
        ("ALASKA", "quake",
         "M7.5 Quake Off Alaska; Tsunami Warning",
         "A M7.5 quake near the Aleutian Islands prompted a tsunami "
         "warning; a M6.8 quake also shook southern Mexico."),
    ]
    card_w = (CW - 24) // 2
    card_h = 142
    card_x = [MARGIN, MARGIN + card_w + 24]
    card_y = [y, y + card_h + 10]
    for i, (kicker, icon, headline, body) in enumerate(cards):
        x0 = card_x[i % 2]
        y0 = card_y[i // 2]
        d.rectangle([x0, y0, x0 + card_w, y0 + card_h], fill=CARD_BG,
                    outline=(200, 192, 172), width=1)
        d.rectangle([x0, y0, x0 + card_w, y0 + 4], fill=RED)
        draw_icon(d, x0 + 40, y0 + 38, icon)
        tx = x0 + 76
        tw = card_w - 76 - 14
        d.text((tx, y0 + 12), kicker, font=font(SANS_BOLD, 14), fill=RED)
        hy = draw_wrapped(d, tx, y0 + 34, headline, font(SERIF_BOLD, 21),
                          tw, INK, leading=24)
        draw_wrapped(d, tx, hy + 2, body, font(SERIF, 15), tw,
                     (50, 48, 44), leading=18)

    # --- ALSO strip ----------------------------------------------------
    y = card_y[1] + card_h + 12
    d.line([MARGIN, y, W - MARGIN, y], fill=INK, width=2)
    y += 8
    d.text((MARGIN, y), "ALSO IN THE NEWS", font=font(SANS_BOLD, 16),
           fill=RED_DARK)
    y += 26
    also = [
        ("IRAN",
         "The Washington Post reports Iran used Starlink satellites in "
         "attacks on U.S. forces."),
        ("INDIA",
         "Lok Sabha passes the Delimitation Bill, raising parliament to "
         "850 seats with a 33% women's quota."),
        ("CULTURE",
         "Pantone names 'Aqua Splash' its 2027 Colour of the Year; "
         "Oxford picks 'slopaganda' as Word of the Year."),
    ]
    col_w = (CW - 48) // 3
    for i, (kicker, text) in enumerate(also):
        x0 = MARGIN + i * (col_w + 24)
        d.text((x0, y), kicker, font=font(SANS_BOLD, 14), fill=NAVY)
        draw_wrapped(d, x0, y + 22, text, font(SERIF, 15), col_w,
                     (50, 48, 44), leading=19)
        if i < 2:
            d.line([x0 + col_w + 12, y, x0 + col_w + 12, y + 62],
                   fill=(200, 192, 172), width=1)

    # --- footer --------------------------------------------------------
    fy = H - 34
    d.line([MARGIN, fy - 10, W - MARGIN, fy - 10], fill=RULE, width=1)
    centre(d, fy, "Sources: Berkshire Hathaway  \u00b7  Reuters  \u00b7  "
                  "CNN  \u00b7  The Wall Street Journal  \u00b7  BBC  \u00b7  "
                  "The New York Times",
           font(SANS, 13), GREY)
    return img


def main():
    img = build()
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                       "entry.png")
    img.save(out, format="PNG")
    print("wrote", out, img.size)


if __name__ == "__main__":
    main()

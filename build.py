#!/usr/bin/env python3
"""Render the 3 December 2026 front page: THE WORLD, a one-page newspaper.

Draws a 1024x1024 PNG with Pillow. No network, no randomness, no clock:
the same code always writes the same bytes.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36
CONTENT = W - 2 * MARGIN

PAPER = (247, 241, 227)
INK = (26, 35, 64)
RED = (164, 31, 36)
GOLD = (201, 162, 39)
GRAY = (96, 93, 84)
BOX_FILL = (240, 231, 201)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = font("DejaVuSerif-Bold.ttf", 88)
SERIF_HEAD = font("DejaVuSerif-Bold.ttf", 44)
SERIF_DECK = font("DejaVuSerif.ttf", 19)
SERIF_CARD = font("DejaVuSerif-Bold.ttf", 24)
SERIF_STAT = font("DejaVuSerif-Bold.ttf", 30)
SANS_BIG = font("DejaVuSans-Bold.ttf", 20)
SANS_KICK = font("DejaVuSans-Bold.ttf", 16)
SANS_CARD_KICK = font("DejaVuSans-Bold.ttf", 15)
SANS_BODY = font("DejaVuSans.ttf", 14)
SANS_STAT = font("DejaVuSans.ttf", 13)
SANS_ALSO = font("DejaVuSans.ttf", 14)
SANS_ALSO_B = font("DejaVuSans-Bold.ttf", 14)
SANS_FOOT = font("DejaVuSans.ttf", 13)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns a list of lines that fit in width."""
    lines = []
    current = ""
    for word in text.split(" "):
        trial = word if not current else current + " " + word
        if draw.textlength(trial, font=fnt) <= width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def rule(draw, x, y, w, color, thickness=2):
    draw.rectangle([x, y, x + w, y + thickness], fill=color)


def card(draw, x, y, w, h, kicker, headline, body):
    """One story card: red top rule, kicker, headline, body text."""
    rule(draw, x, y, w, RED, 4)
    draw.text((x, y + 14), kicker, font=SANS_CARD_KICK, fill=RED)
    head_lines = wrap(draw, headline, SERIF_CARD, w)
    end = draw_lines(draw, head_lines, x, y + 40, SERIF_CARD, INK, 28)
    body_lines = wrap(draw, body, SANS_BODY, w)
    draw_lines(draw, body_lines, x, end + 8, SANS_BODY, INK, 19)
    print(f"card {kicker!r}: headline {len(head_lines)} lines, body {len(body_lines)} lines")


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # Top red band.
    draw.rectangle([0, 0, W, 10], fill=RED)

    # Masthead.
    title = "THE WORLD"
    tw = draw.textlength(title, font=SERIF_B)
    draw.text(((W - tw) / 2, 24), title, font=SERIF_B, fill=INK)

    # Double rule under the masthead.
    rule(draw, MARGIN, 126, CONTENT, INK, 2)
    rule(draw, MARGIN, 131, CONTENT, INK, 1)

    # Date line.
    date_line = "THURSDAY  3  DECEMBER  2026"
    dw = draw.textlength(date_line, font=SANS_BIG)
    draw.text(((W - dw) / 2, 140), date_line, font=SANS_BIG, fill=RED)

    # ---- Lead story: Buffett ----
    draw.text((MARGIN, 178), "LEAD STORY  ·  OBITUARY", font=SANS_KICK, fill=RED)
    lead_head = "Warren Buffett, the Oracle of Omaha, Dead at 96"
    head_lines = wrap(draw, lead_head, SERIF_HEAD, CONTENT)
    end = draw_lines(draw, head_lines, MARGIN, 204, SERIF_HEAD, INK, 52)
    print(f"lead headline: {len(head_lines)} lines")

    deck = (
        "Berkshire Hathaway announced on 1 December that its chairman had died. "
        "Buffett led the company as chief executive until the end of 2025 and "
        "remained chairman until September 2026. Barack Obama and Hillary Clinton "
        "led the tributes."
    )
    deck_lines = wrap(draw, deck, SERIF_DECK, CONTENT)
    end = draw_lines(draw, deck_lines, MARGIN, end + 10, SERIF_DECK, INK, 26)
    print(f"lead deck: {len(deck_lines)} lines")

    # Stat strip: three boxes under the lead.
    stats = [
        ("96", "years old"),
        ("End of 2025", "stepped down as chief executive"),
        ("Sep 2026", "stepped down as chairman"),
    ]
    box_w = (CONTENT - 2 * 20) // 3
    box_y = 404
    box_h = 56
    for i, (big, small) in enumerate(stats):
        bx = MARGIN + i * (box_w + 20)
        draw.rectangle([bx, box_y, bx + box_w, box_y + box_h],
                       fill=BOX_FILL, outline=GOLD, width=1)
        bw = draw.textlength(big, font=SERIF_STAT)
        draw.text((bx + (box_w - bw) / 2, box_y + 4), big,
                  font=SERIF_STAT, fill=INK)
        sw = draw.textlength(small, font=SANS_STAT)
        draw.text((bx + (box_w - sw) / 2, box_y + 36), small,
                  font=SANS_STAT, fill=GRAY)

    rule(draw, MARGIN, 476, CONTENT, INK, 2)

    # ---- Second row: Kim + Caine ----
    card_w = (CONTENT - 20) // 2
    row2_y = 492
    card(draw, MARGIN, row2_y, card_w, 192, "NORTH KOREA  ·  CHINA",
         "Kim Jong Un Makes First State Visit to Beijing Since 1982",
         "North Korea's leader arrived by armoured train, was greeted with a "
         "21-gun salute and met President Xi Jinping in the Chinese capital.")
    card(draw, MARGIN + card_w + 20, row2_y, card_w, 192, "OBITUARY  ·  LONDON",
         "Michael Caine, Screen Icon of Six Decades, Dead at 93",
         "The London-born actor, twice an Oscar winner, died in London on "
         "1 December. Tributes praised a career from Alfie to The Dark Knight.")

    # ---- Third row: Ukraine + quakes ----
    row3_y = 692
    card(draw, MARGIN, row3_y, card_w, 192, "UKRAINE",
         "Russian Strikes Kill 24 in Ukraine; German Embassy in Kyiv Damaged",
         "Missile and drone attacks hit cities across Ukraine, officials said. "
         "The German embassy in Kyiv was damaged in the strikes, Reuters reported.")
    card(draw, MARGIN + card_w + 20, row3_y, card_w, 192, "EARTHQUAKES",
         "Magnitude 7.5 Quake Strikes Off Alaska; 6.8 Hits Southern Mexico",
         "A powerful earthquake off the Alaskan coast triggered a tsunami "
         "warning. Hours earlier, a magnitude 6.8 quake shook southern Mexico.")

    # ---- Also strip: three short items ----
    draw.text((MARGIN, 892), "ALSO IN THE NEWS", font=SANS_KICK, fill=RED)
    rule(draw, MARGIN, 916, CONTENT, INK, 1)
    also = [
        ("IRAN", "Iran used Starlink in an attack on US forces, the "
         "Washington Post reported."),
        ("INDIA", "Lok Sabha passed the Delimitation Bill: 850 seats, "
         "33% women's quota."),
        ("CULTURE", "'Aqua Splash' is Pantone's Colour of the Year 2027; "
         "Oxford's Word of the Year: 'slopaganda'."),
    ]
    col_w = (CONTENT - 2 * 20) // 3
    for i, (label, text) in enumerate(also):
        cx = MARGIN + i * (col_w + 20)
        draw.text((cx, 926), label, font=SANS_ALSO_B, fill=INK)
        item_lines = wrap(draw, text, SANS_ALSO, col_w)
        draw_lines(draw, item_lines, cx, 948, SANS_ALSO, INK, 17)
        print(f"also {label}: {len(item_lines)} lines")

    # Footer: sources.
    footer = "Sources: Berkshire Hathaway  ·  CNN  ·  Reuters  ·  BBC  ·  PEOPLE"
    fw = draw.textlength(footer, font=SANS_FOOT)
    draw.text(((W - fw) / 2, 1000), footer, font=SANS_FOOT, fill=GRAY)

    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out_path, format="PNG")
    print(f"saved {out_path} ({os.path.getsize(out_path)} bytes)")


if __name__ == "__main__":
    main()

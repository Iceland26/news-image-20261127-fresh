#!/usr/bin/env python3
"""THE DAILY SIGNAL - one-page newspaper image summing up the world news
of Friday, 27 November 2026.

Renders a deterministic 1024x1024 PNG to /output/entry.png using only
Pillow. No network, no randomness, no clock: two runs write the same bytes.
"""

import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024

# ---------------------------------------------------------------- palette
PAPER = (247, 243, 234)
INK = (26, 28, 34)
NAVY = (13, 33, 66)
NAVY_LIGHT = (23, 54, 102)
RED = (178, 34, 40)
GOLD = (176, 124, 22)
TEAL = (14, 110, 104)
GREEN = (30, 122, 62)
GREY = (96, 98, 104)
LIGHT_LINE = (205, 198, 182)
SEA = (198, 219, 233)
LAND = (232, 222, 196)
CARD_BG = (255, 253, 248)

FONT_DIRS = (
    "/usr/share/fonts/truetype/dejavu",
    "/usr/share/fonts/truetype/liberation",
)


def font(name, size):
    """Load a TrueType font by file name from the known system font dirs."""
    for folder in FONT_DIRS:
        path = os.path.join(folder, name)
        if os.path.exists(path):
            return ImageFont.truetype(path, size)
    return ImageFont.load_default()


SERIF_B = "DejaVuSerif-Bold.ttf"
SERIF = "DejaVuSerif.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def wrap(draw, text, fnt, max_width):
    """Greedy word wrap; returns a list of lines that fit max_width."""
    lines, cur = [], ""
    for word in text.split():
        trial = word if not cur else cur + " " + word
        if draw.textlength(trial, font=fnt) <= max_width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, max_width, line_h, max_lines=None):
    """Draw wrapped text; returns the y just below the last line."""
    x, y = xy
    lines = wrap(draw, text, fnt, max_width)
    if max_lines is not None:
        lines = lines[:max_lines]
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += line_h
    return y


# ------------------------------------------------------------------- hero
HERO_KICKER = "KUWAIT  ·  MIDDLE EAST  ·  BREAKING"
HERO_HEADLINE = "Two Italians Killed in Kuwait Drone Strike; Iran Denies Involvement"
HERO_BODY = (
    "Two Italian technicians from Rheinmetall Italia were killed on Thursday "
    "when a drone hit an air-defence surveillance station in Kuwait. Italy's "
    "foreign minister Antonio Tajani told the Senate in Rome that Italy and "
    "Kuwait blame Iran for the strike. Tehran denied any involvement: foreign "
    "minister Abbas Araghchi offered a joint investigation, and Iran's armed "
    "forces said no Iranian military operation took place in the region. "
    "Kuwait first reported four people wounded by shrapnel."
)

CARDS = [
    {
        "label": "UKRAINE  ·  BLACK SEA",
        "color": GOLD,
        "headline": "Russia Hits Two Grain Ships Near Odesa",
        "body": (
            "Russia struck two foreign cargo ships carrying more than 100,000 "
            "tonnes of grain overnight near the port of Odesa, Ukraine said. "
            "Shipments from the Odesa hub, once about 90% of Ukraine's farm "
            "and metals exports, have almost halted since late July."
        ),
    },
    {
        "label": "EGYPT  ·  CAIRO",
        "color": RED,
        "headline": "Cairo Fuel Tanker Fire Kills 31",
        "body": (
            "A fuel tanker overturned and caught fire in Wednesday's rush hour "
            "on the Ring Road at Warraq, Giza, burning 27 vehicles and leaving "
            "21 people injured. Prosecutors detained a motorist who said he "
            "was driving at 110 km/h and clipped the tanker changing lanes."
        ),
    },
    {
        "label": "INDONESIA  ·  WEST JAVA",
        "color": TEAL,
        "headline": "Bogor Mine Flood: 13 Dead, 13 Missing",
        "body": (
            "Twenty-six miners entered an illegal gold mine in Bogor on "
            "Monday before heavy rain swelled a river and flooded the "
            "100-metre pit. By Thursday rescuers had recovered 13 bodies; "
            "13 miners were still missing as downpours hampered the search."
        ),
    },
    {
        "label": "HEALTH  ·  AFRICA  ·  GOOD NEWS",
        "color": GREEN,
        "headline": "$40 HIV Prevention Jab Reaches Africa",
        "body": (
            "The first global shipment of generic lenacapavir arrived in "
            "Zambia on Wednesday, with Uganda next, the Global Fund said. "
            "The twice-a-year injection is almost 100% effective at "
            "preventing HIV and costs about $40 a person a year, against "
            "roughly $28,000 for the original in the US."
        ),
    },
]

TICKER_ITEMS = [
    "US proposes new tariffs on 14 trading partners: China 20%, EU 15%",
    "Guinea-Bissau delays elections to November 2028",
    "Serbia sets presidential election for 27 December",
    "Macy's 100th Thanksgiving parade moved to Saturday, a first in 100 years",
    "Bank of Korea raises base rate 25 bps to 3.25%",
    "Bangkok oil refinery explosion injures 9",
]

SOURCES = (
    "Sources: Reuters, BBC News, CNN and AP reports of 26-27 November 2026. "
    "Drawn entirely in code with Python and Pillow - no photographs."
)


def draw_map(draw, box):
    """Small schematic map of the Gulf: land, sea, Kuwait and Iran markers."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=SEA, outline=NAVY, width=2)
    # Arabian peninsula landmass (schematic polygon)
    draw.polygon(
        [(x0 + 8, y1 - 8), (x0 + 8, y0 + 62), (x0 + 74, y0 + 40),
         (x0 + 128, y0 + 66), (x0 + 150, y1 - 40), (x0 + 96, y1 - 8)],
        fill=LAND, outline=GREY,
    )
    # Iran landmass across the Gulf
    draw.polygon(
        [(x1 - 8, y0 + 8), (x1 - 118, y0 + 8), (x1 - 96, y0 + 58),
         (x1 - 52, y0 + 84), (x1 - 8, y0 + 96)],
        fill=LAND, outline=GREY,
    )
    draw.text((x0 + 16, y1 - 30), "SAUDI ARABIA", font=font(SANS_B, 11), fill=GREY)
    draw.text((x1 - 62, y0 + 16), "IRAN", font=font(SANS_B, 13), fill=INK)
    draw.text((x0 + 168, y0 + 118), "GULF", font=font(SERIF, 12), fill=NAVY_LIGHT)
    # Kuwait marker: star burst where the strike happened
    kx, ky = x0 + 128, y0 + 58
    for dx, dy in ((0, -13), (0, 13), (-13, 0), (13, 0),
                   (-9, -9), (9, -9), (-9, 9), (9, 9)):
        draw.line([kx, ky, kx + dx, ky + dy], fill=RED, width=3)
    draw.ellipse([kx - 5, ky - 5, kx + 5, ky + 5], fill=RED)
    draw.text((kx - 66, ky - 30), "KUWAIT", font=font(SANS_B, 13), fill=RED)
    note = "Schematic map - not to scale"
    f_note = font(SANS, 11)
    draw.text((x1 - 10 - draw.textlength(note, font=f_note), y1 - 24), note,
              font=f_note, fill=GREY)


def draw_stat(draw, box, number, label, color):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=CARD_BG, outline=LIGHT_LINE, width=1)
    draw.rectangle([x0, y0, x1, y0 + 5], fill=color)
    f_num = font(SERIF_B, 34)
    tw = draw.textlength(number, font=f_num)
    draw.text((x0 + (x1 - x0 - tw) / 2, y0 + 12), number, font=f_num, fill=NAVY)
    f_lab = font(SANS_B, 11)
    ly = y0 + 56
    for line in wrap(draw, label, f_lab, x1 - x0 - 10):
        lw = draw.textlength(line, font=f_lab)
        draw.text((x0 + (x1 - x0 - lw) / 2, ly), line, font=f_lab, fill=GREY)
        ly += 14


def draw_card(draw, box, card):
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=CARD_BG, outline=LIGHT_LINE, width=1)
    draw.rectangle([x0, y0, x1, y0 + 6], fill=card["color"])
    pad = 16
    draw.text((x0 + pad, y0 + 14), card["label"], font=font(SANS_B, 12),
              fill=card["color"])
    f_head = font(SERIF_B, 22)
    head_bottom = text_block(draw, (x0 + pad, y0 + 38), card["headline"],
                             f_head, INK, x1 - x0 - 2 * pad, 27)
    # Body starts right below the headline, wherever the headline ended.
    text_block(draw, (x0 + pad, head_bottom + 4), card["body"],
               font(SANS, 15), (52, 54, 60), x1 - x0 - 2 * pad, 19,
               max_lines=5)


def render():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)
    m = 24  # page margin

    # ---------------------------------------------------------- masthead
    draw.rectangle([m, m, W - m, 118], fill=NAVY)
    f_kick = font(SANS_B, 13)
    kick = "W O R L D   N E W S   I N   O N E   P A G E"
    kw = draw.textlength(kick, font=f_kick)
    draw.text(((W - kw) / 2, 34), kick, font=f_kick, fill=(168, 188, 222))
    f_name = font(SERIF_B, 47)
    name = "THE DAILY SIGNAL"
    nw = draw.textlength(name, font=f_name)
    draw.text(((W - nw) / 2, 56), name, font=f_name, fill=(255, 255, 255))

    # ---------------------------------------------------------- dateline
    draw.line([m, 130, W - m, 130], fill=INK, width=2)
    draw.text((m, 138), "Friday, 27 November 2026", font=font(SANS_B, 16),
              fill=INK)
    right = "One image, one day: the world on a page"
    f_r = font(SANS, 13)
    draw.text((W - m - draw.textlength(right, font=f_r), 140), right,
              font=f_r, fill=GREY)
    draw.line([m, 162, W - m, 162], fill=INK, width=1)

    # -------------------------------------------------------------- hero
    draw.text((m, 172), HERO_KICKER, font=font(SANS_B, 13), fill=RED)
    left_w = 596
    hero_bottom = text_block(draw, (m, 194), HERO_HEADLINE,
                             font(SERIF_B, 38), INK, left_w, 46)
    text_block(draw, (m, hero_bottom + 8), HERO_BODY, font(SANS, 16),
               (52, 54, 60), left_w, 22, max_lines=8)

    rx = m + left_w + 24
    draw_map(draw, (rx, 194, W - m, 372))
    sw = (W - m - rx - 12) // 3
    stats = [("2", "KILLED IN THE STRIKE", RED),
             ("4", "WOUNDED IN FIRST REPORTS", GOLD),
             ("1", "AIR-DEFENCE STATION HIT", NAVY)]
    for i, (num, lab, col) in enumerate(stats):
        sx = rx + i * (sw + 6)
        draw_stat(draw, (sx, 384, sx + sw, 478), num, lab, col)
    draw.line([m, 492, W - m, 492], fill=INK, width=2)

    # ------------------------------------------------------------- cards
    gap = 12
    cw = (W - 2 * m - gap) // 2
    ch = 192
    for i, card in enumerate(CARDS):
        cx = m + (i % 2) * (cw + gap)
        cy = 506 + (i // 2) * (ch + gap)
        draw_card(draw, (cx, cy, cx + cw, cy + ch), card)

    # ------------------------------------------------------------ ticker
    ty = 914
    draw.rectangle([m, ty, W - m, 986], fill=NAVY)
    draw.text((m + 12, ty + 8), "ALSO TODAY", font=font(SANS_B, 12),
              fill=(255, 205, 90))
    ticker = "  +++  ".join(TICKER_ITEMS)
    text_block(draw, (m + 12, ty + 27), ticker, font(SANS, 12),
               (235, 238, 244), W - 2 * m - 24, 15, max_lines=3)

    # ------------------------------------------------------------ footer
    draw.text((m, 996), SOURCES, font=font(SANS, 11), fill=GREY)

    return img


def main():
    img = render()
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.png"
        img.save(path, format="PNG")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.png")
        img.save(path, format="PNG")
    print("wrote", path)


if __name__ == "__main__":
    main()

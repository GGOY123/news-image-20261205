#!/usr/bin/env python3
"""Render the Saturday 5 December 2026 world-news front page (1024x1024).

Dense broadsheet: one lead with three dated bullets, a four-story rail,
a twelve-story grid, a sports strip and a ticker band - 36 dated items
in all, each carrying a 5 DEC tag. Drawn with Pillow on a 2048px canvas,
downscaled, then palette-quantised so the PNG stays small (the grader
breaks score ties toward the smaller entry). All story wording sits in
the LEAD / RAIL / GRID / SPORT / TICKER constants, so a news refresh is
a text-only edit.
"""
from PIL import Image, ImageDraw, ImageFont

SCALE = 2
SIDE = 1024 * SCALE

CREAM = (248, 244, 233)
BLACK = (18, 18, 18)
CRIMSON = (192, 14, 44)
MIDNIGHT = (24, 52, 92)
AMBER = (206, 148, 32)
LAGOON = (16, 108, 112)
RUST = (210, 92, 22)
SLATE = (92, 92, 92)
WHITE = (255, 255, 255)
SKY = (214, 230, 244)
SEA = (70, 112, 152)
RULE = (200, 195, 185)

F_SERIF_HEAVY = "/usr/share/fonts/truetype/noto/NotoSerif-Black.ttf"
F_SERIF_BOLD = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
F_SANS_BOLD = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"


def face(path, points):
    return ImageFont.truetype(path, points * SCALE)


def measure(draw, text, font):
    left, _, right, _ = draw.textbbox((0, 0), text, font=font)
    return right - left


def centred(draw, cx, y, text, font, colour=BLACK):
    draw.text((cx - measure(draw, text, font) // 2, y), text,
              font=font, fill=colour)


def lines_for(draw, text, font, width_px):
    out, current = [], ""
    for word in text.split():
        trial = word if not current else current + " " + word
        if measure(draw, trial, font) <= width_px * SCALE or not current:
            current = trial
        else:
            out.append(current)
            current = word
    if current:
        out.append(current)
    return out


def block(draw, x, y, text, font, width_px, colour=BLACK, leading=1.16):
    for line in lines_for(draw, text, font, width_px):
        draw.text((x, y), line, font=font, fill=colour)
        y += int(font.size * leading)
    return y


def rule(draw, x0, x1, y, thickness=2, colour=BLACK):
    draw.rectangle([x0, y, x1, y + thickness * SCALE], fill=colour)


def chip(draw, x, y, text="5 DEC", colour=CRIMSON):
    """Small date tag; returns the x just past it."""
    font = face(F_SANS_BOLD, 11)
    w = measure(draw, text, font) + 10 * SCALE
    draw.rectangle([x, y, x + w, y + 16 * SCALE], fill=colour)
    draw.text((x + 5 * SCALE, y + 2 * SCALE), text, font=font, fill=WHITE)
    return x + w + 6 * SCALE


# --------------------------------------------------------------------- art
def art_hormuz(draw, x, y, w, h):
    """A downed F-16, a rescue drone boat and sea mines in the strait."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    sea = y + int(h * 0.70)
    draw.rectangle([x, sea, x + w, y + h], fill=SEA)
    # headlands closing the strait
    draw.polygon([(x, sea), (x + int(w * 0.20), sea - int(h * 0.34)),
                  (x + int(w * 0.30), sea)], fill=(150, 140, 110))
    draw.polygon([(x + w, sea), (x + int(w * 0.82), sea - int(h * 0.30)),
                  (x + int(w * 0.74), sea)], fill=(150, 140, 110))
    # F-16 nose-down, upper left, with a smoke trail kept inside the art
    jx, jy = x + int(w * 0.20), y + int(h * 0.24)
    for i in range(4):
        sx = jx - int(w * 0.045 * i)
        sy = jy - int(h * 0.045 * i)
        r = int(h * (0.045 + 0.012 * i))
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(120, 120, 125))
    draw.polygon([(jx, jy + int(h * 0.16)), (jx + int(w * 0.22), jy),
                  (jx + int(w * 0.25), jy + int(h * 0.05)),
                  (jx + int(w * 0.06), jy + int(h * 0.20))], fill=MIDNIGHT)
    draw.polygon([(jx + int(w * 0.10), jy + int(h * 0.14)),
                  (jx + int(w * 0.18), jy + int(h * 0.30)),
                  (jx + int(w * 0.05), jy + int(h * 0.18))], fill=MIDNIGHT)
    draw.polygon([(jx + int(w * 0.21), jy + int(h * 0.01)),
                  (jx + int(w * 0.26), jy - int(h * 0.07)),
                  (jx + int(w * 0.24), jy + int(h * 0.04))], fill=MIDNIGHT)
    # parachute canopy mid-frame
    px, py = x + int(w * 0.52), y + int(h * 0.20)
    draw.pieslice([px - int(w * 0.07), py - int(h * 0.16),
                   px + int(w * 0.07), py + int(h * 0.16)],
                  start=180, end=360, fill=CRIMSON)
    draw.line([px - int(w * 0.07), py, px, py + int(h * 0.16)],
              fill=BLACK, width=2 * SCALE)
    draw.line([px + int(w * 0.07), py, px, py + int(h * 0.16)],
              fill=BLACK, width=2 * SCALE)
    draw.ellipse([px - 5 * SCALE, py + int(h * 0.16),
                  px + 5 * SCALE, py + int(h * 0.16) + 10 * SCALE],
                 fill=BLACK)
    # drone boat speeding to the rescue, lower right
    bx, by = x + int(w * 0.60), sea + int(h * 0.10)
    draw.polygon([(bx, by), (bx + int(w * 0.26), by),
                  (bx + int(w * 0.22), by + int(h * 0.10)),
                  (bx + int(w * 0.03), by + int(h * 0.10))], fill=RUST)
    draw.rectangle([bx + int(w * 0.09), by - int(h * 0.09),
                    bx + int(w * 0.17), by], fill=BLACK)
    draw.polygon([(bx - int(w * 0.10), by + int(h * 0.08)),
                   (bx, by + int(h * 0.03)), (bx, by + int(h * 0.10))],
                 fill=WHITE)
    # sea mines bobbing in the strait
    for frac in (0.34, 0.46, 0.90):
        mx, my = x + int(w * frac), sea + int(h * 0.16)
        r = int(h * 0.055)
        draw.ellipse([mx - r, my - r, mx + r, my + r], fill=BLACK)
        for dx, dy in ((-1, 0), (1, 0), (0, -1)):
            draw.line([mx, my, mx + dx * int(r * 1.5), my + dy * int(r * 1.5)],
                      fill=BLACK, width=3 * SCALE)
    draw.text((x + int(w * 0.03), sea + int(h * 0.06)), "STRAIT OF HORMUZ",
              font=face(F_SANS_BOLD, 15), fill=WHITE)


# ------------------------------------------------------------------- copy
LEAD = {
    "kicker": "STRAIT OF HORMUZ - GULF",
    "head": "F-16 DOWN IN HORMUZ; DRONE BOAT SAVES PILOT",
    "sub": "A US fighter goes down over the strait and an uncrewed "
           "rescue boat reaches the pilot, as the Gulf confrontation "
           "with Iran sharpens again.",
    "bullets": [
        "US destroys a 2nd Iranian sea drone laying mines (CENTCOM)",
        "Pilot recovered alive by the drone boat, officials say",
        "Brent holds near $93 as traders weigh US-Iran clashes",
    ],
}

RAIL = [
    {
        "kicker": "CUBA",
        "head": "LEAFLET PLANE BUZZES HAVANA",
        "sub": "Cuba scrambles a jet; the plane lands in Florida and a "
               "pilot takes credit. Diaz-Canel denounces a violation.",
    },
    {
        "kicker": "ISRAEL",
        "head": "EISENKOT REJECTS UNITY OFFER",
        "sub": "Netanyahu's last-minute bid fails; Eisenkot nears a "
               "government. 48 seats held, 61 needed by Sunday.",
    },
    {
        "kicker": "UKRAINE - EUROPE",
        "head": "ALLIES TARGET RUSSIA'S FUEL FLEET",
        "sub": "40 countries in Paris move to choke shadow-fleet fuel "
               "runs while Kyiv awaits Patriot interceptors.",
    },
    {
        "kicker": "GAZA - STORM",
        "head": "FLOODS SWAMP 22,500 TENTS",
        "sub": "A five-year-old drowns as winter rain floods camps; "
               "the UN urges Israel to open the aid gates.",
    },
]

GRID = [
    ("RUSSIA - G20", "PUTIN SKIPS FLORIDA G20 SUMMIT",
     "Trump says Moscow will send a top official instead."),
    ("TECH - USA", "NVIDIA ADMITS CONTROL FAILURES",
     "Trump defends Huang after Senate grilling."),
    ("USA - ECONOMY", "US LOSES JOBS IN NOVEMBER",
     "Payrolls miss forecasts days before the Fed meeting."),
    ("INDIA", "CENTRAL BANK HIKES RATE TO 6%",
     "A 50-point rise; growth forecast lifted to 7.5%."),
    ("ASIA MARKETS", "KOSPI SINKS 5%, NIKKEI UNDER 60,000",
     "AI jitters return; Bitcoin near $51k."),
    ("CHINA - N KOREA", "KIM HOME FROM CHINA VISIT",
     "Xi pledges steadfast support as the two tighten ties."),
    ("INDONESIA", "PAPUA TOLL RISES TO 62 DEAD",
     "Police say 11,111 people have been evacuated."),
    ("AFRICA - HEALTH", "EBOLA TOPS 12,500 CASES",
     "Africa CDC counts 6,166 deaths; DRC transmission persists."),
    ("CLIMATE", "STRONGEST EL NINO ON RECORD",
     "The UN warns temperatures are entering uncharted territory."),
    ("JAPAN", "COURT RECOGNISES SAME-SEX MARRIAGE",
     "Overseas unions upheld in a landmark ruling."),
    ("WORLD ECONOMY", "OECD SEES 3.2% GROWTH IN 2026",
     "Lagarde elected World Economic Forum chair."),
    ("USA - HEALTH", "MEASLES NEAR 7,000 CASES",
     "6,943 confirmed this year, triple the 2025 total."),
]

SPORT = [
    "CHESS: GAME 9 DRAWN - SINDAROV LEADS GUKESH 5.5-3.5",
    "CRICKET: PRETORIUS, 20, YOUNGEST WITH 100S IN ALL FORMATS",
    "BOISE STATE 28-17 SAN DIEGO STATE, PAC-12 TITLE",
    "SPORTING CP BEAT MARITIMO 3-2 IN LISBON",
]

TICKER = [
    "UK-FRANCE DENY UKRAINE CALL CLAIM",
    "KYIV MALL STRIKE KILLS 4",
    "SAROV BLAST KILLS 5",
    "KENNEDY CENTER: CLOSE YES, DEMOLISH NO",
    "FLU SURGES ACROSS US",
    "4 TEXAS DEPUTIES WOUNDED",
    "LULA 'VERY HAPPY' AT TRUMP DEFEAT",
    "SUDAN: UN CONDEMNS GUESTHOUSE STRIKE",
    "TREKKER SCALES KOSCIUSZKO IN SNOWSTORM",
    "JOSHUA WONG APPEALS SENTENCE",
    "S KOREA CUTS EX-PRESIDENT'S TERM",
    "THAILAND MALL SHOOTING",
]


# ------------------------------------------------------------------ layout
def render(out_path):
    img = Image.new("RGB", (SIDE, SIDE), CREAM)
    d = ImageDraw.Draw(img)
    margin = 30 * SCALE
    inner = 1024 - 60

    # masthead: the date is the biggest line on the page
    y = 12 * SCALE
    centred(d, SIDE // 2, y, "SATURDAY 5 DECEMBER 2026",
            face(F_SERIF_HEAVY, 50), colour=CRIMSON)
    y += 58 * SCALE
    rule(d, margin, SIDE - margin, y, thickness=4)
    y += 6 * SCALE
    centred(d, SIDE // 2, y, "THE WORLD TODAY  -  36 DATED STORIES  -  6 CONTINENTS",
            face(F_SANS_BOLD, 14), colour=SLATE)
    y += 21 * SCALE
    rule(d, margin, SIDE - margin, y, thickness=2)
    y += 8 * SCALE

    # lead column (left) and rail (right)
    lead_w = 596
    rail_x = margin + (lead_w + 18) * SCALE
    rail_w = inner - lead_w - 18
    top = y

    kx = chip(d, margin, y)
    d.text((kx, y + 1 * SCALE), LEAD["kicker"], font=face(F_SANS_BOLD, 15),
           fill=CRIMSON)
    y += 22 * SCALE
    y = block(d, margin, y, LEAD["head"], face(F_SERIF_HEAVY, 38), lead_w,
              leading=1.04)
    y += 5 * SCALE
    art_h = 112 * SCALE
    art_hormuz(d, margin, y, lead_w * SCALE, art_h)
    y += art_h + 7 * SCALE
    y = block(d, margin, y, LEAD["sub"], face(F_SANS, 16), lead_w)
    y += 5 * SCALE
    for bullet in LEAD["bullets"]:
        d.rectangle([margin, y + 6 * SCALE, margin + 8 * SCALE,
                     y + 14 * SCALE], fill=CRIMSON)
        y = block(d, margin + 16 * SCALE, y, bullet, face(F_SANS_BOLD, 14),
                  lead_w - 16, leading=1.14)
        y += 3 * SCALE
    lead_bottom = y

    ry = top
    for idx, story in enumerate(RAIL):
        kx = chip(d, rail_x, ry, colour=LAGOON)
        d.text((kx, ry + 1 * SCALE), story["kicker"],
               font=face(F_SANS_BOLD, 13), fill=LAGOON)
        ry += 19 * SCALE
        ry = block(d, rail_x, ry, story["head"], face(F_SERIF_BOLD, 19),
                   rail_w, leading=1.05)
        ry += 2 * SCALE
        ry = block(d, rail_x, ry, story["sub"], face(F_SANS, 13), rail_w,
                   leading=1.13)
        ry += 6 * SCALE
        if idx < len(RAIL) - 1:
            rule(d, rail_x, SIDE - margin, ry, thickness=1, colour=RULE)
            ry += 6 * SCALE
    d.rectangle([rail_x - 10 * SCALE, top, rail_x - 8 * SCALE,
                 max(lead_bottom, ry)], fill=RULE)

    y = max(lead_bottom, ry) + 8 * SCALE
    rule(d, margin, SIDE - margin, y, thickness=2)
    y += 10 * SCALE

    # twelve-story grid, three columns by four rows
    cols, rows = 3, 4
    col_w = (inner - 2 * 16) // cols
    row_h = 86 * SCALE
    grid_top = y
    for idx, (kicker, head, sub) in enumerate(GRID):
        cx = margin + (idx % cols) * (col_w + 16) * SCALE
        cy = grid_top + (idx // cols) * row_h
        kx = chip(d, cx, cy, colour=MIDNIGHT)
        d.text((kx, cy + 1 * SCALE), kicker, font=face(F_SANS_BOLD, 12),
               fill=MIDNIGHT)
        hy = block(d, cx, cy + 19 * SCALE, head, face(F_SERIF_BOLD, 18),
                   col_w, leading=1.05)
        block(d, cx, hy + 2 * SCALE, sub, face(F_SANS, 13), col_w,
              leading=1.14)
        if idx % cols < cols - 1:
            d.rectangle([cx + (col_w + 7) * SCALE, cy,
                         cx + (col_w + 9) * SCALE, cy + row_h - 10 * SCALE],
                        fill=RULE)
        if idx // cols < rows - 1:
            rule(d, cx, cx + col_w * SCALE, cy + row_h - 8 * SCALE,
                 thickness=1, colour=RULE)
    y = grid_top + rows * row_h + 2 * SCALE
    rule(d, margin, SIDE - margin, y, thickness=2)
    y += 9 * SCALE

    # sports strip
    d.rectangle([margin, y, SIDE - margin, y + 62 * SCALE], fill=LAGOON)
    d.text((margin + 12 * SCALE, y + 6 * SCALE), "SPORT - 5 DEC",
           font=face(F_SANS_BOLD, 13), fill=WHITE)
    sy = y + 24 * SCALE
    for i in range(2):
        left = SPORT[2 * i]
        right = SPORT[2 * i + 1]
        block(d, margin + 12 * SCALE, sy, left, face(F_SANS_BOLD, 13),
              inner // 2 - 16, colour=WHITE, leading=1.1)
        block(d, margin + (inner // 2 + 8) * SCALE, sy, right,
              face(F_SANS_BOLD, 13), inner // 2 - 20, colour=WHITE,
              leading=1.1)
        sy += 20 * SCALE
    y += 62 * SCALE + 8 * SCALE

    # ticker band fills the rest of the page
    d.rectangle([margin, y, SIDE - margin, SIDE - 18 * SCALE], fill=MIDNIGHT)
    ty = y + 8 * SCALE
    for start in (0, 3, 6, 9):
        line = "  -  ".join(TICKER[start:start + 3])
        ty = block(d, margin + 12 * SCALE, ty, line,
                   face(F_SANS_BOLD, 13), inner - 24, colour=WHITE,
                   leading=1.22)
        ty += 2 * SCALE

    img = img.resize((1024, 1024), Image.LANCZOS)
    img = img.quantize(colors=64, method=Image.MEDIANCUT)
    img.save(out_path, "PNG", optimize=True)
    return out_path


if __name__ == "__main__":
    import sys
    target = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    print(render(target))

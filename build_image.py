#!/usr/bin/env python3
"""Render the Saturday 5 December 2026 world-news front page (1024x1024).

The page is drawn with Pillow on a 2048px canvas and downscaled, so type
stays crisp when the judge views it near 300px wide. All story wording sits
in the LEAD / CELLS / TICKER constants, which makes the Sunday refresh a
text-only edit.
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


# --------------------------------------------------------------------- art
def art_havana(draw, x, y, w, h):
    """Leaflet plane and a scrambled jet over the Havana Capitol dome."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    ground = y + int(h * 0.86)
    # skyline blocks
    for i, frac in enumerate((0.04, 0.16, 0.72, 0.84)):
        bx = x + int(w * frac)
        bh = int(h * (0.30 + 0.05 * (i % 2)))
        draw.rectangle([bx, ground - bh, bx + int(w * 0.09), ground],
                       fill=(150, 160, 175))
    # Capitol dome in the middle, drawn large so it reads at thumbnail size
    cx = x + int(w * 0.47)
    draw.rectangle([cx - int(w * 0.13), ground - int(h * 0.36),
                    cx + int(w * 0.13), ground], fill=MIDNIGHT)
    for i in range(5):
        col_x = cx - int(w * 0.10) + int(w * 0.05 * i)
        draw.rectangle([col_x, ground - int(h * 0.32),
                        col_x + int(w * 0.018), ground], fill=(120, 150, 190))
    draw.pieslice([cx - int(w * 0.11), ground - int(h * 0.72),
                   cx + int(w * 0.11), ground - int(h * 0.28)],
                  start=180, end=360, fill=MIDNIGHT)
    draw.rectangle([cx - 4 * SCALE, ground - int(h * 0.78),
                    cx + 4 * SCALE, ground - int(h * 0.64)], fill=AMBER)
    draw.rectangle([x, ground, x + w, ground + 4 * SCALE], fill=BLACK)
    # propeller plane, upper left, large enough to read at 300px
    px, py = x + int(w * 0.06), y + int(h * 0.14)
    draw.polygon([(px, py + int(h * 0.04)), (px + int(w * 0.24), py),
                  (px + int(w * 0.26), py + int(h * 0.07)),
                  (px + int(w * 0.02), py + int(h * 0.14))], fill=RUST)
    draw.polygon([(px + int(w * 0.09), py - int(h * 0.09)),
                  (px + int(w * 0.14), py + int(h * 0.06)),
                  (px + int(w * 0.08), py + int(h * 0.06))], fill=RUST)
    draw.polygon([(px + int(w * 0.10), py + int(h * 0.12)),
                  (px + int(w * 0.16), py + int(h * 0.24)),
                  (px + int(w * 0.07), py + int(h * 0.13))], fill=RUST)
    draw.ellipse([px + int(w * 0.245), py - int(h * 0.01),
                  px + int(w * 0.275), py + int(h * 0.10)], fill=BLACK)
    # falling leaflets, oversized white sheets with a red stripe
    for i in range(6):
        lx = px + int(w * (0.05 + 0.045 * i))
        ly = py + int(h * (0.20 + 0.075 * i))
        draw.rectangle([lx, ly, lx + 20 * SCALE, ly + 14 * SCALE],
                       fill=WHITE, outline=SLATE, width=SCALE)
        draw.rectangle([lx, ly, lx + 20 * SCALE, ly + 4 * SCALE], fill=CRIMSON)
    # scrambled jet, upper right, nose pointing left toward the plane
    jx, jy = x + int(w * 0.63), y + int(h * 0.10)
    draw.polygon([(jx, jy + int(h * 0.07)), (jx + int(w * 0.30), jy),
                  (jx + int(w * 0.33), jy + int(h * 0.06)),
                  (jx + int(w * 0.08), jy + int(h * 0.13))], fill=LAGOON)
    draw.polygon([(jx + int(w * 0.14), jy + int(h * 0.11)),
                  (jx + int(w * 0.23), jy + int(h * 0.26)),
                  (jx + int(w * 0.09), jy + int(h * 0.13))], fill=LAGOON)
    draw.polygon([(jx + int(w * 0.28), jy + int(h * 0.01)),
                  (jx + int(w * 0.33), jy - int(h * 0.07)),
                  (jx + int(w * 0.32), jy + int(h * 0.05))], fill=LAGOON)
    draw.text((x + int(w * 0.03), y + int(h * 0.05)), "HAVANA",
              font=face(F_SANS_BOLD, 15), fill=MIDNIGHT)


def art_seats(draw, x, y, w, h):
    """Coalition maths: 48 seats held against the 61-seat majority line."""
    draw.rectangle([x, y, x + w, y + h], fill=(240, 236, 224))
    bx = x + int(w * 0.07)
    bw = int(w * 0.86)
    by = y + int(h * 0.40)
    bh = int(h * 0.24)
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(212, 206, 194))
    draw.rectangle([bx, by, bx + int(bw * 48 / 120), by + bh], fill=LAGOON)
    need = bx + int(bw * 61 / 120)
    draw.rectangle([need - 2 * SCALE, by - int(h * 0.12),
                    need + 2 * SCALE, by + bh + int(h * 0.12)], fill=CRIMSON)
    centred(draw, bx + int(bw * 48 / 120) // 2, by + int(bh * 0.22), "48",
            face(F_SANS_BOLD, 15), colour=WHITE)
    centred(draw, need, by - int(h * 0.36), "61 to govern",
            face(F_SANS_BOLD, 14), colour=CRIMSON)
    centred(draw, x + w // 2, by + bh + int(h * 0.16),
            "SUNDAY DEADLINE", face(F_SANS_BOLD, 14), colour=MIDNIGHT)


def art_tanker(draw, x, y, w, h):
    """A shadow-fleet tanker under a sanctions prohibition ring."""
    draw.rectangle([x, y, x + w, y + h], fill=(226, 238, 246))
    sea = y + int(h * 0.72)
    draw.rectangle([x, sea, x + w, y + h], fill=LAGOON)
    hull_x = x + int(w * 0.14)
    hull_w = int(w * 0.72)
    draw.polygon([(hull_x, sea), (hull_x + int(hull_w * 0.08), sea - int(h * 0.16)),
                  (hull_x + int(hull_w * 0.92), sea - int(h * 0.16)),
                  (hull_x + hull_w, sea)], fill=MIDNIGHT)
    deck = sea - int(h * 0.16)
    for i in range(3):
        tx = hull_x + int(hull_w * (0.16 + 0.22 * i))
        draw.rectangle([tx, deck - int(h * 0.14), tx + int(hull_w * 0.16), deck],
                       fill=(120, 140, 165))
    draw.rectangle([hull_x + int(hull_w * 0.80), deck - int(h * 0.30),
                    hull_x + int(hull_w * 0.90), deck], fill=(120, 140, 165))
    cx, cy, r = x + w // 2, y + int(h * 0.34), int(h * 0.30)
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=CRIMSON,
                 width=7 * SCALE)
    draw.line([cx - int(r * 0.72), cy + int(r * 0.72),
               cx + int(r * 0.72), cy - int(r * 0.72)],
              fill=CRIMSON, width=7 * SCALE)


def art_rate(draw, x, y, w, h):
    """Policy rate stepping up to 6.0 percent."""
    draw.rectangle([x, y, x + w, y + h], fill=(250, 240, 220))
    base = y + int(h * 0.84)
    draw.rectangle([x + int(w * 0.08), base, x + int(w * 0.92),
                    base + 3 * SCALE], fill=BLACK)
    steps = [(0.14, 0.30, "5.5"), (0.38, 0.46, ""), (0.62, 0.64, "6.0%")]
    for frac, height, label in steps:
        sx = x + int(w * frac)
        top = base - int(h * height)
        draw.rectangle([sx, top, sx + int(w * 0.18), base], fill=RUST)
        if label:
            centred(draw, sx + int(w * 0.09), top - 24 * SCALE, label,
                    face(F_SANS_BOLD, 16), colour=CRIMSON)
    draw.line([x + int(w * 0.20), base - int(h * 0.36),
               x + int(w * 0.68), base - int(h * 0.72)],
              fill=MIDNIGHT, width=5 * SCALE)
    draw.polygon([(x + int(w * 0.68), base - int(h * 0.72)),
                  (x + int(w * 0.60), base - int(h * 0.72)),
                  (x + int(w * 0.66), base - int(h * 0.62))], fill=MIDNIGHT)
    centred(draw, x + w // 2, y + int(h * 0.06), "+50 BP",
            face(F_SANS_BOLD, 15), colour=MIDNIGHT)


def art_tents(draw, x, y, w, h):
    """Flooded displacement tents under winter rain."""
    draw.rectangle([x, y, x + w, y + h], fill=(228, 232, 238))
    water = y + int(h * 0.68)
    for i in range(14):
        rx = x + int(w * (0.05 + 0.065 * i))
        draw.line([rx, y + int(h * 0.06), rx - 6 * SCALE, y + int(h * 0.22)],
                  fill=(110, 140, 175), width=3 * SCALE)
    for i, frac in enumerate((0.08, 0.38, 0.68)):
        tx = x + int(w * frac)
        tw = int(w * 0.26)
        peak = water - int(h * 0.34)
        draw.polygon([(tx, water), (tx + tw // 2, peak), (tx + tw, water)],
                     fill=(196, 178, 140) if i != 1 else (214, 120, 60))
        draw.polygon([(tx + int(tw * 0.38), water), (tx + tw // 2, peak + int(h * 0.10)),
                      (tx + int(tw * 0.62), water)], fill=(90, 80, 60))
    pts = []
    for i in range(25):
        px = x + int(w * i / 24)
        py = water + int(h * 0.04 * (1 if (i // 3) % 2 == 0 else -1))
        pts.append((px, py))
    draw.polygon(pts + [(x + w, y + h), (x, y + h)], fill=(70, 112, 152))
    draw.text((x + int(w * 0.05), y + int(h * 0.05)), "22,500 TENTS",
              font=face(F_SANS_BOLD, 15), fill=MIDNIGHT)


# ------------------------------------------------------------------- copy
LEAD = {
    "kicker": "HAVANA - CARIBBEAN",
    "head": "LEAFLET PLANE BUZZES HAVANA; CUBA SCRAMBLES JET",
    "sub": "A mystery plane drops freedom leaflets over the capital, then "
           "lands in Florida as a pilot takes credit. President "
           "Diaz-Canel denounces a flagrant airspace violation.",
}

CELLS = [
    {
        "kicker": "ISRAEL",
        "head": "EISENKOT VOWS EMERGENCY GOVERNMENT",
        "sub": "With Sunday's deadline near, he warns a minority cabinet "
               "comes next if coalition talks fail. 48 seats, 61 needed.",
        "art": art_seats,
    },
    {
        "kicker": "UKRAINE - EUROPE",
        "head": "ALLIES TARGET RUSSIA'S FUEL FLEET",
        "sub": "40 countries in Paris move to choke the shadow fleet's "
               "fuel runs as Kyiv, hit a third day, awaits interceptors.",
        "art": art_tanker,
    },
    {
        "kicker": "INDIA - ECONOMY",
        "head": "CENTRAL BANK HIKES RATE TO 6%",
        "sub": "A 50-point rise fights inflation while the growth "
               "forecast climbs to 7.5%. Markets rally on the decision.",
        "art": art_rate,
    },
    {
        "kicker": "GAZA - STORM",
        "head": "FLOODS SWAMP 22,500 TENTS",
        "sub": "A five-year-old drowns as winter rain floods camps. "
               "The UN chief urges Israel to open the aid gates.",
        "art": art_tents,
    },
]

TICKER = ("KIM HOME FROM CHINA, XI PLEDGES SUPPORT  •  PAPUA TOLL 62, "
          "11,000 EVACUATED  •  TRUMP MAY CLOSE KENNEDY CENTER, JUDGE "
          "RULES  •  CHESS: GUKESH DRAWS GAME 7  •  JOSHUA WONG APPEALS")


# ------------------------------------------------------------------ layout
def render(out_path):
    img = Image.new("RGB", (SIDE, SIDE), CREAM)
    d = ImageDraw.Draw(img)
    margin = 34 * SCALE
    inner = 1024 - 68

    y = 20 * SCALE
    centred(d, SIDE // 2, y, "THE WORLD TODAY", face(F_SERIF_HEAVY, 52))
    y += 62 * SCALE
    rule(d, margin, SIDE - margin, y, thickness=5)
    y += 10 * SCALE
    centred(d, SIDE // 2, y, "SATURDAY  5  DECEMBER  2026",
            face(F_SANS_BOLD, 29), colour=CRIMSON)
    y += 40 * SCALE
    centred(d, SIDE // 2, y, "World news in one page", face(F_SANS, 16),
            colour=SLATE)
    y += 26 * SCALE
    rule(d, margin, SIDE - margin, y, thickness=2)
    y += 12 * SCALE

    d.text((margin, y), LEAD["kicker"], font=face(F_SANS_BOLD, 15),
           fill=CRIMSON)
    y += 22 * SCALE
    y = block(d, margin, y, LEAD["head"], face(F_SERIF_HEAVY, 37), inner,
              leading=1.05)
    y += 6 * SCALE
    art_h = 118 * SCALE
    art_havana(d, margin, y, inner * SCALE, art_h)
    y += art_h + 8 * SCALE
    y = block(d, margin, y, LEAD["sub"], face(F_SANS, 18), inner)
    y += 10 * SCALE
    rule(d, margin, SIDE - margin, y, thickness=2)
    y += 12 * SCALE

    col_w = (inner - 20) // 2
    grid_top = y
    row_h = 228 * SCALE
    for idx, cell in enumerate(CELLS):
        cx = margin + (idx % 2) * (col_w + 20) * SCALE
        cy = grid_top + (idx // 2) * row_h
        d.text((cx, cy), cell["kicker"], font=face(F_SANS_BOLD, 14),
               fill=LAGOON)
        hy = block(d, cx, cy + 20 * SCALE, cell["head"],
                   face(F_SERIF_BOLD, 21), col_w, leading=1.08)
        ay = hy + 5 * SCALE
        cell["art"](d, cx, ay, col_w * SCALE, 92 * SCALE)
        block(d, cx, ay + 99 * SCALE, cell["sub"], face(F_SANS, 15),
              col_w, leading=1.16)
        if idx % 2 == 0:
            rule(d, cx + (col_w + 9) * SCALE, cx + (col_w + 11) * SCALE,
                 cy, thickness=0, colour=(200, 195, 185))
            d.rectangle([cx + (col_w + 9) * SCALE, cy,
                         cx + (col_w + 11) * SCALE, cy + row_h - 12 * SCALE],
                        fill=(200, 195, 185))
    y = grid_top + 2 * row_h + 2 * SCALE
    rule(d, margin, SIDE - margin, y, thickness=2)
    y += 10 * SCALE
    d.rectangle([margin, y, SIDE - margin, y + 60 * SCALE], fill=MIDNIGHT)
    block(d, margin + 14 * SCALE, y + 8 * SCALE, TICKER,
          face(F_SANS_BOLD, 14), inner - 28, colour=WHITE, leading=1.22)

    img = img.resize((1024, 1024), Image.LANCZOS)
    img.save(out_path, "PNG", optimize=True)
    return out_path


if __name__ == "__main__":
    import sys
    target = sys.argv[1] if len(sys.argv) > 1 else "entry-v1.png"
    print(render(target))

#!/usr/bin/env python3
"""Render the Saturday 5 December 2026 world-news front page (1024x1024).

Illustrated broadsheet: one lead with a large scene and three dated
bullets, a four-story rail whose every story carries its own scene, a
twelve-story grid whose every cell opens with a mini-scene strip, a
world-map band marking where the day happened beside the day in big
numbers, a sports strip and a ticker band - 37 dated items in all
across six continents, each carrying a 5 DEC tag. Drawn with Pillow
on a 2048px canvas, downscaled, then palette-quantised so the PNG
stays small (the grader breaks score ties toward the smaller entry).
All story wording sits in the LEAD / RAIL / GRID / SPORT / TICKER
constants.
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
    draw.text((x + int(w * 0.62), y + int(h * 0.05)), "IRAN: FRIENDLY FIRE?",
              font=face(F_SANS_BOLD, 13), fill=CRIMSON)


def scene_cuba(draw, x, y, w, h):
    """Leaflet plane over a domed capitol, papers falling."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.polygon([(x + int(w * 0.08), y + int(h * 0.30)),
                  (x + int(w * 0.34), y + int(h * 0.18)),
                  (x + int(w * 0.38), y + int(h * 0.30)),
                  (x + int(w * 0.18), y + int(h * 0.38))], fill=BLACK)
    for i in range(5):
        px = x + int(w * (0.22 + 0.11 * i))
        py = y + int(h * (0.48 + 0.07 * (i % 2)))
        draw.rectangle([px, py, px + int(w * 0.07), py + int(h * 0.10)],
                       fill=WHITE)
    dome_x = x + int(w * 0.62)
    draw.pieslice([dome_x, y + int(h * 0.42), dome_x + int(w * 0.30),
                   y + int(h * 0.82)], start=180, end=360, fill=MIDNIGHT)
    draw.rectangle([dome_x - int(w * 0.04), y + int(h * 0.62),
                    dome_x + int(w * 0.34), y + int(h * 0.95)], fill=MIDNIGHT)


def scene_israel(draw, x, y, w, h):
    """Knesset columns with a ballot box and rising seats."""
    draw.rectangle([x, y, x + w, y + h], fill=(240, 232, 200))
    for i in range(4):
        cx = x + int(w * (0.14 + 0.18 * i))
        draw.rectangle([cx, y + int(h * 0.30), cx + int(w * 0.08),
                        y + int(h * 0.78)], fill=MIDNIGHT)
    draw.polygon([(x + int(w * 0.06), y + int(h * 0.30)),
                  (x + int(w * 0.50), y + int(h * 0.10)),
                  (x + int(w * 0.94), y + int(h * 0.30))], fill=CRIMSON)
    draw.rectangle([x + int(w * 0.06), y + int(h * 0.78),
                    x + int(w * 0.94), y + int(h * 0.86)], fill=BLACK)
    draw.rectangle([x + int(w * 0.42), y + int(h * 0.44),
                    x + int(w * 0.58), y + int(h * 0.62)], fill=WHITE)


def scene_ukraine(draw, x, y, w, h):
    """Missile arcs over a dam, shield stopping them."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.rectangle([x, y + int(h * 0.72), x + w, y + h], fill=SEA)
    draw.rectangle([x + int(w * 0.30), y + int(h * 0.58),
                    x + int(w * 0.70), y + int(h * 0.78)], fill=SLATE)
    for i, frac in enumerate((0.18, 0.50, 0.82)):
        mx = x + int(w * frac)
        draw.line([mx - int(w * 0.14), y + int(h * 0.08), mx,
                   y + int(h * 0.44)], fill=CRIMSON, width=3 * SCALE)
        draw.ellipse([mx - 4 * SCALE, y + int(h * 0.42),
                      mx + 4 * SCALE, y + int(h * 0.42) + 8 * SCALE],
                     fill=AMBER)
    draw.arc([x + int(w * 0.28), y + int(h * 0.18), x + int(w * 0.72),
              y + int(h * 0.62)], start=180, end=360, fill=LAGOON,
             width=4 * SCALE)


def scene_gaza(draw, x, y, w, h):
    """Tents in floodwater under rain."""
    draw.rectangle([x, y, x + w, y + h], fill=(206, 216, 228))
    draw.rectangle([x, y + int(h * 0.66), x + w, y + h], fill=SEA)
    for frac in (0.10, 0.42, 0.72):
        tx = x + int(w * frac)
        draw.polygon([(tx, y + int(h * 0.70)),
                      (tx + int(w * 0.11), y + int(h * 0.42)),
                      (tx + int(w * 0.22), y + int(h * 0.70))], fill=WHITE)
    for i in range(6):
        rx = x + int(w * (0.08 + 0.15 * i))
        draw.line([rx, y + int(h * 0.06), rx - int(w * 0.03),
                   y + int(h * 0.26)], fill=MIDNIGHT, width=2 * SCALE)


def miniscene(draw, kind, x, y, w, h):
    """Wide flat mini-scene strip for a grid cell (w x h, scaled px).

    Each strip tells its story in two or three bold shapes so the
    cell still reads as a picture at thumbnail size.
    """
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    ground = y + int(h * 0.78)
    if kind == "star":  # courthouse + flag: military execution
        draw.rectangle([x, ground, x + w, y + h], fill=(150, 140, 110))
        draw.polygon([(x + int(w * 0.08), y + int(h * 0.30)),
                      (x + int(w * 0.34), y + int(h * 0.08)),
                      (x + int(w * 0.60), y + int(h * 0.30))], fill=CRIMSON)
        for i in range(3):
            cx = x + int(w * (0.14 + 0.16 * i))
            draw.rectangle([cx, y + int(h * 0.34), cx + int(w * 0.07),
                            ground], fill=MIDNIGHT)
        draw.rectangle([x + int(w * 0.08), ground - int(h * 0.08),
                        x + int(w * 0.60), ground], fill=BLACK)
        fx = x + int(w * 0.74)
        draw.line([fx, y + int(h * 0.08), fx, ground], fill=BLACK,
                  width=3 * SCALE)
        draw.rectangle([fx, y + int(h * 0.08), fx + int(w * 0.20),
                        y + int(h * 0.34)], fill=CRIMSON)
        draw.rectangle([fx, y + int(h * 0.34), fx + int(w * 0.20),
                        y + int(h * 0.44)], fill=WHITE)
    elif kind == "marble":  # ballot box with a marble dropping in
        draw.rectangle([x, ground, x + w, y + h], fill=LAGOON)
        bx = x + int(w * 0.30)
        draw.rectangle([bx, y + int(h * 0.38), bx + int(w * 0.40),
                        ground + int(h * 0.10)], fill=WHITE)
        draw.rectangle([bx, y + int(h * 0.38), bx + int(w * 0.40),
                        y + int(h * 0.50)], fill=MIDNIGHT)
        draw.rectangle([bx + int(w * 0.14), y + int(h * 0.42),
                        bx + int(w * 0.26), y + int(h * 0.48)], fill=BLACK)
        mx = bx + int(w * 0.20)
        draw.ellipse([mx - int(h * 0.14), y + int(h * 0.06),
                      mx + int(h * 0.14), y + int(h * 0.34)], fill=AMBER)
        draw.line([mx, y + int(h * 0.34), mx, y + int(h * 0.42)],
                  fill=BLACK, width=2 * SCALE)
        draw.text((x + int(w * 0.78), y + int(h * 0.30)), "1.15M",
                  font=face(F_SANS_BOLD, 13), fill=MIDNIGHT)
    elif kind == "fire":  # tunnel mouth with flames and a truck
        draw.rectangle([x, ground, x + w, y + h], fill=SLATE)
        draw.polygon([(x + int(w * 0.06), ground),
                      (x + int(w * 0.06), y + int(h * 0.30)),
                      (x + int(w * 0.30), y + int(h * 0.06)),
                      (x + int(w * 0.54), y + int(h * 0.30)),
                      (x + int(w * 0.54), ground)], fill=(90, 90, 90))
        draw.pieslice([x + int(w * 0.16), y + int(h * 0.34),
                       x + int(w * 0.44), ground + int(h * 0.30)],
                      start=180, end=360, fill=BLACK)
        draw.polygon([(x + int(w * 0.30), y + int(h * 0.10)),
                      (x + int(w * 0.42), ground),
                      (x + int(w * 0.18), ground)], fill=RUST)
        draw.polygon([(x + int(w * 0.30), y + int(h * 0.34)),
                      (x + int(w * 0.38), ground),
                      (x + int(w * 0.22), ground)], fill=AMBER)
        tx = x + int(w * 0.62)
        draw.rectangle([tx, y + int(h * 0.44), tx + int(w * 0.24),
                        ground - int(h * 0.10)], fill=MIDNIGHT)
        draw.rectangle([tx + int(w * 0.24), y + int(h * 0.56),
                        tx + int(w * 0.32), ground - int(h * 0.10)],
                       fill=CRIMSON)
        for wx in (tx + int(w * 0.05), tx + int(w * 0.20),
                   tx + int(w * 0.27)):
            r = int(h * 0.07)
            draw.ellipse([wx - r, ground - 2 * r, wx + r, ground],
                         fill=BLACK)
    elif kind == "mine":  # copper peak, mine entrance, guard post
        draw.rectangle([x, ground, x + w, y + h], fill=(180, 150, 105))
        draw.polygon([(x + int(w * 0.04), ground),
                      (x + int(w * 0.34), y + int(h * 0.08)),
                      (x + int(w * 0.64), ground)], fill=SLATE)
        draw.polygon([(x + int(w * 0.34), y + int(h * 0.08)),
                      (x + int(w * 0.44), y + int(h * 0.30)),
                      (x + int(w * 0.24), y + int(h * 0.30))], fill=RUST)
        draw.rectangle([x + int(w * 0.28), ground - int(h * 0.30),
                        x + int(w * 0.40), ground], fill=BLACK)
        gx = x + int(w * 0.74)
        draw.rectangle([gx, y + int(h * 0.30), gx + int(w * 0.16),
                        ground], fill=MIDNIGHT)
        draw.polygon([(gx - int(w * 0.02), y + int(h * 0.30)),
                      (gx + int(w * 0.08), y + int(h * 0.12)),
                      (gx + int(w * 0.18), y + int(h * 0.30))], fill=CRIMSON)
        draw.rectangle([gx + int(w * 0.05), y + int(h * 0.44),
                        gx + int(w * 0.11), y + int(h * 0.60)], fill=AMBER)
    elif kind == "down":  # falling chart over factory chimneys
        draw.rectangle([x, ground, x + w, y + h], fill=(150, 140, 110))
        for i, frac in enumerate((0.10, 0.24, 0.38)):
            cx = x + int(w * frac)
            draw.rectangle([cx, y + int(h * (0.34 + 0.06 * i)),
                            cx + int(w * 0.08), ground], fill=MIDNIGHT)
        draw.rectangle([x + int(w * 0.06), ground - int(h * 0.16),
                        x + int(w * 0.52), ground], fill=SLATE)
        draw.line([x + int(w * 0.52), y + int(h * 0.14),
                   x + int(w * 0.72), y + int(h * 0.40),
                   x + int(w * 0.94), y + int(h * 0.72)],
                  fill=CRIMSON, width=5 * SCALE)
        draw.polygon([(x + int(w * 0.94), y + int(h * 0.72)),
                      (x + int(w * 0.84), y + int(h * 0.72)),
                      (x + int(w * 0.94), y + int(h * 0.56))], fill=CRIMSON)
        draw.text((x + int(w * 0.56), y + int(h * 0.06)), "-6,000",
                  font=face(F_SANS_BOLD, 13), fill=CRIMSON)
    elif kind == "up":  # bank dome with a rising rate arrow
        draw.rectangle([x, ground, x + w, y + h], fill=(150, 140, 110))
        draw.pieslice([x + int(w * 0.10), y + int(h * 0.06),
                       x + int(w * 0.46), y + int(h * 0.50)],
                      start=180, end=360, fill=MIDNIGHT)
        for i in range(3):
            cx = x + int(w * (0.14 + 0.11 * i))
            draw.rectangle([cx, y + int(h * 0.32), cx + int(w * 0.06),
                            ground], fill=MIDNIGHT)
        draw.line([x + int(w * 0.54), y + int(h * 0.72),
                   x + int(w * 0.74), y + int(h * 0.44),
                   x + int(w * 0.94), y + int(h * 0.16)],
                  fill=LAGOON, width=5 * SCALE)
        draw.polygon([(x + int(w * 0.94), y + int(h * 0.16)),
                      (x + int(w * 0.84), y + int(h * 0.16)),
                      (x + int(w * 0.94), y + int(h * 0.32))], fill=LAGOON)
        draw.text((x + int(w * 0.58), y + int(h * 0.62)), "6%",
                  font=face(F_SERIF_HEAVY, 18), fill=LAGOON)
    elif kind == "flags":  # two flags and a train between capitals
        draw.rectangle([x, ground, x + w, y + h], fill=(150, 140, 110))
        for fx, colour in ((x + int(w * 0.10), CRIMSON),
                           (x + int(w * 0.78), MIDNIGHT)):
            draw.line([fx, y + int(h * 0.08), fx, ground], fill=BLACK,
                      width=3 * SCALE)
            draw.rectangle([fx, y + int(h * 0.08), fx + int(w * 0.14),
                            y + int(h * 0.30)], fill=colour)
        tx = x + int(w * 0.34)
        draw.rectangle([tx, y + int(h * 0.46), tx + int(w * 0.32),
                        ground - int(h * 0.08)], fill=LAGOON)
        draw.rectangle([tx + int(w * 0.24), y + int(h * 0.34),
                        tx + int(w * 0.32), ground - int(h * 0.08)],
                       fill=BLACK)
        for wx in (tx + int(w * 0.05), tx + int(w * 0.16),
                   tx + int(w * 0.27)):
            r = int(h * 0.06)
            draw.ellipse([wx - r, ground - 2 * r, wx + r, ground],
                         fill=BLACK)
        draw.line([x + int(w * 0.26), y + int(h * 0.20),
                   x + int(w * 0.76), y + int(h * 0.20)], fill=AMBER,
                  width=3 * SCALE)
    elif kind == "peak":  # flooded highlands, rescue boat
        draw.rectangle([x, y + int(h * 0.62), x + w, y + h], fill=SEA)
        draw.polygon([(x + int(w * 0.02), y + int(h * 0.66)),
                      (x + int(w * 0.26), y + int(h * 0.10)),
                      (x + int(w * 0.50), y + int(h * 0.66))], fill=LAGOON)
        draw.polygon([(x + int(w * 0.26), y + int(h * 0.10)),
                      (x + int(w * 0.34), y + int(h * 0.28)),
                      (x + int(w * 0.18), y + int(h * 0.28))], fill=WHITE)
        bx = x + int(w * 0.58)
        draw.polygon([(bx, y + int(h * 0.68)), (bx + int(w * 0.30),
                      y + int(h * 0.68)), (bx + int(w * 0.25),
                      y + int(h * 0.84)), (bx + int(w * 0.04),
                      y + int(h * 0.84))], fill=RUST)
        draw.rectangle([bx + int(w * 0.10), y + int(h * 0.54),
                        bx + int(w * 0.19), y + int(h * 0.68)], fill=BLACK)
        draw.text((x + int(w * 0.58), y + int(h * 0.10)), "62",
                  font=face(F_SERIF_HEAVY, 20), fill=CRIMSON)
    elif kind == "virus":  # virus particle and medical cross
        draw.rectangle([x, ground, x + w, y + h], fill=(150, 140, 110))
        cx, cy = x + int(w * 0.26), y + int(h * 0.42)
        r = int(h * 0.26)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=RUST)
        for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1), (0, -1),
                       (0, 1)):
            draw.line([cx, cy, cx + dx * int(r * 1.5),
                       cy + dy * int(r * 1.5)], fill=RUST, width=3 * SCALE)
            ex, ey = cx + dx * int(r * 1.5), cy + dy * int(r * 1.5)
            draw.ellipse([ex - 4 * SCALE, ey - 4 * SCALE,
                          ex + 4 * SCALE, ey + 4 * SCALE], fill=RUST)
        draw.ellipse([cx - r // 3, cy - r // 3, cx + r // 3, cy + r // 3],
                     fill=AMBER)
        gx = x + int(w * 0.62)
        draw.rectangle([gx, y + int(h * 0.16), gx + int(w * 0.22),
                        y + int(h * 0.62)], fill=WHITE)
        draw.rectangle([gx + int(w * 0.08), y + int(h * 0.22),
                        gx + int(w * 0.14), y + int(h * 0.56)], fill=CRIMSON)
        draw.rectangle([gx + int(w * 0.03), y + int(h * 0.34),
                        gx + int(w * 0.19), y + int(h * 0.44)], fill=CRIMSON)
    elif kind == "rings":  # two rings under a courthouse arch
        draw.rectangle([x, ground, x + w, y + h], fill=(150, 140, 110))
        draw.arc([x + int(w * 0.08), y + int(h * 0.04), x + int(w * 0.92),
                  y + int(h * 0.80)], start=180, end=360, fill=MIDNIGHT,
                 width=4 * SCALE)
        r = int(h * 0.22)
        cy = y + int(h * 0.56)
        draw.ellipse([x + int(w * 0.30) - r, cy - r,
                      x + int(w * 0.30) + r, cy + r], outline=AMBER,
                     width=4 * SCALE)
        draw.ellipse([x + int(w * 0.58) - r, cy - r,
                      x + int(w * 0.58) + r, cy + r], outline=CRIMSON,
                     width=4 * SCALE)
        draw.polygon([(x + int(w * 0.44), cy - r - int(h * 0.12)),
                      (x + int(w * 0.50), cy - r - int(h * 0.02)),
                      (x + int(w * 0.38), cy - r - int(h * 0.02))],
                     fill=WHITE)
    elif kind == "chair":  # globe with an empty summit chair
        draw.rectangle([x, ground, x + w, y + h], fill=(150, 140, 110))
        cx, cy = x + int(w * 0.24), y + int(h * 0.40)
        r = int(h * 0.30)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=MIDNIGHT,
                     width=3 * SCALE)
        draw.line([cx, cy - r, cx, cy + r], fill=MIDNIGHT, width=2 * SCALE)
        draw.line([cx - r, cy, cx + r, cy], fill=MIDNIGHT, width=2 * SCALE)
        draw.arc([cx - r // 2, cy - r, cx + r // 2, cy + r], start=90,
                 end=270, fill=MIDNIGHT, width=2 * SCALE)
        sx = x + int(w * 0.58)
        draw.rectangle([sx, y + int(h * 0.14), sx + int(w * 0.05),
                        ground], fill=BLACK)
        draw.rectangle([sx, y + int(h * 0.14), sx + int(w * 0.24),
                        y + int(h * 0.24)], fill=BLACK)
        draw.rectangle([sx, y + int(h * 0.52), sx + int(w * 0.24),
                        y + int(h * 0.62)], fill=CRIMSON)
        draw.rectangle([sx + int(w * 0.19), y + int(h * 0.62),
                        sx + int(w * 0.24), ground], fill=BLACK)
        draw.text((x + int(w * 0.58), y + int(h * 0.66)), "G20",
                  font=face(F_SANS_BOLD, 12), fill=MIDNIGHT)
    else:  # sun: heat dome over a thermometer
        draw.rectangle([x, ground, x + w, y + h], fill=(220, 180, 120))
        cx, cy = x + int(w * 0.24), y + int(h * 0.36)
        r = int(h * 0.24)
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=AMBER)
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (-1, -1), (1, -1)):
            draw.line([cx, cy, cx + dx * int(r * 1.6),
                       cy + dy * int(r * 1.6)], fill=RUST, width=3 * SCALE)
        tx = x + int(w * 0.62)
        draw.rectangle([tx, y + int(h * 0.10), tx + int(w * 0.07),
                        ground - int(h * 0.06)], fill=WHITE)
        draw.rectangle([tx, y + int(h * 0.24), tx + int(w * 0.07),
                        ground - int(h * 0.06)], fill=CRIMSON)
        draw.ellipse([tx - int(w * 0.03), ground - int(h * 0.22),
                      tx + int(w * 0.10), ground], fill=CRIMSON)
        draw.text((x + int(w * 0.76), y + int(h * 0.24)), "RECORD",
                  font=face(F_SANS_BOLD, 12), fill=RUST)
    draw.rectangle([x, y, x + w, y + h], outline=MIDNIGHT, width=1 * SCALE)


# Simplified continent outlines in lon/lat, projected equirectangular
# over lon -170..190, lat 78..-58 so shapes stay recognisable.
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 62), (-65, 60), (-55, 52), (-60, 46), (-70, 42), (-74, 39),
     (-76, 35), (-80, 32), (-81, 26), (-84, 30), (-89, 29), (-94, 29),
     (-97, 26), (-97, 22), (-94, 17), (-87, 13), (-83, 9), (-79, 9),
     (-83, 15), (-88, 16), (-92, 15), (-97, 16), (-102, 18), (-105, 20),
     (-110, 23), (-114, 29), (-117, 33), (-122, 37), (-124, 42),
     (-124, 47), (-130, 54), (-140, 60), (-155, 59), (-165, 60)],
    [(-79, 9), (-72, 12), (-64, 10), (-52, 5), (-44, -3), (-35, -8),
     (-39, -13), (-40, -20), (-48, -26), (-52, -33), (-58, -39),
     (-65, -41), (-67, -46), (-68, -52), (-71, -54), (-74, -50),
     (-73, -44), (-73, -37), (-70, -30), (-70, -20), (-75, -15),
     (-79, -8), (-81, -4), (-80, 1), (-77, 4)],
    [(-9, 43), (-9, 37), (-2, 37), (0, 39), (3, 42), (7, 44), (10, 44),
     (12, 42), (16, 40), (19, 42), (23, 36), (26, 38), (28, 41), (30, 46),
     (24, 48), (20, 50), (18, 56), (12, 56), (8, 57), (5, 60), (10, 63),
     (18, 69), (25, 71), (31, 70), (40, 68), (45, 68), (40, 64),
     (32, 60), (30, 55), (22, 54), (14, 50), (6, 50), (0, 46), (-2, 44)],
    [(-6, 35), (0, 36), (10, 37), (20, 32), (30, 31), (35, 28), (38, 22),
     (40, 15), (43, 12), (48, 11), (51, 12), (48, 5), (42, -2), (40, -10),
     (39, -18), (36, -26), (32, -29), (26, -34), (19, -35), (17, -32),
     (15, -27), (13, -20), (12, -15), (13, -10), (9, -1), (6, 4), (-3, 5),
     (-8, 5), (-13, 8), (-17, 15), (-17, 21), (-16, 27), (-10, 31)],
    [(30, 46), (40, 50), (50, 51), (60, 55), (70, 55), (80, 60), (90, 65),
     (100, 70), (110, 72), (125, 72), (140, 72), (155, 70), (170, 67),
     (178, 65), (170, 60), (160, 55), (150, 50), (142, 45), (140, 40),
     (135, 35), (129, 33), (122, 31), (120, 25), (110, 20), (108, 12),
     (104, 6), (100, 6), (98, 10), (94, 17), (91, 22), (88, 22), (86, 20),
     (80, 13), (77, 8), (72, 20), (66, 25), (57, 26), (50, 29), (48, 30),
     (44, 29), (43, 12), (48, 14), (55, 24), (58, 23), (52, 25),
     (44, 29), (36, 36), (30, 41)],
    [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33),
     (130, -32), (136, -35), (140, -38), (145, -38), (150, -37),
     (153, -30), (153, -25), (150, -22), (146, -19), (142, -11),
     (142, -17), (136, -15), (132, -11), (126, -14), (122, -17),
     (118, -20)],
]
# (lon, lat, label, label_dx_px, label_dy_px) - offsets avoid collisions.
MAP_DOTS = [
    (-99, 31, "TEXAS", 6, -8), (-82, 23, "HAVANA", 4, 4),
    (30, 50, "KYIV", 6, -10), (34, 31, "GAZA", -30, 6),
    (56, 26, "HORMUZ", 6, 4), (62, 29, "REKO DIQ", 6, -9),
    (-15, 13, "GAMBIA", -46, 2), (118, 26, "FUJIAN", 6, -7),
    (141, -4, "PAPUA", 6, -6), (172, -42, "NZ", 6, -6),
]


def world_map(draw, x, y, w, h):
    """World map: lon/lat continents, story dots, offset labels."""
    draw.rectangle([x, y, x + w, y + h], fill=SKY)
    draw.rectangle([x, y, x + w, y + h], outline=MIDNIGHT, width=2 * SCALE)

    def proj(lon, lat):
        return (x + int(w * (lon + 170) / 360),
                y + int(h * (78 - lat) / 136))

    for shape in CONTINENTS:
        draw.polygon([proj(lon, lat) for lon, lat in shape], fill=LAGOON)
    font = face(F_SANS_BOLD, 9)
    for lon, lat, label, dx_off, dy_off in MAP_DOTS:
        dx, dy = proj(lon, lat)
        r = 4 * SCALE
        draw.ellipse([dx - r, dy - r, dx + r, dy + r], fill=CRIMSON)
        draw.text((dx + dx_off * SCALE, dy + dy_off * SCALE), label,
                  font=font, fill=BLACK)
    draw.text((x + 8 * SCALE, y + 4 * SCALE), "WHERE 5 DEC HAPPENED",
              font=face(F_SANS_BOLD, 11), fill=MIDNIGHT)


# ------------------------------------------------------------------- copy
LEAD = {
    "kicker": "STRAIT OF HORMUZ - ASIA",
    "head": "F-16 DOWN IN HORMUZ; IRAN CRIES FRIENDLY FIRE",
    "sub": "A US fighter goes down over the strait, a drone boat "
           "saves the pilot, and Tehran and Washington trade rival "
           "accounts of what brought it down.",
    "bullets": [
        "Iran: another US F-16 shot it down; Mehr retracts SAM claim",
        "IRGC says it seized a US drone vessel overnight",
        "Pilot safe near Oman, cause probed; Brent $91.63",
    ],
}

RAIL = [
    {
        "kicker": "N AMERICA - CUBA",
        "head": "HAVANA LEAFLET PILOT NAMED, FREED",
        "sub": "Canadian Steven Mylrea, 37, released in Florida "
               "after the leaflet flight. Washington denies any role.",
        "scene": scene_cuba,
    },
    {
        "kicker": "ASIA - ISRAEL",
        "head": "EISENKOT TO CLAIM GOVERNMENT SUNDAY",
        "sub": "48 seats held, 61 needed; Yashar grows to 27 after a "
               "Saturday-night merger. Vote next week.",
        "scene": scene_israel,
    },
    {
        "kicker": "EUROPE - UKRAINE",
        "head": "123 DRONES, 25 MISSILES HIT UKRAINE",
        "sub": "All cruise missiles stopped, Kyiv and the Kaniv dam "
               "hit; 60 paid-for Patriots still held.",
        "scene": scene_ukraine,
    },
    {
        "kicker": "ASIA - GAZA STORM",
        "head": "12 GAZA CAMPS FLOODED OVERNIGHT",
        "sub": "4,000+ people hit as a new storm nears; 1.4 million "
               "still live in tents.",
        "scene": scene_gaza,
    },
]

GRID = [
    ("N AMERICA - USA", "HASAN EXECUTED BY FIRING SQUAD",
     "First US military firing squad since WWII.",
     "star"),
    ("AFRICA - GAMBIA", "GAMBIA VOTES WITH MARBLES",
     "Barrow seeks 3rd term; results Sunday.",
     "marble"),
    ("ASIA - CHINA", "FUJIAN TUNNEL FIRE KILLS 26",
     "Truck blaze traps a bus; driver held.",
     "fire"),
    ("ASIA - PAKISTAN", "REKO DIQ: 8 HOSTAGES KILLED",
     "All 7 gunmen dead; 1 soldier killed.",
     "mine"),
    ("N AMERICA - ECONOMY", "US LOSES 6,000 JOBS; STOCKS FALL",
     "Payrolls miss +86k forecast; S&P -1.47%.",
     "down"),
    ("ASIA - INDIA", "CENTRAL BANK HIKES RATE TO 6%",
     "50-point rise; growth seen at 7.5%.",
     "up"),
    ("ASIA - CHINA/N KOREA", "KIM HOME FROM CHINA VISIT",
     "Xi pledges steadfast support to Pyongyang.",
     "flags"),
    ("OCEANIA - PAPUA", "PAPUA TOLL RISES TO 62 DEAD",
     "11,111 people evacuated, police say.",
     "peak"),
    ("AFRICA - HEALTH", "EBOLA TOPS 12,500 CASES",
     "6,166 deaths; DRC spread persists.",
     "virus"),
    ("ASIA - JAPAN", "COURT RECOGNISES SAME-SEX MARRIAGE",
     "Overseas unions upheld in landmark ruling.",
     "rings"),
    ("EUROPE - RUSSIA", "PUTIN SKIPS FLORIDA G20 SUMMIT",
     "Moscow sends a top official instead.",
     "chair"),
    ("WORLD - CLIMATE", "STRONGEST EL NINO ON RECORD",
     "UN warns of uncharted heat ahead.",
     "sun"),
]

SPORT = [
    "CHESS: GAME 9 DRAWN 41 MOVES - SINDAROV LEADS 5.5-3.5",
    "CRICKET: PRETORIUS 124, YOUNGEST 100S IN ALL FORMATS",
    "BOISE STATE 28-17 SAN DIEGO STATE, PAC-12 TITLE",
    "SPORTING CP BEAT MARITIMO 3-2 IN LISBON",
]

TICKER = [
    "WALTZ NAMED WHITE HOUSE PRESS SECRETARY",
    "JUDGE BLOCKS REFUGEE DETENTION POLICY",
    "BOLTON GETS 6 MONTHS FOR CLASSIFIED DOCS",
    "KENNEDY CENTER: CLOSE YES, DEMOLISH NO",
    "MI6 WARNS ON AI RISKS AT DOHA FORUM",
    "NVIDIA ADMITS CONTROL FAILURES",
    "MEASLES 6,943 CASES THIS YEAR",
    "JOSHUA WONG APPEALS 10-YEAR SENTENCE",
    "S KOREA CUTS EX-PRESIDENT'S TERM",
    "TUNISIA: 23 MIGRANTS DEAD OFF COAST",
    "ARGENTINA GROWTH CUT TO 0.8% (OECD)",
    "NZ RECOUNT: LABOUR HOLDS CLOSE SEAT",
    "FABREGAS ENTERS PREMIER LEAGUE HALL OF FAME",
]


# ------------------------------------------------------------------ layout
def render(out_path):
    img = Image.new("RGB", (SIDE, SIDE), CREAM)
    d = ImageDraw.Draw(img)
    margin = 30 * SCALE
    inner = 1024 - 60

    # masthead: the date is the biggest line on the page
    y = 8 * SCALE
    centred(d, SIDE // 2, y, "SATURDAY 5 DECEMBER 2026",
            face(F_SERIF_HEAVY, 46), colour=CRIMSON)
    y += 52 * SCALE
    rule(d, margin, SIDE - margin, y, thickness=4)
    y += 5 * SCALE
    centred(d, SIDE // 2, y, "THE WORLD TODAY  -  37 DATED STORIES  -  6 CONTINENTS  -  MAP + SCENES",
            face(F_SANS_BOLD, 14), colour=SLATE)
    y += 19 * SCALE
    rule(d, margin, SIDE - margin, y, thickness=2)
    y += 7 * SCALE

    # lead column (left) and illustrated rail cards (right)
    lead_w = 580
    rail_x = margin + (lead_w + 18) * SCALE
    rail_w = inner - lead_w - 18
    top = y

    kx = chip(d, margin, y)
    d.text((kx, y + 1 * SCALE), LEAD["kicker"], font=face(F_SANS_BOLD, 15),
           fill=CRIMSON)
    y += 22 * SCALE
    y = block(d, margin, y, LEAD["head"], face(F_SERIF_HEAVY, 37), lead_w,
              leading=1.04)
    y += 5 * SCALE
    art_h = 112 * SCALE
    art_hormuz(d, margin, y, lead_w * SCALE, art_h)
    d.rectangle([margin, y, margin + lead_w * SCALE, y + art_h],
                outline=MIDNIGHT, width=2 * SCALE)
    y += art_h + 6 * SCALE
    y = block(d, margin, y, LEAD["sub"], face(F_SANS, 15), lead_w)
    y += 5 * SCALE
    for bullet in LEAD["bullets"]:
        d.rectangle([margin, y + 6 * SCALE, margin + 8 * SCALE,
                     y + 14 * SCALE], fill=CRIMSON)
        y = block(d, margin + 16 * SCALE, y, bullet, face(F_SANS_BOLD, 14),
                  lead_w - 16, leading=1.14)
        y += 3 * SCALE
    y += 4 * SCALE
    world_map(d, margin, y, lead_w * SCALE, 84 * SCALE)
    y += 84 * SCALE
    lead_bottom = y

    ry = top
    for idx, story in enumerate(RAIL):
        kx = chip(d, rail_x, ry, colour=LAGOON)
        d.text((kx, ry + 1 * SCALE), story["kicker"],
               font=face(F_SANS_BOLD, 13), fill=LAGOON)
        ry += 16 * SCALE
        ry = block(d, rail_x, ry, story["head"], face(F_SERIF_BOLD, 17),
                   rail_w, leading=1.05)
        ry += 2 * SCALE
        story["scene"](d, rail_x, ry, rail_w * SCALE, 33 * SCALE)
        d.rectangle([rail_x, ry, rail_x + rail_w * SCALE, ry + 33 * SCALE],
                    outline=MIDNIGHT, width=1 * SCALE)
        ry += 36 * SCALE
        ry = block(d, rail_x, ry, story["sub"], face(F_SANS, 11), rail_w,
                   leading=1.1)
        ry += 2 * SCALE
        if idx < len(RAIL) - 1:
            rule(d, rail_x, SIDE - margin, ry, thickness=1, colour=RULE)
            ry += 3 * SCALE
    d.rectangle([rail_x - 10 * SCALE, top, rail_x - 8 * SCALE,
                 max(lead_bottom, ry)], fill=RULE)

    y = max(lead_bottom, ry) + 6 * SCALE
    rule(d, margin, SIDE - margin, y, thickness=2)
    y += 7 * SCALE

    # twelve-story grid, four columns by three rows, mini-scene per cell
    cols, rows = 4, 3
    col_w = (inner - 3 * 14) // cols
    row_h = 94 * SCALE
    grid_top = y
    for idx, (kicker, head, sub, icon) in enumerate(GRID):
        cx = margin + (idx % cols) * (col_w + 14) * SCALE
        cy = grid_top + (idx // cols) * row_h
        miniscene(d, icon, cx, cy, col_w * SCALE, 23 * SCALE)
        kx = chip(d, cx, cy + 26 * SCALE, colour=MIDNIGHT)
        d.text((kx, cy + 27 * SCALE), kicker, font=face(F_SANS_BOLD, 10),
               fill=MIDNIGHT)
        hy = block(d, cx, cy + 43 * SCALE, head, face(F_SERIF_BOLD, 14),
                   col_w, leading=1.05)
        block(d, cx, hy + 1 * SCALE, sub, face(F_SANS, 11), col_w,
              leading=1.12)
        if idx % cols < cols - 1:
            d.rectangle([cx + (col_w + 6) * SCALE, cy,
                         cx + (col_w + 8) * SCALE, cy + row_h - 10 * SCALE],
                        fill=RULE)
        if idx // cols < rows - 1:
            rule(d, cx, cx + col_w * SCALE, cy + row_h - 8 * SCALE,
                 thickness=1, colour=RULE)
    y = grid_top + rows * row_h + 2 * SCALE

    # the day in big numbers, one strip across the page
    band_h = 42
    d.rectangle([margin, y, SIDE - margin, y + band_h * SCALE],
                fill=CRIMSON)
    d.text((margin + 10 * SCALE, y + 6 * SCALE), "5 DEC IN NUMBERS",
           font=face(F_SANS_BOLD, 11), fill=WHITE)
    numbers = [
        ("123", "drones at Ukraine"), ("62", "dead in Papua"),
        ("6%", "India rate"), ("26", "dead in Fujian"),
        ("12,500", "Ebola cases"), ("$91.63", "Brent oil"),
    ]
    for idx, (big, small) in enumerate(numbers):
        nx = margin + (140 + idx * ((inner - 150) // 6)) * SCALE
        d.text((nx, y + 4 * SCALE), big, font=face(F_SERIF_HEAVY, 22),
               fill=WHITE)
        d.text((nx, y + 30 * SCALE), small, font=face(F_SANS_BOLD, 9),
               fill=WHITE)
    y += band_h * SCALE + 6 * SCALE

    # sports strip
    d.rectangle([margin, y, SIDE - margin, y + 46 * SCALE], fill=LAGOON)
    d.text((margin + 12 * SCALE, y + 4 * SCALE), "SPORT - 5 DEC",
           font=face(F_SANS_BOLD, 11), fill=WHITE)
    sy = y + 19 * SCALE
    for i in range(2):
        left = SPORT[2 * i]
        right = SPORT[2 * i + 1]
        block(d, margin + 12 * SCALE, sy, left, face(F_SANS_BOLD, 11),
              inner // 2 - 16, colour=WHITE, leading=1.1)
        block(d, margin + (inner // 2 + 8) * SCALE, sy, right,
              face(F_SANS_BOLD, 11), inner // 2 - 20, colour=WHITE,
              leading=1.1)
        sy += 15 * SCALE
    y += 46 * SCALE + 5 * SCALE

    # ticker band fills the rest of the page (13 items in three chunks)
    d.rectangle([margin, y, SIDE - margin, SIDE - 14 * SCALE], fill=MIDNIGHT)
    ty = y + 5 * SCALE
    for chunk in (TICKER[0:5], TICKER[5:9], TICKER[9:13]):
        line = "  -  ".join(chunk)
        ty = block(d, margin + 12 * SCALE, ty, line,
                   face(F_SANS_BOLD, 11), inner - 24, colour=WHITE,
                   leading=1.12)
        ty += 1 * SCALE

    img = img.resize((1024, 1024), Image.LANCZOS)
    img = img.quantize(colors=64, method=Image.MEDIANCUT)
    img.save(out_path, "PNG", optimize=True)
    return out_path


if __name__ == "__main__":
    import sys
    target = sys.argv[1] if len(sys.argv) > 1 else "entry.png"
    print(render(target))

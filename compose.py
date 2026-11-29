#!/usr/bin/env python3
"""Draw the front page of THE WORLD TODAY for Saturday 28 November 2026.

Everything is drawn in code with PIL: no external images, no photographs,
no copied artwork. Every headline and fact was verified against Reuters,
AP, Al Jazeera, IRNA, ABC and other wires reporting 28 November 2026.
"""
import math

from PIL import Image, ImageDraw, ImageFont

PAGE_W, PAGE_H = 1024, 1024
PAPER = (248, 243, 232)
INK = (18, 18, 18)
DARKGREY = (58, 56, 50)
MIDGREY = (96, 92, 84)
ACCENT = (146, 24, 24)
NIGHT = (16, 42, 66)
NIGHT_DEEP = (9, 28, 46)
DUSK = (238, 190, 128)
DUSK_LOW = (247, 224, 178)
FLAME = (232, 116, 42)
FLAME_HOT = (250, 208, 92)
HULL = (30, 30, 34)

FONT_DIR = "/usr/share/fonts/truetype/dejavu/"
SERIF_BOLD = FONT_DIR + "DejaVuSerif-Bold.ttf"
SERIF_PLAIN = FONT_DIR + "DejaVuSerif.ttf"
SANS_PLAIN = FONT_DIR + "DejaVuSans.ttf"
SANS_BOLD = FONT_DIR + "DejaVuSans-Bold.ttf"


def load(path, size):
    return ImageFont.truetype(path, size)


def fit_lines(draw, text, fnt, max_w):
    """Greedy wrap of `text` into lines no wider than max_w."""
    out = []
    for chunk in text.split("\n"):
        words = chunk.split()
        if not words:
            out.append("")
            continue
        line = words[0]
        for word in words[1:]:
            trial = line + " " + word
            if draw.textlength(trial, font=fnt) <= max_w:
                line = trial
            else:
                out.append(line)
                line = word
        out.append(line)
    return out


def para(draw, x, y, text, fnt, max_w, step, colour=INK, centre=False):
    """Draw wrapped paragraph; return y below the last line."""
    for line in fit_lines(draw, text, fnt, max_w):
        lx = x + (max_w - draw.textlength(line, font=fnt)) / 2 if centre else x
        draw.text((lx, y), line, font=fnt, fill=colour)
        y += step
    return y


def hrule(draw, x, y, w, thick=2, colour=DARKGREY):
    draw.rectangle([x, y, x + w, y + thick], fill=colour)
    return y + thick


def strait_scene(draw, x, y, w, h):
    """Dusk in the strait: two tankers, one burning, mines in the water."""
    # sky bands
    draw.rectangle([x, y, x + w, y + h * 0.30], fill=DUSK)
    draw.rectangle([x, y + h * 0.30, x + w, y + h * 0.48], fill=DUSK_LOW)
    # low sun
    sx, sy, sr = x + w * 0.84, y + h * 0.26, 22
    draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=(224, 118, 48))
    # rocky headland on the left (Khasab side)
    draw.polygon(
        [
            (x, y + h * 0.48),
            (x + w * 0.16, y + h * 0.30),
            (x + w * 0.24, y + h * 0.48),
        ],
        fill=(72, 66, 58),
    )
    draw.polygon(
        [
            (x + w * 0.14, y + h * 0.48),
            (x + w * 0.30, y + h * 0.40),
            (x + w * 0.38, y + h * 0.48),
        ],
        fill=(92, 86, 76),
    )
    # sea
    draw.rectangle([x, y + h * 0.48, x + w, y + h], fill=NIGHT)
    draw.rectangle([x, y + h * 0.48, x + w, y + h * 0.52], fill=NIGHT_DEEP)
    # wave marks
    for frac in (0.60, 0.72, 0.86, 0.96):
        wy = y + h * frac
        for k in range(7):
            ax = x + 18 + k * (w - 60) / 7
            draw.arc([ax, wy - 5, ax + 36, wy + 5], 195, 345,
                     fill=(110, 168, 190), width=3)
    # far tanker, upright, small
    fx0, fy0 = x + w * 0.62, y + h * 0.56
    draw.rectangle([fx0, fy0, fx0 + 150, fy0 + 16], fill=(44, 44, 48))
    draw.rectangle([fx0 + 96, fy0 - 18, fx0 + 128, fy0], fill=(226, 222, 212))
    draw.rectangle([fx0 + 96, fy0 - 18, fx0 + 128, fy0 - 12], fill=ACCENT)
    # near tanker, listing, on fire at the bow
    hx0, hy0 = x + w * 0.08, y + h * 0.60
    hx1 = x + w * 0.52
    draw.polygon(
        [(hx0, hy0), (hx1, hy0 + 6), (hx1 - 30, hy0 + 36),
         (hx0 + 46, hy0 + 32)],
        fill=HULL,
    )
    draw.rectangle([hx0, hy0 - 5, hx1, hy0 + 2], fill=ACCENT)
    bx0 = hx0 + (hx1 - hx0) * 0.58
    draw.rectangle([bx0, hy0 - 34, bx0 + 62, hy0 - 5], fill=(226, 222, 212))
    draw.rectangle([bx0 + 6, hy0 - 28, bx0 + 56, hy0 - 20], fill=NIGHT)
    draw.rectangle([bx0 + 6, hy0 - 16, bx0 + 56, hy0 - 10], fill=NIGHT)
    # flames at the bow
    bx = hx0 + 30
    draw.polygon([(bx - 16, hy0 - 4), (bx - 4, hy0 - 46), (bx + 12, hy0 - 4)],
                 fill=FLAME)
    draw.polygon([(bx - 6, hy0 - 4), (bx + 2, hy0 - 30), (bx + 14, hy0 - 4)],
                 fill=FLAME_HOT)
    # smoke curling up
    smx, smy = bx + 4, hy0 - 48
    for dx, dy, rr in [(0, 0, 8), (9, -10, 9), (2, -18, 8)]:
        draw.ellipse([smx + dx - rr, smy + dy - rr, smx + dx + rr,
                      smy + dy + rr], fill=(70, 68, 66))
    # a naval mine drifting ahead of the burning ship
    mx, my, mr = x + w * 0.72, y + h * 0.82, 15
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        x1 = mx + (mr - 2) * math.cos(a)
        y1 = my + (mr - 2) * math.sin(a)
        x2 = mx + (mr + 10) * math.cos(a)
        y2 = my + (mr + 10) * math.sin(a)
        draw.line([x1, y1, x2, y2], fill=(14, 14, 14), width=4)
    draw.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=(14, 14, 14))
    draw.ellipse([mx - 6, my - 6, mx + 6, my + 6], fill=(110, 110, 110))
    # second mine, smaller, near the far tanker
    mx2, my2, mr2 = x + w * 0.88, y + h * 0.66, 10
    for ang in range(0, 360, 45):
        a = math.radians(ang)
        x1 = mx2 + (mr2 - 2) * math.cos(a)
        y1 = my2 + (mr2 - 2) * math.sin(a)
        x2 = mx2 + (mr2 + 8) * math.cos(a)
        y2 = my2 + (mr2 + 8) * math.sin(a)
        draw.line([x1, y1, x2, y2], fill=(14, 14, 14), width=3)
    draw.ellipse([mx2 - mr2, my2 - mr2, mx2 + mr2, my2 + mr2],
                 fill=(14, 14, 14))
    # gulls
    for gx, gy in [(0.42, 0.14), (0.50, 0.09), (0.56, 0.17)]:
        px = x + w * gx
        py = y + h * gy
        draw.arc([px - 11, py - 5, px, py + 5], 300, 360, fill=DARKGREY,
                 width=3)
        draw.arc([px, py - 5, px + 11, py + 5], 180, 240, fill=DARKGREY,
                 width=3)


def build_page():
    img = Image.new("RGB", (PAGE_W, PAGE_H), PAPER)
    d = ImageDraw.Draw(img)
    margin = 36
    content_w = PAGE_W - 2 * margin
    y = 22

    # ---- masthead ----
    mast_f = load(SERIF_BOLD, 66)
    mast = "THE WORLD TODAY"
    d.text(((PAGE_W - d.textlength(mast, font=mast_f)) / 2, y), mast,
           font=mast_f, fill=INK)
    y += 78
    y = hrule(d, margin, y, content_w, 5)
    y += 6
    date_f = load(SANS_BOLD, 24)
    tag_f = load(SANS_PLAIN, 21)
    d.text((margin, y), "SATURDAY, 28 NOVEMBER 2026", font=date_f, fill=ACCENT)
    tag = "WORLD EDITION  •  ONE DAY, ONE PAGE"
    d.text((PAGE_W - margin - d.textlength(tag, font=tag_f), y + 2), tag,
           font=tag_f, fill=MIDGREY)
    y += 30
    y = hrule(d, margin, y, content_w, 2)
    y += 8

    # ---- lead picture ----
    pic_h = 128
    strait_scene(d, margin, y, content_w, pic_h)
    y += pic_h + 6
    cap_f = load(SANS_PLAIN, 18)
    y = para(d, margin, y,
             "A tanker burns after striking a mine in the Strait of Hormuz. "
             "Illustration drawn for this page.",
             cap_f, content_w, 22, colour=MIDGREY)
    y += 4
    y = hrule(d, margin, y, content_w, 2)
    y += 8

    # ---- lead story ----
    lead_f = load(SERIF_BOLD, 38)
    y = para(d, margin, y, "MORE TANKERS HIT MINES IN STRAIT OF HORMUZ",
             lead_f, content_w, 41)
    y += 2
    deck_f = load(SERIF_PLAIN, 23)
    y = para(d, margin, y,
             "Iran says two ships struck mines near Khasab; US disables a "
             "vessel breaching its blockade; Houthi missile at Riyadh shot down",
             deck_f, content_w, 27, colour=(42, 42, 42))
    y += 4
    body_f = load(SERIF_PLAIN, 21)
    y = para(d, margin, y,
             "Two oil tankers exploded and caught fire after striking naval "
             "mines in the Strait of Hormuz, Iran's Revolutionary Guard said "
             "early on Saturday \u2014 one near Oman's Khasab port, the other "
             "east of the strait. Brent crude eased to about $91 a barrel. "
             "The US military said it disabled a ship trying to breach its "
             "blockade of Iranian ports, and Saudi defences stopped a "
             "Houthi cruise missile aimed at Riyadh.",
             body_f, content_w, 24)
    y += 6
    y = hrule(d, margin, y, content_w, 2)
    y += 8

    # ---- three stories in a row ----
    col_w = (content_w - 48) // 3
    gap = 24
    head_f = load(SERIF_BOLD, 23)
    small_f = load(SERIF_PLAIN, 17)
    stories = [
        ("ZELENSKYY FAULTS TRUMP'S 'FRIENDSHIP'",
         "Kyiv's leader questions the US stance as Russia claims 1,246 "
         "drones downed overnight; Ukraine offers a Black Sea ceasefire."),
        ("VICTORIA SWEEPS LABOR OUT AFTER 12 YEARS",
         "Australia's conservatives win a landslide; Jess Wilson to be the "
         "state's first elected woman premier."),
        ("TAIWAN VOTES AS CHINA SENDS WARPLANES",
         "Local elections across 22 cities and counties; voters back "
         "dropping the nuclear-free policy."),
    ]
    top = y
    lowest = top
    for i, (head, body) in enumerate(stories):
        xx = margin + i * (col_w + gap)
        yy = para(d, xx, top, head, head_f, col_w, 26)
        yy = para(d, xx, yy + 3, body, small_f, col_w, 20)
        lowest = max(lowest, yy)
    y = lowest + 6
    y = hrule(d, margin, y, content_w, 2)
    y += 6

    # ---- also today: six short items, two rows of three ----
    d.text((margin, y), "ALSO TODAY", font=load(SANS_BOLD, 21), fill=ACCENT)
    y += 24
    item_h = load(SANS_BOLD, 17)
    item_b = load(SERIF_PLAIN, 16)
    items = [
        ("School blast kills 7 in Afghanistan",
         "Explosion at a depot beside a school in Kunar; about 100 hurt."),
        ("Cult leader guilty of 123 deaths",
         "Kenya court convicts Paul Mackenzie over the Shakahola cult."),
        ("Two MSF staff killed in Gaza",
         "Israeli strike outside a Gaza City clinic; charity's toll now 17."),
        ("Peru helicopter crash kills 8",
         "Air force helicopter down in the VRAEM valley on a rescue mission."),
        ("Germany passes record budget",
         "Bundestag approves \u20ac556bn for 2027, with \u20ac210bn in new "
         "borrowing."),
        ("400,000 still without power in US",
         "Thanksgiving storm outages linger; flights cancelled in the east."),
    ]
    row_y = y
    for row in range(2):
        row_bottom = row_y
        for col in range(3):
            title, body = items[row * 3 + col]
            xx = margin + col * (col_w + gap)
            yy = para(d, xx, row_y, title, item_h, col_w, 19)
            yy = para(d, xx, yy + 2, body, item_b, col_w, 18,
                      colour=(42, 42, 42))
            row_bottom = max(row_bottom, yy)
        row_y = row_bottom + 4
    y = row_y + 4
    y = hrule(d, margin, y, content_w, 2)
    y += 6

    # ---- footer ----
    foot_f = load(SANS_PLAIN, 17)
    foot = ("Sources: Reuters  •  AP  •  Al Jazeera  •  IRNA  •  ABC   —   "
            "All events of Saturday 28 November 2026")
    d.text(((PAGE_W - d.textlength(foot, font=foot_f)) / 2, y), foot,
           font=foot_f, fill=MIDGREY)
    y += 20
    foot2_f = load(SANS_BOLD, 16)
    foot2 = "THE WORLD TODAY — THE DAY'S NEWS IN ONE IMAGE"
    d.text(((PAGE_W - d.textlength(foot2, font=foot2_f)) / 2, y), foot2,
           font=foot2_f, fill=ACCENT)

    assert y + 28 <= PAGE_H, f"layout overflow: footer ends at {y}"
    img.save("entry.png", optimize=True)
    print("saved entry.png", img.size, "footer ends at y =", y)


if __name__ == "__main__":
    build_page()

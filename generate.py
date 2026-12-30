#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Generates the konversacio brand kit: master SVGs, PNG exports, favicon.ico and the website's head icons.

The mark is an @ that is a speech bubble, with the k of the wordmark in place of the a: the k's leg, half in the accent,
runs into the ring, and the ring ends in the bubble's tail. Read the other way it is an arrow that comes around in a
curve and arrives at a line. The wordmark is Rubik Bold (fonts/, OFL) as outlines, so it needs no font where it is
shown; its "io" is the accent.

Needs rsvg-convert and uharfbuzz. Run from anywhere:
    nix shell --impure --expr 'with import (builtins.getFlake "nixpkgs") {}; [ librsvg (python3.withPackages (p: [ p.uharfbuzz ])) ]' \\
      -c python3 generate.py
Edit this file, not the exports.
"""
import os

import uharfbuzz as hb

from brandkit import export, svg

HERE = os.path.dirname(os.path.abspath(__file__))
NAME = "konversacio"
TAGLINE = "One address for every conversation"

NIGHT = "#0D1117"         # near-black – backgrounds
PAPER = "#E6EDF3"         # text and strokes on dark
INK = "#14202B"             # text and strokes on light
ACCENT = "#FFA3C7"       # rosé – the one accent, on dark
ACCENT_DARK = "#B23A73"  # the accent on light backgrounds
STEEL = "#5B7083"           # rules, secondary
REED = "#8B949E"            # muted text
GRID = "#1C232B"           # faint grid on dark
MONO = "ui-monospace, 'SF Mono', Menlo, 'DejaVu Sans Mono', Consolas, monospace"

DARK = dict(face=PAPER, accent=ACCENT, bg=NIGHT)
LIGHT = dict(face=INK, accent=ACCENT_DARK, bg="#FFFFFF")

# --- mark (drawn in a 100×100 box) -----------------------------------------------------------------------------------

MARK_BOX = "-1 4 100 100"   # the mark is drawn from (7,4) to (91,104), the tip of its tail included
# The k is the glyph of Rubik Bold, in the font's units; ACROSS and ALONG are the directions of its leg, whose middle
# runs at a distance of 384.8 from the origin.
ACROSS, ALONG = (.7721, .6357), (.6357, -.7721)
K_SCALE, K_LEFT, K_BASE = .0635, 32, 67.5   # the k in the mark's box: scale, left edge of its stem, baseline
CUT = 125                                    # where the leg changes from the accent to the ring


def mark(p=DARK, width=9):
    """Stem and arm are the font's outline; the leg narrows to the ring's width up to the cut and goes on as the ring."""
    def pt(x, y):
        return f"{K_LEFT + (x - 84) * K_SCALE:.2f},{K_BASE - y * K_SCALE:.2f}"

    def leg(t, side):   # a point on the leg: t along it, side −1, 0 or 1 for its edges and its middle
        return pt(*(384.8 * ACROSS[i] + t * ALONG[i] + side * width / 2 / K_SCALE * ACROSS[i] for i in (0, 1)))

    def q(*v):
        return "Q" + " ".join(pt(v[i], v[i + 1]) for i in range(0, len(v), 2))

    def l(x, y):
        return "L" + pt(x, y)

    x, y = map(float, leg(CUT, 0).split(","))
    line = (f"M{leg(CUT - 40, 0)} L{x},{y} C{x + 4.1:.2f},{y + 5:.2f} {x + 9:.2f},64.5 66,64.5 C78,64.5 86,57 86,46 "
            "A37,37 0 1 0 49,83 H60 L80,95 V76")
    k = " ".join(["M" + pt(84, 0), q(73, 0, 66, 7), q(59, 14, 59, 25), l(59, 685), q(59, 696, 66, 703), q(73, 710, 84, 710),
                  l(200, 710), q(210, 710, 217.5, 703), q(225, 696, 225, 685), l(225, 350), l(364, 503), q(370, 509, 376.5, 514.5),
                  q(383, 520, 397, 520), l(531, 520), q(540, 520, 546.5, 513.5), q(553, 507, 553, 498), q(553, 488, 545, 481),
                  l(365, 287), "L" + leg(CUT, 1), "L" + leg(CUT, -1), l(225, 207), l(225, 25), q(225, 14, 217.5, 7), q(210, 0, 200, 0), "Z"])
    return (f'<path d="{line}" fill="none" stroke="{p["face"]}" stroke-width="{width}" stroke-linejoin="miter"/>'
            f'<path d="{k}" fill="{p["accent"]}"/>')


def flat_mark(color):
    return mark(dict(face=color, accent=color))


def small_mark(p=DARK):
    """16–48 px: heavier lines."""
    return mark(p, 10)


def placed(body, cx, cy, width, box=100):
    k = width / box
    return f'<g transform="translate({cx} {cy}) scale({k:.4f}) translate(-49 -54)">{body}</g>'


def icon(rounded=True, small=False):
    r = 160 if rounded else 0
    body = small_mark() if small else mark()
    return svg("0 0 1024 1024", f'<rect width="1024" height="1024" rx="{r}" fill="{NIGHT}"/>'
               + placed(body, 512, 512, 800 if small else 720))


# --- wordmark (Rubik Bold as outlines) ----------------------------------------------------------------------

SIZE = 92
FONT = os.path.join(HERE, "fonts", "Rubik-Bold.ttf")


def glyphs():
    """The outlines of the name, shaped with kerning: a path and an x position each, the width, and the scale."""
    font = hb.Font(hb.Face(hb.Blob.from_file_path(FONT)))
    buf = hb.Buffer()
    buf.add_str(NAME)
    buf.guess_segment_properties()
    hb.shape(font, buf, {"kern": True, "liga": False})
    out, x = [], 0
    for info, pos in zip(buf.glyph_infos, buf.glyph_positions):
        d = []
        draw = hb.DrawFuncs()
        draw.set_move_to_func(lambda x, y, d: d.append(f"M{x:g},{y:g}"))
        draw.set_line_to_func(lambda x, y, d: d.append(f"L{x:g},{y:g}"))
        draw.set_quadratic_to_func(lambda a, b, x, y, d: d.append(f"Q{a:g},{b:g} {x:g},{y:g}"))
        draw.set_cubic_to_func(lambda a, b, c, e, x, y, d: d.append(f"C{a:g},{b:g} {c:g},{e:g} {x:g},{y:g}"))
        draw.set_close_path_func(lambda d: d.append("Z"))
        font.draw_glyph(info.codepoint, draw, d)
        out.append((" ".join(d), x + pos.x_offset))
        x += pos.x_advance
    return out, x, SIZE / font.face.upem


def wordmark_body(p=DARK):
    """The name, its "io" in the accent. Returns the body and its width; the baseline is at y = 80."""
    paths, width, k = glyphs()
    body = "".join(f'<path transform="translate({x * k:.2f} 80) scale({k:.5f} {-k:.5f})" d="{d}" '
                   f'fill="{p["accent"] if i >= len(paths) - 2 else p["face"]}"/>' for i, (d, x) in enumerate(paths))
    return body, width * k


def wordmark(p=DARK):
    body, width = wordmark_body(p)
    return svg(f"-8 10 {width + 16:.0f} 90", body)


def lockup(p=DARK):
    body, width = wordmark_body(p)
    return svg(f"-4 2 {width + 134:.0f} 106", placed(mark(p), 50, 55, 92) + f'<g transform="translate(122 0)">{body}</g>')


def social():
    """1280×640: GitHub social preview, link previews ."""
    body, _ = wordmark_body(DARK)
    grid = "".join(f'<line x1="{x}" y1="0" x2="{x}" y2="640" stroke="{GRID}"/>' for x in range(0, 1281, 64)) + \
           "".join(f'<line x1="0" y1="{y}" x2="1280" y2="{y}" stroke="{GRID}"/>' for y in range(0, 641, 64))
    return svg("0 0 1280 640", f'<rect width="1280" height="640" fill="{NIGHT}"/>{grid}'
               + placed(mark(), 260, 320, 300) +
               f'<g transform="translate(478 210) scale(1.25)">{body}</g>'
               f'<text x="480" y="420" font-family="{MONO}" font-size="28" fill="{PAPER}">{TAGLINE}</text>'
               f'<text x="480" y="466" font-family="{MONO}" font-size="24" fill="{REED}">// free software · a falkOSS project</text>',
               (1280, 640))


def favicon():
    """The small mark, transparent: paper on dark tabs, ink on light ones."""
    style = (f'<style>.f{{stroke:{PAPER}}}.c{{fill:{ACCENT}}}'
             f'@media (prefers-color-scheme: light){{.f{{stroke:{INK}}}.c{{fill:{ACCENT_DARK}}}}}</style>')
    body = small_mark().replace(f'stroke="{PAPER}"', 'class="f"').replace(f'fill="{ACCENT}"', 'class="c"')
    return svg(MARK_BOX, style + body)


def main():
    kit = {
        "icon": icon(),
        "icon-square": icon(rounded=False),
        "icon-small": icon(small=True),
        "mark-on-dark": svg(MARK_BOX, mark(DARK)),
        "mark-on-light": svg(MARK_BOX, mark(LIGHT)),
        "mark-black": svg(MARK_BOX, flat_mark("#000000")),
        "mark-white": svg(MARK_BOX, flat_mark("#FFFFFF")),
        "wordmark-on-dark": wordmark(DARK),
        "wordmark-on-light": wordmark(LIGHT),
        "lockup-on-dark": lockup(DARK),
        "lockup-on-light": lockup(LIGHT),
        "social": social(),
        "favicon": favicon(),
    }
    export(HERE, NAME, kit, NIGHT)


if __name__ == "__main__":
    main()

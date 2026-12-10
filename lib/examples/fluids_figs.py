#!/usr/bin/env python3
"""fluids figures. Run: PY figs.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "lib"))
from circuit_kit import doc, line, text, render  # noqa: E402

FIG = os.path.join(HERE, "figures")
os.makedirs(FIG, exist_ok=True)


def save(qid, w, h, body):
    svg = doc(w, h, body)
    open(os.path.join(FIG, qid + ".svg"), "w", encoding="utf-8").write(svg)
    render(svg, os.path.join(FIG, qid + ".png"), w, h, scale=2)
    print("drawn", qid)


def ahead(x, y, d):
    """arrow head with its tip at (x, y) pointing in direction d (u, d, l, r)."""
    a, b = 11, 5
    p = {"u": [(x, y), (x - b, y + a), (x + b, y + a)], "d": [(x, y), (x - b, y - a), (x + b, y - a)],
         "l": [(x, y), (x + a, y - b), (x + a, y + b)], "r": [(x, y), (x - a, y - b), (x - a, y + b)]}[d]
    return '<polygon points="%s" fill="#000" stroke="none"/>' % " ".join(f"{u:.1f},{v:.1f}" for u, v in p)


def vdim(x, y1, y2, label, side="r", size=22):
    """vertical double-headed dimension arrow from y1 to y2 at x, label beside it."""
    out = line(x, y1 + 2, x, y2 - 2, w=1.6) + ahead(x, y1, "u") + ahead(x, y2, "d")
    if side == "r":
        out += text(x + 12, (y1 + y2) / 2, label, size=size, anchor="start")
    else:
        out += text(x - 12, (y1 + y2) / 2, label, size=size, anchor="end")
    return out


def wlabel(x, y, s, size=24):
    """centred label on a white patch (so liquid marks do not run through the letters)."""
    w = 0.56 * size * len(s) + 14
    return (f'<rect x="{x-w/2:.1f}" y="{y-size*0.7:.1f}" width="{w:.1f}" height="{size*1.4:.1f}" fill="#fff" stroke="none"/>'
            + text(x, y, s, size=size))


def dash(x1, y1, x2, y2):
    return line(x1, y1, x2, y2, w=1.4, dash="6 5")


def water_marks(x1, x2, y1, y2, step=26):
    """a few short dashes = liquid (NCERT style), no shading."""
    out, y, k = "", y1 + 16, 0
    while y < y2 - 6:
        x = x1 + 14 + (13 if k % 2 else 0)
        while x + 14 < x2 - 8:
            out += line(x, y, x + 14, y, w=1.2)
            x += 44
        y += step
        k += 1
    return out


# ------------------------------------------------------------------ fl-ct-27 manometer (heights to scale, 10 px = 1 cm)
def fig27():
    W, H = 640, 560
    b = ""
    b += ('<defs><pattern id="hg" width="7" height="7" patternUnits="userSpaceOnUse" patternTransform="rotate(45)">'
          '<line x1="0" y1="0" x2="0" y2="7" stroke="#000" stroke-width="1.3"/></pattern></defs>')
    yL, yR, yW = 360, 260, 124          # mercury surface (cylinder arm), mercury surface (open arm), water top
    # mercury (hatched) and water (short dashes)
    b += ('<path d="M250,%d L290,%d L290,400 A60,60 0 0 0 410,400 L410,%d L450,%d L450,400 A100,100 0 0 1 250,400 Z" '
          'fill="url(#hg)" stroke="none"/>' % (yL, yL, yR, yR))
    b += water_marks(410, 450, yW, yR, step=22)
    # glass: wall 1 (top of the side tube, inner bend), wall 2 (bottom of the side tube, outer bend)
    b += '<path d="M170,100 L290,100 L290,400 A60,60 0 0 0 410,400 L410,70" />'
    b += '<path d="M170,140 L250,140 L250,400 A100,100 0 0 0 450,400 L450,70" />'
    # liquid surfaces
    b += line(250, yL, 290, yL) + line(410, yR, 450, yR) + line(410, yW, 450, yW)
    # gas cylinder
    b += '<path d="M170,100 L170,50 L40,50 L40,190 L170,190 L170,140" />'
    b += text(105, 120, "gas", size=24)
    # dimensions
    b += dash(292, yL, 545, yL) + dash(452, yR, 545, yR) + dash(452, yW, 545, yW)
    b += vdim(525, yR, yL, "10.0 cm") + vdim(525, yW, yR, "13.6 cm")
    # labels
    b += text(350, 190, "water", size=22) + line(382, 190, 424, 190, w=1.4)
    b += text(350, 535, "mercury", size=22) + line(350, 520, 350, 484, w=1.4)
    b += text(430, 44, "open to air", size=22)
    save("fl-ct-27", W, H, b)


# ------------------------------------------------------------------ fl-ct-29 tank, oil on water, door (to scale, 160 px = 1 m)
def fig29():
    W, H = 700, 520
    xl, xr, top, bot = 80, 480, 60, 460
    ys, yi = 110, 270                    # oil surface, oil-water interface (1.0 m)
    yd1, yd2 = yi + 48, yi + 48 + 80     # door top 0.30 m below the interface, door 0.50 m tall
    b = ""
    b += water_marks(xl, xr, yi, bot, step=30)
    b += f'<path d="M{xl},{top} L{xl},{bot} L{xr},{bot} L{xr},{top}" />'
    b += line(xl, ys, xr, ys) + line(xl, yi, xr, yi)
    b += f'<rect x="{xr-7}" y="{yd1}" width="14" height="{yd2-yd1}" fill="#fff"/>'
    b += line(xr - 7, yd1, xr + 7, yd2, w=1.2) + line(xr + 7, yd1, xr - 7, yd2, w=1.2)
    b += text(240, 190, "oil", size=24) + wlabel(240, 372, "water")
    b += text(395, 358, "door", size=22) + line(424, 358, 468, 358, w=1.4)
    for y in (ys, yi, yd1, yd2):
        b += dash(xr + (10 if y in (yd1, yd2) else 3), y, 560, y)
    b += vdim(540, ys, yi, "1.0 m") + vdim(540, yi, yd1, "0.30 m") + vdim(540, yd1, yd2, "0.50 m")
    save("fl-ct-29", W, H, b)


# ------------------------------------------------------------------ fl-ct-35 tank on a platform, piston, side hole
def fig35():
    W, H = 780, 580
    g = 510                               # ground
    xl, xr = 190, 470
    yb, yh, ys = 440, 384, 160            # tank bottom, hole, water surface (280 px = 1 m vertically)
    b = ""
    b += water_marks(xl, xr, ys, yb, step=34)
    # ground
    b += line(20, g, 760, g)
    for x in range(30, 760, 22):
        b += line(x, g + 12, x + 10, g, w=1.2)
    # platform
    b += f'<rect x="170" y="{yb}" width="320" height="{g-yb}" fill="#fff"/>'
    b += text(330, (yb + g) / 2 + 1, "platform", size=22)
    # tank walls (gap = hole on the right wall)
    b += f'<path d="M{xl},100 L{xl},{yb} L{xr},{yb} L{xr},{yh+6}" />' + line(xr, yh - 6, xr, 100)
    # piston
    b += f'<rect x="{xl+2}" y="{ys-22}" width="{xr-xl-4}" height="22" fill="#fff"/>'
    for x in range(xl + 14, xr - 10, 16):
        b += line(x, ys - 2, x + 10, ys - 20, w=1.1)
    b += text(330, 78, "piston", size=22) + line(330, 92, 330, ys - 24, w=1.4)
    b += wlabel(330, 280, "water")
    b += text(505, yh - 24, "hole", size=22, anchor="start") + line(500, yh - 18, xr + 6, yh - 4, w=1.4)
    # jet (schematic)
    pts = []
    x0, x1 = xr + 2, 650
    for i in range(41):
        t = i / 40
        pts.append((x0 + (x1 - x0) * t, yh + (g - yh) * t * t))
    b += '<polyline points="%s" stroke="#000" stroke-width="1.8" stroke-dasharray="7 5" fill="none"/>' % " ".join(
        f"{u:.1f},{v:.1f}" for u, v in pts)
    # dimensions on the left
    b += dash(120, ys, xl - 3, ys) + dash(120, yh, xr - 8, yh) + dash(120, yb, 168, yb)
    b += vdim(140, ys, yh, "0.80 m", side="l") + vdim(140, yh, yb, "0.20 m", side="l") + vdim(140, yb, g, "0.25 m", side="l")
    b += text(640, 300, "(not to scale)", size=20)
    save("fl-ct-35", W, H, b)


# ------------------------------------------------------------------ fl-ct-14 block across oil and water (NOT to scale)
def fig14():
    W, H = 720, 540
    xl, xr, top, bot = 140, 560, 70, 480
    yo, yi = 220, 300                    # oil surface, interface
    bx1, bx2, by1, by2 = 300, 400, 110, 410   # 110 px above the oil = 110 px in the water (checker fix)
    b = ""
    b += water_marks(xl, xr, yi, bot, step=30)
    b += f'<path d="M{xl},{top} L{xl},{bot} L{xr},{bot} L{xr},{top}" />'
    b += line(xl, yo, xr, yo) + line(xl, yi, xr, yi)
    b += f'<rect x="{bx1}" y="{by1}" width="{bx2-bx1}" height="{by2-by1}" fill="#fff"/>'
    b += text(350, 160, "block", size=22)
    b += text(220, 260, "oil", size=24) + wlabel(220, 392, "water")
    b += vdim(425, by1, by2, "") + wlabel(470, 350, "20 cm", size=22)
    b += dash(xr + 3, yo, 610, yo) + dash(xr + 3, yi, 610, yi) + vdim(590, yo, yi, "5.0 cm")
    b += text(350, 512, "(not to scale)", size=20)
    save("fl-ct-14", W, H, b)


if __name__ == "__main__":
    fig14(); fig27(); fig29(); fig35()

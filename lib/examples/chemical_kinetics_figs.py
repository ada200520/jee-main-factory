#!/usr/bin/env python
"""figs.py - all pictures of the chemical-kinetics test. Run: PY figs.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "lib"))
from circuit_kit import doc, line, text, dot, graph, render, MINUS  # noqa: E402

FIG = os.path.join(HERE, "figures")
os.makedirs(FIG, exist_ok=True)
SUP = '<tspan dy="-8" font-size="15">%s</tspan><tspan dy="8" font-size="1">\u200b</tspan>'
SUB = '<tspan dy="6" font-size="15">%s</tspan><tspan dy="-6" font-size="1">\u200b</tspan>'
KJ = "kJ mol" + SUP % (MINUS + "1")


def save(qid, w, h, body):
    svg = doc(w, h, body)
    open(os.path.join(FIG, qid + ".svg"), "w", encoding="utf-8").write(svg)
    render(svg, os.path.join(FIG, qid + ".png"), w, h)
    print("ok", qid)


def axes(x0, y0, x1, y1):
    """Plain axes without numbers: origin (x0,y0), x axis to x1, y axis up to y1."""
    o = line(x0, y0, x1, y0) + line(x0, y0, x0, y1)
    o += f'<polygon points="{x1},{y0} {x1-14},{y0-7} {x1-14},{y0+7}" fill="#000" stroke="none"/>'
    o += f'<polygon points="{x0},{y1} {x0-7},{y1+14} {x0+7},{y1+14}" fill="#000" stroke="none"/>'
    return o


def varrow(x, ya, yb):
    """Double-headed vertical arrow between ya and yb."""
    top, bot = min(ya, yb), max(ya, yb)
    o = line(x, top + 4, x, bot - 4, w=2)
    o += f'<polygon points="{x},{top} {x-6},{top+13} {x+6},{top+13}" fill="#000" stroke="none"/>'
    o += f'<polygon points="{x},{bot} {x-6},{bot-13} {x+6},{bot-13}" fill="#000" stroke="none"/>'
    return o


def smooth(points, dash=None):
    """Curve through the points with a horizontal tangent at each (maxima, minima, plateau ends)."""
    d = f"M{points[0][0]:.1f},{points[0][1]:.1f}"
    for (xa, ya), (xb, yb) in zip(points, points[1:]):
        if abs(ya - yb) < 1e-6:
            d += f" L{xb:.1f},{yb:.1f}"
        else:
            xm = (xa + xb) / 2
            d += f" C{xm:.1f},{ya:.1f} {xm:.1f},{yb:.1f} {xb:.1f},{yb:.1f}"
    ds = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<path d="{d}" fill="none"{ds}/>'


def q16():
    w, h = 620, 440
    x0, y0 = 110, 360
    b = axes(x0, y0, 570, 50)
    b += line(150, 100, 520, 320)
    b += text(x0 - 14, 62, "log" + SUB % "10" + " k", size=22, anchor="end")
    b += text(545, y0 + 34, "1/T", size=22)
    b += text(360, 170, "slope = " + MINUS + "6.0 × 10" + SUP % "3" + " K", size=22, anchor="start")
    save("ck-ct-16", w, h, b)


def q18():
    w, h = 700, 500
    x0, ybase = 80, 450
    Y = lambda e: 345 - e * 2.7
    b = axes(x0, ybase, 670, 40)
    pts = [(110, 0), (170, 0), (235, 40), (300, 10), (375, 90), (450, 30), (520, 60), (590, -20), (650, -20)]
    b += smooth([(x, Y(e)) for x, e in pts])
    b += text(140, Y(0) - 22, "R (0)", size=22)
    b += text(235, Y(40) - 20, "+40", size=22)
    b += text(300, Y(10) + 22, "+10", size=22)
    b += text(375, Y(90) - 20, "+90", size=22)
    b += text(450, Y(30) + 22, "+30", size=22)
    b += text(520, Y(60) - 20, "+60", size=22)
    b += text(622, Y(-20) + 24, "P (" + MINUS + "20)", size=22)
    b += text(x0 + 12, 30, "Energy (" + KJ + ")", size=22, anchor="start")
    b += text(375, ybase + 30, "Reaction path", size=22)
    save("ck-ct-18", w, h, b)


def q26():
    w, h = 640, 470
    g, P = graph(110, 370, 440, 290, 1.0, 50, 0.4, 20, "Initial concentration (mol L" + SUP % (MINUS + "1") + ")",
                 "Half-life (min)", xfmt=lambda v: f"{v:.2f}", yfmt=lambda v: f"{v:.0f}", grid=False)
    b = g
    for xv, yv in ((0.80, 40), (0.40, 20)):
        px, py = P(xv, yv)
        b += line(px, 370, px, py, w=1.6, dash="6 5") + line(110, py, px, py, w=1.6, dash="6 5") + dot(px, py, 6)
    save("ck-ct-26", w, h, b)


def q28():
    w, h = 670, 500
    x0, ybase = 70, 460
    Y = lambda e: 330 - e * 1.7
    b = axes(x0, ybase, 645, 30)
    b += smooth([(90, Y(0)), (260, Y(0)), (370, Y(150)), (480, Y(-40)), (610, Y(-40))])
    b += line(140, Y(150), 370, Y(150), w=1.6, dash="6 5")          # level of the top of the barrier
    b += line(480, Y(0), 620, Y(0), w=1.6, dash="6 5")              # level of A carried to the right
    b += varrow(150, Y(0), Y(150))
    b += text(162, Y(150) + 60, "150 " + KJ, size=21, anchor="start")
    b += varrow(585, Y(0), Y(-40))
    b += text(535, Y(-40) + 28, "ΔH = " + MINUS + "40 " + KJ, size=21)
    b += text(215, Y(0) + 24, "A", size=24)
    b += text(510, Y(-40) - 20, "B", size=24)
    b += text(x0 + 12, 22, "Energy", size=22, anchor="start")
    b += text(360, ybase + 26, "Progress of reaction", size=22)
    save("ck-ct-28", w, h, b)


if __name__ == "__main__":
    for f in (q16, q18, q26, q28):
        f()

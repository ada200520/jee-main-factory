# Pictures for the Current Electricity chapter test (JEE Main). Re-runnable: draws every figure into figures/<id>.svg/.png
# Run: PY figs.py [id ...]
import math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "lib"))
from circuit_kit import doc, line, poly, text, dot, render, STROKE, MINUS  # noqa: E402

OHM = "Ω"
FIG = {}


def fig(qid, w, h):
    def deco(fn):
        FIG[qid] = (fn, w, h)
        return fn
    return deco


# ------------------------------------------------------------------ parts between two arbitrary points
def _uv(p1, p2):
    dx, dy = p2[0] - p1[0], p2[1] - p1[1]
    L = math.hypot(dx, dy)
    return L, (dx / L, dy / L), (-dy / L, dx / L)


def wire(*pts):
    return poly(list(pts))


def res(p1, p2, label=None, off=None, anchor="middle", size=22, zig=72):
    """Zigzag resistor (6 peaks, amplitude 11, like circuit_kit.resistor_h) centred on the segment p1-p2."""
    L, u, n = _uv(p1, p2)
    a = (L - zig) / 2
    pts = [p1, (p1[0] + u[0] * a, p1[1] + u[1] * a)]
    step = zig / 6
    for i in range(6):
        d = a + step * (i + 0.5)
        s = -11 if i % 2 == 0 else 11
        pts.append((p1[0] + u[0] * d + n[0] * s, p1[1] + u[1] * d + n[1] * s))
    pts += [(p1[0] + u[0] * (a + zig), p1[1] + u[1] * (a + zig)), p2]
    out = poly(pts)
    if label:
        mx, my = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
        if off is None:
            horizontal = abs(u[0]) > abs(u[1])
            off = (0, -28) if horizontal else (22, 0)
            if not horizontal:
                anchor = "start"
        out += text(mx + off[0], my + off[1], label, size=size, anchor=anchor)
    return out


def cell(p1, p2, plus="a", sign_side=-1, signs=True):
    """One cell in the middle of p1-p2: long thin plate = +, short thick plate = -. plus='a' -> + plate faces p1."""
    L, u, n = _uv(p1, p2)
    cx, cy = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
    A = (cx - 8 * u[0], cy - 8 * u[1])
    B = (cx + 8 * u[0], cy + 8 * u[1])
    lp, sp = (A, B) if plus == "a" else (B, A)
    out = line(p1[0], p1[1], A[0], A[1]) + line(B[0], B[1], p2[0], p2[1])
    out += line(lp[0] - 24 * n[0], lp[1] - 24 * n[1], lp[0] + 24 * n[0], lp[1] + 24 * n[1], w=2.6)
    out += line(sp[0] - 12 * n[0], sp[1] - 12 * n[1], sp[0] + 12 * n[0], sp[1] + 12 * n[1], w=7)
    if signs:
        sa, sb = ("+", MINUS) if plus == "a" else (MINUS, "+")
        k = 32 * sign_side
        out += text(A[0] - 14 * u[0] + k * n[0], A[1] - 14 * u[1] + k * n[1], sa, size=24)
        out += text(B[0] + 14 * u[0] + k * n[0], B[1] + 14 * u[1] + k * n[1], sb, size=24)
    return out


def meter(p1, p2, letter):
    L, u, n = _uv(p1, p2)
    cx, cy = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
    r = 22
    out = line(p1[0], p1[1], cx - r * u[0], cy - r * u[1]) + line(cx + r * u[0], cy + r * u[1], p2[0], p2[1])
    out += f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="#fff"/>' + text(cx, cy + 1, letter, size=24, weight="bold")
    return out


def switch(p1, p2, closed=False, gap=44):
    """Switch in the middle of p1-p2: two small contacts and a blade (raised when open)."""
    L, u, n = _uv(p1, p2)
    cx, cy = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
    A = (cx - gap / 2 * u[0], cy - gap / 2 * u[1])
    B = (cx + gap / 2 * u[0], cy + gap / 2 * u[1])
    out = line(p1[0], p1[1], A[0], A[1]) + line(B[0], B[1], p2[0], p2[1])
    if closed:
        out += line(A[0], A[1], B[0], B[1])
    else:
        ang = math.radians(30)
        ex = A[0] + (gap + 2) * (u[0] * math.cos(ang) - n[0] * math.sin(ang))
        ey = A[1] + (gap + 2) * (u[1] * math.cos(ang) - n[1] * math.sin(ang))
        out += line(A[0], A[1], ex, ey)
    out += dot(A[0], A[1], 5) + dot(B[0], B[1], 5)
    return out


def capacitor(p1, p2):
    L, u, n = _uv(p1, p2)
    cx, cy = (p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2
    A = (cx - 7 * u[0], cy - 7 * u[1])
    B = (cx + 7 * u[0], cy + 7 * u[1])
    out = line(p1[0], p1[1], A[0], A[1]) + line(B[0], B[1], p2[0], p2[1])
    for P in (A, B):
        out += line(P[0] - 22 * n[0], P[1] - 22 * n[1], P[0] + 22 * n[0], P[1] + 22 * n[1], w=3.2)
    return out


def arrowhead(x, y, ux, uy, size=14):
    """Filled arrowhead with its tip at (x, y) pointing along (ux, uy)."""
    nx, ny = -uy, ux
    bx, by = x - size * ux, y - size * uy
    return (f'<polygon points="{x:.1f},{y:.1f} {bx + 6 * nx:.1f},{by + 6 * ny:.1f} {bx - 6 * nx:.1f},{by - 6 * ny:.1f}" '
            f'fill="#000" stroke="none"/>')


def arrow(p1, p2, w=2):
    L, u, n = _uv(p1, p2)
    return line(p1[0], p1[1], p2[0] - 6 * u[0], p2[1] - 6 * u[1], w=w) + arrowhead(p2[0], p2[1], u[0], u[1])


def dim(p1, p2, w=1.6):
    """Double-headed dimension line."""
    L, u, n = _uv(p1, p2)
    return (line(p1[0] + 6 * u[0], p1[1] + 6 * u[1], p2[0] - 6 * u[0], p2[1] - 6 * u[1], w=w)
            + arrowhead(p2[0], p2[1], u[0], u[1], 12) + arrowhead(p1[0], p1[1], -u[0], -u[1], 12))


def terminal(x, y, label, side):
    dx = -22 if side == "left" else 22
    return dot(x, y, 5.5) + text(x + dx, y, label, size=24, weight="bold")


# ------------------------------------------------------------------ shared layouts
def two_path(top, bot, labels, mid_parts, extra="", yt=90, yb=310, ym=200, xm=350):
    """Terminals A and B; top path A -top[0]- N1 -top[1]- B; bottom path A -bot[0]- N2 -bot[1]- B.
    labels = (N1, N2). mid_parts(xm, yt, yb) draws what joins N1 and N2 and returns (svg, half_width_of_node_rail)."""
    xa, xb = 120, 580
    mid, hw = mid_parts(xm, yt, yb)
    b = terminal(50, ym, "A", "left") + terminal(650, ym, "B", "right")
    b += wire((50, ym), (xa, ym)) + wire((xb, ym), (650, ym))
    b += wire((xa, yt), (xa, yb)) + wire((xb, yt), (xb, yb)) + dot(xa, ym) + dot(xb, ym)
    b += res((xa, yt), (xm - hw, yt), top[0]) + res((xm + hw, yt), (xb, yt), top[1])
    b += res((xa, yb), (xm - hw, yb), bot[0], off=(0, 30)) + res((xm + hw, yb), (xb, yb), bot[1], off=(0, 30))
    if hw:
        b += wire((xm - hw, yt), (xm + hw, yt)) + wire((xm - hw, yb), (xm + hw, yb))
    b += mid
    b += text(xm, yt - 26, labels[0], size=24, weight="bold") + text(xm, yb + 28, labels[1], size=24, weight="bold")
    return b + extra


# ------------------------------------------------------------------ the figures
@fig("ce-ct-06", 700, 300)
def f06():
    xl, xr, cy, a = 130, 570, 130, 42
    b = ""
    # side lines of the tapering rod
    b += line(xl, cy - a, xr, cy - 2 * a) + line(xl, cy + a, xr, cy + 2 * a)
    # far (left) end face: outer half solid, inner half dashed; near (right) end face: full ellipse
    b += f'<path d="M {xl} {cy - a} A 13 {a} 0 0 0 {xl} {cy + a}" />'
    b += f'<path d="M {xl} {cy - a} A 13 {a} 0 0 1 {xl} {cy + a}" stroke-dasharray="6 6" stroke-width="1.8"/>'
    b += f'<ellipse cx="{xr}" cy="{cy}" rx="26" ry="{2 * a}" fill="#fff"/>'
    # radii
    b += dot(xl, cy, 3) + arrow((xl, cy), (xl, cy - a), w=1.6) + text(xl - 34, cy - a / 2, "a", size=24, italic=True)
    b += line(xl - 24, cy - a / 2, xl - 4, cy - a / 2, w=1.2)
    b += dot(xr, cy, 3) + arrow((xr, cy), (xr, cy - 2 * a), w=1.6) + text(xr + 52, cy - a, "2a", size=24, italic=True)
    b += line(xr + 4, cy - a, xr + 34, cy - a, w=1.2)
    # length
    yd = cy + 2 * a + 42
    b += line(xl, cy + a + 8, xl, yd + 10, w=1.2) + line(xr, cy + 2 * a + 8, xr, yd + 10, w=1.2)
    b += dim((xl, yd), (xr, yd)) + f'<rect x="{(xl + xr) / 2 - 22}" y="{yd - 16}" width="44" height="32" fill="#fff" stroke="none"/>'
    b += text((xl + xr) / 2, yd, "L", size=24, italic=True)
    return b


@fig("ce-ct-09", 460, 420)
def f09():
    cx, cy, R = 230, 210, 150
    pts = [(cx + R * math.cos(math.radians(112.5 - 45 * k)), cy - R * math.sin(math.radians(112.5 - 45 * k)))
           for k in range(8)]
    b = poly(pts + [pts[0]])
    A, B = pts[0], pts[2]          # corners 0 and 2: exactly one corner (1) between them
    b += dot(*A, 5.5) + dot(*B, 5.5)
    b += text(A[0] - 14, A[1] - 24, "A", size=24, weight="bold") + text(B[0] + 26, B[1], "B", size=24, weight="bold")
    return b


@fig("ce-ct-10", 700, 400)
def f10():
    def mid(xm, yt, yb):
        s = res((xm - 45, yt), (xm - 45, yb), f"10 {OHM}", off=(-22, 0), anchor="end")
        s += switch((xm + 45, yt), (xm + 45, yb), closed=True) + text(xm + 67, (yt + yb) / 2, "S", size=24)
        s += dot(xm - 45, yt) + dot(xm + 45, yt) + dot(xm - 45, yb) + dot(xm + 45, yb)
        return s, 45
    return two_path((f"8 {OHM}", f"6 {OHM}"), (f"24 {OHM}", f"2 {OHM}"), ("C", "D"), mid)


@fig("ce-ct-49", 700, 400)
def f49():
    def mid(xm, yt, yb):
        return res((xm, yt), (xm, yb), f"5 {OHM}") + dot(xm, yt) + dot(xm, yb), 0
    return two_path((f"5 {OHM}", f"20 {OHM}"), (f"30 {OHM}", f"10 {OHM}"), ("C", "D"), mid)


@fig("ce-ct-25", 700, 470)
def f25():
    def mid(xm, yt, yb):
        return res((xm, yt), (xm, yb), f"4 {OHM}") + dot(xm, yt) + dot(xm, yb), 0
    # direct 9 ohm from A to B drawn as a third, lowest path
    yb, y9 = 280, 400
    extra = dot(120, yb) + dot(580, yb) + wire((120, yb), (120, y9)) + wire((580, yb), (580, y9)) + res((120, y9), (580, y9), f"9 {OHM}", off=(0, 30))
    return two_path((f"1 {OHM}", f"2 {OHM}"), (f"3 {OHM}", f"6 {OHM}"), ("P", "Q"), mid, extra=extra,
                    yt=80, yb=yb, ym=180)


@fig("ce-ct-27", 700, 500)
def f27():
    def mid(xm, yt, yb):
        return meter((xm, yt), (xm, yb), "V") + dot(xm, yt) + dot(xm, yb), 0
    xa, xb, yb, yc = 120, 580, 310, 420
    b = dot(xa, 200, 5.5) + dot(xb, 200, 5.5)
    b += text(xa - 24, 200, "A", size=24, weight="bold") + text(xb + 24, 200, "B", size=24, weight="bold")
    b += wire((xa, 90), (xa, yc)) + wire((xb, 90), (xb, yc))
    b += res((xa, 90), (350, 90), f"2 {OHM}") + res((350, 90), (xb, 90), f"4 {OHM}")
    b += res((xa, yb), (350, yb), f"3 {OHM}", off=(0, 30)) + res((350, yb), (xb, yb), f"1 {OHM}", off=(0, 30))
    m, _ = mid(350, 90, yb)
    b += m + text(350, 64, "C", size=24, weight="bold") + text(350, yb + 28, "D", size=24, weight="bold")
    b += dot(xa, yb) + dot(xb, yb)
    b += cell((xa, yc), (xb, yc), plus="a") + text(350, yc + 46, "12 V", size=22)
    return b


def loop_with_pair(emf_label, r_series, r_top, r_bot):
    """Cell on the bottom rail; top rail: series resistor, then a parallel pair."""
    yt, yb = 110, 300
    b = wire((60, yb), (60, yt)) + res((60, yt), (300, yt), r_series)
    b += dot(300, yt) + dot(580, yt)
    b += wire((300, 55), (300, 165)) + wire((580, 55), (580, 165))
    b += res((300, 55), (580, 55), r_top) + res((300, 165), (580, 165), r_bot, off=(0, 30))
    b += wire((580, yt), (650, yt), (650, yb))
    b += cell((60, yb), (650, yb), plus="a") + text(355, yb + 46, emf_label, size=22)
    return b


@fig("ce-ct-12", 710, 370)
def f12():
    return loop_with_pair(f"18 V, 1 {OHM}", f"3 {OHM}", f"30 {OHM}", "X")


@fig("ce-ct-13", 710, 370)
def f13():
    return loop_with_pair("21 V", f"3 {OHM}", f"6 {OHM}", f"12 {OHM}")


@fig("ce-ct-24", 760, 210)
def f24():
    y = 120
    b = terminal(50, y, "A", "left") + terminal(710, y, "B", "right")
    b += wire((50, y), (150, y)) + res((150, y), (310, y), f"4 {OHM}")
    b += cell((310, y), (450, y), plus="b") + text(380, y + 48, f"10 V, 1 {OHM}", size=22)
    b += res((450, y), (610, y), f"2 {OHM}") + wire((610, y), (710, y))
    b += arrow((70, y - 30), (130, y - 30)) + text(100, y - 56, "2 A", size=22)
    return b


@fig("ce-ct-26", 700, 550)
def f26():
    A, B, C, D = (130, 230), (350, 60), (570, 230), (350, 400)
    M = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
    b = res(A, M, f"6 {OHM}", off=(-22, -22), anchor="end") + res(M, B, "S", off=(-22, -22), anchor="end")
    b += res(B, C, f"4 {OHM}", off=(26, -22), anchor="start")
    b += res(D, C, f"6 {OHM}", off=(26, 26), anchor="start")
    b += res(A, D, f"12 {OHM}", off=(-26, 26), anchor="end")
    b += meter(B, D, "G")
    b += wire(A, (60, 230), (60, 500)) + wire(C, (640, 230), (640, 500)) + cell((60, 500), (640, 500), plus="a")
    for P in (A, B, C, D):
        b += dot(*P, 5)
    b += text(A[0] + 4, A[1] - 26, "A", size=24, weight="bold") + text(B[0], B[1] - 26, "B", size=24, weight="bold")
    b += text(C[0] - 4, C[1] - 26, "C", size=24, weight="bold") + text(D[0], D[1] + 28, "D", size=24, weight="bold")
    return b


@fig("ce-ct-30", 720, 400)
def f30():
    yt, yb, ys = 190, 340, 80
    b = wire((60, yb), (60, yt)) + res((60, yt), (320, yt), f"1100 {OHM}")
    b += meter((320, yt), (600, yt), "G") + wire((600, yt), (660, yt), (660, yb))
    b += dot(320, yt) + dot(600, yt)
    b += wire((320, yt), (320, ys)) + switch((320, ys), (430, ys)) + text(375, ys + 30, "K", size=22)
    b += res((430, ys), (600, ys), f"100 {OHM}") + wire((600, ys), (600, yt))
    b += cell((60, yb), (660, yb), plus="a")
    return b


@fig("ce-ct-31", 720, 420)
def f31():
    yt, yb, ys = 190, 350, 80
    b = wire((60, yb), (60, yt)) + meter((60, yt), (330, yt), "V") + text(195, yt + 46, f"10 k{OHM}", size=22)
    b += res((330, yt), (590, yt), f"100 {OHM}", off=(0, 32))
    b += wire((590, yt), (660, yt), (660, yb)) + dot(330, yt) + dot(590, yt)
    b += wire((330, yt), (330, ys)) + meter((330, ys), (590, ys), "A") + wire((590, ys), (590, yt))
    b += text(460, ys - 40, f"0.1 {OHM}", size=22)
    b += cell((60, yb), (660, yb), plus="a") + text(360, yb + 46, "6 V", size=22)
    return b


@fig("ce-ct-33", 780, 400)
def f33():
    yt, yb = 120, 330
    b = wire((60, yb), (60, yt)) + switch((60, yt), (190, yt)) + text(125, yt + 30, "S", size=22)
    b += res((190, yt), (360, yt), f"4 {OHM}")
    b += dot(360, yt) + dot(660, yt) + wire((360, 55), (360, 195)) + wire((660, 55), (660, 195))
    b += res((360, 55), (660, 55), f"12 {OHM}")
    b += capacitor((360, 195), (500, 195)) + text(430, 195 + 46, "2 μF", size=22)
    b += res((500, 195), (660, 195), f"6 {OHM}", off=(0, 32))
    b += wire((660, yt), (720, yt), (720, yb))
    b += cell((60, yb), (720, yb), plus="a") + text(390, yb + 46, "24 V", size=22)
    return b


@fig("ce-ct-34", 720, 400)
def f34():
    xs, yt, yb = (120, 360, 600), 90, 310
    b = ""
    for i in range(2):
        b += res((xs[i], yt), (xs[i + 1], yt)) + res((xs[i], yb), (xs[i + 1], yb))
    for i, x in enumerate(xs):
        b += res((x, yt), (x, yb)) + dot(x, yt, 5) + dot(x, yb, 5)
        b += text(x, yt - 28, f"T{i + 1}", size=24, weight="bold") + text(x, yb + 30, f"B{i + 1}", size=24, weight="bold")
    return b


@fig("ce-ct-39", 720, 440)
def f39():
    A, B, C, D, P = (140, 370), (450, 370), (590, 270), (280, 270), (365, 60)
    b = wire(A, B, C) + wire(P, A) + wire(P, B) + wire(P, C)
    for X, Y in ((A, D), (D, C), (P, D)):          # edges at the back, dashed
        b += line(X[0], X[1], Y[0], Y[1], w=2.2, dash="9 7")
    for X in (A, B, C, D, P):
        b += dot(*X, 5)
    b += text(A[0] - 22, A[1] + 10, "A", size=24, weight="bold") + text(B[0] + 22, B[1] + 10, "B", size=24, weight="bold")
    b += text(C[0] + 24, C[1], "C", size=24, weight="bold") + text(D[0] - 24, D[1] - 6, "D", size=24, weight="bold")
    b += text(P[0], P[1] - 26, "P", size=24, weight="bold")
    return b


@fig("ce-ct-42", 700, 380)
def f42():
    yt, yb = 90, 300
    b = wire((70, yb), (70, yt)) + cell((70, yt), (350, yt), plus="a") + cell((350, yt), (630, yt), plus="a")
    b += wire((630, yt), (630, yb)) + res((70, yb), (630, yb), "R", off=(0, 32))
    b += text(210, yt + 50, "Cell 1", size=22) + text(210, yt + 80, f"6 V, 2 {OHM}", size=22)
    b += text(490, yt + 50, "Cell 2", size=22) + text(490, yt + 80, f"4.5 V, 0.5 {OHM}", size=22)
    return b


@fig("ce-ct-43", 790, 440)
def f43():
    yt, yb = 90, 340
    x1, x2, x3, x4 = 135, 295, 495, 655
    b = wire((x1, yt), (x2, yt)) + res((x2, yt), (x3, yt), f"2 {OHM}") + wire((x3, yt), (x4, yt))
    b += wire((x1, yb), (x4, yb))
    b += cell((x1, yt), (x1, yb), plus="a", sign_side=-1)       # + plate on top (towards P), signs on the right
    b += text(x1 - 36, 200, "16 V", size=22, anchor="end") + text(x1 - 36, 230, f"2 {OHM}", size=22, anchor="end")
    b += res((x2, yt), (x2, yb), f"4 {OHM}") + res((x3, yt), (x3, yb), f"4 {OHM}", off=(-22, 0), anchor="end")
    b += cell((x4, yt), (x4, yb), plus="a", sign_side=1)        # + plate on top (towards Q), signs on the left
    b += text(x4 + 36, 200, "2 V", size=22, anchor="start") + text(x4 + 36, 230, f"2 {OHM}", size=22, anchor="start")
    b += dot(x2, yt, 5) + dot(x3, yt, 5) + dot(x2, yb, 5) + dot(x3, yb, 5)
    b += text(x2, yt - 28, "P", size=24, weight="bold") + text(x3, yt - 28, "Q", size=24, weight="bold")
    b += text((x2 + x3) / 2, yb + 30, "G", size=24, weight="bold") + dot((x2 + x3) / 2, yb, 5)
    return b


@fig("ce-ct-44", 760, 480)
def f44():
    xl, xr, yw, ys, yc = 100, 660, 370, 150, 60
    xn = xl + 0.25 * (xr - xl)                       # null point drawn at one quarter of the wire
    b = line(xl, yw, xr, yw, w=3.4)                  # bridge wire
    b += wire((xl, yw), (xl, ys), (220, ys)) + res((220, ys), (340, ys), f"16 {OHM}")
    b += wire((340, ys), (420, ys)) + res((420, ys), (540, ys), "X") + wire((540, ys), (xr, ys), (xr, yw))
    b += dot(380, ys) + meter((380, ys), (380, ys + 130), "G")
    b += wire((380, ys + 130), (xn, yw - 44)) + arrow((xn, yw - 44), (xn, yw - 3), w=STROKE)
    b += dot(xl, ys) + dot(xr, ys) + wire((xl, ys), (xl, yc)) + wire((xr, ys), (xr, yc))
    b += cell((xl, yc), (xr, yc), plus="a")
    yd = yw + 34
    b += line(xl, yw + 8, xl, yd + 10, w=1.2) + line(xn, yw + 8, xn, yd + 10, w=1.2) + dim((xl, yd), (xn, yd))
    b += text((xl + xn) / 2, yd + 28, "25.0 cm", size=22)
    return b


@fig("ce-ct-47", 780, 470)
def f47():
    xl, xr, yw, yd, ys = 120, 660, 240, 80, 370
    b = line(xl, yw, xr, yw, w=3.4) + dot(xl, yw) + dot(xr, yw)
    b += text(530, yw + 30, f"wire: 400 cm, 8 {OHM}", size=22)
    # driver circuit
    b += wire((xl, yw), (xl, yd)) + cell((xl, yd), (400, yd), plus="a") + text(260, yd + 48, f"2.0 V, 1 {OHM}", size=22)
    b += res((400, yd), (xr, yd), f"15 {OHM}") + wire((xr, yd), (xr, yw))
    # secondary circuit
    b += wire((xl, yw), (xl, ys)) + cell((xl, ys), (300, ys), plus="a") + text(210, ys + 48, "0.50 V", size=22)
    b += meter((300, ys), (390, ys), "G") + wire((390, ys), (390, yw + 44)) + arrow((390, yw + 44), (390, yw + 3), w=STROKE)
    b += text(770, 450, "(not to scale)", size=20, anchor="end")
    return b


if __name__ == "__main__":
    want = sys.argv[1:] or sorted(FIG)
    for qid in want:
        fn, w, h = FIG[qid]
        svg = doc(w, h, fn())
        open(os.path.join(HERE, "figures", qid + ".svg"), "w", encoding="utf-8").write(svg)
        render(svg, os.path.join(HERE, "figures", qid + ".png"), w, h)
        print("drew", qid, w, h)

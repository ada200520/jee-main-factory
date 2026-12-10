"""geofig - clean maths figures for MCQ tests.  SVG authored by code, PNG rendered by Playwright.

    from geofig import Plane, Space3D, save_png          # run WITHOUT -I so this sibling module imports
    p = Plane(-1, 8, -1, 7); p.axes(); p.polygon([(1, 1), (6, 2), (3, 6)], names="ABC", coords=True)
    p.save_png("fig.png")                                # 2x PNG, white background, <= ~250 KB

Design rules (fixed by the factory): white background, black strokes 2-3 px, labels 20-24 px sans-serif,
arrowheads on axes, TRUE SCALE (equal x:y in Plane; points outside the view raise instead of being clipped).
Labels are placed by a small optimiser (never on a line, never on each other, never on a dot); whatever it
cannot place cleanly is listed in fig.warnings.  to_svg() needs no browser; only save_png() uses Playwright.
Points are plain (x, y) / (x, y, z) tuples, so results of intersect(), foot(), reflect() ... feed straight in.
Label text: A_1 / x^2 / A_{12} sub- and superscripts, "-" becomes a true minus, A' a prime, and \\theta \\alpha
\\beta \\phi \\pi \\ell \\deg \\angle \\perp \\le \\ge \\sqrt \\pm \\times \\infty ... give the symbol.
"""
from __future__ import annotations

import glob
import itertools
import math
import os
import re
import warnings
from fractions import Fraction
from math import atan2, ceil, cos, degrees, floor, hypot, radians, sin

__all__ = ["Plane", "Space3D", "save_png", "save_pngs", "fmt", "eq_str", "line_eq", "intersect",
           "foot", "reflect", "midpoint", "centroid", "dist"]

FONT = "Helvetica, Arial, sans-serif"
INK, GRIDC, TICKC = "#000", "#d9d9d9", "#333"
SW, SW_AX = 2.6, 2.2            # main stroke, axes stroke
DASH = "7 5"
FS, FS_TICK = 22, 20            # point-label size, tick-number size (px)
DOT_R = 4.6
_uid = itertools.count(1)

# ----------------------------------------------------------------------------------------- numbers
def fmt(v, nd=2):
    """Plain number text: 3, 2.5, 7/2 (Fraction).  Uses the ASCII '-'; labels turn it into a true minus."""
    if isinstance(v, Fraction):
        return str(v.numerator) if v.denominator == 1 else f"{v.numerator}/{v.denominator}"
    v = float(v)
    if abs(v - round(v)) < 1e-9:
        return str(int(round(v)))
    s = f"{v:.{nd}f}".rstrip("0").rstrip(".")
    return "0" if s in ("-0", "") else s


def _coords(p):
    return "(" + ", ".join(fmt(v) for v in p) + ")"


def eq_str(a, b, c=0):
    """ax + by + c = 0 as text: eq_str(3, -4, -2) -> '3x - 4y - 2 = 0'."""
    def term(co, var, first):
        if co == 0:
            return ""
        mag = abs(co)
        body = var if (mag == 1 and var) else fmt(mag) + var
        return ("-" if co < 0 else "") + body if first else (" - " if co < 0 else " + ") + body
    s = term(a, "x", True)
    s += term(b, "y", s == "")
    s += term(c, "", s == "")
    return (s or "0") + " = 0"


# -------------------------------------------------------------------------- 2D helpers (model space)
def line_eq(p, q):
    """(a, b, c) with ax + by + c = 0 through p and q (small integers when the input is integer)."""
    (x1, y1), (x2, y2) = p[:2], q[:2]
    a, b = y2 - y1, x1 - x2
    c = -(a * x1 + b * y1)
    if all(float(v).is_integer() for v in (a, b, c)):
        a, b, c = int(a), int(b), int(c)
        g = math.gcd(math.gcd(abs(a), abs(b)), abs(c)) or 1
        a, b, c = a // g, b // g, c // g
        if a < 0 or (a == 0 and b < 0):
            a, b, c = -a, -b, -c
    return a, b, c


def intersect(l1, l2):
    """Meeting point of two lines (a, b, c)."""
    a1, b1, c1 = l1
    a2, b2, c2 = l2
    d = a1 * b2 - a2 * b1
    if abs(d) < 1e-12:
        raise ValueError("lines are parallel")
    return ((b1 * c2 - b2 * c1) / d, (c1 * a2 - c2 * a1) / d)


def foot(p, l):
    """Foot of the perpendicular from p to the line l = (a, b, c)."""
    a, b, c = l
    t = (a * p[0] + b * p[1] + c) / (a * a + b * b)
    return (p[0] - a * t, p[1] - b * t)


def reflect(p, l):
    """Mirror image of p in the line l = (a, b, c)."""
    a, b, c = l
    t = (a * p[0] + b * p[1] + c) / (a * a + b * b)
    return (p[0] - 2 * a * t, p[1] - 2 * b * t)


def midpoint(p, q):
    return tuple((u + v) / 2 for u, v in zip(p, q))


def centroid(*pts):
    pts = pts[0] if len(pts) == 1 and isinstance(pts[0][0], (tuple, list)) else pts
    return tuple(sum(c) / len(pts) for c in zip(*pts))


def dist(p, q):
    return math.sqrt(sum((u - v) ** 2 for u, v in zip(p, q)))


# ----------------------------------------------------------------------------------- text and metrics
# Helvetica/Arial advance widths (1/1000 em) for ASCII 32..126; the renderer's sans-serif is Helvetica/Arial.
_W = [278, 278, 355, 556, 556, 889, 667, 191, 333, 333, 389, 584, 278, 333, 278, 278,
      556, 556, 556, 556, 556, 556, 556, 556, 556, 556, 278, 278, 584, 584, 584, 556, 1015,
      667, 667, 722, 722, 667, 611, 778, 722, 278, 500, 667, 556, 833, 722, 778, 667, 778, 722, 667,
      611, 722, 667, 944, 667, 667, 611, 278, 278, 278, 469, 556, 333,
      556, 556, 500, 556, 556, 278, 556, 556, 222, 222, 500, 222, 833, 556, 556, 556, 556, 333, 500,
      278, 556, 500, 722, 500, 500, 500, 334, 260, 334, 584]
_AFM = {chr(32 + i): w for i, w in enumerate(_W)}
_AFM.update({"\u2212": 584, "\u00d7": 584, "\u00f7": 549, "\u00b1": 549, "\u00b0": 400, "\u2032": 333,
             "\u2264": 549, "\u2265": 549, "\u2260": 549, "\u221a": 549, "\u03c0": 549, "\u03b8": 612,
             "\u03b1": 611, "\u03b2": 611, "\u03b3": 556, "\u03b4": 611, "\u03c6": 722, "\u03bb": 556,
             "\u03bc": 611, "\u03c3": 611, "\u03c9": 758, "\u0394": 722, "\u03a3": 611, "\u03a9": 778,
             "\u2113": 323, "\u2220": 598, "\u22a5": 750, "\u2225": 346, "\u25b3": 1000, "\u2192": 1000,
             "\u00b7": 278, "\u2248": 549, "\u221e": 713})
_SYM = {"alpha": "α", "beta": "β", "gamma": "γ", "delta": "δ", "theta": "θ",
        "phi": "φ", "lambda": "λ", "mu": "μ", "pi": "π", "sigma": "σ",
        "omega": "ω", "Delta": "Δ", "Sigma": "Σ", "Omega": "Ω", "ell": "ℓ",
        "deg": "°", "degree": "°", "sqrt": "√", "pm": "±", "times": "×",
        "div": "÷", "le": "≤", "ge": "≥", "ne": "≠", "infty": "∞",
        "perp": "⊥", "parallel": "∥", "angle": "∠", "triangle": "△",
        "cdot": "·", "to": "→", "approx": "≈", "prime": "′"}
_SUBS = {"sub": 0.22, "sup": -0.40, "n": 0.0}   # baseline shift (x font size) for the three run kinds
_SMALL = 0.72                                      # size of sub/superscripts


def _runs(text):
    """Parse a label into [(mode, text)], mode in n / sub / sup."""
    t = re.sub(r"\\([A-Za-z]+)", lambda m: _SYM.get(m.group(1), m.group(0)), str(text))
    t = t.replace("<=", "≤").replace(">=", "≥").replace("!=", "≠").replace("->", "→")
    out, cur, i = [], "", 0
    while i < len(t):
        ch = t[i]
        if ch in "_^" and i + 1 < len(t):
            if cur:
                out.append(("n", cur))
                cur = ""
            if t[i + 1] == "{":
                j = t.find("}", i + 2)
                j = len(t) if j < 0 else j
                arg, i = t[i + 2:j], j + 1
            else:
                arg, i = t[i + 1], i + 2
            out.append(("sub" if ch == "_" else "sup", arg))
            continue
        cur += ch
        i += 1
    if cur:
        out.append(("n", cur))
    return [(m, s.replace("-", "−").replace("'", "′")) for m, s in out]


def _width(runs, fs):
    return sum(_AFM.get(c, 600) * (fs * (_SMALL if m != "n" else 1.0)) / 1000.0 for m, s in runs for c in s)


def _esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


class _Lab:
    """One text label.  kind: fixed (centre known) | point | along | angle | free (candidate list)."""

    def __init__(self, text, fs, kind, color=INK, **kw):
        self.text, self.fs, self.kind, self.color = str(text), fs, kind, color
        self.runs = _runs(text)
        self.w = _width(self.runs, fs) * 1.04 + 1.5
        plain = "".join(s for _, s in self.runs)
        has_sub = any(m == "sub" for m, _ in self.runs)
        has_sup = any(m == "sup" for m, _ in self.runs)
        self.top = (0.58 if has_sup else 0.42) * fs
        self.bot = (0.60 if (has_sub or any(c in plain for c in "(),;gjpqy[]{}|ℓ")) else 0.42) * fs
        self.sel = None
        self.pos = self.fixed = self.side = None
        self.rw = 0.06                   # pull to stay inside the plot region (per px outside)
        self.clear = 0.4                 # strokes closer than hw + clear count as touching the label
        self.__dict__.update(kw)

    def box_at(self, cx, cy):
        return (cx - self.w / 2, cy - self.top, cx + self.w / 2, cy + self.bot)

    def box(self):
        return self.box_at(*self.sel)

    def ext(self, ux, uy):
        """Support function of the label box about its anchor, in direction (ux, uy) (pixel axes)."""
        return self.w / 2 * abs(ux) + (self.bot * uy if uy >= 0 else -self.top * uy)

    def svg(self, halo="#fff"):
        cx, cy = self.sel
        fs, parts, cur = self.fs, [], 0.0
        for mode, s in self.runs:
            tgt = _SUBS[mode] * fs
            a = ""
            if abs(tgt - cur) > 1e-9:
                a += f' dy="{tgt - cur:.2f}"'
            if mode != "n":
                a += f' font-size="{fs * _SMALL:.1f}"'
            parts.append(f"<tspan{a}>{_esc(s)}</tspan>")
            cur = tgt
        return (f'<text x="{cx:.2f}" y="{cy + 0.36 * fs:.2f}" text-anchor="middle" font-size="{fs}" '
                f'fill="{self.color}" stroke="{halo}" stroke-width="5" stroke-linejoin="round" '
                f'paint-order="stroke">{"".join(parts)}</text>')


# ---------------------------------------------------------------------------------------- label layout
class _Obs:
    """Pixel-space things a label must keep clear of."""

    def __init__(self):
        self.segs, self.dots = [], []

    def seg(self, x1, y1, x2, y2, hw=1.4):
        if abs(x1 - x2) + abs(y1 - y2) > 1e-6:
            self.segs.append((x1, y1, x2, y2, hw))

    def poly(self, pts, hw=1.4, closed=False):
        pts = list(pts)
        for a, b in zip(pts, pts[1:] + (pts[:1] if closed and len(pts) > 2 else [])):
            self.seg(a[0], a[1], b[0], b[1], hw)

    def dot(self, x, y, r):
        self.dots.append((x, y, r))


def _hex_rgb(col):
    col = (col or "#000").lstrip("#")
    if len(col) == 3:
        col = "".join(c * 2 for c in col)
    try:
        return [int(col[k:k + 2], 16) for k in (0, 2, 4)] if len(col) == 6 else None
    except ValueError:
        return None


def _inside(pts, x, y):
    ok, j = False, len(pts) - 1
    for i in range(len(pts)):
        (xi, yi), (xj, yj) = pts[i], pts[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi:
            ok = not ok
        j = i
    return ok


class _Ctx:
    def __init__(self, uid):
        self.obs, self.labels, self.defs, self.uid = _Obs(), [], [], uid
        self.shades = []                     # (pixel polygon, opacity, colour), for halo matching

    def halo(self, x, y):
        """Label halo colour: white, or the shade colour when the label sits on a shaded region."""
        for pts, op, col in self.shades:
            rgb = _hex_rgb(col)
            if rgb and _inside(pts, x, y):
                return "#" + "".join(f"{round(255 * (1 - op) + c * op):02x}" for c in rgb)
        return "#fff"


def _seg_rect_len(x1, y1, x2, y2, rx0, ry0, rx1, ry1):
    """Length of segment inside rectangle (Liang-Barsky)."""
    dx, dy = x2 - x1, y2 - y1
    t0, t1 = 0.0, 1.0
    for p, q in ((-dx, x1 - rx0), (dx, rx1 - x1), (-dy, y1 - ry0), (dy, ry1 - y1)):
        if p == 0:
            if q < 0:
                return 0.0
        else:
            t = q / p
            if p < 0:
                if t > t1:
                    return 0.0
                t0 = max(t0, t)
            else:
                if t < t0:
                    return 0.0
                t1 = min(t1, t)
    return max(0.0, t1 - t0) * hypot(dx, dy)


def _adiff(a, b):
    return abs((a - b + 180.0) % 360.0 - 180.0)


def _ang(dx, dy):
    """Direction of a pixel vector as a maths angle in degrees (0 = right, 90 = up)."""
    return degrees(atan2(-dy, dx)) % 360.0


def _rays(obs, X, Y):
    """Directions (maths degrees) of drawn strokes leaving the point (X, Y)."""
    out = []
    for ax, ay, bx, by, _ in obs.segs:
        dx, dy = bx - ax, by - ay
        L2 = dx * dx + dy * dy
        t = min(1.0, max(0.0, ((X - ax) * dx + (Y - ay) * dy) / L2))
        if hypot(X - (ax + t * dx), Y - (ay + t * dy)) > 2.4:
            continue
        if hypot(X - ax, Y - ay) > 3.0:
            out.append(_ang(ax - X, ay - Y))
        if hypot(X - bx, Y - by) > 3.0:
            out.append(_ang(bx - X, by - Y))
    ded = []
    for a in out:
        if all(_adiff(a, b) > 3.0 for b in ded):
            ded.append(a)
    return ded


_COMPASS = {"e": 0, "ne": 45, "n": 90, "nw": 135, "w": 180, "sw": 225, "s": 270, "se": 315}


def _cands(L, obs):
    """Candidate label centres [(cx, cy, preference_cost)] for a movable label."""
    out = []
    if L.kind == "free":
        return L.cands
    if L.kind == "point":
        X, Y, r = L.ax, L.ay, L.r
        if L.fixed is not None:                       # explicit dx, dy (dy up)
            return [(X + L.fixed[0], Y - L.fixed[1], 0.0)]
        rays = _rays(obs, X, Y)
        hint = _COMPASS.get(L.pos, L.pos) if L.pos is not None else None
        for gi, g in enumerate((r + 3.5, r + 8.0, r + 14.0, r + 22.0, r + 32.0, r + 44.0)):
            for k in range(36):
                th = 10.0 * k
                ux, uy = cos(radians(th)), -sin(radians(th))
                D = g + L.ext(-ux, -uy)
                clear = min([_adiff(th, a) for a in rays] + [90.0])
                pref = 9.0 * (1 - min(clear, 90.0) / 90.0) + 2.4 * gi + 0.006 * _adiff(th, 40)
                if hint is not None:
                    pref += 0.12 * _adiff(th, hint)
                out.append((X + ux * D, Y + uy * D, pref))
        return out
    if L.kind == "along":                              # beside a segment, at parameter t
        x1, y1, x2, y2 = L.seg
        ln = hypot(x2 - x1, y2 - y1) or 1.0
        dx, dy = (x2 - x1) / ln, (y2 - y1) / ln
        nl = (dy, -dx)                                 # visual left of the direction of travel
        t0 = L.t0
        ts = sorted({round(min(0.95, max(0.05, t0 + d)), 3) for d in
                     (0, .05, -.05, .1, -.1, .16, -.16, .24, -.24, .34, -.34, .46, -.46)})
        for t in ts:
            px, py = x1 + t * (x2 - x1), y1 + t * (y2 - y1)
            for sd in (1, -1):
                nx, ny = sd * nl[0], sd * nl[1]
                D = L.gap + L.ext(-nx, -ny)
                want = L.side if L.side is not None else None
                if want is None:
                    sp = 0.0 if ny < -0.2 else (0.8 if abs(ny) <= 0.2 and nx > 0 else 1.6)
                else:
                    sp = 0.0 if sd == want else 4.0
                out.append((px + nx * D, py + ny * D, 14.0 * abs(t - t0) + sp))
        return out
    if L.kind == "curve":                              # beside a curve: anchors (x, y, tx, ty) along its visible part
        A, n = L.anchors, len(L.anchors)
        for k in range(25):
            f = 0.04 + 0.92 * k / 24
            px, py, tx, ty = A[min(n - 1, int(f * (n - 1)))]
            for sd in (1, -1):
                nx, ny = sd * ty, -sd * tx
                D = L.gap + L.ext(-nx, -ny)
                out.append((px + nx * D, py + ny * D, 12.0 * abs(f - L.t0) + (0.0 if ny < -0.2 else 1.5)))
        return out
    if L.kind == "angle":
        for gi, g in enumerate((6.0, 11.0, 18.0, 27.0, 38.0)):
            for da in (0, -9, 9, -18, 18):
                th = L.beta + da
                ux, uy = cos(radians(th)), -sin(radians(th))
                D = L.r + g + L.ext(-ux, -uy)
                out.append((L.ax + ux * D, L.ay + uy * D, 1.3 * gi + 0.12 * abs(da)))
        return out
    raise ValueError(L.kind)


def _static_cost(L, cx, cy, obs, fboxes, sboxes, region, canvas):
    x0, y0, x1, y1 = L.box_at(cx, cy)
    c = 0.0
    for ax, ay, bx, by, hw in obs.segs:
        if max(ax, bx) < x0 - hw - 4 or min(ax, bx) > x1 + hw + 4 or max(ay, by) < y0 - hw - 4 or min(ay, by) > y1 + hw + 4:
            continue
        e = hw + L.clear
        n = _seg_rect_len(ax, ay, bx, by, x0 - e, y0 - e, x1 + e, y1 + e)
        if n > 0:
            c += 60 + 8 * n
            continue
        e = hw + L.clear + 3.2
        n = _seg_rect_len(ax, ay, bx, by, x0 - e, y0 - e, x1 + e, y1 + e)
        if n > 0:
            c += 2 + 0.2 * n
    for dx, dy, r in obs.dots:
        d = hypot(max(x0 - dx, 0, dx - x1), max(y0 - dy, 0, dy - y1))
        if d < r + 1.0:
            c += 70
        elif d < r + 3.5:
            c += 4
    for a0, b0, a1, b1 in fboxes:
        ox, oy = min(x1, a1) - max(x0, a0), min(y1, b1) - max(y0, b0)
        if ox > 0 and oy > 0:
            c += 60 + 0.2 * ox * oy
        elif ox > -1.5 and oy > -1.5:
            c += 5
    for a0, b0, a1, b1 in sboxes:                       # tick numbers: avoided, but they give way (flip / vanish)
        if min(x1, a1) - max(x0, a0) > 0 and min(y1, b1) - max(y0, b0) > 0:
            c += 22
    if canvas is not None:
        o = max(0, canvas[0] + 3 - x0) + max(0, x1 - (canvas[2] - 3)) + max(0, canvas[1] + 3 - y0) + max(0, y1 - (canvas[3] - 3))
        if o > 0:
            c += 8 + 1.2 * o
    if region is not None:
        o = max(0, region[0] - x0) + max(0, x1 - region[2]) + max(0, region[1] - y0) + max(0, y1 - region[3])
        c += L.rw * o
    return c


def _place(ctx, warns, region=None, canvas=None):
    """Choose a position for every movable label (greedy + iterated refinement); tick numbers go last
    and flip to the other side of their axis, or vanish, when a stroke or label is in the way."""
    obs, labs = ctx.obs, ctx.labels
    for O in [L for L in labs if getattr(L, "auto_o", False)]:        # the user labelled the origin himself
        if any(M is not O and M.kind == "point" and hypot(M.ax - O.ax, M.ay - O.ay) < 3.0 for M in labs):
            labs.remove(O)
    fixed = [L for L in labs if L.kind == "fixed"]
    ticks = [L for L in labs if L.kind == "tick"]
    for L in fixed:
        L.sel = (L.cx, L.cy)
    fboxes = [L.box() for L in fixed]
    sboxes = [L.box_at(*L.cands[0][:2]) for L in ticks]
    mov = [L for L in labs if L.kind not in ("fixed", "tick")]
    for L in mov:
        L.table = [(cx, cy, pref + _static_cost(L, cx, cy, obs, fboxes, sboxes, region, canvas)) for cx, cy, pref in _cands(L, obs)]
        L.sel = None
        L.cost = min(c for _, _, c in L.table)
    order = sorted(mov, key=lambda L: -L.cost)

    def dyn(L, cx, cy, others):
        x0, y0, x1, y1 = L.box_at(cx, cy)
        c = 0.0
        for a0, b0, a1, b1 in others:
            ox, oy = min(x1, a1) - max(x0, a0), min(y1, b1) - max(y0, b0)
            if ox > 0 and oy > 0:
                c += 60 + 0.2 * ox * oy
            elif ox > -2 and oy > -2:
                c += 5
        return c

    for sweep in range(4):
        seq = order if sweep == 0 else mov
        for L in seq:
            others = [M.box() for M in mov if M is not L and M.sel is not None]
            best = None
            for i, (cx, cy, c) in enumerate(L.table):
                t = c + (dyn(L, cx, cy, others) if others else 0.0)
                if best is None or t < best[0] - 1e-9:
                    best = (t, i)
            L.idx = best[1]
            L.sel = L.table[L.idx][:2]
    for L in mov:                                   # judge the final layout, not the layout at decision time
        others = [M.box() for M in mov if M is not L]
        L.cost = L.table[L.idx][2] + dyn(L, *L.sel, others)
        if L.cost >= 58:
            warns.append(f"label {L.text!r} could not be placed cleanly (overlaps a line, dot or label); "
                         f"move it with pos= / dx= dy= or enlarge the view")
    for L in fixed:                                  # free text the author placed: tell him if it sits on something
        if getattr(L, "check", False):
            others = [M.box() for M in labs if M is not L and M.sel is not None and M.kind != "tick"]
            if _static_cost(L, L.cx, L.cy, obs, others, [], None, None) >= 58:
                warns.append(f"text {L.text!r} sits on a line, dot or label; move it")
    placed = fboxes + [L.box() for L in mov]
    kept = []
    for L in ticks:
        best = None
        for cx, cy, pref in L.cands:
            c = pref + _static_cost(L, cx, cy, obs, placed, [], region, None)
            if best is None or c < best[0] - 1e-9:
                best = (c, cx, cy)
        if best[0] < 50:
            L.sel = (best[1], best[2])
            placed.append(L.box())
            kept.append(L)
        else:
            L.sel = None
    return fixed + mov + kept


# ------------------------------------------------------------------------------------ svg primitives
def _arrowhead(tx, ty, ux, uy, color=INK, L=14.0, hw=5.0, obs=None):
    bx, by = tx - ux * L, ty - uy * L
    if obs is not None:                                  # labels keep clear of the head as well
        obs.seg(tx, ty, bx, by, hw * 0.85)
    nx, ny = -uy, ux
    mx, my = bx + ux * 3.2, by + uy * 3.2
    return (f'<path d="M{tx:.2f} {ty:.2f}L{bx + nx * hw:.2f} {by + ny * hw:.2f}L{mx:.2f} {my:.2f}'
            f'L{bx - nx * hw:.2f} {by - ny * hw:.2f}Z" fill="{color}"/>')


def _style(width=SW, dashed=False, color=INK):
    cap = "butt" if dashed else "round"
    s = f'stroke="{color}" stroke-width="{width}" fill="none" stroke-linecap="{cap}" stroke-linejoin="round"'
    return s + (f' stroke-dasharray="{DASH}"' if dashed else "")


def _line_svg(x1, y1, x2, y2, **kw):
    return f'<line x1="{x1:.2f}" y1="{y1:.2f}" x2="{x2:.2f}" y2="{y2:.2f}" {_style(**kw)}/>'


def _poly_svg(pts, closed=False, **kw):
    d = "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in pts) + ("Z" if closed else "")
    return f'<path d="{d}" {_style(**kw)}/>'


def _ticks_svg(x1, y1, x2, y2, n, color=INK, obs=None):
    """n short bars across the middle of a segment (equal-length marks)."""
    ln = hypot(x2 - x1, y2 - y1) or 1.0
    ux, uy = (x2 - x1) / ln, (y2 - y1) / ln
    nx, ny = -uy, ux
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    out = []
    for i in range(n):
        o = (i - (n - 1) / 2) * 6.5
        cx, cy = mx + ux * o, my + uy * o
        a, b = (cx - nx * 5.5, cy - ny * 5.5), (cx + nx * 5.5, cy + ny * 5.5)
        out.append(_line_svg(*a, *b, width=2.0, color=color))
        if obs is not None:
            obs.seg(*a, *b, 1.2)
    return "".join(out)


def _leader_svg(L):
    """Thin leader from a far-away point label back to its dot (only when the label had to move > 30 px)."""
    if L.kind != "point" or L.fixed is not None or not hasattr(L, "ax"):
        return ""
    x0, y0, x1, y1 = L.box()
    nx, ny = min(max(L.ax, x0), x1), min(max(L.ay, y0), y1)
    d = hypot(L.ax - nx, L.ay - ny)
    if d <= 30.0:
        return ""
    ux, uy = (L.ax - nx) / d, (L.ay - ny) / d
    return _line_svg(nx + ux * 1.5, ny + uy * 1.5, L.ax - ux * (L.r + 2.5), L.ay - uy * (L.r + 2.5), width=1.2, color="#555")


class _Fig:
    def __init__(self, font=FS):
        self.font = font
        self.warnings = []
        self._items = []
        self._uid = next(_uid)

    def _add(self, layer, fn):
        self._items.append((layer, fn))

    @staticmethod
    def _txt(label, p, coords):
        if coords:
            return (label or "") + _coords(p)
        return label or None

    def _finish(self, vb, layers, ctx):
        x0, y0, x1, y1 = vb
        x0, y0 = floor(x0), floor(y0)
        W, H = int(ceil(x1 - x0 - 1e-6)), int(ceil(y1 - y0 - 1e-6))
        self.W, self.H = W, H
        defs = f"<defs>{''.join(ctx.defs)}</defs>" if ctx.defs else ""
        body = "".join("".join(l) for l in layers)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="{x0:.2f} {y0:.2f} {W} {H}" '
                f'font-family="{FONT}" style="display:block">{defs}'
                f'<rect x="{x0:.2f}" y="{y0:.2f}" width="{W}" height="{H}" fill="#fff"/>{body}</svg>')

    def save_png(self, path, scale=2, max_kb=250):
        svg = self.to_svg()
        return save_png(svg, path, self.W, self.H, scale=scale, max_kb=max_kb)

    def check(self):
        """Build and return the list of layout warnings (empty = clean)."""
        self.to_svg()
        return self.warnings


# ===================================================================================== 2D: Plane
class Plane(_Fig):
    """Coordinate plane with equal x:y scale.  Layers: grid < shade < axes < strokes < dots < text."""
    ML, MR, MT, MB = 46, 46, 34, 44
    EXT = 18                                   # axes run this far past the grid, ending in arrowheads

    def __init__(self, xmin, xmax, ymin, ymax, width=700, grid=True, step=1, max_height=640, font=FS):
        super().__init__(font)
        if not (xmax > xmin and ymax > ymin):
            raise ValueError("need xmin < xmax and ymin < ymax")
        self.xmin, self.xmax, self.ymin, self.ymax = (float(v) for v in (xmin, xmax, ymin, ymax))
        self.grid, self.step = grid, step
        self.s = min((width - self.ML - self.MR) / (self.xmax - self.xmin),
                     (max_height - self.MT - self.MB) / (self.ymax - self.ymin))
        self.pw, self.ph = self.s * (self.xmax - self.xmin), self.s * (self.ymax - self.ymin)
        self.cw, self.ch = self.ML + self.pw + self.MR, self.MT + self.ph + self.MB     # base canvas
        self.W, self.H = ceil(self.cw), ceil(self.ch)                                    # final size (set by to_svg)

    # ---- mapping
    def X(self, x):
        return self.ML + (x - self.xmin) * self.s

    def Y(self, y):
        return self.MT + (self.ymax - y) * self.s

    def px(self, p):
        return (self.X(p[0]), self.Y(p[1]))

    def _chk(self, p, what="point"):
        e = 1e-9
        if not (self.xmin - e <= p[0] <= self.xmax + e and self.ymin - e <= p[1] <= self.ymax + e):
            raise ValueError(f"{what} {_coords(p)} lies outside the view x[{fmt(self.xmin)},{fmt(self.xmax)}] "
                             f"y[{fmt(self.ymin)},{fmt(self.ymax)}]; enlarge the Plane")

    @staticmethod
    def _pt(x, y, label):
        if isinstance(x, (tuple, list)):
            if isinstance(y, str) and label is None:
                label = y
            x, y = x[0], x[1]
        return float(x), float(y), label

    # ---- furniture
    def axes(self, ticks=True, tick_step=None, labels=("x", "y"), origin=True, arrows="both"):
        """x- and y-axis with arrowheads, tick marks + numbers, axis names and the origin O."""
        def f(ctx):
            ext, both = self.EXT, arrows == "both"
            ax_, ay_ = min(max(0.0, self.xmin), self.xmax), min(max(0.0, self.ymin), self.ymax)
            X0, Y0 = self.X(ax_), self.Y(ay_)
            negx, negy = self.xmin < 0 and both, self.ymin < 0 and both
            xs = self.X(self.xmin) - (ext if negx else 0)
            xe = self.X(self.xmax) + ext
            ye = self.Y(self.ymax) - ext
            ys = self.Y(self.ymin) + (ext if negy else 0)
            out = [_line_svg(xs + (9 if negx else 0), Y0, xe - 9, Y0, width=SW_AX),
                   _line_svg(X0, ys - (9 if negy else 0), X0, ye + 9, width=SW_AX),
                   _arrowhead(xe, Y0, 1, 0, obs=ctx.obs), _arrowhead(X0, ye, 0, -1, obs=ctx.obs)]
            if negx:
                out.append(_arrowhead(xs, Y0, -1, 0, obs=ctx.obs))
            if negy:
                out.append(_arrowhead(X0, ys, 0, 1, obs=ctx.obs))
            ctx.obs.seg(xs, Y0, xe, Y0, 1.3)
            ctx.obs.seg(X0, ys, X0, ye, 1.3)
            origin_in = self.xmin <= 0 <= self.xmax and self.ymin <= 0 <= self.ymax
            # ticks and numbers
            if ticks:
                tf = FS_TICK
                ts = tick_step
                if ts is None:                   # thin the numbers so neighbours never touch
                    wide = max(_width(_runs(fmt(v)), tf) for v in (self.xmin, self.xmax, self.ymin, self.ymax))
                    k = next(m for m in (1, 2, 5, 10, 20, 50, 100, 200, 500) if m * self.s * self.step >= max(wide + 14, 30))
                    ts = self.step * k
                for axis in "xy":
                    lo, hi = (self.xmin, self.xmax) if axis == "x" else (self.ymin, self.ymax)
                    for n in range(ceil(lo / ts - 1e-9), floor(hi / ts + 1e-9) + 1):
                        v = n * ts
                        if origin_in and abs(v) < 1e-9:
                            continue
                        lab = _Lab(fmt(v), tf, "tick", color=TICKC, clear=-0.9)
                        w2 = lab.w / 2
                        if axis == "x":          # below the axis; else sidestepped along it; else above
                            X = self.X(v)
                            out.append(_line_svg(X, Y0 - 4.5, X, Y0 + 4.5, width=1.6))
                            lab.cands = [(X, Y0 + 21, 0.0), (X + w2 + 5, Y0 + 21, 2.0), (X - w2 - 5, Y0 + 21, 2.0),
                                         (X, Y0 - 21, 4.0), (X + w2 + 5, Y0 - 21, 5.5), (X - w2 - 5, Y0 - 21, 5.5)]
                        else:                    # left of the axis; else right; else sidestepped
                            Y = self.Y(v)
                            out.append(_line_svg(X0 - 4.5, Y, X0 + 4.5, Y, width=1.6))
                            lab.cands = [(X0 - 10 - w2, Y, 0.0), (X0 + 10 + w2, Y, 3.0), (X0 - 10 - w2, Y - 11, 4.0),
                                         (X0 - 10 - w2, Y + 11, 4.0), (X0 + 10 + w2, Y - 11, 6.0), (X0 + 10 + w2, Y + 11, 6.0)]
                        ctx.labels.append(lab)
            # axis names
            if labels:
                lx = _Lab(labels[0], FS, "fixed")
                lx.cx, lx.cy = xe + 8 + lx.w / 2 + 2, Y0 - 2
                ly = _Lab(labels[1], FS, "fixed")
                ly.cx, ly.cy = X0 + 8 + ly.w / 2 + 3, ye + 6
                ctx.labels += [lx, ly]
            if origin and origin_in:
                ctx.labels.append(_Lab("O", FS, "point", ax=X0, ay=Y0, r=1.0, pos="sw", auto_o=True))
            return "".join(out)
        self._add(2, f)

    def _grid_svg(self):
        st = self.step
        out = []
        for n in range(ceil(self.xmin / st - 1e-9), floor(self.xmax / st + 1e-9) + 1):
            X = self.X(n * st)
            out.append(f'<line x1="{X:.2f}" y1="{self.MT:.2f}" x2="{X:.2f}" y2="{self.MT + self.ph:.2f}"/>')
        for n in range(ceil(self.ymin / st - 1e-9), floor(self.ymax / st + 1e-9) + 1):
            Y = self.Y(n * st)
            out.append(f'<line x1="{self.ML:.2f}" y1="{Y:.2f}" x2="{self.ML + self.pw:.2f}" y2="{Y:.2f}"/>')
        return f'<g stroke="{GRIDC}" stroke-width="1.3">{"".join(out)}</g>'

    # ---- points, segments, lines
    def point(self, x, y=None, label=None, dot=True, pos=None, dx=None, dy=None, coords=False,
              hollow=False, r=DOT_R, size=None):
        """Dot at (x, y) with a label placed clear of everything.  pos='ne' (or degrees) nudges the preferred
        side; dx, dy (px, dy up) fix the label centre exactly.  coords=True appends (x, y) to the label."""
        x, y, label = self._pt(x, y, label)
        self._chk((x, y))
        text = self._txt(label, (x, y), coords)

        def f(ctx):
            X, Y = self.X(x), self.Y(y)
            svg = ""
            if dot:
                svg = (f'<circle cx="{X:.2f}" cy="{Y:.2f}" r="{r}" fill="#fff" stroke="{INK}" stroke-width="2"/>'
                       if hollow else f'<circle cx="{X:.2f}" cy="{Y:.2f}" r="{r}" fill="{INK}"/>')
                ctx.obs.dot(X, Y, r)
            if text:
                fx = None if (dx is None and dy is None) else (dx or 0, dy or 0)
                ctx.labels.append(_Lab(text, size or self.font, "point", ax=X, ay=Y, r=(r if dot else 1.5), pos=pos, fixed=fx))
            return svg
        self._add(4, f)
        return (x, y)

    def text(self, x, y, s, size=None, dx=0, dy=0, color=INK):
        """Free text centred at (x, y) (+ pixel offset dx, dy-up).  Fixed: other labels avoid it."""
        def f(ctx):
            lab = _Lab(s, size or self.font, "fixed", color=color, check=True)
            lab.cx, lab.cy = self.X(x) + dx, self.Y(y) - dy
            ctx.labels.append(lab)
        self._add(5, f)

    def segment(self, p, q, dashed=False, label=None, width=SW, arrow=False, ticks=0, side=None, where=0.5,
                color=INK, size=None):
        """Segment p-q.  label sits beside it (side='left'/'right' of p->q, where=0..1 along);
        arrow=True/'end' adds a head at q ('both' at both ends); ticks=n draws equal-length marks."""
        self._chk(p)
        self._chk(q)

        def f(ctx):
            x1, y1, x2, y2 = *self.px(p), *self.px(q)
            ln = hypot(x2 - x1, y2 - y1) or 1.0
            ux, uy = (x2 - x1) / ln, (y2 - y1) / ln
            a, b = arrow in (True, "end", "both"), arrow in ("start", "both")
            sx, sy = (x1 + ux * 9, y1 + uy * 9) if b else (x1, y1)
            ex, ey = (x2 - ux * 9, y2 - uy * 9) if a else (x2, y2)
            svg = _line_svg(sx, sy, ex, ey, width=width, dashed=dashed, color=color)
            if a:
                svg += _arrowhead(x2, y2, ux, uy, color, 12, 4.4, ctx.obs)
            if b:
                svg += _arrowhead(x1, y1, -ux, -uy, color, 12, 4.4, ctx.obs)
            if ticks:
                svg += _ticks_svg(x1, y1, x2, y2, ticks, color, ctx.obs)
            ctx.obs.seg(x1, y1, x2, y2, width / 2 + 0.2)
            if label:
                sd = {"left": 1, "right": -1}.get(side)
                ctx.labels.append(_Lab(label, size or FS - 1, "along", seg=(x1, y1, x2, y2), t0=where, side=sd, gap=6))
            return svg
        self._add(3, f)

    def marks(self, p, q, n=1):
        """n short equal-length marks across the middle of segment p-q (draws no line itself)."""
        def f(ctx):
            return _ticks_svg(*self.px(p), *self.px(q), n, INK, ctx.obs)
        self._add(3, f)

    def _clip(self, a, b, c):
        x0, x1, y0, y1 = self.xmin, self.xmax, self.ymin, self.ymax
        e, pts = 1e-9, []
        if abs(b) > 1e-12:
            pts += [(x, -(a * x + c) / b) for x in (x0, x1) if y0 - e <= -(a * x + c) / b <= y1 + e]
        if abs(a) > 1e-12:
            pts += [(-(b * y + c) / a, y) for y in (y0, y1) if x0 - e <= -(b * y + c) / a <= x1 + e]
        if len(pts) < 2:
            raise ValueError(f"line {eq_str(a, b, c)} does not cross the view")
        p, q = max(itertools.combinations(pts, 2), key=lambda t: dist(*t))
        return (p, q) if (p[0], p[1]) <= (q[0], q[1]) else (q, p)

    def line(self, a, b, c, label=None, where="end", dashed=False, arrows=True, width=SW, side=None, size=None):
        """The whole line ax + by + c = 0 clipped to the view, arrowheads at both ends.  where='end'|'start'|
        'mid'|0..1 says where along the line the label goes (end = right/upper end)."""
        p, q = self._clip(a, b, c)
        t0 = {"end": 0.84, "start": 0.16, "mid": 0.5}.get(where, where)

        def f(ctx):
            x1, y1, x2, y2 = *self.px(p), *self.px(q)
            ln = hypot(x2 - x1, y2 - y1) or 1.0
            ux, uy = (x2 - x1) / ln, (y2 - y1) / ln
            sx, sy, ex, ey = (x1 + ux * 9, y1 + uy * 9, x2 - ux * 9, y2 - uy * 9) if arrows else (x1, y1, x2, y2)
            svg = _line_svg(sx, sy, ex, ey, width=width, dashed=dashed)
            if arrows:
                svg += _arrowhead(x2, y2, ux, uy, INK, 12, 4.4, ctx.obs) + _arrowhead(x1, y1, -ux, -uy, INK, 12, 4.4, ctx.obs)
            ctx.obs.seg(x1, y1, x2, y2, width / 2 + 0.2)
            if label:
                sd = {"left": 1, "right": -1}.get(side)
                ctx.labels.append(_Lab(label, size or FS - 1, "along", seg=(x1, y1, x2, y2), t0=t0, side=sd, gap=7, rw=0.6))
            return svg
        self._add(3, f)
        return (a, b, c)

    def line_through(self, p, q, **kw):
        """Line through two points (clipped to the view)."""
        return self.line(*line_eq(p, q), **kw)

    def ray(self, p, q, label=None, dashed=False, width=SW):
        """Ray from p through q to the edge of the view, arrowhead at the far end."""
        self._chk(p)
        dx, dy = q[0] - p[0], q[1] - p[1]
        ts = ([(self.xmax - p[0]) / dx] if dx > 0 else []) + ([(self.xmin - p[0]) / dx] if dx < 0 else []) + \
             ([(self.ymax - p[1]) / dy] if dy > 0 else []) + ([(self.ymin - p[1]) / dy] if dy < 0 else [])
        t = min(ts)
        self.segment(p, (p[0] + t * dx, p[1] + t * dy), dashed=dashed, label=label, width=width, arrow=True, where=0.7)

    def polygon(self, pts, names=None, coords=False, fill=None, dashed=False, width=SW, closed=True):
        """Closed polygon; names='ABC' (or a list) also puts dots + labels on the vertices.
        fill=True or a colour shades it lightly."""
        for p in pts:
            self._chk(p, "vertex")
        if fill:
            self.shade(pts, color=None if fill is True else fill)

        def f(ctx):
            P = [self.px(p) for p in pts]
            ctx.obs.poly(P, width / 2 + 0.2, closed)
            return _poly_svg(P, closed, width=width, dashed=dashed)
        self._add(3, f)
        if names:
            for p, nm in zip(pts, names):
                self.point(p, nm, coords=coords)

    def shade(self, pts, opacity=0.15, color=None):
        """Light fill (default grey) under the grid; no outline."""
        for p in pts:
            self._chk(p, "vertex")

        def f(ctx):
            P = list(map(self.px, pts))
            ctx.shades.append((P, opacity, color or INK))
            d = "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in P) + "Z"
            return f'<path d="{d}" fill="{color or INK}" fill-opacity="{opacity}" stroke="none"/>'
        self._add(1, f)

    def right_angle(self, at, p, q, size=15):
        """Right-angle square at `at` between the rays towards p and q."""
        self._chk(at)

        def f(ctx):
            X, Y = self.px(at)
            vs = []
            for t in (p, q):
                tx, ty = self.px(t)
                n = hypot(tx - X, ty - Y) or 1.0
                vs.append(((tx - X) / n, (ty - Y) / n))
            (u1, v1), (u2, v2) = vs
            pts = [(X + u1 * size, Y + v1 * size), (X + (u1 + u2) * size, Y + (v1 + v2) * size), (X + u2 * size, Y + v2 * size)]
            ctx.obs.poly(pts, 1.2)
            return _poly_svg(pts, width=1.9)
        self._add(3, f)

    def angle_arc(self, at, p, q, label=None, r=34, arcs=1, size=None):
        """Arc (the smaller angle) at `at` between the rays towards p and q, with an optional label."""
        self._chk(at)

        def f(ctx):
            X, Y = self.px(at)
            a1, a2 = (_ang(*(c - o for c, o in zip(self.px(t), (X, Y)))) for t in (p, q))
            d = (a2 - a1 + 180.0) % 360.0 - 180.0
            out = []
            for k in range(arcs):
                rr = r + 6 * k
                pa = (X + rr * cos(radians(a1)), Y - rr * sin(radians(a1)))
                pb = (X + rr * cos(radians(a1 + d)), Y - rr * sin(radians(a1 + d)))
                out.append(f'<path d="M{pa[0]:.2f} {pa[1]:.2f}A{rr} {rr} 0 0 {0 if d > 0 else 1} {pb[0]:.2f} {pb[1]:.2f}" '
                           f'{_style(1.9)}/>')
                n = max(6, int(abs(d) / 6))
                ctx.obs.poly(tuple((X + rr * cos(radians(a1 + d * i / n)), Y - rr * sin(radians(a1 + d * i / n))) for i in range(n + 1)), 1.2)
            if label:
                ctx.labels.append(_Lab(label, size or self.font, "angle", ax=X, ay=Y, r=r + 6 * (arcs - 1), beta=a1 + d / 2))
            return "".join(out)
        self._add(3, f)

    # ---- curves (circles, conics, graphs)
    def curve(self, fn, t0, t1, n=240, dashed=False, width=SW, label=None, label_at=0.8, closed=False):
        """Parametric curve fn(t) -> (x, y), clipped to the view.  circle()/ellipse()/plot() build on this."""
        pts = [fn(t0 + (t1 - t0) * i / n) for i in range(n + 1)]

        def f(ctx):
            P = [self.px(p) for p in pts]
            vx0, vy0, vx1, vy1 = self.ML, self.MT, self.ML + self.pw, self.MT + self.ph
            cid = f"gf{ctx.uid}v"
            if not any("id=\"%s\"" % cid in d for d in ctx.defs):
                ctx.defs.append(f'<clipPath id="{cid}"><rect x="{vx0:.2f}" y="{vy0:.2f}" width="{self.pw:.2f}" height="{self.ph:.2f}"/></clipPath>')
            # thin obstacles: keep only visible pieces, ~6 px apart
            last, thin = None, []
            for x, y in P:
                if last is None or hypot(x - last[0], y - last[1]) >= 6:
                    thin.append((x, y))
                    last = (x, y)
            if P[-1] != thin[-1]:
                thin.append(P[-1])
            for a, b in zip(thin, thin[1:] + (thin[:1] if closed else [])):
                if all(vx0 - 2 <= u <= vx1 + 2 and vy0 - 2 <= v <= vy1 + 2 for u, v in (a, b)):
                    ctx.obs.seg(a[0], a[1], b[0], b[1], width / 2 + 0.2)
            svg = f'<g clip-path="url(#{cid})">{_poly_svg(P, closed, width=width, dashed=dashed)}</g>'
            if label:
                anchors = []
                for i, (x, y) in enumerate(P):
                    if vx0 + 6 <= x <= vx1 - 6 and vy0 + 6 <= y <= vy1 - 6:
                        a, b = P[max(0, i - 2)], P[min(len(P) - 1, i + 2)]
                        ln = hypot(b[0] - a[0], b[1] - a[1]) or 1.0
                        anchors.append((x, y, (b[0] - a[0]) / ln, (b[1] - a[1]) / ln))
                if anchors:
                    ctx.labels.append(_Lab(label, FS - 1, "curve", anchors=anchors, t0=label_at, gap=7, rw=0.6))
            return svg
        self._add(3, f)

    def circle(self, center, r, **kw):
        """Circle (true circle: x and y scales are equal)."""
        cx, cy = center
        self.curve(lambda t: (cx + r * cos(t), cy + r * sin(t)), 0, 2 * math.pi, n=180, closed=True, **kw)

    def ellipse(self, center, a, b, angle=0, **kw):
        """Ellipse with semi-axes a (along `angle` degrees) and b."""
        cx, cy, ca, sa = center[0], center[1], cos(radians(angle)), sin(radians(angle))
        self.curve(lambda t: (cx + a * cos(t) * ca - b * sin(t) * sa, cy + a * cos(t) * sa + b * sin(t) * ca),
                   0, 2 * math.pi, n=240, closed=True, **kw)

    def plot(self, fn, x0=None, x1=None, **kw):
        """Graph of y = fn(x) over [x0, x1] (default: the view); jumps outside the view are clipped."""
        x0 = self.xmin if x0 is None else x0
        x1 = self.xmax if x1 is None else x1
        self.curve(lambda t: (t, fn(t)), x0, x1, n=300, **kw)

    # ---- output
    def to_svg(self):
        self.warnings = []
        ctx = _Ctx(self._uid)
        layers = [[] for _ in range(6)]
        if self.grid:
            layers[0].append(self._grid_svg())
        for layer, fn in self._items:
            out = fn(ctx)
            if out:
                layers[layer].append(out)
        region = (self.ML, self.MT, self.ML + self.pw, self.MT + self.ph)
        labs = _place(ctx, self.warnings, region, (0, 0, self.cw, self.ch))
        x0, y0, x1, y1 = 0.0, 0.0, self.cw, self.ch
        for L in labs:
            layers[4].append(_leader_svg(L))
            layers[5].append(L.svg(ctx.halo(*L.sel)))
            b = L.box()
            x0, y0, x1, y1 = min(x0, b[0] - 3), min(y0, b[1] - 3), max(x1, b[2] + 3), max(y1, b[3] + 3)
        return self._finish((x0, y0, x1, y1), layers, ctx)


# ======================================================================================= 3D: Space3D
class Space3D(_Fig):
    """Oblique (cabinet) projection: x towards the viewer (lower-left, 45 deg, half scale), y right, z up.
    Points are (x, y, z) tuples.  The picture is scaled to `width` (labels included)."""

    def __init__(self, width=700, angle=45, ratio=0.5, max_height=640, font=FS, pad=12):
        super().__init__(font)
        self.width, self.max_height, self.pad = width, max_height, pad
        self.kx, self.ky = ratio * cos(radians(angle)), ratio * sin(radians(angle))
        self._pts = []                 # model points (for the extent)
        self._axes = None
        self.s = self.ox = self.oy = 0.0

    # ---- projection
    def proj(self, x, y, z):
        """Screen (u right, v up) of a model point at unit scale."""
        return (y - self.kx * x, z - self.ky * x)

    def px(self, p):
        u, v = self.proj(*p)
        return (self.ox + self.s * u, self.oy - self.s * v)

    def _note(self, *pts):
        self._pts += [tuple(float(c) for c in p) for p in pts]

    # ---- furniture
    def axes(self, lengths=None, neg=None, labels=("x", "y", "z"), origin=True):
        """Three axes with arrowheads and names; lengths=(lx, ly, lz) or automatic (just past the content);
        neg = length of the negative stubs (default 1 unit, more if the content goes negative; 0 = none)."""
        self._axes = dict(lengths=lengths, neg=neg)
        if lengths:
            self._note((lengths[0], 0, 0), (0, lengths[1], 0), (0, 0, lengths[2]))

        def f(ctx):
            L, Nn = self._axis_len(), self._axis_neg()
            out = []
            for i, name in enumerate(labels):
                tip, end = [0, 0, 0], [0, 0, 0]
                tip[i], end[i] = L[i], -Nn[i]
                (X0, Y0), (X1, Y1), (Xn, Yn) = self.px((0, 0, 0)), self.px(tip), self.px(end)
                ln = hypot(X1 - X0, Y1 - Y0)
                ux, uy = (X1 - X0) / ln, (Y1 - Y0) / ln
                ng = Nn[i] > 0
                sx, sy = (Xn + ux * 9, Yn + uy * 9) if ng else (X0, Y0)
                out.append(_line_svg(sx, sy, X1 - ux * 9, Y1 - uy * 9, width=SW_AX))
                out.append(_arrowhead(X1, Y1, ux, uy, obs=ctx.obs))
                if ng:
                    out.append(_arrowhead(Xn, Yn, -ux, -uy, obs=ctx.obs))
                ctx.obs.seg(Xn if ng else X0, Yn if ng else Y0, X1, Y1, 1.3)
                lab = _Lab(name, FS, "fixed")
                D = 9 + lab.ext(-ux, -uy)
                lab.cx, lab.cy = X1 + ux * D, Y1 + uy * D
                ctx.labels.append(lab)
            if origin:
                ctx.labels.append(_Lab("O", FS, "point", ax=self.px((0, 0, 0))[0], ay=self.px((0, 0, 0))[1], r=1.0, pos=None, auto_o=True))
            return "".join(out)
        self._add(2, f)

    def _axis_len(self):
        a = self._axes or {}
        if a.get("lengths"):
            return tuple(a["lengths"])
        m = [max([0.0] + [p[i] for p in self._pts if p[i] > 0]) for i in range(3)]
        return tuple(max(3.0, ceil(v - 1e-9) + 1.0) for v in m)

    def _axis_neg(self):
        n = (self._axes or {}).get("neg")
        if n is not None:
            return tuple(n) if isinstance(n, (tuple, list)) else (n, n, n)
        m = [max([0.0] + [-p[i] for p in self._pts if p[i] < 0]) for i in range(3)]
        return tuple(ceil(v - 1e-9) + 1.0 if v > 0 else 1.0 for v in m)

    # ---- items
    def segment3(self, p, q, dashed=False, label=None, width=SW, ticks=0, arrow=False, side=None, where=0.5, size=None):
        """Segment in space; dashed=True for hidden or construction edges."""
        self._note(p, q)

        def f(ctx):
            x1, y1, x2, y2 = *self.px(p), *self.px(q)
            ln = hypot(x2 - x1, y2 - y1) or 1.0
            ux, uy = (x2 - x1) / ln, (y2 - y1) / ln
            ex, ey = (x2 - ux * 9, y2 - uy * 9) if arrow else (x2, y2)
            svg = _line_svg(x1, y1, ex, ey, width=width, dashed=dashed)
            if arrow:
                svg += _arrowhead(x2, y2, ux, uy, INK, 12, 4.4, ctx.obs)
            if ticks:
                svg += _ticks_svg(x1, y1, x2, y2, ticks, INK, ctx.obs)
            ctx.obs.seg(x1, y1, x2, y2, width / 2 + 0.2)
            if label:
                sd = {"left": 1, "right": -1}.get(side)
                ctx.labels.append(_Lab(label, size or FS - 1, "along", seg=(x1, y1, x2, y2), t0=where, side=sd, gap=6))
            return svg
        self._add(3, f)

    def marks3(self, p, q, n=1):
        """n short equal-length marks across the middle of the segment p-q (draws no line itself)."""
        self._note(p, q)

        def f(ctx):
            return _ticks_svg(*self.px(p), *self.px(q), n, INK, ctx.obs)
        self._add(3, f)

    def point(self, x, y=None, z=None, label=None, dot=True, drops=True, feet=False, coords=False,
              pos=None, dx=None, dy=None, size=None):
        """Dot at (x, y, z).  drops=True draws the dashed coordinate box down to the axes and planes;
        'planes' (3 perpendiculars), 'xy' (foot in the xy-plane + its axis feet), 'path' (O along x, y, z).
        feet=True marks the three axis feet with their values (or feet=('A','B','C') names)."""
        if isinstance(x, (tuple, list)):
            if isinstance(y, str) and label is None:
                label = y
            x, y, z = x
        x, y, z = float(x), float(y), float(z)
        P = (x, y, z)
        self._note(P)
        segs = []
        if drops:
            F = [(0, y, z), (x, 0, z), (x, y, 0)]
            if drops is True or drops == "box":
                segs = [(P, q) for q in F] + [((0, y, z), (0, 0, z)), ((0, y, z), (0, y, 0)), ((x, 0, z), (0, 0, z)),
                                             ((x, 0, z), (x, 0, 0)), ((x, y, 0), (x, 0, 0)), ((x, y, 0), (0, y, 0))]
            elif drops == "planes":
                segs = [(P, q) for q in F]
            elif drops == "xy":
                segs = [(P, (x, y, 0)), ((x, y, 0), (x, 0, 0)), ((x, y, 0), (0, y, 0))]
            elif drops == "path":
                segs = [((x, 0, 0), (x, y, 0)), ((x, y, 0), P)]
        for a, b in segs:
            if dist(a, b) > 1e-9:
                self.segment3(a, b, dashed=True, width=2.0)
        if feet:
            names = feet if isinstance(feet, (tuple, list)) else tuple(fmt(v) for v in (x, y, z))
            for q, nm in zip(((x, 0, 0), (0, y, 0), (0, 0, z)), names):
                if dist(q, (0, 0, 0)) > 1e-9:
                    self.point3(q, nm, dot=True, size=FS_TICK + 2, r=3.4)
        self.point3(P, label, dot=dot, coords=coords, pos=pos, dx=dx, dy=dy, size=size)
        return P

    def point3(self, p, label=None, dot=True, coords=False, pos=None, dx=None, dy=None, size=None, r=DOT_R):
        """Dot (optional) + label at a 3D point, no projections."""
        p = tuple(float(c) for c in p)
        self._note(p)
        text = self._txt(label, p, coords)

        def f(ctx):
            X, Y = self.px(p)
            svg = ""
            if dot:
                svg = f'<circle cx="{X:.2f}" cy="{Y:.2f}" r="{r}" fill="{INK}"/>'
                ctx.obs.dot(X, Y, r)
            if text:
                fx = None if (dx is None and dy is None) else (dx or 0, dy or 0)
                ctx.labels.append(_Lab(text, size or self.font, "point", ax=X, ay=Y, r=(r if dot else 1.5), pos=pos, fixed=fx))
            return svg
        self._add(4, f)
        return p

    def label3(self, p, text, pos=None, dx=None, dy=None, size=None):
        """Text beside a 3D point without a dot."""
        return self.point3(p, text, dot=False, pos=pos, dx=dx, dy=dy, size=size)

    def triangle3(self, p, q, r, names=None, coords=False, fill=None, dashed=False, width=SW):
        """Triangle in space (flat: no hidden edges); names='ABC' puts dots + labels on the vertices."""
        self._note(p, q, r)
        if fill:
            self.shade3([p, q, r], color=None if fill is True else fill)

        def f(ctx):
            P = [self.px(t) for t in (p, q, r)]
            ctx.obs.poly(P, width / 2 + 0.2, True)
            return _poly_svg(P, True, width=width, dashed=dashed)
        self._add(3, f)
        if names:
            for t, nm in zip((p, q, r), names):
                self.point3(t, nm, coords=coords)

    def shade3(self, pts, opacity=0.15, color=None):
        self._note(*pts)

        def f(ctx):
            P = list(map(self.px, pts))
            ctx.shades.append((P, opacity, color or INK))
            d = "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in P) + "Z"
            return f'<path d="{d}" fill="{color or INK}" fill-opacity="{opacity}" stroke="none"/>'
        self._add(1, f)

    _BOXKEYS = ("000", "100", "010", "001", "110", "011", "101", "111")

    def box(self, origin=(0, 0, 0), dims=(1, 1, 1), names=None, coords=False, hidden=True, fill=None):
        """Cuboid with its three hidden edges dashed (the oblique view hides the vertex farthest from the viewer).
        names='OABCDEFG' labels the vertices 000,100,010,001,110,011,101,111 (digit 1 = far end along x,y,z);
        or pass a dict {'000': 'O', ...}.  coords=True adds coordinates to the names."""
        o, d = origin, dims
        V = {k: tuple(o[i] + (d[i] if k[i] == "1" else 0) for i in range(3)) for k in self._BOXKEYS}
        self._note(*V.values())
        hv = "".join("0" if c > 0 else "1" for c in (1.0, self.kx, self.ky))      # vertex hidden from the viewer
        for k, v in V.items():
            for i in range(3):
                if k[i] == "0":
                    k2 = k[:i] + "1" + k[i + 1:]
                    dashed = hidden and hv in (k, k2)
                    self.segment3(v, V[k2], dashed=dashed, width=2.0 if dashed else SW)
        if fill:
            fx = "1" if 1.0 > 0 else "0"
            fy = "1" if self.kx > 0 else "0"
            fz = "1" if self.ky > 0 else "0"
            faces = [[k for k in self._BOXKEYS if k[0] == fx], [k for k in self._BOXKEYS if k[1] == fy],
                     [k for k in self._BOXKEYS if k[2] == fz]]
            for fc in faces:                      # order the four corners around the face
                c = [V[k] for k in fc]
                cen = tuple(sum(t) / 4 for t in zip(*c))
                u0 = self.proj(*cen)
                c.sort(key=lambda t: math.atan2(self.proj(*t)[1] - u0[1], self.proj(*t)[0] - u0[0]))
                self.shade3(c, color=None if fill is True else fill)
        if names:
            nm = dict(zip(self._BOXKEYS, names)) if not isinstance(names, dict) else names
            for k, t in nm.items():
                self.point3(V[k], t, coords=coords)
        return V

    # ---- output
    def _extent_units(self):
        pts = list(self._pts)
        if self._axes is not None:
            L, N = self._axis_len(), self._axis_neg()
            for i in range(3):
                for sgn, ln in ((1, L[i]), (-1, N[i])):
                    t = [0, 0, 0]
                    t[i] = sgn * ln
                    pts.append(tuple(t))
            pts.append((0, 0, 0))
        us = [self.proj(*p) for p in pts] or [(0.0, 0.0), (1.0, 1.0)]
        return (min(u for u, _ in us), max(u for u, _ in us), min(v for _, v in us), max(v for _, v in us))

    def _render(self, s):
        umin, umax, vmin, vmax = self._extent_units()
        self.s, self.ox, self.oy = s, -umin * s, vmax * s
        self.warnings = []
        ctx = _Ctx(self._uid)
        layers = [[] for _ in range(6)]
        for layer, fn in self._items:
            out = fn(ctx)
            if out:
                layers[layer].append(out)
        labs = _place(ctx, self.warnings)
        xs, ys = [], []
        for ax, ay, bx, by, hw in ctx.obs.segs:
            xs += [ax - hw, bx + hw]
            ys += [ay - hw, by + hw]
        for x, y, r in ctx.obs.dots:
            xs += [x - r, x + r]
            ys += [y - r, y + r]
        for L in labs:
            b = L.box()
            xs += [b[0] - 3, b[2] + 3]
            ys += [b[1] - 3, b[3] + 3]
        if not xs:
            xs, ys = [0.0, 10.0], [0.0, 10.0]
        return ctx, layers, labs, (min(xs), min(ys), max(xs), max(ys))

    def to_svg(self):
        umin, umax, vmin, vmax = self._extent_units()
        gw, gh = max(umax - umin, 1e-6), max(vmax - vmin, 1e-6)
        pad = self.pad
        s = (self.width - 2 * pad - 90) / gw
        for _ in range(4):
            ctx, layers, labs, bb = self._render(s)
            ow, oh = (bb[2] - bb[0]) - gw * s, (bb[3] - bb[1]) - gh * s     # label overhang beyond the geometry
            s_new = min((self.width - 2 * pad - ow) / gw, (self.max_height - 2 * pad - oh) / gh)
            if abs(s_new - s) < 0.4:
                break
            s = s_new
        ctx, layers, labs, bb = self._render(s)
        for L in labs:
            layers[4].append(_leader_svg(L))
            layers[5].append(L.svg(ctx.halo(*L.sel)))
        return self._finish((bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad), layers, ctx)


# =========================================================================================== PNG output
_CHROME = None


def _launch(p):
    """Start Chromium: default build first, else the newest headless shell in the Playwright cache."""
    global _CHROME
    if _CHROME is None:
        env = os.environ.get("GEOFIG_CHROME")
        try:
            if env:
                raise RuntimeError
            b = p.chromium.launch(timeout=20000)
            _CHROME = ""
            return b
        except Exception:
            found = sorted(glob.glob(os.path.expanduser(
                "~/Library/Caches/ms-playwright/chromium_headless_shell-*/chrome-headless-shell-*/chrome-headless-shell")))
            _CHROME = env or (found[-1] if found else "")
    return p.chromium.launch(executable_path=_CHROME or None, timeout=30000)


def _png_job(browser, svg, path, w, h, scale, max_kb):
    for sc in (scale, 1.5, 1):
        page = browser.new_page(viewport={"width": int(w), "height": int(h)}, device_scale_factor=sc)
        try:
            page.set_content("<body style='margin:0;background:#fff'>" + svg + "</body>")
            page.screenshot(path=path, clip={"x": 0, "y": 0, "width": int(w), "height": int(h)})
        finally:
            page.close()
        if os.path.getsize(path) <= max_kb * 1024:
            return path
    warnings.warn(f"{path}: {os.path.getsize(path) // 1024} KB (over {max_kb} KB)")
    return path


def _size_of(svg):
    m = re.search(r'<svg[^>]*?\swidth="([\d.]+)"[^>]*?\sheight="([\d.]+)"', svg)
    return (math.ceil(float(m.group(1))), math.ceil(float(m.group(2)))) if m else (800, 500)


def save_pngs(jobs, scale=2, max_kb=250):
    """Render several figures with one browser: jobs = [(svg_or_fig, path), ...]."""
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        browser = _launch(p)
        try:
            for svg, path in jobs:
                if hasattr(svg, "to_svg"):
                    svg = svg.to_svg()
                w, h = _size_of(svg)
                _png_job(browser, svg, path, w, h, scale, max_kb)
        finally:
            browser.close()
    return [path for _, path in jobs]


def save_png(svg, path, width=None, height=None, scale=2, max_kb=250):
    """Render an SVG string to a PNG (white background, device scale 2, falls back to a lower scale when
    the file would exceed max_kb).  width/height default to the svg's own size."""
    from playwright.sync_api import sync_playwright
    w, h = (width, height) if width and height else _size_of(svg)
    with sync_playwright() as p:
        browser = _launch(p)
        try:
            _png_job(browser, svg, path, math.ceil(w), math.ceil(h), scale, max_kb)
        finally:
            browser.close()
    return path

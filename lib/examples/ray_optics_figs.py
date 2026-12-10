#!/usr/bin/env python
"""All pictures of the ray-optics chapter test. Re-runnable:
PY figs.py [id ...]
Writes figures/<question id>.svg and .png (2x). Plain black lines, set-up only: never the image, never the path
the student must find."""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "lib"))
from circuit_kit import doc, line, poly, text, dot, render  # noqa: E402

FS = 22
THIN = 1.4


def head(x, y, dx, dy, size=13):
    """Filled arrowhead with its tip at (x, y), pointing along (dx, dy)."""
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    bx, by = x - ux * size, y - uy * size
    px, py = -uy * size * 0.42, ux * size * 0.42
    return (f'<polygon points="{x:.1f},{y:.1f} {bx+px:.1f},{by+py:.1f} {bx-px:.1f},{by-py:.1f}" '
            f'fill="#000" stroke="none"/>')


def arrow(x1, y1, x2, y2, w=2.6):
    return line(x1, y1, x2, y2, w=w) + head(x2, y2, x2 - x1, y2 - y1)


def ray(x1, y1, x2, y2, at=0.55):
    """A light ray: line with an arrowhead part-way along it."""
    mx, my = x1 + (x2 - x1) * at, y1 + (y2 - y1) * at
    return line(x1, y1, x2, y2) + head(mx, my, x2 - x1, y2 - y1, size=15)


def hdim(x1, x2, y, label, dy=-16, size=FS):
    """Horizontal dimension: thin double-headed arrow with end ticks and its label."""
    out = line(x1, y, x2, y, w=THIN) + head(x1, y, -1, 0, 10) + head(x2, y, 1, 0, 10)
    out += line(x1, y - 8, x1, y + 8, w=THIN) + line(x2, y - 8, x2, y + 8, w=THIN)
    return out + text((x1 + x2) / 2, y + dy, label, size=size)


def vdim(x, y1, y2, label, dx=12, anchor="start", size=FS):
    out = line(x, y1, x, y2, w=THIN) + head(x, y1, 0, -1, 10) + head(x, y2, 0, 1, 10)
    out += line(x - 8, y1, x + 8, y1, w=THIN) + line(x - 8, y2, x + 8, y2, w=THIN)
    return out + text(x + dx, (y1 + y2) / 2, label, size=size, anchor=anchor)


def axis(x1, x2, y):
    return line(x1, y, x2, y, w=THIN, dash="14 5 3 5")


def lens(x, y, h=80, b=14):
    """Thin convex lens (two arcs) centred at (x, y), half-height h."""
    r = (h * h + b * b) / (2 * b)
    return (f'<path d="M {x:.1f} {y-h:.1f} A {r:.1f} {r:.1f} 0 0 1 {x:.1f} {y+h:.1f} '
            f'A {r:.1f} {r:.1f} 0 0 1 {x:.1f} {y-h:.1f} Z" fill="#fff"/>')


def arc_pts(cx, cy, r, a1, a2, n=40):
    """Points on a circle, angles in degrees measured from +x towards +y (down on the screen)."""
    return [(cx + r * math.cos(math.radians(a1 + (a2 - a1) * i / n)),
             cy + r * math.sin(math.radians(a1 + (a2 - a1) * i / n))) for i in range(n + 1)]


def hatch_curve(pts, cx, cy, away=True, every=4, length=11, fixed=None):
    """Short hatch strokes on the back of a curved mirror (the side away from / towards the centre)."""
    out = ""
    for i in range(1, len(pts) - 1, every):
        x, y = pts[i]
        nx, ny = x - cx, y - cy
        L = math.hypot(nx, ny)
        nx, ny = nx / L, ny / L
        if not away:
            nx, ny = -nx, -ny
        tx, ty = -ny, nx
        if fixed:                       # all strokes parallel (same absolute direction)
            out += line(x, y, x + fixed[0] * length, y + fixed[1] * length, w=THIN)
            continue
        out += line(x, y, x + (nx + 0.6 * tx) * length, y + (ny + 0.6 * ty) * length, w=THIN)
    return out


def hatch_h(x1, x2, y, up=True, step=16, length=11):
    out = ""
    x = x1 + 6
    s = -1 if up else 1
    while x < x2:
        out += line(x, y, x + 7, y + s * length, w=THIN)
        x += step
    return out


def eye(x, y, s=1.0):
    """Small eye symbol looking down, centred at (x, y)."""
    w = 26 * s
    return (f'<path d="M {x-w:.1f} {y:.1f} Q {x:.1f} {y-18*s:.1f} {x+w:.1f} {y:.1f} '
            f'Q {x:.1f} {y+18*s:.1f} {x-w:.1f} {y:.1f} Z" fill="#fff"/>' + dot(x, y, 6 * s))


def obj_arrow(x, y, h=44):
    return arrow(x, y, x, y - h, w=3.2)


def nts(w, h, s="(not to scale)"):
    return text(w - 14, h - 18, s, size=20, anchor="end")


def sub(base, s):
    return f'{base}<tspan dy="6" font-size="16">{s}</tspan>'


FIGS = {}


def fig(qid, w, h):
    def deco(fn):
        FIGS[qid] = (fn, w, h)
        return fn
    return deco


# ---------------------------------------------------------------- Q6 concave mirror under water
@fig("ro-ct-06", 700, 510)
def q6():
    xl, xr, top, bot = 200, 480, 110, 423
    ys, yp, cx = 180, 420, 340          # water surface, pole level (12 cm = 240 px), axis
    o = poly([(xl, top), (xl, bot), (xr, bot), (xr, top)])
    o += line(xl, ys, xr, ys)
    R = 260
    pts = arc_pts(cx, yp - R, R, 90 - 22.6, 90 + 22.6, 40)
    o += poly(pts, w=3.2) + hatch_curve(pts, cx, yp - R, away=True, every=3, fixed=(-0.6, 1.0))
    o += line(cx, 70, cx, yp, w=THIN, dash="14 5 3 5")
    yb = yp - 160                       # bead 8.0 cm above the pole
    o += dot(cx, yb, 6) + text(cx + 16, yb - 4, "bead", anchor="start")
    o += eye(cx, 52) + text(cx + 40, 52, "eye", anchor="start")
    o += text(xl + 14, ys + 26, "water", anchor="start")
    # dimensions, outside the tank
    o += line(xr, ys, 560, ys, w=1, dash="4 4") + line(cx, yp, 560, yp, w=1, dash="4 4")
    o += vdim(545, ys, yp, "12 cm")
    o += line(cx, yb, 140, yb, w=1, dash="4 4") + line(cx, yp, 140, yp, w=1, dash="4 4")
    o += vdim(155, yb, yp, "8.0 cm", dx=-12, anchor="end")
    o += text(cx, 458, "concave mirror, radius of curvature 24 cm")
    o += nts(700, 510)
    return o


# ---------------------------------------------------------------- Q9 ray on two layers
@fig("ro-ct-09", 700, 430)
def q9():
    x1, x2, y0, y1, y2 = 50, 560, 170, 250, 370     # 40 px per cm: glass 2.0 cm, liquid 3.0 cm
    o = line(x1, y0, x2, y0) + line(x1, y1, x2, y1) + line(x1, y2, x2, y2)
    px = 250
    L = 150
    sx, sy = px - L * math.sin(math.radians(60)), y0 - L * math.cos(math.radians(60))
    o += ray(sx, sy, px, y0)
    o += line(px, 40, px, y0, w=THIN, dash="7 5")
    a = arc_pts(px, y0, 46, -150, -90, 20)          # from the ray (150 deg up-left) to the normal (up)
    o += poly(a, w=THIN) + text(px - 34, y0 - 72, "60°")
    o += text(x2 - 10, 120, "air", anchor="end")
    o += text(x2 - 10, (y0 + y1) / 2, "glass, refractive index 1.5", anchor="end")
    o += text(x2 - 10, (y1 + y2) / 2, "liquid, refractive index √3", anchor="end")
    o += vdim(590, y0, y1, "2.0 cm") + vdim(590, y1, y2, "3.0 cm")
    return o


# ---------------------------------------------------------------- Q17 glass block in a liquid
@fig("ro-ct-17", 700, 400)
def q17():
    xe, xr, yt, yb = 250, 660, 140, 260
    ym = (yt + yb) / 2
    o = line(xe, yt, xr, yt) + line(xe, yb, xr, yb) + line(xe, yt, xe, yb)
    # broken right end (the block is long)
    o += poly([(xr, yt), (xr - 10, yt + 30), (xr + 10, yt + 60), (xr - 10, yt + 90), (xr, yb)], w=THIN)
    o += line(xe - 150, ym, xe + 60, ym, w=THIN, dash="7 5")
    ang = 45
    L = 170
    sx, sy = xe - L * math.cos(math.radians(ang)), ym - L * math.sin(math.radians(ang))
    o += ray(sx, sy, xe, ym)
    a = arc_pts(xe, ym, 62, 180, 180 + ang, 20)
    o += poly(a, w=THIN) + text(xe - 82, ym - 28, "i", italic=True, size=24)
    o += text(70, ym + 60, "air")
    o += text(xe - 6, yb + 30, "end face", anchor="end", size=20)
    o += text((xe + xr) / 2 + 20, ym, "glass, refractive index 1.60")
    o += text((xe + xr) / 2 + 20, yt - 48, "liquid, refractive index 1.28")
    o += text((xe + xr) / 2 + 20, yb + 62, "liquid, refractive index 1.28")
    o += nts(700, 400)
    return o


# ---------------------------------------------------------------- Q25 convex end of a glass rod
@fig("ro-ct-25", 720, 340)
def q25():
    y = 180
    cx, r = 410, 70                      # 7 px per cm: R = 10 cm, object 30 cm from the pole
    xp, xo = cx - r, cx - r - 210
    o = axis(30, 700, y)
    pts = arc_pts(cx, y, r, 90, 270, 50)
    o += poly(pts)
    xr = 690
    o += line(cx, y - r, xr, y - r) + line(cx, y + r, xr, y + r)
    o += poly([(xr, y - r), (xr - 10, y - r + 35), (xr + 10, y - r + 70), (xr - 10, y - r + 105), (xr, y + r)], w=THIN)
    o += obj_arrow(xo, y, 46) + text(xo, y - 64, "2.0 mm") + text(xo, y + 24, "object", size=20)
    o += hdim(xo, xp, y + 58, "30 cm", dy=22)
    o += dot(cx, y, 4.5)
    ex, ey = cx + r * math.cos(math.radians(-125)), y + r * math.sin(math.radians(-125))
    o += line(cx, y, ex, ey, w=THIN) + head(ex, ey, ex - cx, ey - y, 10)
    o += text(cx + 12, y - 34, "10 cm", anchor="start")
    o += text(110, 40, "air")
    o += text(575, y + 34, "glass, refractive", size=20) + text(575, y + 58, "index 1.5", size=20)
    o += text(cx + r + 60, y - r - 26, "glass rod")
    o += nts(720, 340)
    return o


# ---------------------------------------------------------------- Q28 Newton's formula
@fig("ro-ct-28", 720, 300)
def q28():
    y, xl = 160, 330
    xf1, xf2, xo, xi = xl - 120, xl + 120, xl - 220, xl + 280
    o = axis(30, 700, y) + lens(xl, y, 82, 14)
    for x, lab in ((xf1, sub("F", "1")), (xf2, sub("F", "2"))):
        o += line(x, y - 8, x, y + 8) + text(x, y + 30, lab)
    o += dot(xo, y, 5.5) + text(xo, y + 30, "object", size=20)
    o += dot(xi, y, 5.5) + text(xi, y + 30, "image", size=20)
    o += hdim(xo, xf1, y - 46, "5.0 cm") + hdim(xf2, xi, y - 46, "20 cm")
    o += text(xl, 36, "convex lens")
    o += nts(720, 300)
    return o


# ---------------------------------------------------------------- Q43 mirror on a wall, eye, ball path (top view)
@fig("ro-ct-43", 720, 540)
def q43():
    yw, xn = 80, 320
    o = line(50, yw, 640, yw) + hatch_h(50, 640, yw, up=True)
    o += text(600, yw - 34, "wall", anchor="end")
    o += line(xn - 60, yw + 5, xn + 60, yw + 5, w=7)          # the mirror, 40 cm wide
    o += line(xn, yw + 5, xn, 500, w=THIN, dash="14 5 3 5")
    o += text(xn + 10, 330, "central normal", anchor="start", size=20)
    o += hdim(xn - 60, xn + 60, yw + 40, "")
    o += text(xn + 74, yw + 40, "40 cm", anchor="start")
    o += text(xn - 74, yw + 30, "mirror", anchor="end", size=20)
    xe, ye = xn - 90, 230
    o += dot(xe, ye, 7) + text(xe - 12, ye - 24, "eye", anchor="end")
    o += line(xe, ye, 110, ye, w=1, dash="4 4")
    o += vdim(125, yw, ye, "1.0 m", dx=-12, anchor="end")
    o += line(xe, ye, xe, ye + 52, w=1, dash="4 4")
    o += hdim(xe, xn, ye + 44, "30 cm", dy=22)
    yb = 450
    o += line(50, yb, 640, yb, w=THIN, dash="9 6")
    o += f'<circle cx="150" cy="{yb}" r="11" fill="#fff"/>' + text(150, yb + 30, "ball")
    o += text(470, yb + 28, "path of the ball", size=20)
    o += vdim(590, yw, yb, "3.0 m", dx=-12, anchor="end")
    o += text(14, 520, "top view", size=20, anchor="start")
    o += nts(720, 540)
    return o


# ---------------------------------------------------------------- Q45 rod along the axis of a lens
@fig("ro-ct-45", 720, 330)
def q45():
    y, xl = 130, 560                    # 25 px per cm
    xa, xb = xl - 14 * 25, xl - 12 * 25
    o = axis(30, 700, y) + lens(xl, y, 82, 14)
    o += line(xa, y, xb, y, w=8) + text((xa + xb) / 2, y - 26, "rod")
    o += line(xb, y, xb, 222, w=1, dash="4 4") + line(xa, y, xa, 282, w=1, dash="4 4")
    o += line(xl, y + 82, xl, 282, w=1, dash="4 4")
    o += hdim(xb, xl, 210, "12 cm") + hdim(xa, xl, 270, "14 cm")
    o += text(700, 26, "convex lens, focal length 10 cm", anchor="end")
    return o


# ---------------------------------------------------------------- Q47 coin under water and oil
@fig("ro-ct-47", 640, 520)
def q47():
    xl, xr, top, bot = 150, 430, 110, 460
    yw, yo = 340, 170                   # water 12 cm; oil thickness unknown
    o = poly([(xl, top), (xl, bot), (xr, bot), (xr, top)])
    o += line(xl, yw, xr, yw) + line(xl, yo, xr, yo)
    cx = (xl + xr) / 2
    o += line(cx - 22, bot - 5, cx + 22, bot - 5, w=8) + text(cx, bot - 28, "coin", size=20)
    o += text(cx, yo + 60, "oil") + text(cx, yo + 88, "refractive index 1.5", size=20)
    o += text(cx, yw + 34, "water") + text(cx, yw + 62, "refractive index 4/3", size=20)
    o += line(xr, yo, 500, yo, w=1, dash="4 4") + line(xr, yw, 500, yw, w=1, dash="4 4")
    o += line(xr, bot, 500, bot, w=1, dash="4 4")
    o += vdim(485, yo, yw, "?", size=26) + vdim(485, yw, bot, "12 cm")
    o += eye(cx, 52) + text(cx + 40, 52, "eye", anchor="start")
    o += nts(640, 520)
    return o


# ---------------------------------------------------------------- Q50 glass sphere and a point object
@fig("ro-ct-50", 720, 360)
def q50():
    y, cx, r = 160, 520, 90             # 15 px per cm: radius 6.0 cm, object 18 cm from the nearer surface
    xo = cx - r - 270
    o = axis(30, 700, y)
    o += f'<circle cx="{cx}" cy="{y}" r="{r}" fill="none"/>'
    o += dot(xo, y, 5.5) + text(xo, y - 26, "object")
    o += hdim(xo, cx - r, y + 46, "18 cm", dy=22)
    o += dot(cx, y, 4)
    ex, ey = cx + r * math.cos(math.radians(-50)), y + r * math.sin(math.radians(-50))
    o += line(cx, y, ex, ey, w=THIN) + head(ex, ey, ex - cx, ey - y, 10)
    o += text(cx - 6, y - 40, "6.0 cm", anchor="end")
    o += text(cx, y + r + 34, "glass sphere, refractive index 1.5")
    o += text(110, 40, "air")
    return o


# ---------------------------------------------------------------- Q52 plano-convex lens on a plate, water in the gap
@fig("ro-ct-52", 700, 420)
def q52():
    cx, yt, yp = 330, 150, 220          # flat top of the lens, top of the plate
    hw = 150
    R = (hw * hw + (yp - yt) ** 2) / (2 * (yp - yt))
    half = math.degrees(math.asin(hw / R))
    pts = arc_pts(cx, yp - R, R, 90 - half, 90 + half, 60)
    o = poly(pts) + line(cx - hw, yt, cx + hw, yt)
    # glass plate
    o += f'<rect x="90" y="{yp}" width="480" height="40" fill="none"/>'
    # water edges (held in the thin gap)
    o += f'<path d="M {cx-hw} {yt} Q {cx-hw+14} {yt+38} {cx-hw-6} {yp}"/>'
    o += f'<path d="M {cx+hw} {yt} Q {cx+hw-14} {yt+38} {cx+hw+6} {yp}"/>'
    o += text(cx, yt + 22, "glass lens", size=20)
    o += text(cx, 44, "plano-convex lens, refractive index 1.5")
    o += line(cx + 60, 60, cx + 40, yt - 4, w=THIN)
    # leader to the water
    wx, wy = cx + hw - 22, yp - 12
    o += line(wx, wy, 560, 130, w=THIN) + dot(wx, wy, 3)
    o += text(566, 92, "water,", anchor="start", size=20) + text(566, 116, "refractive", anchor="start", size=20)
    o += text(566, 140, "index 4/3", anchor="start", size=20)
    # leader to the curved face
    k = pts[44]
    o += line(k[0], k[1], 150, 330, w=THIN) + head(k[0], k[1], k[0] - 150, k[1] - 330, 10)
    o += text(40, 350, "curved face, radius of curvature 30 cm", anchor="start")
    o += text(560, yp + 64, "flat glass plate", anchor="end")
    o += nts(700, 420)
    return o


# ---------------------------------------------------------------- Q53 object and two convex lenses
@fig("ro-ct-53", 720, 340)
def q53():
    y = 170                              # 7.6 px per cm
    xo = 70
    x1, x2 = xo + 30 * 7.6, xo + 65 * 7.6
    o = axis(30, 700, y) + lens(x1, y, 80, 14) + lens(x2, y, 80, 14)
    o += obj_arrow(xo, y, 46) + text(xo + 6, y - 66, "object")
    for x in (x1, x2):
        o += text(x, 40, "convex lens") + text(x, 66, "focal length 10 cm", size=20)
    o += line(xo, y, xo, 300, w=1, dash="4 4") + line(x1, y + 80, x1, 300, w=1, dash="4 4")
    o += line(x2, y + 80, x2, 300, w=1, dash="4 4")
    o += hdim(xo, x1, 288, "30 cm") + hdim(x1, x2, 288, "35 cm")
    return o


def mirror_v(xp, y, concave_to_left, h=84, R=200):
    """Spherical mirror with pole (xp, y), reflecting side facing left. concave_to_left: concave towards the lens."""
    half = math.degrees(math.asin(h / R))
    if concave_to_left:                 # centre on the left, pole is the rightmost point
        cx = xp - R
        pts = arc_pts(cx, y, R, -half, half, 40)
        return poly(pts, w=3.2) + hatch_curve(pts, cx, y, away=True, every=3, fixed=(1.0, 0.6))
    cx = xp + R                         # convex towards the left: centre on the right
    pts = arc_pts(cx, y, R, 180 - half, 180 + half, 40)
    return poly(pts, w=3.2) + hatch_curve(pts, cx, y, away=False, every=3, fixed=(1.0, 0.6))


# ---------------------------------------------------------------- Q54 lens + concave mirror, light returns
@fig("ro-ct-54", 720, 360)
def q54():
    y, xo, xl, xm = 180, 70, 250, 560   # gap drawn 41 cm at the 24 cm scale: matches neither 48 nor 68
    o = axis(30, 700, y) + lens(xl, y, 80, 14)
    o += obj_arrow(xo, y, 46) + text(xo + 6, y - 66, "object")
    o += mirror_v(xm, y, True)
    o += text(xl, 40, "convex lens") + text(xl, 66, "focal length 16 cm", size=20)
    o += text(xm + 20, 40, "concave mirror", anchor="end") + text(xm + 20, 66, "radius of curvature 20 cm", size=20, anchor="end")
    o += line(xo, y, xo, 318, w=1, dash="4 4") + line(xl, y + 80, xl, 318, w=1, dash="4 4")
    o += line(xm, y, xm, 318, w=1, dash="4 4")
    o += hdim(xo, xl, 306, "24 cm") + hdim(xl, xm, 306, "?", size=26)
    o += nts(720, 360).replace(f'y="{360-18:.1f}"', 'y="346.0"')
    return o


# ---------------------------------------------------------------- Q55 lens + convex mirror
@fig("ro-ct-55", 720, 380)
def q55():
    y, xo = 180, 70                      # 8.75 px per cm
    xl = xo + 16 * 8.75
    xm = xl + 38 * 8.75
    o = axis(30, 700, y) + lens(xl, y, 80, 14)
    o += obj_arrow(xo, y, 46) + text(xo + 6, y - 66, "object")
    o += mirror_v(xm, y, False)
    o += text(xl + 20, 40, "convex lens") + text(xl + 20, 66, "focal length 12 cm", size=20)
    o += text(xm + 10, 40, "convex mirror") + text(xm + 10, 66, "radius of curvature 40 cm", size=20)
    o += line(xo, y, xo, 318, w=1, dash="4 4") + line(xl, y + 80, xl, 318, w=1, dash="4 4")
    o += line(xm, y, xm, 318, w=1, dash="4 4")
    o += hdim(xo, xl, 306, "16 cm") + hdim(xl, xm, 306, "38 cm")
    o += nts(720, 380)
    return o


# ---------------------------------------------------------------- Q60 two parallel mirrors, entering ray
@fig("ro-ct-60", 720, 360)
def q60():
    x1, x2, yu, yl = 170, 640, 120, 200
    o = line(x1, yu, x2, yu, w=3.2) + hatch_h(x1, x2, yu, up=True)
    o += line(x1, yl, x2, yl, w=3.2) + hatch_h(x1, x2, yl, up=False)
    t = math.tan(math.radians(37))
    sx = 40
    ex = x1 + 62
    o += line(sx, yu - (x1 - sx) * t, ex, yu + (ex - x1) * t) + head(ex, yu + (ex - x1) * t, 1, t, 15)
    mx = 105
    o += head(mx, yu - (x1 - mx) * t, 1, t, 15)
    a = arc_pts(x1, yu, 46, 0, 37, 16)
    o += poly(a, w=THIN) + text(x1 + 74, yu + 22, "37°")
    o += text(24, 80, "ray", anchor="start")
    o += line(x1, yl, x1, 282, w=1, dash="4 4") + line(x2, yl, x2, 282, w=1, dash="4 4")
    o += hdim(x1, x2, 270, "60 cm", dy=22)
    o += line(x2, yu, 690, yu, w=1, dash="4 4") + line(x2, yl, 690, yl, w=1, dash="4 4")
    o += vdim(676, yu, yl, "4.0 cm", dx=-12, anchor="end")
    o += text((x1 + x2) / 2 + 40, yu - 36, "mirror") + text((x1 + x2) / 2 - 60, yl + 34, "mirror")
    o += nts(720, 360)
    return o


def main(only):
    os.makedirs(os.path.join(HERE, "figures"), exist_ok=True)
    for qid, (fn, w, h) in FIGS.items():
        if only and qid not in only:
            continue
        svg = doc(w, h, fn())
        open(os.path.join(HERE, "figures", qid + ".svg"), "w", encoding="utf-8").write(svg)
        render(svg, os.path.join(HERE, "figures", qid + ".png"), w, h, scale=2)
        print("drew", qid)


if __name__ == "__main__":
    main(set(sys.argv[1:]))

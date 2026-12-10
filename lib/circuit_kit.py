# SVG figure helpers for Electricity Test A Part 1 (NCERT-style symbols). Pure string building; render() needs
# Playwright (run with PY, without -I so this module imports).
from pathlib import Path

STROKE = 2.6
FONT = "Helvetica, Arial, sans-serif"
MINUS = "−"


def doc(w, h, body):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<rect x="0" y="0" width="{w}" height="{h}" fill="#fff"/>'
            f'<g font-family="{FONT}" fill="none" stroke="#000" stroke-width="{STROKE}" stroke-linecap="round" '
            f'stroke-linejoin="round">{body}</g></svg>')


def line(x1, y1, x2, y2, w=STROKE, dash=None, color="#000"):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="{color}" stroke-width="{w}"{d}/>'


def poly(points, w=STROKE, color="#000"):
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polyline points="{pts}" stroke="{color}" stroke-width="{w}" fill="none"/>'


def text(x, y, s, size=22, anchor="middle", weight="normal", italic=False, color="#000"):
    st = ' font-style="italic"' if italic else ""
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}"{st} '
            f'fill="{color}" stroke="none" dominant-baseline="middle">{s}</text>')


def dot(x, y, r=4.5):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#000" stroke="none"/>'


def resistor_h(x1, x2, y, label=None, label_dy=-24, size=22):
    """Zigzag resistor between (x1,y) and (x2,y), leads included."""
    L = x2 - x1
    lead = L * 0.18
    a, b = x1 + lead, x2 - lead
    n = 6
    step = (b - a) / n
    pts = [(x1, y), (a, y)]
    for i in range(n):
        pts.append((a + step * (i + 0.5), y + (-11 if i % 2 == 0 else 11)))
    pts += [(b, y), (x2, y)]
    out = poly(pts)
    if label:
        out += text((x1 + x2) / 2, y + label_dy, label, size=size)
    return out


def cell_h(x, y, plus_left=True, labels=True):
    """One cell on a horizontal wire: long thin plate (+) and short thick plate (-), 16 px apart, centred at x.
    Returns (svg, x_left_terminal, x_right_terminal)."""
    xl, xr = x - 8, x + 8
    long_x, short_x = (xl, xr) if plus_left else (xr, xl)
    out = line(long_x, y - 24, long_x, y + 24, w=2.6) + line(short_x, y - 12, short_x, y + 12, w=7)
    if labels:
        out += text(long_x + (-14 if plus_left else 14), y - 30, "+", size=24)
        out += text(short_x + (14 if plus_left else -14), y - 30, MINUS, size=24)
    return out, xl, xr


def battery_h(x_left, y, n, gap=34, plus_left=True, label=None):
    """n cells in series on a horizontal wire starting at x_left. Returns (svg, x_left_terminal, x_right_terminal)."""
    out = ""
    xs = [x_left + 8 + i * gap for i in range(n)]
    for i, xc in enumerate(xs):
        s, l, r = cell_h(xc, y, plus_left=plus_left, labels=False)
        out += s
        if i:
            out += line(xs[i - 1] + 8, y, l, y)
    xl, xr = xs[0] - 8, xs[-1] + 8
    # + and - at the battery ends only
    if plus_left:
        out += text(xl - 14, y - 30, "+", size=24) + text(xr + 14, y - 30, MINUS, size=24)
    else:
        out += text(xl - 14, y - 30, MINUS, size=24) + text(xr + 14, y - 30, "+", size=24)
    if label:
        out += text((xl + xr) / 2, y + 42, label, size=22)
    return out, xl, xr


def key_h(x, y, label="K"):
    """Closed plug key centred at x on a horizontal wire (circle with plug dot). Returns (svg, x_left, x_right)."""
    r = 12
    out = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff"/>' + dot(x, y, 4)
    if label:
        out += text(x, y - 28, label, size=22)
    return out, x - r, x + r


def meter(x, y, letter, plus_side, vertical):
    """Meter circle (radius 22) with its letter; plus_side in {'top','bottom','left','right'} marks the + terminal.
    Returns (svg, end_a, end_b) where the ends are the contact points (top/bottom or left/right)."""
    r = 22
    out = f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="#fff"/>' + text(x, y + 1, letter, size=24, weight="bold")
    if vertical:
        a, b = (x, y - r), (x, y + r)
        top_sign = "+" if plus_side == "top" else MINUS
        bot_sign = MINUS if plus_side == "top" else "+"
        out += text(x + 34, y - 18, top_sign, size=24) + text(x + 34, y + 18, bot_sign, size=24)
    else:
        a, b = (x - r, y), (x + r, y)
        left_sign = "+" if plus_side == "left" else MINUS
        right_sign = MINUS if plus_side == "left" else "+"
        out += text(x - 30, y - 26, left_sign, size=24) + text(x + 30, y - 26, right_sign, size=24)
    return out, a, b


def render(svg, png_path, w, h, scale=2):
    from playwright.sync_api import sync_playwright
    Path(png_path).parent.mkdir(parents=True, exist_ok=True)
    import glob
    with sync_playwright() as p:
        try:
            browser = p.chromium.launch()
        except Exception:   # the venv's Playwright expects an older headless shell than the one in the cache
            exe = sorted(glob.glob(str(Path.home() / "Library/Caches/ms-playwright/chromium_headless_shell-*/"
                                       "chrome-headless-shell-mac-arm64/chrome-headless-shell")))[-1]
            browser = p.chromium.launch(executable_path=exe)
        page = browser.new_page(viewport={"width": w, "height": h}, device_scale_factor=scale)
        page.set_content("<html><body style='margin:0;background:#fff'>" + svg + "</body></html>")
        page.locator("svg").screenshot(path=str(png_path))
        browser.close()


# ------------------------------------------------------------------------------------------------ graphs
def graph(x0, y0, w, h, xmax, ymax, xstep, ystep, xlabel, ylabel, xfmt=str, yfmt=str, grid=True):
    """Axes with origin at (x0, y0) (SVG coords; y up = smaller y). Returns (svg, to_px) with to_px(xv, yv)."""
    sx, sy = w / xmax, h / ymax

    def to_px(xv, yv):
        return x0 + xv * sx, y0 - yv * sy

    out = ""
    if grid:
        k = 1
        while k * xstep <= xmax + 1e-9:
            px, _ = to_px(k * xstep, 0)
            out += line(px, y0, px, y0 - h, w=1, color="#c8c8c8")
            k += 1
        k = 1
        while k * ystep <= ymax + 1e-9:
            _, py = to_px(0, k * ystep)
            out += line(x0, py, x0 + w, py, w=1, color="#c8c8c8")
            k += 1
    # axes with arrowheads
    out += line(x0, y0, x0 + w + 30, y0) + line(x0, y0, x0, y0 - h - 30)
    ax, ay = x0 + w + 30, y0
    out += f'<polygon points="{ax},{ay} {ax-14},{ay-7} {ax-14},{ay+7}" fill="#000" stroke="none"/>'
    bx, by = x0, y0 - h - 30
    out += f'<polygon points="{bx},{by} {bx-7},{by+14} {bx+7},{by+14}" fill="#000" stroke="none"/>'
    # ticks + numbers
    k = 1
    while k * xstep <= xmax + 1e-9:
        px, _ = to_px(k * xstep, 0)
        out += line(px, y0, px, y0 + 7) + text(px, y0 + 24, xfmt(k * xstep), size=20)
        k += 1
    k = 1
    while k * ystep <= ymax + 1e-9:
        _, py = to_px(0, k * ystep)
        out += line(x0 - 7, py, x0, py) + text(x0 - 12, py, yfmt(k * ystep), size=20, anchor="end")
        k += 1
    out += text(x0 - 14, y0 + 22, "0", size=20, anchor="end")
    out += text(x0 + w / 2, y0 + 58, xlabel, size=22)
    out += text(x0 + 10, y0 - h - 34, ylabel, size=22, anchor="start")
    return out, to_px

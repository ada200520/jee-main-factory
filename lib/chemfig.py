#!/usr/bin/env python3
"""chemfig - organic structures and reaction schemes by code: RDKit -> one SVG -> PNG (Playwright, in a subprocess).
Run with CHEM = PY (WITHOUT -I; it has rdkit). `sys.path.insert(0, FACT + "/lib"); from chemfig import *`.
`Scene.to_svg()` needs no browser; `save_png` / `save_pngs` call PWV (focus-lab-omr venv, Playwright) through lib/svg2png.py.
One look for every figure: plain black bond-line drawing on white, ONE bond length everywhere, no colours, no gradients.

Build a figure as a row of items (left to right, centred vertically):
    s = Scene()
    s.row([M("CC(O)C", label="A"), Arrow(top="conc. H2SO4", bottom="443 K"), M("CC=C"), Plus(), M("O", methyl=True, name="H2O")])
    s.save_png("f.png")
Items: M(smiles, label=, name=, methyl=, rotate=, flip=, hl=, bond=)  a molecule (label = a letter shown under it; name = text under it);
       Arrow(top=, bottom=, length=, kind="forward"|"resonance"|"equilibrium"|"back");  Plus();  Text(s, size=);  Gap(px).
Curved arrows (electron movement) go on top once the row is placed:
    s.curve(s.atom(0, 3), s.bond_mid(0, 1, 2), bend=0.5, head="full"|"half")   # start / end are scene points
    s.fission(i, a, b, kind="hetero"|"homo", toward=b)   # bond a-b of molecule i breaking (draw it with bond=60)
    s.atom(i, k) = scene point of atom k of the i-th molecule in the row; s.bond_mid(i, a, b) = middle of the bond a-b.
Text inside figures: ASCII, `H2O` style (digits after a letter become subscripts), `^+` `^-` for charges, `->` is not translated (use Arrow).
Checking helpers (RDKit): canon, same, formula, n_sigma_pi, hybridisations, alkene_products, substitution_degree, n_alpha_h.
"""
from __future__ import annotations

import html
import json
import math
import os
import re
import subprocess
import tempfile

from rdkit import Chem
from rdkit.Chem import rdDepictor, rdMolDescriptors
from rdkit.Chem.Draw import rdMolDraw2D

PWV = os.environ.get("PACK_PY") or __import__("sys").executable   # the pack's own Python has Playwright
HERE = os.path.dirname(os.path.abspath(__file__))
BOND = 34.0          # bond length in px for every molecule
INK = "#111111"
FONT = "Inter, 'Helvetica Neue', Helvetica, Arial, sans-serif"
LABEL_SIZE = 17
PAD = 14


# ------------------------------------------------------------------------------------------------ text
def _rich(s: str, x: float, y: float, size=LABEL_SIZE, anchor="middle", weight="400") -> str:
    """SVG <text> with subscripts for digits after letters/brackets and superscripts after ^ (^+ ^- ^2+)."""
    out, i, sub = [], 0, False
    s = str(s)
    while i < len(s):
        c = s[i]
        if c == "^":
            j = i + 1
            m = re.match(r"\^(\d*[+\-]|\([^)]*\)|[+\-]|\d+)", s[i:])
            if m:
                out.append(f'<tspan baseline-shift="super" font-size="{size * 0.68:.1f}">{html.escape(m.group(1))}</tspan>')
                i += len(m.group(0))
                continue
        if c.isdigit() and i > 0 and (s[i - 1].isalpha() or s[i - 1] in ")]" or (s[i - 1].isdigit() and sub)):
            out.append(f'<tspan baseline-shift="sub" font-size="{size * 0.68:.1f}">{c}</tspan>')
            sub = True
        else:
            out.append(html.escape(c))
            sub = False
        i += 1
    return (f'<text x="{x:.1f}" y="{y:.1f}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" '
            f'text-anchor="{anchor}" fill="{INK}">{"".join(out)}</text>')


def _text_w(s: str, size=LABEL_SIZE) -> float:
    plain = re.sub(r"\^(\d*[+\-]|\([^)]*\)|[+\-]|\d+)", "-", str(s))
    return 0.58 * size * len(plain) + 4


# ------------------------------------------------------------------------------------------------ molecules
_NUM = re.compile(r"(-?\d+\.?\d*)[ ,](-?\d+\.?\d*)")


def _bbox_of(svg: str):
    xs, ys = [], []
    for d in re.findall(r"\sd=['\"]([^'\"]+)['\"]", svg):
        for a, b in _NUM.findall(d):
            xs.append(float(a)); ys.append(float(b))
    for cx, cy, rx, ry in re.findall(r"<ellipse[^>]*?cx=['\"]([\d.\-]+)['\"][^>]*?cy=['\"]([\d.\-]+)['\"][^>]*?rx=['\"]([\d.\-]+)['\"][^>]*?ry=['\"]([\d.\-]+)['\"]", svg):
        xs += [float(cx) - float(rx), float(cx) + float(rx)]; ys += [float(cy) - float(ry), float(cy) + float(ry)]
    if not xs:
        raise ValueError("empty drawing")
    return min(xs), min(ys), max(xs), max(ys)


def _rotate(m, deg):
    conf = m.GetConformer()
    a = math.radians(deg)
    for i in range(m.GetNumAtoms()):
        p = conf.GetAtomPosition(i)
        conf.SetAtomPosition(i, (p.x * math.cos(a) - p.y * math.sin(a), p.x * math.sin(a) + p.y * math.cos(a), 0))


def draw_mol(smiles: str, methyl=False, rotate=0, flip=False, hl=None, bond=BOND):
    """-> dict(svg=inner svg, bbox, atoms={idx: (x, y)}) in the molecule's own canvas coordinates (not yet moved)."""
    m = Chem.MolFromSmiles(smiles)
    if m is None:
        raise ValueError(f"bad SMILES: {smiles}")
    rdDepictor.SetPreferCoordGen(True)
    rdDepictor.Compute2DCoords(m)
    if flip:
        conf = m.GetConformer()
        for i in range(m.GetNumAtoms()):
            p = conf.GetAtomPosition(i); conf.SetAtomPosition(i, (-p.x, p.y, 0))
    if rotate:
        _rotate(m, rotate)
    W, H = 1000, 700
    d = rdMolDraw2D.MolDraw2DSVG(W, H)
    o = d.drawOptions()
    o.fixedBondLength = bond
    o.bondLineWidth = 2.0
    o.multipleBondOffset = 0.14
    o.clearBackground = False
    o.useBWAtomPalette()
    o.padding = 0.0
    o.explicitMethyl = bool(methyl)
    o.fixedFontSize = 16
    o.minFontSize = 16
    o.maxFontSize = 16
    o.annotationFontScale = 0.6
    o.legendFontSize = 16
    if hl:
        o.setHighlightColour((0.85, 0.85, 0.85, 1.0))
        d.DrawMolecule(m, highlightAtoms=list(hl), highlightAtomColors={i: (0.85, 0.85, 0.85, 1.0) for i in hl})
    else:
        d.DrawMolecule(m)
    d.FinishDrawing()
    svg = d.GetDrawingText()
    inner = svg.split("<!-- END OF HEADER -->", 1)[-1].rsplit("</svg>", 1)[0]
    atoms = {i: (d.GetDrawCoords(i).x, d.GetDrawCoords(i).y) for i in range(m.GetNumAtoms())}
    return dict(svg=inner, bbox=_bbox_of(inner), atoms=atoms, mol=m)


# ------------------------------------------------------------------------------------------------ items
class M:
    def __init__(self, smiles, label=None, name=None, methyl=False, rotate=0, flip=False, hl=None, bond=BOND):
        self.smiles, self.label, self.name = smiles, label, name
        self.d = draw_mol(smiles, methyl=methyl, rotate=rotate, flip=flip, hl=hl, bond=bond)
        x0, y0, x1, y1 = self.d["bbox"]
        self.w, self.h = x1 - x0, y1 - y0
        self.caption = ("(" + label + ")") if label and len(label) <= 2 else label
        self.under = [t for t in (self.caption, name) if t]
        self.x = self.y = 0.0     # top-left of the molecule's bbox in the scene (set by Scene.row)
        self.ox, self.oy = x0, y0

    def width(self):
        return max(self.w, max((_text_w(t, LABEL_SIZE - 1) for t in self.under), default=0))

    def up(self):
        return self.h / 2

    def down(self, maxh=None):
        h = self.h if maxh is None else maxh
        return h / 2 + (6 + 22 * len(self.under) if self.under else 0)

    def pt(self, k):
        ax, ay = self.d["atoms"][k]
        return (self.x + (ax - self.ox), self.y + (ay - self.oy))


class Arrow:
    def __init__(self, top=None, bottom=None, length=96, kind="forward"):
        self.top, self.bottom, self.length, self.kind = top, bottom, length, kind

    def width(self):
        return max(self.length, _text_w(self.top or "", LABEL_SIZE - 3) + 14, _text_w(self.bottom or "", LABEL_SIZE - 3) + 14)

    def up(self):
        return 28 if self.top else 8

    def down(self, maxh=None):
        return 30 if self.bottom else 8


class Plus:
    def width(self):
        return 22

    def up(self):
        return 12

    def down(self, maxh=None):
        return 12


class Text:
    def __init__(self, s, size=LABEL_SIZE):
        self.s, self.size = s, size

    def width(self):
        return _text_w(self.s, self.size)

    def up(self):
        return self.size * 0.8

    def down(self, maxh=None):
        return self.size * 0.5


class Gap:
    def __init__(self, px):
        self.px = px

    def width(self):
        return self.px

    def up(self):
        return 0

    def down(self, maxh=None):
        return 0


# ------------------------------------------------------------------------------------------------ scene
def _arrow_head(x, y, direction, size=9):
    """filled arrow head at (x, y) pointing along direction (+1 right, -1 left)."""
    return (f'<polygon points="{x:.1f},{y:.1f} {x - direction * size:.1f},{y - size * 0.45:.1f} '
            f'{x - direction * size:.1f},{y + size * 0.45:.1f}" fill="{INK}"/>')


class Scene:
    def __init__(self, gap=20, margin=PAD):
        self.gap, self.margin = gap, margin
        self.parts: list[str] = []
        self.mols: list[M] = []
        self.W = self.H = 0
        self._over: list[str] = []

    # ---- layout: one row of items, centred on one line; returns the y where a next row may start
    def row(self, items, y=None, x0=None):
        gaps = [self.gap] * (len(items) - 1)
        for k, it in enumerate(items):
            if isinstance(it, Gap):
                if k > 0: gaps[k - 1] = 0
                if k < len(gaps): gaps[k] = 0
        maxh = max((it.h for it in items if isinstance(it, M)), default=0)
        base = self.margin if y is None else y
        mid = base + max(it.up() for it in items)
        bottom = mid + max(it.down(maxh) for it in items)
        x = self.margin if x0 is None else x0
        cap_y = mid + maxh / 2 + 20
        for k, it in enumerate(items):
            w = it.width()
            if isinstance(it, M):
                it.x = x + (w - it.w) / 2
                it.y = mid - it.h / 2
                self.parts.append(f'<g transform="translate({it.x - it.ox:.1f},{it.y - it.oy:.1f})">{it.d["svg"]}</g>')
                yy = cap_y
                for t in it.under:
                    self.parts.append(_rich(t, x + w / 2, yy, size=LABEL_SIZE - 1, weight="600" if t == it.caption else "400"))
                    yy += 22
                self.mols.append(it)
            elif isinstance(it, Arrow):
                self._arrow(it, x, mid, w)
            elif isinstance(it, Plus):
                self.parts.append(_rich("+", x + w / 2, mid + 7, size=22))
            elif isinstance(it, Text):
                self.parts.append(_rich(it.s, x + w / 2, mid + it.size * 0.35, size=it.size))
            x += w + (gaps[k] if k < len(gaps) else 0)
        self.W = max(self.W, x + self.margin)
        self.H = max(self.H, bottom + self.margin)
        return bottom + self.margin

    def _arrow(self, a: Arrow, x, mid, w):
        x0, x1 = x + (w - a.length) / 2, x + (w + a.length) / 2
        sw = 'stroke="%s" stroke-width="2" fill="none"' % INK
        if a.kind == "forward":
            self.parts.append(f'<line x1="{x0:.1f}" y1="{mid:.1f}" x2="{x1 - 7:.1f}" y2="{mid:.1f}" {sw}/>' + _arrow_head(x1, mid, 1))
        elif a.kind == "back":
            self.parts.append(f'<line x1="{x0 + 7:.1f}" y1="{mid:.1f}" x2="{x1:.1f}" y2="{mid:.1f}" {sw}/>' + _arrow_head(x0, mid, -1))
        elif a.kind == "resonance":
            self.parts.append(f'<line x1="{x0 + 7:.1f}" y1="{mid:.1f}" x2="{x1 - 7:.1f}" y2="{mid:.1f}" {sw}/>' + _arrow_head(x1, mid, 1) + _arrow_head(x0, mid, -1))
        elif a.kind == "equilibrium":
            yt, yb = mid - 3.5, mid + 3.5      # top: half arrow to the right (barb above); bottom: half arrow to the left (barb below)
            self.parts.append(
                f'<line x1="{x0:.1f}" y1="{yt:.1f}" x2="{x1:.1f}" y2="{yt:.1f}" {sw}/>'
                f'<polyline points="{x1 - 9:.1f},{yt - 5:.1f} {x1:.1f},{yt:.1f}" {sw}/>'
                f'<line x1="{x0:.1f}" y1="{yb:.1f}" x2="{x1:.1f}" y2="{yb:.1f}" {sw}/>'
                f'<polyline points="{x0 + 9:.1f},{yb + 5:.1f} {x0:.1f},{yb:.1f}" {sw}/>')
        if a.top:
            self.parts.append(_rich(a.top, x + w / 2, mid - 9, size=LABEL_SIZE - 3))
        if a.bottom:
            self.parts.append(_rich(a.bottom, x + w / 2, mid + 22, size=LABEL_SIZE - 3))

    def atom(self, i, k):
        return self.mols[i].pt(k)

    def bond_mid(self, i, a, b):
        p, q = self.mols[i].pt(a), self.mols[i].pt(b)
        return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)

    # ---- curved arrows (electron movement), drawn after the row
    def curve(self, p, q, bend=0.45, head="full", side="up", trim_start=0, trim_end=0):
        """Quadratic curve from p to q; bend = sagitta as a fraction of the length; side = 'up' (default) | 'down' | +1 | -1 picks the side;
        head = 'full' (pair of electrons) or 'half' (single electron, fish-hook); trim_start / trim_end (px) keep it off atom labels."""
        (x0, y0), (x1, y1) = p, q
        L0 = math.hypot(x1 - x0, y1 - y0) or 1.0
        ux, uy = (x1 - x0) / L0, (y1 - y0) / L0
        x0, y0, x1, y1 = x0 + ux * trim_start, y0 + uy * trim_start, x1 - ux * trim_end, y1 - uy * trim_end
        mx, my = (x0 + x1) / 2, (y0 + y1) / 2
        dx, dy = x1 - x0, y1 - y0
        L = math.hypot(dx, dy) or 1.0
        nx, ny = -dy / L, dx / L
        sg = side if isinstance(side, (int, float)) else ((1 if ny < 0 else -1) if side == "up" else (-1 if ny < 0 else 1))
        cx, cy = mx + sg * nx * bend * L, my + sg * ny * bend * L
        # shorten the end a little so the head touches the target
        t = 0.97
        ex = (1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t * t * x1
        ey = (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t * t * y1
        ang = math.atan2(y1 - ey, x1 - ex)
        hx, hy = x1, y1
        s = 8
        if head == "full":
            pts = [(hx, hy), (hx - s * math.cos(ang - 0.45), hy - s * math.sin(ang - 0.45)),
                   (hx - s * math.cos(ang + 0.45), hy - s * math.sin(ang + 0.45))]
            hd = f'<polygon points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="{INK}"/>'
        else:   # half head: one barb only
            bx, by = hx - s * math.cos(ang - 0.45), hy - s * math.sin(ang - 0.45)
            hd = f'<polyline points="{bx:.1f},{by:.1f} {hx:.1f},{hy:.1f}" stroke="{INK}" stroke-width="2" fill="none"/>'
        self._over.append(f'<path d="M {x0:.1f},{y0:.1f} Q {cx:.1f},{cy:.1f} {ex:.1f},{ey:.1f}" stroke="{INK}" stroke-width="1.8" fill="none"/>' + hd)
        return self

    def fission(self, i, a, b, kind="hetero", toward=None, bend=0.8, trim=13):
        """Bond a-b of molecule i breaking: kind='hetero' = ONE full-headed arrow from the bond to atom `toward` (default b);
        kind='homo' = TWO half-headed arrows from the bond, one to each atom. Draw the molecule with bond=60 so the arrows have room."""
        mid, pa, pb = self.bond_mid(i, a, b), self.atom(i, a), self.atom(i, b)
        if kind == "hetero":
            self.curve(mid, pa if toward == a else pb, bend=bend, head="full", trim_end=trim)
        else:
            self.curve(mid, pa, bend=bend, head="half", trim_end=trim)
            self.curve(mid, pb, bend=bend, head="half", trim_end=trim)
        return self

    def note(self, x, y, s, size=LABEL_SIZE - 2, anchor="middle"):
        self._over.append(_rich(s, x, y, size=size, anchor=anchor))
        return self

    # ---- output
    def to_svg(self):
        W, H = math.ceil(self.W), math.ceil(self.H)
        body = "".join(self.parts) + "".join(self._over)
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">'
                f'<rect width="{W}" height="{H}" fill="#fff"/>{body}</svg>')

    def save_svg(self, path):
        open(path, "w").write(self.to_svg())
        return path

    def save_png(self, path, scale=2):
        return save_pngs([(self, path)], scale=scale)[0]


def save_pngs(jobs, scale=2, max_kb=250):
    """jobs = [(Scene_or_svg_string, png_path), ...]; one browser for all (PWV subprocess)."""
    items = []
    with tempfile.TemporaryDirectory() as td:
        for k, (s, path) in enumerate(jobs):
            svg = s.to_svg() if hasattr(s, "to_svg") else s
            sp = os.path.join(td, f"f{k}.svg")
            open(sp, "w").write(svg)
            items.append([sp, path])
        r = subprocess.run([PWV, os.path.join(HERE, "svg2png.py"), json.dumps(items), str(scale), str(max_kb)],
                           capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError("svg2png failed: " + (r.stderr or r.stdout)[-600:])
    return [p for _, p in jobs]


# ------------------------------------------------------------------------------------------------ checking helpers
def _m(smi, h=False):
    m = Chem.MolFromSmiles(smi)
    if m is None:
        raise ValueError("bad SMILES " + smi)
    return Chem.AddHs(m) if h else m


def canon(smi):
    return Chem.MolToSmiles(_m(smi))


def same(a, b):
    return canon(a) == canon(b)


def formula(smi):
    return rdMolDescriptors.CalcMolFormula(_m(smi))


def n_sigma_pi(smi):
    """(sigma, pi) bonds counting every C-H and every other bond; aromatic rings counted by their Kekule form."""
    m = _m(smi, h=True)
    Chem.Kekulize(m, clearAromaticFlags=True)
    sigma = m.GetNumBonds()
    pi = sum(int(round(b.GetBondTypeAsDouble())) - 1 for b in m.GetBonds())
    return sigma, pi


def hybridisations(smi):
    """{atom index (heavy atoms, SMILES order): 'sp'|'sp2'|'sp3'} - RDKit's own assignment."""
    m = _m(smi)
    return {a.GetIdx(): str(a.GetHybridization()).lower() for a in m.GetAtoms() if a.GetAtomicNum() > 1}


def substitution_degree(alkene_smi):
    """Largest number of carbon substituents on a C=C (ethene 0, propene 1, but-2-ene 2, 2-methylbut-2-ene 3, tetrasubstituted 4)."""
    m = _m(alkene_smi)
    best = 0
    for b in m.GetBonds():
        if b.GetBondType() == Chem.BondType.DOUBLE and b.GetBeginAtom().GetAtomicNum() == 6 and b.GetEndAtom().GetAtomicNum() == 6:
            n = 0
            for a in (b.GetBeginAtom(), b.GetEndAtom()):
                n += sum(1 for nb in a.GetNeighbors() if nb.GetIdx() not in (b.GetBeginAtomIdx(), b.GetEndAtomIdx()) and nb.GetAtomicNum() == 6)
            best = max(best, n)
    return best


def alkene_products(smi, lg="O", stereo=False):
    """All alkenes from beta elimination of an alcohol (lg='O' = the OH) or an alkyl halide (lg='Cl'|'Br'|'I'):
    dict canonical SMILES -> substitution degree. stereo=True lists E and Z of a product separately.
    Skeleton rearrangements (carbocation shifts) are NOT enumerated: reason about them yourself."""
    from rdkit.Chem.EnumerateStereoisomers import EnumerateStereoisomers, StereoEnumerationOptions
    m = _m(smi)
    out = {}
    for a in m.GetAtoms():
        if a.GetSymbol() != lg or a.GetDegree() != 1:
            continue
        c = a.GetNeighbors()[0]
        if c.GetAtomicNum() != 6:
            continue
        for b in c.GetNeighbors():
            if b.GetIdx() == a.GetIdx() or b.GetAtomicNum() != 6 or b.GetTotalNumHs() < 1:
                continue
            rw = Chem.RWMol(m)
            rw.GetBondBetweenAtoms(c.GetIdx(), b.GetIdx()).SetBondType(Chem.BondType.DOUBLE)
            rw.RemoveAtom(a.GetIdx())
            try:
                p = rw.GetMol(); Chem.SanitizeMol(p)
            except Exception:
                continue
            if stereo:
                for iso in EnumerateStereoisomers(p, options=StereoEnumerationOptions(onlyUnassigned=True, unique=True)):
                    k = Chem.MolToSmiles(iso); out[k] = substitution_degree(k)
            else:
                k = Chem.MolToSmiles(p); out[k] = substitution_degree(k)
    return out


def n_alpha_h(smi, atom_idx):
    """Hydrogens on the carbons attached to atom atom_idx (the alpha hydrogens of a carbocation / alkene carbon)."""
    m = _m(smi)
    a = m.GetAtomWithIdx(atom_idx)
    return sum(n.GetTotalNumHs() for n in a.GetNeighbors() if n.GetAtomicNum() == 6)

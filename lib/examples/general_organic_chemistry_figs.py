#!/usr/bin/env python3
"""figs.py - every picture of the general-organic-chemistry test. Re-runnable.
Run: PY figs.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(os.path.dirname(HERE), "lib"))
import chemfig as cf
from chemfig import *
from rdkit import Chem
from rdkit.Chem import rdDepictor

FIG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "figures")   # (chemfig's * import replaces HERE)
os.makedirs(FIG, exist_ok=True)
JOBS = []
_MFS, _C2D = Chem.MolFromSmiles, rdDepictor.Compute2DCoords


def MX(mol, keep=False, **kw):
    """an M item from a ready RDKit mol (explicit H kept, group labels, own coordinates)."""
    Chem.MolFromSmiles = lambda s, *a, **k: Chem.Mol(mol)
    if keep:
        rdDepictor.Compute2DCoords = lambda m, *a, **k: 0
    try:
        return M("custom", **kw)
    finally:
        Chem.MolFromSmiles, rdDepictor.Compute2DCoords = _MFS, _C2D


def nitro(smi, **kw):
    """the molecule `smi` drawn with every nitro group written NO2 (the group is cut out of the checked SMILES by RDKit)."""
    m = _MFS(smi)
    out = Chem.ReplaceSubstructs(m, Chem.MolFromSmarts("[N+](=O)[O-]"), _MFS("*"), replaceAll=True)[0]
    Chem.SanitizeMol(out)
    n = 0
    for a in out.GetAtoms():
        if a.GetAtomicNum() == 0:
            a.SetProp("_displayLabel", "NO<sub>2</sub>"); a.SetProp("_displayLabelW", "O<sub>2</sub>N"); n += 1
    assert n == len(m.GetSubstructMatches(Chem.MolFromSmarts("[N+](=O)[O-]"))) and n >= 1, smi
    return MX(out, **kw)


def withH(smi, **kw):
    p = Chem.SmilesParserParams(); p.removeHs = False
    return MX(Chem.MolFromSmiles(smi, p), **kw)


def cat(smi, **kw):
    """a carbocation whose C+ carries ONE hydrogen: write it CH+ (RDKit alone prints a bare C+)."""
    m = _MFS(smi); n = 0
    for a in m.GetAtoms():
        if a.GetSymbol() == "C" and a.GetFormalCharge() == 1 and a.GetTotalNumHs() == 1:
            a.SetProp("_displayLabel", "CH<sup>+</sup>"); a.SetProp("_displayLabelW", "<sup>+</sup>HC"); n += 1
    assert n == 1, smi
    return MX(m, **kw)


rdDepictor.SetPreferCoordGen(True)


def up_angle(smi, patt):
    """degrees to rotate so that the bond (ring atom -> atom matching patt's first atom) points straight up: narrow, phone-friendly."""
    import math
    m = _MFS(smi); _C2D(m)
    c, n = m.GetSubstructMatch(Chem.MolFromSmarts(patt))[:2]
    pc, pn = m.GetConformer().GetAtomPosition(c), m.GetConformer().GetAtomPosition(n)
    return 90 - math.degrees(math.atan2(pc.y - pn.y, pc.x - pn.x))


def anion(scene_items, smi, **kw):
    """an O- anion with the O written plain; returns (item, index of O-) so the minus can be put on the far side of O, larger."""
    m = _MFS(smi)
    (o,) = [a.GetIdx() for a in m.GetAtoms() if a.GetFormalCharge() == -1]
    m.GetAtomWithIdx(o).SetProp("_displayLabel", "O"); m.GetAtomWithIdx(o).SetProp("_displayLabelW", "O")
    nb = m.GetAtomWithIdx(o).GetNeighbors()[0].GetIdx()
    it = MX(m, **kw); scene_items.append((it, o, nb)); return it


def minus(scene, i, o, nb, d=17):
    import math
    (x, y), (xn, yn) = scene.atom(i, o), scene.atom(i, nb)
    scene.note(x + (15 if x > xn else -15), y - 6, "\u2212", size=20)      # raised, on the side of O away from the bond


def check(drawn, other, fml):
    assert same(drawn, other), (drawn, other)
    assert formula(drawn) == fml, (drawn, formula(drawn), fml)
    return drawn


def out(qid, scene):
    scene.save_svg(os.path.join(FIG, qid + ".svg")) if hasattr(scene, "save_svg") else open(os.path.join(FIG, qid + ".svg"), "w").write(scene)
    JOBS.append((scene, os.path.join(FIG, qid + ".png")))


# ---------------------------------------------------------------- 03: 2-chloro-4-hydroxybenzaldehyde (the ring the words describe)
smi = check("O=Cc1ccc(O)cc1Cl", "Oc1ccc(C=O)c(Cl)c1", "C7H5ClO2")
m = Chem.MolFromSmiles(smi)
# Cl on the carbon next to the CHO carbon; OH para to it
assert m.HasSubstructMatch(Chem.MolFromSmarts("O=[CH]c1c(Cl)cc([OH])cc1"))
s = Scene(); s.row([withH("[H]C(=O)c1ccc(O)cc1Cl")]); out("goc-ct-03", s)
assert same("[H]C(=O)c1ccc(O)cc1Cl", smi)

# ---------------------------------------------------------------- 14: three structures of methanamide
I, II, III = "[H]C([O-])=[NH2+]", "[H][C+]([O-])N", "[H]C(=O)N"      # atom order H, C, O, N in all three
for x in (I, II, III):
    assert formula(x) == "CH3NO", (x, formula(x))
assert same(III, "NC=O")
mI, mII = Chem.MolFromSmiles(I), Chem.MolFromSmiles(II)
assert sorted((a.GetSymbol(), a.GetFormalCharge()) for a in mI.GetAtoms()) == [("C", 0), ("N", 1), ("O", -1)]
assert sorted((a.GetSymbol(), a.GetFormalCharge()) for a in mII.GetAtoms()) == [("C", 1), ("N", 0), ("O", -1)]
def res3(smi, lab, ref=[]):
    """the three structures on ONE set of atom positions (resonance structures differ only in electrons)."""
    p = Chem.SmilesParserParams(); p.removeHs = False
    mol = _MFS(smi, p); _C2D(mol)
    if ref:
        for i in range(4):
            mol.GetConformer().SetAtomPosition(i, ref[0].GetConformer().GetAtomPosition(i))
    else:
        ref.append(mol)
    assert [a.GetSymbol() for a in mol.GetAtoms()] == ["H", "C", "O", "N"]
    it = MX(mol, keep=True, label=lab)
    it.caption = "(" + lab + ")"; it.under = [it.caption]
    return it
s = Scene(gap=56); s.row([res3(III, "III")][:0] + [res3(I, "I"), res3(II, "II"), res3(III, "III")]); out("goc-ct-14", s)

# ---------------------------------------------------------------- 16: P, Q, R cations
P = check("[CH+]1C=CC=C1", "C1=C[CH+]C=C1", "C5H5+")
Q = check("[CH+]1C=CC=CC=C1", "C1=CC=C[CH+]C=C1", "C7H7+")
R = check("C=CC=C[CH2+]", "[CH2+]C=CC=C", "C5H7+")
s = Scene(gap=48); s.row([cat(P, label="P"), cat(Q, label="Q"), M(R, label="R", methyl=True)]); out("goc-ct-16", s)

# ---------------------------------------------------------------- 18: benzyl cations P-T
B = {"P": check("[CH2+]c1ccccc1", "c1ccc([CH2+])cc1", "C7H7+"),
     "Q": check("[CH2+]c1ccc([N+](=O)[O-])cc1", "[O-][N+](=O)c1ccc([CH2+])cc1", "C7H6NO2+"),
     "R": check("[CH2+]c1ccc(OC)cc1", "COc1ccc([CH2+])cc1", "C8H9O+"),
     "S": check("[CH2+]c1cccc(OC)c1", "COc1cccc([CH2+])c1", "C8H9O+"),
     "T": check("[CH2+]c1ccc(C)cc1", "Cc1ccc([CH2+])cc1", "C8H9+")}
para = lambda g: Chem.MolFromSmarts("[CH2+]c1ccc(%s)cc1" % g)
meta = lambda g: Chem.MolFromSmarts("[CH2+]c1cccc(%s)c1" % g)
assert _MFS(B["Q"]).HasSubstructMatch(para("[N+]")) and _MFS(B["R"]).HasSubstructMatch(para("O[CH3]"))
assert _MFS(B["S"]).HasSubstructMatch(meta("O[CH3]")) and not _MFS(B["S"]).HasSubstructMatch(para("O"))
assert _MFS(B["T"]).HasSubstructMatch(para("[CH3]"))
s = Scene(gap=56)       # two per row, CH2+ on top: fits a 340 px phone column without shrinking the charges
ua = lambda k: up_angle(B[k], "[CH2+]c")
y = s.row([M(B["P"], label="P", methyl=True, rotate=ua("P")), nitro(B["Q"], label="Q", methyl=True, rotate=ua("Q"))])
y = s.row([M(B["R"], label="R", methyl=True, rotate=ua("R")), M(B["S"], label="S", methyl=True, rotate=ua("S"))], y=y)
s.row([M(B["T"], label="T", methyl=True, rotate=ua("T"))], y=y)
print("18 width 1x", s.W)
out("goc-ct-18", s)

# ---------------------------------------------------------------- 19: carbocations P-S
H = {"P": check("[CH+](c1ccccc1)c1ccccc1", "c1ccc([CH+]c2ccccc2)cc1", "C13H11+"),
     "Q": check("[CH3+]", "[CH3+]", "CH3+"),
     "R": check("[C+](c1ccccc1)(c1ccccc1)c1ccccc1", "c1ccc([C+](c2ccccc2)c2ccccc2)cc1", "C19H15+"),
     "S": check("[CH2+]c1ccccc1", "c1ccc([CH2+])cc1", "C7H7+")}
s = Scene(gap=56)
y = s.row([cat(H["P"], label="P"), M(H["Q"], label="Q", methyl=True)])
s.row([M(H["R"], label="R", methyl=True), M(H["S"], label="S", methyl=True, rotate=up_angle(H["S"], "[CH2+]c"))], y=y)
print("19 width 1x", s.W); out("goc-ct-19", s)

# ---------------------------------------------------------------- 20: 3-methylbut-1-ene + HBr
a = check("C=CC(C)C", "CC(C)C=C", "C5H10")
s = Scene(); s.row([M(a), Arrow(top="HBr", bottom="no peroxide", length=120), Text("major product = ?")]); out("goc-ct-20", s)

# ---------------------------------------------------------------- 22: cumene + Br2, two conditions
c = check("CC(C)c1ccccc1", "c1ccc(C(C)C)cc1", "C9H12")
s = Scene()
y = s.row([Text("(i)"), Gap(5), M(c), Arrow(top="Br2, sunlight", bottom="no catalyst", length=230), Text("?")])
s.row([Text("(ii)"), M(c), Arrow(top="Br2, anhydrous FeBr3", bottom="dark", length=230), Text("?")], y=y)
out("goc-ct-22", s)

# ---------------------------------------------------------------- 27: anions P, Q, R
A = {"P": check("[O-]c1ccccc1", "c1ccc([O-])cc1", "C6H5O-"),
     "Q": check("CC(=O)[O-]", "[O-]C(C)=O", "C2H3O2-"),
     "R": check("CC[O-]", "[O-]CC", "C2H5O-")}
s = Scene(gap=60, margin=30); L = []
s.row([anion(L, A[k], label=k, methyl=True) for k in "PQR"])
for i, (it, o, nb) in enumerate(L):
    minus(s, i, o, nb)
out("goc-ct-27", s)

# ---------------------------------------------------------------- 31: bases P-T
N = {"P": check("Nc1ccccc1", "c1ccc(N)cc1", "C6H7N"),
     "Q": check("CC(=O)Nc1ccccc1", "O=C(C)Nc1ccccc1", "C8H9NO"),
     "R": check("Nc1ccc(Cl)cc1", "Clc1ccc(N)cc1", "C6H6ClN"),
     "S": check("CCN", "NCC", "C2H7N"),
     "T": check("Cc1ccc(N)cc1", "Nc1ccc(C)cc1", "C7H9N")}
assert _MFS(N["R"]).HasSubstructMatch(Chem.MolFromSmarts("Nc1ccc(Cl)cc1")) and _MFS(N["T"]).HasSubstructMatch(Chem.MolFromSmarts("Nc1ccc([CH3])cc1"))
s = Scene(gap=64); y = s.row([M(N[k], label=k, methyl=True) for k in "PQR"]); s.row([M(N[k], label=k, methyl=True) for k in "ST"], y=y); out("goc-ct-31", s)

# ---------------------------------------------------------------- 32: benzene compounds P-U
E = {"P": check("c1ccccc1", "C1=CC=CC=C1", "C6H6"),
     "Q": check("O=[N+]([O-])c1ccccc1", "c1ccc([N+](=O)[O-])cc1", "C6H5NO2"),
     "R": check("Cc1ccccc1", "c1ccc(C)cc1", "C7H8"),
     "S": check("O=Cc1ccccc1", "c1ccc(C=O)cc1", "C7H6O"),
     "T": check("CC(=O)Nc1ccccc1", "O=C(C)Nc1ccccc1", "C8H9NO"),
     "U": check("Clc1ccccc1", "c1ccc(Cl)cc1", "C6H5Cl")}
s = Scene(gap=64)
y = s.row([M(E["P"], label="P"), nitro("[N+](=O)([O-])c1ccccc1", label="Q"), M(E["R"], label="R", methyl=True)])
s.row([withH("[H]C(=O)c1ccccc1", label="S"), M(E["T"], label="T", methyl=True), M(E["U"], label="U")], y=y)
assert same("[N+](=O)([O-])c1ccccc1", E["Q"]) and same("[H]C(=O)c1ccccc1", E["S"])
out("goc-ct-32", s)

# ---------------------------------------------------------------- 33: 4-nitrodiphenyl ether, mononitration
d = check("[N+](=O)([O-])c1ccc(Oc2ccccc2)cc1", "c1ccc(Oc2ccc([N+](=O)[O-])cc2)cc1", "C12H9NO3")
assert _MFS(d).HasSubstructMatch(Chem.MolFromSmarts("[N+]c1ccc(Oc2ccccc2)cc1"))
s = Scene(); s.row([nitro(d), Arrow(top="mononitration", length=130), Text("major product = ?")]); out("goc-ct-33", s)

# ---------------------------------------------------------------- 43: alkenes P-S
K = {"P": check("C/C=C/CC", "CC/C=C/C", "C5H10"), "Q": check("C=CCCC", "CCCC=C", "C5H10"),
     "R": check("CC(C)=CC", "CC=C(C)C", "C5H10"), "S": check("C/C=C\\CC", "CC/C=C\\C", "C5H10")}
assert not same(K["P"], K["S"])
from rdkit.Chem import rdMolTransforms
ms = [M(K[k], label=k) for k in "PQRS"]
# the drawing itself must be trans for P and cis for S: C1-C2=C3-C4 torsion of the 2-D picture
for it, want in ((ms[0], 180), (ms[3], 0)):
    mol = it.d["mol"]; mt = mol.GetSubstructMatch(Chem.MolFromSmarts("[CH3]C=C[CH2]"))
    ang = abs(rdMolTransforms.GetDihedralDeg(mol.GetConformer(), *mt))
    assert abs(ang - want) < 5, (want, ang)
s = Scene(gap=52); s.row(ms); out("goc-ct-43", s)

# ---------------------------------------------------------------- 48: five molecules (no wedges)
C = [(check("CCC(C)Br", "CC(Br)CC", "C4H9Br"), "2-bromobutane"), (check("CCC(Br)CC", "BrC(CC)CC", "C5H11Br"), "3-bromopentane"),
     (check("CC1CCC(O)CC1", "OC1CCC(C)CC1", "C7H14O"), "4-methylcyclohexan-1-ol"),
     (check("CC1CCCC(O)C1", "OC1CC(C)CCC1", "C7H14O"), "3-methylcyclohexan-1-ol"),
     (check("CCC(C)CO", "OCC(C)CC", "C5H12O"), "2-methylbutan-1-ol")]
s = Scene(gap=44)
y = s.row([M(x, name=n) for x, n in C[:3]])
s.row([M(x, name=n) for x, n in C[3:]], y=y)
out("goc-ct-48", s)

# ---------------------------------------------------------------- 56: six ring compounds
R6 = [(check("c1cc[nH]c1", "C1=CNC=C1", "C4H5N"), "pyrrole"), (check("c1ccoc1", "C1=COC=C1", "C4H4O"), "furan"),
      (check("c1ccsc1", "C1=CSC=C1", "C4H4S"), "thiophene"), (check("c1ccncc1", "C1=CC=NC=C1", "C5H5N"), "pyridine"),
      (check("C1C=COC=C1", "O1C=CCC=C1", "C5H6O"), "4H-pyran")]
ann = check("C1=CC=CC=CC=CC=C1", "C1=CC=CC=CC=CC=C1", "C10H10")
# cyclodecapentaene drawn on the outline of two fused hexagons WITHOUT the middle bond (the usual picture: two CH point into the ring)
nap = _MFS("c1ccc2ccccc2c1"); _C2D(nap)
am = _MFS(ann); _C2D(am)
assert am.GetNumBonds() == 10 and am.GetNumAtoms() == 10
for i in range(10):
    assert nap.GetBondBetweenAtoms(i, (i + 1) % 10) is not None and am.GetBondBetweenAtoms(i, (i + 1) % 10) is not None
    am.GetConformer().SetAtomPosition(i, nap.GetConformer().GetAtomPosition(i))
s = Scene(gap=48)
y = s.row([M(x, name=n) for x, n in R6[:3]])
s.row([M(R6[3][0], name="pyridine"), M(R6[4][0], name="4H-pyran"), MX(am, keep=True, name="cyclodeca-1,3,5,7,9-pentaene")], y=y)
out("goc-ct-56", s)

# ---------------------------------------------------------------- 59: eight benzene compounds
D = [(check("CCc1ccccc1", "c1ccc(CC)cc1", "C8H10"), "ethylbenzene"), (check("Brc1ccccc1", "c1ccc(Br)cc1", "C6H5Br"), "bromobenzene"),
     (check("OC(=O)c1ccccc1", "O=C(O)c1ccccc1", "C7H6O2"), "benzoic acid"), (check("N#Cc1ccccc1", "c1ccc(C#N)cc1", "C7H5N"), "benzonitrile"),
     (check("OS(=O)(=O)c1ccccc1", "O=S(=O)(O)c1ccccc1", "C6H6O3S"), "benzenesulphonic acid"),
     (check("CC(=O)Nc1ccccc1", "O=C(C)Nc1ccccc1", "C8H9NO"), "N-phenylethanamide"),
     (check("CC(=O)c1ccccc1", "O=C(C)c1ccccc1", "C8H8O"), "1-phenylethan-1-one"), (check("Oc1ccccc1", "c1ccc(O)cc1", "C6H6O"), "phenol")]
s = Scene(gap=22); y = None      # two per row for the phone; the long name sits next to the shortest
for a, b in ((0, 1), (2, 3), (4, 7), (5, 6)):
    y = s.row([M(D[a][0], name=D[a][1], methyl=True), M(D[b][0], name=D[b][1], methyl=True)], y=y)
print("59 width 1x", s.W)
out("goc-ct-59", s)


# ---------------------------------------------------------------- 55: TLC plate (drawn to scale, 1 cm = 44 px)
def tlc():
    u, x0, pw, top = 44.0, 190.0, 150.0, 20.0
    hplate = 9.8                                    # plate a little taller than the solvent front (height not given, not labelled)
    yb = top + hplate * u                           # bottom edge
    Y = lambda cm: yb - cm * u
    W, Hh = 680, int(yb + 50)
    f = 'font-family="Helvetica, Arial, sans-serif" font-size="20" fill="#111"'
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Hh}" viewBox="0 0 {W} {Hh}"><rect width="{W}" height="{Hh}" fill="#fff"/>']
    p.append(f'<rect x="{x0}" y="{top}" width="{pw}" height="{hplate * u}" fill="none" stroke="#111" stroke-width="2"/>')
    p.append(f'<line x1="{x0}" y1="{Y(1.5)}" x2="{x0 + pw}" y2="{Y(1.5)}" stroke="#111" stroke-width="1.6"/>')
    p.append(f'<line x1="{x0}" y1="{Y(9.0)}" x2="{x0 + pw}" y2="{Y(9.0)}" stroke="#111" stroke-width="1.6" stroke-dasharray="7 5"/>')
    p.append(f'<ellipse cx="{x0 + pw / 2}" cy="{Y(4.5)}" rx="11" ry="8" fill="#111"/>')
    for cm, lab in ((9.0, "solvent front"), (4.5, "spot"), (1.5, "base line"), (0, "bottom edge")):
        p.append(f'<text x="{x0 - 14}" y="{Y(cm) + 7}" text-anchor="end" {f}>{lab}</text>')
    # heights above the bottom edge: three dimension lines on the right
    for k, (cm, lab) in enumerate(((1.5, "1.5 cm"), (4.5, "4.5 cm"), (9.0, "9.0 cm"))):
        x = x0 + pw + 40 + 96 * k
        p.append(f'<line x1="{x0 + pw + 4}" y1="{Y(cm)}" x2="{x + 10}" y2="{Y(cm)}" stroke="#111" stroke-width="1" stroke-dasharray="3 4"/>')
        p.append(f'<line x1="{x}" y1="{Y(cm) + 2}" x2="{x}" y2="{yb - 2}" stroke="#111" stroke-width="1.4"/>')
        p.append(f'<polygon points="{x},{Y(cm)} {x - 4.5},{Y(cm) + 10} {x + 4.5},{Y(cm) + 10}" fill="#111"/>')
        p.append(f'<polygon points="{x},{yb} {x - 4.5},{yb - 10} {x + 4.5},{yb - 10}" fill="#111"/>')
        ty = (Y(cm) + yb) / 2 + 7
        p.append(f'<text x="{x + 8}" y="{ty}" {f}>{lab}</text>')
    p.append(f'<line x1="{x0 + pw + 4}" y1="{yb}" x2="{x0 + pw + 40 + 96 * 2 + 10}" y2="{yb}" stroke="#111" stroke-width="1" stroke-dasharray="3 4"/>')
    p.append("</svg>")
    return "".join(p)


out("goc-ct-55", tlc())

save_pngs(JOBS)
print("drawn", len(JOBS), "figures; every structure check passed")

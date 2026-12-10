#!/usr/bin/env python3
"""Self-test of the pack's tools (tools/setup.py runs it with the pack's Python). Ends 'SELFTEST OK' or lists what failed."""
import csv, json, os, subprocess, sys, tempfile
from pathlib import Path

PACK = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACK / "lib"))
tmp = Path(tempfile.mkdtemp(prefix="packtest_"))
EX = PACK / "contracts" / "example.questions.v1.json"
bad = []


def step(name, fn):
    try:
        fn()
        print("ok  ", name, flush=True)
    except Exception as e:  # noqa: BLE001
        bad.append(name)
        print("FAIL", name, "->", repr(e)[:400], flush=True)


def big(p):
    assert Path(p).stat().st_size > 1000, f"{p} is empty"


def t_imports():
    import sympy, numpy, scipy, matplotlib, PIL, rdkit, jsonschema  # noqa: F401


def t_chrome():
    from packenv import chrome
    assert os.path.exists(chrome())


def t_circuit():
    from circuit_kit import doc, line, text, render
    render(doc(400, 200, line(40, 100, 360, 100) + text(200, 80, "R = 6 Ω")), str(tmp / "c.png"), 400, 200)
    big(tmp / "c.png")


def t_chem():
    from chemfig import Scene, M, Arrow
    s = Scene()
    s.row([M("CC(O)C", label="A"), Arrow(top="conc. H2SO4"), M("CC=C", label="B")])
    s.save_png(str(tmp / "m.png"))
    big(tmp / "m.png")


def t_geo():
    from geofig import Plane
    p = Plane(-1, 8, -1, 7)
    p.axes()
    p.polygon([(1, 1), (6, 2), (3, 6)], names="ABC")
    p.save_png(str(tmp / "g.png"))
    big(tmp / "g.png")


def t_mpl():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.figure(figsize=(4, 3))
    plt.plot([0, 1, 2], [0, 1, 4], "k")
    plt.savefig(tmp / "p.png", dpi=120)
    big(tmp / "p.png")


def t_schema():
    import jsonschema
    jsonschema.validate(json.loads(EX.read_text()), json.loads((PACK / "contracts" / "questions.v1.schema.json").read_text()))


def t_katex():
    r = subprocess.run([sys.executable, str(PACK / "tools" / "katex_check.py"), str(EX)], capture_output=True, text=True)
    assert "katex errors 0" in r.stdout, (r.stdout + r.stderr)[-400:]


def t_bank():
    csv.field_size_limit(10**9)
    n = sum(1 for _ in csv.DictReader(open(PACK / "pyq" / "questions.csv", newline="", encoding="utf-8")))
    assert n > 10000, n


def t_maps():
    q = json.loads((PACK / "QUEUE.json").read_text())
    for r in q:
        d = PACK / "type_maps" / r["slug"]
        for f in ("types.json", "types.md", "level_fig.md", "anchors.md"):
            assert (d / f).exists(), f"{r['slug']}/{f} missing"
        for t in json.loads((d / "types.json").read_text())["types"]:
            if t.get("anchor_img"):
                assert (PACK / t["anchor_img"]).exists(), t["anchor_img"]


QUICK = "--quick" in sys.argv   # set-up's fast check: everything except the Chromium-based tools (Chromium installs in the background)
CHROME_TESTS = {"chromium", "circuit picture", "KaTeX check"}
for name, fn in (("python packages", t_imports), ("chromium", t_chrome), ("circuit picture", t_circuit), ("organic structure picture", t_chem),
                 ("geometry picture", t_geo), ("graph (matplotlib)", t_mpl), ("questions file schema", t_schema), ("KaTeX check", t_katex),
                 ("past-question bank", t_bank), ("type maps + anchor pictures", t_maps)):
    if QUICK and name in CHROME_TESTS:
        print("later", name, "(Chromium still installing in the background; the full self-test runs before the first FINALIZE)", flush=True)
        continue
    step(name, fn)
print("SELFTEST OK" if not bad else "SELFTEST FAILED: " + ", ".join(bad))
sys.exit(1 if bad else 0)

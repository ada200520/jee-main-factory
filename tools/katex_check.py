#!/usr/bin/env python3
"""KaTeX check of a questions.v1 file, the way the website will render it (no website needed).
Usage: PY tools/katex_check.py <file.questions.v1.json>
Renders every question text, option and solution step with the bundled KaTeX in headless Chromium and prints the bad
strings, then 'katex errors N | strings K'. Exit 0 only when N = 0."""
import html, json, sys
from pathlib import Path

PACK = Path(__file__).resolve().parents[1]


def main():
    src = Path(sys.argv[1]).resolve()
    d = json.loads(src.read_text())
    items = []
    for q in d["questions"]:
        items.append((q["id"], q.get("question_text", "")))
        for o in q.get("options") or []:
            items.append((q["id"], o.get("text", "")))
        ws = q.get("worked_solution") or []
        for s in ws if isinstance(ws, list) else [ws]:
            items.append((q["id"], s))
    K = (PACK / "lib" / "katex").as_uri() + "/"
    body = "".join(f'<div class="it" data-q="{html.escape(str(i))}">{html.escape(str(t))}</div>' for i, t in items)
    page = f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="{K}katex.min.css">
<script src="{K}katex.min.js"></script><script src="{K}contrib/auto-render.min.js"></script></head><body>{body}
<script>renderMathInElement(document.body,{{delimiters:[{{left:'$$',right:'$$',display:true}},{{left:'$',right:'$',display:false}}],throwOnError:false}});
window.__bad=[...document.querySelectorAll('.it')].filter(e=>e.querySelector('.katex-error')||[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.includes('$'))).map(e=>e.dataset.q+': '+e.textContent.slice(0,90));
</script></body></html>"""
    tmp = src.with_name(src.name + ".katexcheck.html")
    tmp.write_text(page, encoding="utf-8")
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            b = p.chromium.launch()
            pg = b.new_page()
            pg.goto(tmp.as_uri())
            pg.wait_for_function("window.__bad !== undefined", timeout=60000)
            bad = pg.evaluate("window.__bad")
            b.close()
    finally:
        tmp.unlink(missing_ok=True)
    for x in bad:
        print("BAD", x)
    print(f"katex errors {len(bad)} | strings {len(items)}")
    sys.exit(0 if not bad else 1)


if __name__ == "__main__":
    main()

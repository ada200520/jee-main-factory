# Adapted from tests/chemical-bonding/make_pdf.py. Builds the student paper and the key + solutions PDFs from differential_equations_chapter_test.json (KaTeX + headless Chrome).
import json, os, html, subprocess
D = os.path.dirname(os.path.abspath(__file__))
import sys; sys.path.insert(0, os.path.join(D, '..', '..', 'lib')); from packenv import KATEX as K, chrome; CH = chrome()
T = json.load(open(os.path.join(D, 'differential_equations_chapter_test.json'))); H = T['header']; QS = T['questions']
TN = {t['id']: t['name'] for t in json.load(open(os.path.join(D, 'types.json')))['types']}
e = html.escape
SHAPE = {'chain': 'two keys in a row (layered)', 'contrast': 'contrast set (layered)'}
CSS = """
@page { size: A4; margin: 16mm 16mm 16mm 16mm; }
body { font-family: 'Charter', 'Georgia', 'Times New Roman', serif; font-size: 11pt; color: #000; background: #fff; line-height: 1.42; margin: 0; }
h1 { font-size: 16pt; margin: 0 0 2pt 0; font-weight: bold; }
.sub { font-size: 10.5pt; margin-bottom: 8pt; }
.rule { border-top: 1px solid #000; margin: 6pt 0 8pt 0; }
ul.ins { margin: 0 0 6pt 16pt; padding: 0; font-size: 10pt; }
h2 { font-size: 12pt; margin: 12pt 0 4pt 0; border-bottom: 0.5pt solid #000; padding-bottom: 2pt; }
.q { margin: 0 0 9pt 0; break-inside: avoid; }
.qn { font-weight: bold; }
.opts { display: grid; grid-template-columns: 1fr 1fr; column-gap: 18pt; row-gap: 2pt; margin: 3pt 0 0 20pt; }
.opts.one { grid-template-columns: 1fr; }
.ans { margin: 3pt 0 0 20pt; }
table.key { border-collapse: collapse; margin: 4pt 0 8pt 0; font-size: 10pt; }
table.key td, table.key th { border: 0.5pt solid #000; padding: 2pt 6pt; text-align: center; }
.meta { font-size: 9.5pt; margin: 2pt 0 2pt 0; }
.sol { margin: 3pt 0 2pt 0; }
.lbl { font-style: italic; }
.foot { font-size: 9pt; margin-top: 10pt; }
"""
def page(title, body):
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>{e(title)}</title>
<link rel="stylesheet" href="file://{K}katex.min.css"><style>{CSS}</style>
<script src="file://{K}katex.min.js"></script><script src="file://{K}contrib/auto-render.min.js"></script></head>
<body>{body}<script>renderMathInElement(document.body,{{delimiters:[{{left:'$$',right:'$$',display:true}},{{left:'$',right:'$',display:false}}],throwOnError:false}});</script></body></html>"""
dur = H['duration_minutes']
head = f"""<h1>{e(H['title'])}</h1><div class="sub">Class 12 &middot; Mathematics &middot; {len(QS)} questions (MCQ and integer) &middot; Time: {dur//60} h{(" " + str(dur%60) + " min") if dur%60 else ""} ({dur} minutes) &middot; Marking +4 / &minus;1 / 0 &middot; Maximum marks: {4*len(QS)}</div><div class="rule"></div>"""
NM = sum(q["kind"] == "mcq" for q in QS)
ins = f"""<ul class="ins"><li>Questions 1 to {NM} are multiple-choice questions with four options, of which exactly one is correct.</li>
<li>Questions {NM+1} to {len(QS)} are numerical-answer questions. Every numerical answer is an integer.</li>
<li>Marking for both kinds: +4 for a correct answer, &minus;1 for a wrong answer, 0 if not attempted.</li></ul>"""
def qhtml(q, show_opts=True):
    s = f'<div class="q"><span class="qn">{q["number"]}.</span> {e(q["question"])}'
    if os.path.exists(os.path.join(D, 'figs', q['id'] + '.png')):  # the picture, under the question text
        s += f'<div style="margin:4pt 0 2pt 20pt"><img src="figs/{q["id"]}.png" style="max-width:62%;max-height:70mm"></div>'
    if q['kind'] == 'mcq' and show_opts:
        long_ = any(len(v) > 40 for v in q['options'].values())
        s += f'<div class="opts{" one" if long_ else ""}">' + ''.join(f'<div>({k}) {e(v)}</div>' for k, v in q['options'].items()) + '</div>'
    return s
paper = head + ins
for q in QS:
    if q['number'] == 1: paper += '<h2>Section A: Multiple-choice questions</h2>'
    if q['number'] == NM + 1: paper += '<h2>Section B: Numerical-answer questions (integer answers)</h2>'
    paper += qhtml(q) + ('<div class="ans">Answer: ____________</div>' if q['kind'] == 'numerical' else '') + '</div>'
paper += '<div class="foot">End of paper.</div>'
# key + solutions
kb = f"""<h1>{e(H['title'])}: Answer key and solutions</h1><div class="sub">For the teacher. {len(QS)} questions, {dur} minutes, +4 / &minus;1 / 0. Every key, wrong option and slip answer recomputed in Python (verify.py).</div><div class="rule"></div>"""
cells = [(q['number'], q.get('answer') or str(q.get('answer_int'))) for q in QS]
kb += '<table class="key">'
for i in range(0, len(cells), 11):
    row = cells[i:i+11]
    kb += '<tr>' + ''.join(f'<th>{n}</th>' for n, _ in row) + '</tr><tr>' + ''.join(f'<td>{a}</td>' for _, a in row) + '</tr>'
kb += '</table>'
for q in QS:
    kb += qhtml(q)
    tags = '; '.join(f'{t} {e(TN[t])}' for t in q['type_ids'])
    kb += f'<div class="meta"><span class="lbl">Types:</span> {tags} &middot; <span class="lbl">Level</span> {q["level"]} &middot; {SHAPE.get(q["shape"], "single idea")} &middot; {"MCQ" if q["kind"]=="mcq" else "numerical"}</div>'
    ansv = f'({q["answer"]})' if q['kind'] == 'mcq' else str(q['answer_int'])
    kb += f'<div class="sol"><b>Answer: {ansv}.</b> {e(q["worked_solution"])}</div>'
    if q['kind'] == 'mcq':
        kb += '<div class="meta"><span class="lbl">What each wrong option reveals:</span> ' + ' '.join(f'({k}) {e(v)}.' for k, v in sorted(q['option_ideas'].items())) + '</div>'
    else:
        kb += '<div class="meta"><span class="lbl">Slip answers:</span> ' + ' '.join(f'{s["value"]}: {e(s["idea"])}.' for s in q['slip_answers']) + '</div>'
    if q.get('ncert_line'):
        kb += f'<div class="meta"><span class="lbl">NCERT basis:</span> {e(q["ncert_line"])}</div>'
    kb += '</div>'
for name, body in (('differential_equations_chapter_test_paper', paper), ('differential_equations_chapter_test_key_and_solutions', kb)):
    h = os.path.join(D, name + '.html'); open(h, 'w').write(page(name, body))
    subprocess.run([CH, '--headless', '--no-sandbox', '--disable-gpu', '--no-pdf-header-footer', '--virtual-time-budget=8000',
                    '--print-to-pdf=' + os.path.join(D, name + '.pdf'), __import__('pathlib').Path(h).as_uri()], check=True, capture_output=True, timeout=120)
    subprocess.run([CH, '--headless', '--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--virtual-time-budget=8000', '--window-size=900,1300',
                    '--screenshot=' + os.path.join(D, name + '_p1.png'), __import__('pathlib').Path(h).as_uri()], check=True, capture_output=True, timeout=120)
    print('made', name + '.pdf')
# KaTeX error count on the rendered DOM (must be 0)
for name in ('differential_equations_chapter_test_paper', 'differential_equations_chapter_test_key_and_solutions'):
    dom = subprocess.run([CH, '--headless', '--no-sandbox', '--disable-gpu', '--virtual-time-budget=8000', '--dump-dom',
                          __import__('pathlib').Path(os.path.join(D, name + '.html')).as_uri()], capture_output=True, text=True, timeout=120).stdout
    print(name, 'katex nodes', dom.count('class="katex"'), 'katex errors', dom.count('katex-error'), 'raw $ left', dom.count('$'))

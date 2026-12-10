# Brief: add pictures to a LIVE JEE Main chapter test, the question itself unchanged

Owner's words (5 Dec 2026): "That question should not change. Question wording will be changed accordingly."
"Wherever it is naturally using the image in the questions in the book or in the exams, you should use the image there.
Not necessarily, not forcefully."

## The job (one chapter test, given by its slug)
Job folder: `jobs/figures_2026-12-05/` (= JOB). Your chapter: `JOB/<slug>/`.
The live test file (read only, NEVER edit): `tests/<slug>/*.questions.v1.json`.
Evidence of what the real exam draws: `JOB/<slug>/evidence.md` (share of real JEE Main 2019-26 questions with a picture, the types where
most real questions had one, the real question openings).

1. PICK: read every question of the test. Give a picture to a question only where a real JEE Main paper (or NCERT) would naturally
   draw one for that question: a circuit, an optical set-up / ray arrangement, a graph the question talks about, an apparatus, an
   organic structure or reaction scheme, a geometry that the student would otherwise have to rebuild from words. Use evidence.md as the
   guide for how many (the chapter's real share times the test length is a fair target), but your judgment of each question wins:
   never force a picture onto a question that reads naturally in words, never skip one where the words are only standing in for a figure.
   Write the pick list with a one-line reason each at the top of `JOB/<slug>/NOTES.md` before drawing.
2. SAME QUESTION, the hard rule. For each picked question, ONLY two things may change: `question_text` (reworded to point at the
   picture, e.g. "In the circuit shown, ...", and to drop words the picture now carries) and the new picture. Everything else stays
   byte-identical: options, answer / answer_int, worked_solution, type, level, notes. The physics/chemistry, every value, every unit,
   every condition, what is asked, and the difficulty stay exactly the same. Keep each number exactly as the original writes it
   (same digits, same unit: 1.0 m stays "1.0 m", never "100 cm"). Every value must appear in the new text, the picture, or both.
   If a question cannot be drawn without changing it, leave it without a picture and say why in NOTES.md.
3. The picture must:
   - be correct and agree with every word and number (angles, which side, order of elements, signs, polarity, junction labels);
     if lengths are not drawn to scale, print "(not to scale)" in the picture;
   - add NO information the original question did not give, and give NO hint of the answer (never draw the image position,
     the final ray path, a current direction or a product that the question asks the student to find);
   - match labels used by the options and the worked solution (same letters A, B, P, Q, R1...);
   - look like the earlier AfterTest pictures: plain black lines on white, NCERT-style symbols, Helvetica, values printed next to
     their parts, no colour, no shading, readable on a phone (text >= 20 px at 1x, width about 700-1400 px at 2x).
4. Tools (copies in `JOB/lib/`):
   - `circuit_kit.py`: SVG helpers (doc, line, poly, text, dot, resistor_h, cell_h, battery_h, key_h, meter, graph) and
     `render(svg, png_path, w, h, scale=2)`. Run drawing scripts with `PY`
     (no -I; it has Playwright). For optics, mechanics, graphs and apparatus write your own SVG with the same primitives.
   - `chemfig.py` (organic structures and schemes by RDKit; see its header) runs with `PY`
     and renders through `svg2png.py`/geofig with the Playwright python above.
   Put every drawing in ONE script `JOB/<slug>/figs.py` (re-runnable), SVG + PNG into `JOB/<slug>/figures/<question id>.svg/.png`.
5. Write `JOB/<slug>/edits.json`:
   `{"<question id>": {"question_text": "<new wording>", "figure": "figures/<question id>.png",
     "figure_values": ["every value or label printed in the picture, written as in the picture"], "why": "<one line>"}}`
   KaTeX maths in `$...$` as in the original; no HTML.
6. Run `PY JOB/apply.py <slug>` then `PY JOB/guard.py <slug>` until it says PASS. Look at every WARN. Then open every PNG
   yourself (Read the image) and check it against the question, word by word, number by number.
7. Notes for a cut (the usage limit can stop you at any moment): after each finished question append one line to `JOB/<slug>/NOTES.md`
   (id, done / why not). A new agent must be able to continue from NOTES.md alone.

Do not publish anything, do not touch the live test or any other chapter. Your final reply (max 10 lines): how many questions got a
picture (ids), guard result, anything you were unsure about.

export const meta = {
  name: 'jee-chapter-tests-pack',
  description: 'JEE Main chapter tests from the pack: Opus build -> 4 Sonnet blind solves + Opus audit -> Opus fixes -> Sonnet re-solves -> PDFs + questions file -> Opus strict solve -> deliver (git push); max 4 agents at once',
  phases: [
    { title: 'Build', detail: 'Opus builder (analysis/chapter_test_brief.md)', model: 'opus' },
    { title: 'Check', detail: '4 Sonnet blind solvers + Opus audit (toughness, picture, calculation gates)' },
    { title: 'Fix', detail: 'Opus fixer, Sonnet re-solves of changed questions', model: 'opus' },
    { title: 'Final', detail: 'PDFs + questions file, Opus strict solve of the final text, last fixes' },
    { title: 'Deliver', detail: 'tools/deliver.py: every gate again, then git push (nothing is published)', model: 'sonnet' },
  ],
}

// args: { pack: "<absolute path of the pack folder>", items: [[slug, stem, subject, chapter, startStage, missingSolves[], needAudit], ...] }
// = the output of:  PY tools/status.py --args --who <NAME>
const J = args.pack
const ITEMS = args.items
const MAX = Number(args.max) || 16   // the owner, 11 Dec 2026: maximum agents on the friend's account
const STAGES = ['build', 'check', 'fixa', 'resolve_fixa', 'finalize', 'strict', 'lastfix', 'deliver']
let active = 0, halted = false, fails = 0
const waiters = []
function release() {
  active--
  if (!waiters.length) return
  waiters.sort((a, b) => a.pri - b.pri || a.seq - b.seq)
  const w = waiters.shift(); active++; w.resolve()
}
async function limited(pri, seq, fn) {
  if (active < MAX && !waiters.length) active++
  else await new Promise(resolve => waiters.push({ pri, seq, resolve }))
  try {
    if (halted) return null
    const r = await fn()
    if (r === null) {
      fails++
      if (fails >= 3 && !halted) { halted = true; log('3 agents failed in a row: no new starts (likely the usage limit). After the reset run tools/status.py --args again and relaunch: finished work is skipped.') }
    } else fails = 0
    return r
  } finally { release() }
}

const OK = { type: 'object', properties: { ok: { type: 'boolean' }, summary: { type: 'string' } }, required: ['ok', 'summary'] }
const BUILD = { type: 'object', properties: { ok: { type: 'boolean' }, n: { type: 'integer' }, summary: { type: 'string' } }, required: ['ok', 'summary'] }
const FIX = { type: 'object', properties: { ok: { type: 'boolean' }, clean: { type: 'boolean' }, changed: { type: 'integer' }, summary: { type: 'string' } }, required: ['ok', 'changed', 'summary'] }
const DEL = { type: 'object', properties: { delivered: { type: 'boolean' }, summary: { type: 'string' } }, required: ['delivered', 'summary'] }
const short = s => (s || '').replace(/\s+/g, ' ').slice(0, 300)
const HEAD = `PACK = ${J} (cd there first; every path is relative to it). Read analysis/STAGES.md: the top part and ONLY the section named below, and do exactly that stage. Your final answer goes into the StructuredOutput fields.`

const R = []
function rec(slug, stage, ok, note, extra) {
  R.push(Object.assign({ slug, stage, ok, note: short(note) }, extra || {}))
  log(`${slug}: ${stage} ${ok ? 'OK' : 'STOPPED'} - ${short(note).slice(0, 120)}`)
}

async function runTest(it, i) {
  const [slug, stem, subject, chapter, start, missing, needAudit] = it
  const ID = `SLUG=${slug} STEM=${stem} SUBJECT=${subject} CHAPTER=${chapter}.`
  const s0 = STAGES.indexOf(start)
  const at = st => s0 <= STAGES.indexOf(st)
  const P = st => -STAGES.indexOf(st)          // later stages first, so tests finish before new ones start
  const run = (st, prompt, opts) => limited(P(st), i, () => agent(prompt, opts))
  const solve = (file, out, label, phaseName, st) => run(st, `${HEAD} Section "2 CHECK", the SOLVE part. ${ID} BLIND FILE = tests/${slug}/blind/${file} ; OUTPUT = tests/${slug}/blind/${out} . ok = true only if OUTPUT is saved with one entry per question; summary = the reply line the solver brief asks for.`,
    { label, phase: phaseName, model: 'sonnet', schema: OK })

  if (at('build') && s0 === 0) {
    const b = await run('build', `${HEAD} Section "1 BUILD". ${ID}`, { label: `build:${slug}`, phase: 'Build', model: 'opus', schema: BUILD })
    if (!b || !b.ok) { rec(slug, 'build', false, b ? b.summary : 'agent failed'); return }
    rec(slug, 'build', true, b.summary, { n: b.n })
  }

  if (at('check')) {
    const jobs = []
    const miss = s0 === 0 ? ['A_1', 'B_1', 'A_2', 'B_2'] : (missing || [])
    for (const m of miss) { const [w, n] = m.split('_'); jobs.push(solve(`blind_${n}.json`, `check${w}_${n}.json`, `solve${w}${n}:${slug}`, 'Check', 'check')) }
    if (s0 === 0 || needAudit) jobs.push(run('check', `${HEAD} Section "2 CHECK", the AUDIT part. ${ID} ok = true only if the report is saved; summary = the counts per heading and the verdict (at most 120 words).`,
      { label: `audit:${slug}`, phase: 'Check', model: 'opus', schema: OK }))
    const res = await Promise.all(jobs)
    if (res.some(r => !r || !r.ok)) { rec(slug, 'check', false, res.map(r => r ? short(r.summary).slice(0, 80) : 'failed').join(' | ')); return }
  }

  let changedA = -1
  if (at('fixa')) {
    const f = await run('fixa', `${HEAD} Section "3 FIX A". ${ID} clean = true.`, { label: `fixa:${slug}`, phase: 'Fix', model: 'opus', schema: FIX })
    if (!f || !f.ok) { rec(slug, 'fixa', false, f ? f.summary : 'agent failed'); return }
    changedA = f.changed
    rec(slug, 'fixa', true, f.summary, { changed: f.changed })
  }
  if (at('resolve_fixa') && changedA !== 0) {
    const res = await Promise.all(['A', 'B'].map(w => solve('blind_fixa.json', `check${w}_fixa.json`, `resolve${w}a:${slug}`, 'Fix', 'resolve_fixa')))
    if (res.some(r => !r || !r.ok)) { rec(slug, 'resolve_fixa', false, 'a re-solve failed'); return }
  }

  if (at('finalize')) {
    const fin = r => run('finalize', `${HEAD} Section "5 FINALIZE", ROUND = ${r}. ${ID}`, { label: `final${r}:${slug}`, phase: 'Final', model: 'opus', schema: FIX })
    let f = await fin('a')
    if (f && f.ok && !f.clean) {
      const res = await Promise.all(['A', 'B'].map(w => solve('blind_fixb.json', `check${w}_fixb.json`, `resolve${w}b:${slug}`, 'Fix', 'finalize')))
      if (res.some(r => !r || !r.ok)) { rec(slug, 'resolve_fixb', false, 'b re-solve failed'); return }
      f = await fin('b')
    }
    if (!f || !f.ok || !f.clean) { rec(slug, 'finalize', false, f ? f.summary : 'agent failed'); return }
    rec(slug, 'finalize', true, f.summary)
  }

  if (at('strict')) {
    const res = await Promise.all(['1', '2'].map(n => run('strict', `${HEAD} Section "6 STRICT". ${ID} BLIND FILE = tests/${slug}/blind/final_${n}.json ; OUTPUT = tests/${slug}/blind/checkA_${n}_strict.json . ok = true only if OUTPUT is saved; summary = the reply line the solver brief asks for.`,
      { label: `strict${n}:${slug}`, phase: 'Final', model: 'opus', schema: OK })))
    if (res.some(r => !r || !r.ok)) { rec(slug, 'strict', false, 'a strict solve failed'); return }
  }

  if (at('lastfix')) {
    const f = await run('lastfix', `${HEAD} Section "7 LAST FIX" (the Opus part). ${ID} changed = the number of changed questions; clean = true if deliver --check-only is READY apart from the fixc re-solve gate; summary (at most 120 words).`,
      { label: `lastfix:${slug}`, phase: 'Final', model: 'opus', schema: FIX })
    if (!f || !f.ok || f.clean === false) { rec(slug, 'lastfix', false, f ? f.summary : 'agent failed'); return }
    if (f.changed > 0) {
      const res = await Promise.all(['A', 'B'].map(w => solve('blind_fixc.json', `check${w}_fixc.json`, `resolve${w}c:${slug}`, 'Fix', 'lastfix')))
      if (res.some(r => !r || !r.ok)) { rec(slug, 'resolve_fixc', false, 'c re-solve failed'); return }
    }
  }

  const p = await run('deliver', `${HEAD} Section "8 DELIVER". ${ID} Run the deliver command ONCE and report its output. If a gate says STOP: do not edit any test file and do not force anything; delivered = false and summary = the STOP lines. delivered = true only if the output says DELIVERED; summary (at most 80 words).`,
    { label: `deliver:${slug}`, phase: 'Deliver', model: 'sonnet', schema: DEL })
  if (!p || !p.delivered) { rec(slug, 'deliver', false, p ? p.summary : 'agent failed'); return }
  rec(slug, 'deliver', true, p.summary)
}

log(`Starting ${ITEMS.length} chapter tests, at most ${MAX} agents at once; later stages go first so tests finish before new ones start.`)
await Promise.all(ITEMS.map((it, i) => runTest(it, i).catch(e => rec(it[0], 'error', false, String(e)))))
return {
  halted,
  delivered: R.filter(x => x.stage === 'deliver' && x.ok).map(x => x.slug),
  stopped: R.filter(x => !x.ok).map(x => `${x.slug} [${x.stage}] ${x.note}`),
  log: R.map(x => `${x.slug} | ${x.stage} | ${x.ok ? 'ok' : 'NO'} | ${x.note}`),
}

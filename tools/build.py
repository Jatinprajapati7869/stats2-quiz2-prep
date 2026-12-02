#!/usr/bin/env python3
"""Generates the static site from tools/content/*.py. Output HTML is committed; hosting needs no build step."""
import os, re, json, html, sys, importlib, hashlib
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools', 'content')); sys.path.insert(0, os.path.join(ROOT, 'tools'))
L8 = "ABCDEFGH"
KATEX = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/"
FAV = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='14' fill='%233b5bfd'/%3E%3Ctext x='32' y='44' font-size='34' text-anchor='middle' fill='white' font-family='Georgia'%3E%CF%83%3C/text%3E%3C/svg%3E"

def inline(s):
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', s)
def md(text):
    if not text: return ''
    out = []
    for block in re.split(r'\n\s*\n', text.strip()):
        lines = [l.strip() for l in block.strip().split('\n')]
        if lines[0].startswith('$$') or lines[0].startswith('\\['):
            out.append('<div class="dm">' + '\n'.join(lines) + '</div>'); continue
        para, items = [], []
        for l in lines: (items if l.startswith('- ') else para).append(l)
        if para: out.append('<p>' + inline(' '.join(para)) + '</p>')
        if items: out.append('<ul>' + ''.join(f'<li>{inline(i[2:])}</li>' for i in items) + '</ul>')
    return '\n'.join(out)
def plain(s):
    s = re.sub(r'<[^>]+>', ' ', s or ''); s = re.sub(r'\\\(|\\\)|\\\[|\\\]|\$\$', ' ', s)
    s = re.sub(r'\\[a-zA-Z]+', ' ', s); s = re.sub(r'[{}^_*`&]', ' ', s)
    return re.sub(r'\s+', ' ', html.unescape(s)).strip()
def perm(key, n):
    h = int(hashlib.sha256(key.encode()).hexdigest(), 16); p = list(range(n))
    for k in range(n - 1, 0, -1):
        j = h % (k + 1); h //= (k + 1); p[k], p[j] = p[j], p[k]
    return p
def shuffle(q, key):
    """Shuffle a generated MCQ/MSQ deterministically; remap [[X]] letter tokens in the explanation."""
    q = dict(q); q.setdefault('t', 'mcq')
    if q['t'] == 'num' or q.get('noshuffle'): return q
    n = len(q['o']); p = perm(key, n)
    q['o'] = [q['o'][k] for k in p]
    q['a'] = [p.index(a) for a in q['a']] if q['t'] == 'msq' else p.index(q['a'])
    if 'x' in q and q['x']: q['x'] = [q['x'][k] for k in p]
    q['e'] = re.sub(r'\[\[([A-H])\]\]', lambda m: L8[p.index(L8.index(m.group(1)))], q.get('e', ''))
    return q
def qattr(q):
    return html.escape(json.dumps(q, ensure_ascii=False), quote=True)

# ---------------- load content ----------------
WEEKS = []
for n in range(1, 9):
    try: m = importlib.import_module(f'w{n}')
    except ModuleNotFoundError: continue
    W = dict(m.WEEK); W['lessons'] = [dict(l) for l in getattr(m, 'LESSONS', [])]; W['qs'] = []
    for l in W['lessons']: l['w'] = n
    for q in getattr(m, 'QUESTIONS', []):
        q = dict(q); q['week'] = n; q.setdefault('t', 'mcq')
        q['slug'] = f"w{n}-{q['src'].lower().replace('+','x')}-{str(q['n']).lower().replace('(','').replace(')','').replace(' ','')}"
        W['qs'].append(q)
    WEEKS.append(W)
LESSON = {l['id']: l for W in WEEKS for l in W['lessons']}
import gen_practice, yield_analysis
BANK = gen_practice.bank()
YIELD = yield_analysis.analyse(WEEKS)
YIELD_IDS = set(YIELD['high'])
SUBS = {}
for W in WEEKS:
    for l in W['lessons']: SUBS[l['sub']] = dict(name=l.get('subname', l['title']), w=W['num'], href=f"lessons/{l['id']}.html")
for q in BANK:
    assert q['sub'] in SUBS, ('unknown sub', q['sub'], q['id'])

# ---------------- page shell ----------------
def side(p, active):
    s = [f'<h4>Start here</h4>']
    for href, label, pid in [('index.html', 'Start here', 'home'), ('how.html', 'How to use this site', 'how'), ('plan.html', 'Day-by-day study plan', 'plan'), ('highyield.html', 'High-yield (80/20)', 'highyield')]:
        s.append(f'<a href="{p}{href}" class="{"current" if active == pid else ""}"><span class="tick"></span>{label}</a>')
    s.append('<h4>Weeks</h4>')
    for W in WEEKS:
        n = W['num']; op = ' open' if active and (active == f'w{n}' or active.startswith(f'w{n}-') or active.startswith(f'w{n}/')) else ''
        hi = '<span class="wtag">70%</span>' if n >= 5 else ''
        s.append(f'<details{op}><summary>Week {n}: {W["short"]} {hi}</summary>')
        s.append(f'<a href="{p}weeks/w{n}.html" class="{"current" if active == f"w{n}" else ""}"><span class="tick"></span>Overview & path</a>')
        for l in W['lessons']:
            s.append(f'<a href="{p}lessons/{l["id"]}.html" data-pid="{l["id"]}" class="{"current" if active == l["id"] else ""}"><span class="tick"></span>{l["title"]}</a>')
        for src, lab in [('PA', 'Practice assignment'), ('GA', 'Graded assignment')]:
            k = [q for q in W['qs'] if q['src'].startswith(src)]
            if k: s.append(f'<a href="{p}weeks/w{n}.html#{src.lower()}" class="{"current" if active == f"w{n}/{src}" else ""}"><span class="tick"></span>{lab} ({len(k)})</a>')
        s.append(f'<a href="{p}practice/w{n}.html" class="{"current" if active == f"w{n}-practice" else ""}"><span class="tick"></span>New practice ({sum(1 for q in BANK if q["w"] == n)})</a></details>')
    s.append('<h4>Test yourself</h4>')
    for href, label, pid in [('adaptive.html', 'Adaptive quiz', 'adaptive'), ('mock.html?paper=1', 'Mock Quiz 2: Paper 1', 'mock1'), ('mock.html?paper=2', 'Mock Quiz 2: Paper 2', 'mock2'), ('mistakes.html', 'Mistake log', 'mistakes'), ('progress.html', 'My progress', 'progress')]:
        s.append(f'<a href="{p}{href}" class="{"current" if active == pid else ""}"><span class="tick"></span>{label}</a>')
    s.append('<h4>Review</h4>')
    for href, label, pid in [('flashcards.html', 'Flashcards', 'flash'), ('formulas.html', 'Formula sheet', 'formulas'), ('cheatsheet.html', 'One-page cheat sheet', 'cheat'), ('pairs.html', 'Confused pairs', 'pairs'), ('glossary.html', 'Glossary', 'glossary'), ('lastnight.html', 'Last-night review', 'lastnight'), ('lab.html', 'Interactive lab', 'lab')]:
        s.append(f'<a href="{p}{href}" class="{"current" if active == pid else ""}"><span class="tick"></span>{label}</a>')
    return '\n'.join(s)

def page(title, body, depth, active=None, prev=None, nxt=None, scripts='', crumb='', desc='Zero-to-exam prep for IITM Statistics for Data Science 2, Quiz 2 (weeks 1 to 8).'):
    p = '../' * depth
    pager = ''
    if prev or nxt:
        pager = '<nav class="pager">' + (f'<a class="prev" href="{p}{prev[0]}"><small>← Previous</small>{prev[1]}</a>' if prev else '<span></span>') + (f'<a class="next" href="{p}{nxt[0]}"><small>Next →</small>{nxt[1]}</a>' if nxt else '<span></span>') + '</nav>'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(plain(title))} · Stats 2 Quiz 2 Prep</title><meta name="description" content="{html.escape(desc)}">
<link rel="icon" href="{FAV}"><link rel="stylesheet" href="{KATEX}katex.min.css"><link rel="stylesheet" href="{p}assets/style.css">
<script defer src="{KATEX}katex.min.js"></script><script defer src="{KATEX}contrib/auto-render.min.js"></script>
<script defer src="{p}assets/search-index.js"></script><script defer src="{p}assets/data/pages.js"></script><script defer src="{p}assets/app.js"></script>{scripts}
</head><body data-base="{p}"><header class="top"><button class="menu" id="menu" aria-label="menu">☰</button><a class="logo" href="{p}index.html">Stats 2 <span>Quiz 2</span> Prep</a>
<input id="search" type="search" placeholder="Search lessons, questions, formulas  ( / )" autocomplete="off"><div class="hits" id="hits"></div><button id="theme" aria-label="toggle dark mode">◐</button></header>
<div class="layout"><nav class="side">{side(p, active)}</nav><main>{('<div class="crumb">' + crumb + '</div>') if crumb else ''}{body}{pager}</main><aside class="toc"></aside></div></body></html>'''

def write(rel, s):
    path = os.path.join(ROOT, rel); os.makedirs(os.path.dirname(path), exist_ok=True); open(path, 'w').write(s)

def check_html(qdict):
    """Renders an embedded interactive check question."""
    q = dict(qdict); q.setdefault('t', 'mcq')
    return f'<div data-q="{qattr(q)}"></div>'

# ---------------- lesson page ----------------
def lesson_page(l, W, prev, nxt):
    ck = l.get('checks', {}); i = 0
    def sec(id_, title, inner, cls=''):
        return f'<h2 id="{id_}" class="sec">{title}</h2>{inner}'
    def chk(key):
        if key not in ck: return ''
        c = dict(ck[key]); c['id'] = f"{l['id']}-{key}"; c['sub'] = l['sub']; c['w'] = W['num']; c['href'] = f"lessons/{l['id']}.html"
        c = shuffle(c, c['id'])
        return '<div class="small muted" style="margin-top:14px">Check your understanding</div>' + check_html(c)
    b = [f'<span class="tag b">Week {W["num"]}</span>' + (f'<span class="tag hi">High weight</span>' if W['num'] >= 5 else '') + (f'<span class="tag yield">High-yield</span>' if l['id'] in YIELD_IDS else '') + f'<span class="tag">~{l.get("mins", 20)} min</span>',
         f'<h1>{l["title"]}</h1>', f'<p class="muted">{l.get("lead", "")}</p>']
    if l.get('flag'): b.append(f'<div class="box note"><h4>Heads-up</h4>{md(l["flag"])}</div>')
    b.append(sec('prereq', '1. What you need first', ''.join(f'<div class="card"><b>{t}</b>{md(x)}</div>' for t, x in l['pre']) + chk('pre')))
    b.append(sec('big', '2. The big picture', md(l['big']) + chk('big')))
    b.append(sec('analogy', '3. A real-life picture', f'<div class="box analogy">{md(l["analogy"])}</div>'))
    b.append(sec('definition', '4. One-sentence definition', f'<div class="box def">{md(l["defn"])}</div>'))
    b.append(sec('tiny', '5. A tiny example', md(l['tiny']) + chk('tiny')))
    for j, (t, x) in enumerate(l['layers'], 1):
        b.append(sec(f'layer{j}', f'6.{j} Build-up: {t}', md(x) + chk(f'L{j}')))
    if l.get('widget'): b.append(f'<div class="card" data-widget="{l["widget"]}"></div>')
    sym = ''.join(f'<tr><td>{a}</td><td>{m}</td></tr>' for a, m in l.get('symbols', []))
    b.append(sec('formula', '7. Now the formula', md(l['formula']) + (f'<table><tr><th>Symbol</th><th>What it means</th></tr>{sym}</table>' if sym else '') + chk('formula')))
    b.append(sec('traps', '8. Traps and look-alikes', ''.join(f'<div class="box trap">{md(t)}</div>' for t in l['traps'])))
    b.append(sec('summary', '9. Three-line summary', '<ol>' + ''.join(f'<li>{s}</li>' for s in l['summary']) + '</ol>' + f'<div class="box tip"><h4>Memory trick</h4>{md(l["trick"])}</div>'))
    pr = l['practice']
    b.append(sec('practice', '10. Practice problem', f'<div class="card">{md(pr["q"])}<details class="reveal"><summary>Try it on paper first, then reveal the solution</summary>{md(pr["sol"])}</details></div>'))
    rel = [q for W2 in WEEKS for q in W2['qs'] if q.get('lesson') == l['id']]
    if rel: b.append(sec('assign', 'Assignment questions on this idea', '<ul>' + ''.join(f'<li><a href="../q/{q["slug"]}.html">Week {q["week"]} {q["src"]} Q{q["n"]}</a>: {q["c"]}</li>' for q in rel) + '</ul>'))
    b.append(f'<p><button class="btn primary" id="markdone" data-id="{l["id"]}">Mark as done</button> <a class="btn" href="../practice/w{W["num"]}.html?sub={l["sub"]}">Practise this topic →</a></p>')
    scripts = f'<script defer src="../assets/widgets.js"></script>' if l.get('widget') else ''
    return page(l['title'], '\n'.join(b), 1, active=l['id'], prev=prev, nxt=nxt, scripts=scripts, crumb=f'<a href="../weeks/w{W["num"]}.html">Week {W["num"]}</a> › Lesson')

# ---------------- solved assignment question page ----------------
def q_page(q, W, prev, nxt):
    b = [f'<span class="tag b">Week {W["num"]}</span><span class="tag">{"Practice assignment" if q["src"] == "PA" else "Graded assignment"}{" (extra set)" if q["src"].endswith("+") else ""}</span>' + (f'<span class="tag yield">High-yield</span>' if q.get('lesson') in YIELD_IDS else ''),
         f'<h1>Week {W["num"]} {q["src"].rstrip("+")} Q{q["n"]}</h1>']
    if q.get('note'): b.append(f'<div class="box note"><h4>Note</h4>{md(q["note"])}</div>')
    opts = ''
    if q['t'] in ('mcq', 'msq') and q.get('o'):
        opts = '<ol class="opt-list">' + ''.join(f'<li><span class="L">{L8[i]}.</span>{o}</li>' for i, o in enumerate(q['o'])) + '</ol>'
    elif q['t'] == 'num': opts = '<p class="muted small">Numeric answer: type a number.</p>'
    b.append(f'<h2 id="s1">1. The question, in plain words</h2><div class="card">{md(q["q"])}{opts}</div>' + (f'<p><b>In plain words:</b> {q["plain"]}</p>' if q.get('plain') else ''))
    b.append(f'<h2 id="s2">2. What is being tested</h2><p>{q["c"]}</p>')
    lk = LESSON.get(q.get('lesson'))
    b.append(f'<h2 id="s3">3. The theory you need</h2>{md(q["th"])}' + (f'<p class="small">Full lesson from zero: <a href="../lessons/{lk["id"]}.html">{lk["title"]}</a></p>' if lk else ''))
    # try-first interactive
    tq = dict(id=q['slug'], w=W['num'], sub=(lk or {}).get('sub', 'general'), t=q['t'], q='Your answer:', o=q.get('o'), a=q['a'], e='Now compare with the full solution below.', href=f'q/{q["slug"]}.html', hint=q.get('h'))
    if q['t'] == 'num': tq['tol'] = q.get('tol'); tq['ans_tex'] = q.get('ans')
    if q['t'] == 'num' and q.get('tol') is None: tq.pop('tol')
    steps = ''.join(f'<div class="step"><div class="n">{i}</div><div>{d}<div class="why">Why: {w}</div></div></div>' for i, (d, w) in enumerate(q['s'], 1))
    b.append(f'<h2 id="s4">4. Try it first, then the solution</h2><p>Answer it yourself before you open the steps. Effortful recall is what makes it stick.</p>{check_html(tq)}<details class="reveal"><summary>Show the step-by-step solution</summary>{steps}<div class="box tip"><b>Final answer:</b> {q.get("ans") or (L8[q["a"]] if q["t"] == "mcq" else ", ".join(L8[i] for i in q["a"]) if q["t"] == "msq" else q["a"])}</div></details>')
    # options
    ox = ''
    if q['t'] in ('mcq', 'msq') and q.get('o'):
        right = [q['a']] if q['t'] == 'mcq' else q['a']
        ox = '<ul class="opt-list">' + ''.join(f'<li class="{"right" if i in right else ""}"><span class="L">{L8[i]}.</span>{"✅ Correct. " + q["w"] if i in right else "❌ " + (q["x"][i] or "")}</li>' for i in range(len(q['o']))) + '</ul>'
    else:
        ox = f'<p>✅ {q["w"]}</p>' + ('<p><b>Common wrong answers:</b></p><ul>' + ''.join(f'<li>{a}: {w}</li>' for a, w in q.get('x', [])) + '</ul>' if q.get('x') else '')
    b.append(f'<h2 id="s5">5. Why each option is right or wrong</h2>{ox}<div class="box trap"><h4>The trap</h4>{md(q["tr"])}</div>')
    b.append('<h2 id="s6">6. Three variations</h2>' + ''.join(f'<details class="reveal"><summary>Variation {i}: {v}</summary>{md(a)}</details>' for i, (v, a) in enumerate(q['v'], 1)))
    p = dict(q['p']); p['id'] = q['slug'] + '-new'; p['w'] = W['num']; p['sub'] = tq['sub']; p['href'] = f'q/{q["slug"]}.html'; p.setdefault('t', 'mcq'); p = shuffle(p, p['id'])
    b.append(f'<h2 id="s7">7. A new practice question</h2>{check_html(p)}')
    b.append(f'<h2 id="s8">8. Recap and memory trick</h2><ol>' + ''.join(f'<li>{r}</li>' for r in q['r']) + f'</ol><div class="box tip"><h4>Memory trick</h4>{md(q["k"])}</div>')
    b.append(f'<p><button class="btn primary" id="markdone" data-id="{q["slug"]}">Mark as done</button></p>')
    return page(f'Week {W["num"]} {q["src"]} Q{q["n"]}', '\n'.join(b), 1, active=f'w{W["num"]}/{q["src"].rstrip("+")}', prev=prev, nxt=nxt, crumb=f'<a href="../weeks/w{W["num"]}.html">Week {W["num"]}</a> › {"Practice" if q["src"] == "PA" else "Graded"} assignment')

# ---------------- week overview ----------------
def week_page(W, prev, nxt):
    n = W['num']
    b = [f'<span class="tag b">Week {n}</span>' + ('<span class="tag hi">Part of the 70% block</span>' if n >= 5 else '<span class="tag">Part of the 30% block</span>'), f'<h1>Week {n}: {W["title"]}</h1>', md(W['blurb'])]
    if W.get('unclear'): b.append('<div class="box note"><h4>Unclear spots flagged</h4><ul>' + ''.join(f'<li>{u}</li>' for u in W['unclear']) + '</ul></div>')
    b.append('<h2 id="path">Your lesson path</h2><ol class="journey">' + ''.join(f'<li><div><a href="../lessons/{l["id"]}.html" data-pid="{l["id"]}"><b>{l["title"]}</b> <span class="tick"></span></a>{" <span class=\"tag yield\">High-yield</span>" if l["id"] in YIELD_IDS else ""}<div class="small muted">{l.get("lead", "")}</div></div></li>' for l in W['lessons']) + f'<li><div><a href="../practice/w{n}.html"><b>New practice questions</b></a><div class="small muted">{sum(1 for q in BANK if q["w"] == n)} fresh questions, checked instantly.</div></div></li></ol>')
    for src, lab in [('PA', 'Practice assignment, fully solved'), ('GA', 'Graded assignment, fully solved')]:
        k = [q for q in W['qs'] if q['src'].startswith(src)]
        if k: b.append(f'<h2 id="{src.lower()}">{lab}</h2><ul>' + ''.join(f'<li><a href="../q/{q["slug"]}.html" data-pid="{q["slug"]}">Q{q["n"]}{" (extra)" if q["src"].endswith("+") else ""}</a> <span class="tick"></span>{" <span class=\"tag yield\">High-yield</span>" if q.get("lesson") in YIELD_IDS else ""}: {q["c"]}</li>' for q in k) + '</ul>')
    b.append('<h2 id="cheat">Cheat sheet</h2><div class="card"><ul>' + ''.join(f'<li>{c}</li>' for c in W['cheat']) + '</ul></div>')
    b.append('<h2 id="pairs">Confused pairs</h2>' + pairs_table(W['pairs']))
    b.append('<h2 id="gloss">Glossary</h2>' + '<dl>' + ''.join(f'<dt><b>{t}</b></dt><dd>{d}</dd>' for t, d in W['gloss']) + '</dl>')
    b.append(f'<p><a class="btn" href="../flashcards.html?w={n}">Flashcards for week {n} ({len(W["flash"])})</a></p>')
    return page(f'Week {n}: {W["title"]}', '\n'.join(b), 1, active=f'w{n}', prev=prev, nxt=nxt)
def pairs_table(prs):
    return '<table><tr><th>This</th><th>vs. this</th><th>How to tell them apart</th></tr>' + ''.join(f'<tr><td>{a}</td><td>{c}</td><td>{d}</td></tr>' for a, c, d in prs) + '</table>'

# ---------------- tool pages (rendered client-side from data) ----------------
TOOLJS = '<script defer src="{p}assets/data/bank.js"></script><script defer src="{p}assets/tools.js"></script>'
def tool(rel, title, body, active, depth=0, extra=''):
    write(rel, page(title, body, depth, active=active, scripts=TOOLJS.format(p='../' * depth) + extra))

def build():
    seq = [('index.html', 'Start here'), ('how.html', 'How to use this site'), ('plan.html', 'Study plan'), ('highyield.html', 'High-yield (80/20)')]
    for W in WEEKS:
        n = W['num']; seq.append((f'weeks/w{n}.html', f'Week {n} overview'))
        seq += [(f'lessons/{l["id"]}.html', l['title']) for l in W['lessons']]
        seq += [(f'q/{q["slug"]}.html', f'Week {n} {q["src"]} Q{q["n"]}') for q in W['qs']]
        seq.append((f'practice/w{n}.html', f'Week {n} new practice'))
    seq += [('adaptive.html', 'Adaptive quiz'), ('mock.html', 'Mock Quiz 2')]
    pos = {u: i for i, (u, t) in enumerate(seq)}
    def nb(u):
        i = pos[u]; return (seq[i - 1] if i > 0 else None, seq[i + 1] if i + 1 < len(seq) else None)
    for W in WEEKS:
        n = W['num']
        write(f'weeks/w{n}.html', week_page(W, *nb(f'weeks/w{n}.html')))
        for l in W['lessons']: write(f'lessons/{l["id"]}.html', lesson_page(l, W, *nb(f'lessons/{l["id"]}.html')))
        for q in W['qs']: write(f'q/{q["slug"]}.html', q_page(q, W, *nb(f'q/{q["slug"]}.html')))
        pv, nx = nb(f'practice/w{n}.html')
        subs = sorted({q['sub'] for q in BANK if q['w'] == n}, key=lambda s: list(SUBS).index(s))
        body = f'<span class="tag b">Week {n}</span><h1>Week {n}: new practice questions</h1><p>Fresh questions in the course style. Every answer was computed and checked in Python. Wrong answers go to your <a href="../mistakes.html">mistake log</a>.</p><div class="ctrl"><label>Topic <select id="fsub"><option value="">All topics (interleaved)</option>' + ''.join(f'<option value="{s}">{SUBS[s]["name"]}</option>' for s in subs) + '</select></label><label>Difficulty <select id="fd"><option value="">All</option><option>1</option><option>2</option><option>3</option></select></label></div><div id="plist"></div>'
        write(f'practice/w{n}.html', page(f'Week {n} practice', body, 1, active=f'w{n}-practice', prev=pv, nxt=nx, scripts=TOOLJS.format(p='../') + f'<script>window.SQ_PAGE=()=>SQ.tools.practice({n})</script>'))
    import pages
    pages.build_static(globals())
    # data files
    bank = []
    for q in BANK:
        q = shuffle(q, q['id']); q['subname'] = SUBS[q['sub']]['name']; q['href'] = f'practice/w{q["w"]}.html'; bank.append(q)
    flash = [dict(w=W['num'], f=f, b=bk) for W in WEEKS for f, bk in W['flash']]
    yjs = dict(subs=YIELD['high'], cutoff=YIELD['cutoff'], n_topics=YIELD['n_topics'], cover=round(100*YIELD['cover80'], 1), cover20=round(100*YIELD['cover20'], 1))
    write('assets/data/bank.js', 'window.SQ_BANK=' + json.dumps(bank, ensure_ascii=False) + ';\nwindow.SQ_SUBS=' + json.dumps(SUBS, ensure_ascii=False) + ';\nwindow.SQ_FLASH=' + json.dumps(flash, ensure_ascii=False) + ';\nwindow.SQ_MOCKS=' + json.dumps(gen_practice.mocks(bank), ensure_ascii=False) + ';\nwindow.SQ_YIELD=' + json.dumps(yjs, ensure_ascii=False) + ';\n')
    idx = []
    for W in WEEKS:
        idx.append(dict(t=f'Week {W["num"]}: {W["title"]}', k='Week overview', u=f'weeks/w{W["num"]}.html', x=plain(W['blurb'])[:300]))
        for l in W['lessons']: idx.append(dict(t=l['title'], k=f'Week {W["num"]} lesson', u=f'lessons/{l["id"]}.html', x=plain(l['big'] + ' ' + l['defn'] + ' ' + l['formula'])[:500]))
        for q in W['qs']: idx.append(dict(t=f'W{W["num"]} {q["src"]} Q{q["n"]}: {plain(q["c"])[:70]}', k=f'Week {W["num"]} assignment', u=f'q/{q["slug"]}.html', x=plain(q['q'] + ' ' + q['th'])[:500]))
        for t, d in W['gloss']: idx.append(dict(t=plain(t), k=f'Glossary, week {W["num"]}', u='glossary.html', x=plain(d)[:200]))
    for u, t in [('formulas.html', 'Formula sheet'), ('flashcards.html', 'Flashcards'), ('adaptive.html', 'Adaptive quiz'), ('mock.html?paper=1', 'Mock Quiz 2 paper 1'), ('mock.html?paper=2', 'Mock Quiz 2 paper 2'), ('mistakes.html', 'Mistake log'), ('lastnight.html', 'Last-night review'), ('pairs.html', 'Confused pairs'), ('plan.html', 'Study plan'), ('highyield.html', 'High-yield (80/20) path'), ('lab.html', 'Interactive lab: distributions and CLT')]:
        idx.append(dict(t=t, k='Tool', u=u, x=t))
    write('assets/search-index.js', 'window.SQ_INDEX=' + json.dumps(idx, ensure_ascii=False) + ';\n')
    nq = sum(len(W['qs']) for W in WEEKS)
    print('weeks', len(WEEKS), 'lessons', len(LESSON), 'assignment qs', nq, 'bank', len(BANK), 'flash', len(flash), 'high-yield', len(YIELD_IDS), f"({100*YIELD['cover80']:.1f}%)")
if __name__ == '__main__':
    build()

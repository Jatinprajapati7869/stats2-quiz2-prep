"""Renders highyield.html. Called from pages.build_static."""
def highyield_page(G):
    page, md, WEEKS, BANK, YIELD = G['page'], G['md'], G['WEEKS'], G['BANK'], G['YIELD']
    nT, cut = YIELD['n_topics'], YIELD['cutoff']
    cov, cov20, n20 = 100 * YIELD['cover80'], 100 * YIELD['cover20'], YIELD['n20']
    nP, nA, nB = YIELD['n_problems'], YIELD['nA'], YIELD['nB']
    rows = YIELD['rows']
    lessons = YIELD['lessons']
    byid = {r['id']: r for r in rows}

    def pct(x):
        return f'{100 * x:.1f}%'

    top = max(r['score'] for r in rows) or 1
    tr = []
    for r in rows:
        badge = ' <span class="tag yield">High-yield</span>' if r['high'] else ''
        wlab = f'Week {r["week"]}' + (' · 70% block' if r['week'] >= 5 else ' · 30% block')
        bar = f'<div class="bar{" hy" if r["high"] else ""}"><i style="width:{100 * r["score"] / top:.1f}%"></i></div>'
        cls = ' class="hy-row"' if r['high'] else ''
        tr.append(f'<tr{cls}><td>{r["rank"]}</td><td><a href="lessons/{r["id"]}.html">{r["subname"]}</a>{badge}<div class="small muted">{wlab}</div></td><td class="num">{r["nprob"]:g}</td><td class="num">{pct(r["score"])}{bar}</td><td class="num">{pct(r["cum"])}</td></tr>')
        if r['rank'] == cut:
            tr.append(f'<tr class="cut"><td colspan="5">About 80% of the weighted questions is reached here ({cut} of {nT} subtopics, {pct(r["cum"])} coverage).</td></tr>')
    table = '<table class="yield"><thead><tr><th>#</th><th>Subtopic</th><th class="num">Unique problems</th><th class="num">Weighted share</th><th class="num">Cumulative</th></tr></thead><tbody>' + ''.join(tr) + '</tbody></table>'

    steps = []
    for i, k in enumerate(YIELD['path'], 1):
        r = byid[k]
        steps.append(
            f'<li><div><a href="lessons/{k}.html" data-pid="{k}"><b>{i}. {r["subname"]}</b> <span class="tick"></span></a> '
            f'<span class="tag yield">High-yield</span> <span class="small muted">Week {r["week"]} · about {r["mins"]} min</span>'
            f'<div class="small muted">{r["lead"]}</div></div></li>'
        )
    path = (
        f'<ol class="journey">{"".join(steps)}</ol>'
        f'<p class="small muted">Lesson time on this path is about {YIELD["path_mins"]} minutes if you do every section. '
        f'Skim the analogies if you already know the idea, but do every check.</p>'
    )

    forms = []
    for k in YIELD['path']:
        r = byid[k]
        forms.append(
            f'<div class="card"><h3>{r["subname"]} <span class="small muted">Week {r["week"]}</span></h3>'
            f'{md(r["formula"])}<p class="small"><a href="lessons/{k}.html">Open the lesson</a></p></div>'
        )

    pats = []
    for pat in YIELD['patterns']:
        ex = pat.get('example') or {}
        link = (
            f'<p class="small">Worked example: <a href="q/{ex["slug"]}.html">Week {ex["week"]} {ex["src"].rstrip("+")} Q{ex["n"]}</a> — {ex["c"]}</p>'
            if ex else ''
        )
        pats.append(
            f'<div class="card"><h3>{pat["title"]}</h3><p class="small muted">{lessons[pat["lesson"]]["subname"]}</p>'
            f'<p><b>The template.</b> {pat["template"]}</p>{link}</div>'
        )

    n_bank = sum(1 for q in BANK if q['sub'] in YIELD['high'])
    quiz = (
        f'<p>These are new practice questions (not the assignment reprints) on the {cut} high-yield subtopics only. '
        f'The set is 20 questions, mixed across those topics, with harder items first. Answers are checked instantly.</p>'
        f'<p><button class="btn primary" id="ystart" type="button">Start a 20-question focused quiz</button> '
        f'&nbsp; <span class="small muted">{n_bank} practice questions available in this set.</span></p>'
        f'<div id="yquiz"></div>'
    )

    body = f'''<span class="tag yield">High-yield</span><span class="tag">Data from the assignment bank</span>
<h1>High-yield path: what the 80/20 rule actually looks like here</h1>
<p>People often say that 80% of questions come from 20% of the syllabus. That is a useful instinct, but it is not what this quiz's assignment data show.</p>
<div class="stat"><div><b>{cut} of {nT}</b><span>subtopics in the 80% set ({100 * cut / nT:.0f}% of the syllabus)</span></div><div><b>{cov:.0f}%</b><span>of the weighted assignment questions</span></div><div><b>{cov20:.0f}%</b><span>covered by the top {n20} subtopics (the true top 20%)</span></div><div><b>{nP}</b><span>unique PA and GA problems, all 8 weeks</span></div></div>
<div class="box note"><h4>How this was counted (and what it is not)</h4>
<p>Every solved practice and graded question, including later-term extras, was tagged with the lesson it actually tests (so a Week 5 joint-density question is tagged as joint density, not as "Week 5"). Multi-part questions, including one eight-blank fill-in set, count as <b>one</b> problem. The seven Week 6 practice questions that reprint Week 5 practice Q4 to Q10 are counted once.</p>
<p>The score is 85% question weight and 15% lecture emphasis. Question weight gives the Week 1–4 block 30% of the mass and the Week 5–8 block 70%, then splits that mass equally across the unique problems in the block ({nA} in weeks 1–4, {nB} in weeks 5–8). Lecture emphasis uses the in-syllabus lecture transcripts, remapped to the 2024 week list (the older week-5 lectures are the current week-6 joint-density material; lectures 7.6 to 7.8 are the current week-8 CLT and related topics). The week-8 transcripts are about estimation, which is not in this quiz, and were left out. There is no week-6 transcript folder. A small bonus is given when a lecture calls a result "most celebrated" or says an idea "shows up quite often".</p>
<p>This is a map of the <b>assignment bank</b>, not of a past Quiz 2 paper (we do not have those scripts). The real exam can still surprise you. Use this path to spend your first hours well, then keep going if you can.</p></div>

<h2 id="rank">The 28 subtopics, ranked</h2>
<p>Share is the combined score. The bar is scaled to the top subtopic. The gold rows are the smallest set that reaches about 80%.</p>
{table}

<h2 id="path">Fast track (only the 80% set, in a sensible order)</h2>
<p>This is not the rank order. It starts from the ideas those lessons need, then walks the 70% block, and brings in the high-yield pieces of weeks 1 to 4 when they help.</p>
{path}

<h2 id="formulas">Must-know formulas for this path</h2>
<p>Rewrite these from memory the day before, then compare. Every symbol is in the linked lesson.</p>
{''.join(forms)}

<h2 id="patterns">Question patterns that repeat</h2>
<p>Most high-yield assignment items are a remix of one of these templates. Learn the template, then try the worked example (try first, then open the 8-step solution).</p>
{''.join(pats)}

<h2 id="quiz">Focused practice</h2>
{quiz}
'''
    scripts = '<script defer src="assets/data/bank.js"></script><script defer src="assets/tools.js"></script><script>window.SQ_PAGE=()=>SQ.tools.highyield()</script>'
    return page(
        'High-yield (80/20)', body, 0, active='highyield',
        prev=('plan.html', 'Study plan'),
        nxt=(f'weeks/w{WEEKS[0]["num"]}.html', f'Week {WEEKS[0]["num"]} overview'),
        scripts=scripts,
        desc='The smallest set of Stats 2 Quiz 2 subtopics that covers about 80% of the weighted assignment questions, with a fast-track path and a focused quiz.',
    )

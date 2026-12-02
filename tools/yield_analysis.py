"""High-yield (80/20) scoring for Quiz 2, computed at build time.

Each PA/GA problem is tagged with the lesson it actually tests. Multi-part
questions (including fill-in-the-blank sets) count as one problem, with
weight split if the parts test different lessons. The seven Week 6 practice
questions that reprint Week 5 practice Q4–Q10 are counted once.

Question weight (85% of the score): the Week 1–4 block sums to 30% and the
Week 5–8 block sums to 70%, matching the quiz weighting. Inside a block,
every unique problem has the same weight.

Lecture emphasis (15% of the score): each in-syllabus lecture is assigned to
the current (2024) lesson it is mainly about. Transcript folders follow an
older week numbering, so they are remapped (transcript week 5 → current week 6
joint densities; transcript week 7 lectures 7.6–7.8 → current week 8).
Transcript week 8 is estimation, which is not in this quiz, and is not used.
There is no week 6 transcript folder. A small bonus is added when a lecture
calls a result 'most celebrated' or says an idea 'shows up quite often'.
"""
import os, re, collections

TRANSCRIPTS = '/workspace/stats2/source/transcripts'

# Fallback if transcripts are not on disk (e.g. a rebuild from the public repo).
# Units are lecture-equivalents from LEC_MAP + bonuses, computed 2026-12-02.
LEC_UNITS_FALLBACK = {
    'w1-cond': 2.5, 'w1-joint': 2.5, 'w1-marginal': 2.0,
    'w2-functions': 5.0, 'w2-geom': 1.25, 'w2-indep': 2.0,
    'w3-cheb': 1.0, 'w3-expect': 3.25, 'w3-var': 3.0,
    'w4-cdf': 5.25, 'w4-normal': 0.4, 'w4-unexp': 0.6,
    'w5-expect': 1.0, 'w5-mixed': 3.0, 'w5-transform': 4.0,
    'w6-cond': 1.0, 'w6-joint': 0.4, 'w6-marginal': 1.6,
    'w7-lincomb': 0.9, 'w7-sample': 3.15, 'w7-wlln': 0.6,
    'w8-clt': 1.75, 'w8-gamma': 0.5, 'w8-mean': 1.0, 'w8-mgf': 1.0,
}

LEC_MAP = {
    'w1/Lec1.1.txt': 'w1-joint',
    'w1/Lec1.2.txt': 'w1-marginal',
    'w1/Lec1.3.txt': 'w1-cond',
    'w1/Lec1.4.txt': [('w1-joint', 0.5), ('w1-cond', 0.5)],
    'w1/Lec1.5.txt': 'w1-joint',
    'w1/Lec1.6.txt': 'w1-marginal',
    'w1/Lec1.7.txt': 'w1-cond',
    'w2/Lec2.01.txt': 'w2-indep',
    'w2/Lec2.02.txt': 'w2-indep',
    # Lectures on functions of one variable underpin the later continuous-transform lesson.
    'w2/Lec2.03.txt': 'w5-transform',
    'w2/Lec2.04.txt': 'w5-transform',
    'w2/Lec2.05.txt': 'w5-transform',
    'w2/Lec2.06.txt': 'w2-functions',
    'w2/Lec2.07.txt': 'w2-functions',
    'w2/Lec2.08.txt': 'w2-functions',
    'w2/Lec2.09.txt': 'w2-functions',
    'w2/Lec2.10.txt': 'w2-functions',
    'w2/Lec2.11.txt': 'w2-geom',
    'w3/Lec3.1.txt': 'w3-expect',
    'w3/Lec3.2.txt': 'w3-expect',
    'w3/Lec3.3.txt': 'w3-expect',
    'w3/Lec3.4.txt': 'w3-var',
    'w3/Lec3.5.txt': 'w3-var',
    'w3/Lec3.6.txt': 'w3-var',
    'w3/Lec3.7.txt': 'w3-cheb',
    'w4/Lec4.1.txt': 'w4-cdf',
    'w4/Lec4.2.txt': 'w4-cdf',
    'w4/Lec4.3.txt': 'w4-cdf',
    'w4/Lec4.4.txt': 'w4-cdf',
    'w4/Lec4.5.txt': 'w4-cdf',
    'w4/Lec4.6.txt': [('w4-unexp', 0.6), ('w4-normal', 0.4)],
    'w4/Lec4.7.txt': 'w5-transform',
    'w4/Lec4.8.txt': 'w5-expect',
    'w5/Lec5.1.txt': 'w5-mixed',
    'w5/Lec5.2.txt': 'w5-mixed',
    'w5/Lec5.3.txt': 'w5-mixed',
    'w5/Lec5.4.txt': [('w6-joint', 0.4), ('w6-marginal', 0.6)],
    'w5/Lec5.5.txt': 'w6-marginal',
    'w5/Lec5.6.txt': 'w6-cond',
    'w7/Lec7.1.txt': 'w7-sample',
    'w7/Lec7.2.txt': 'w7-sample',
    'w7/Lec7.3.txt': 'w7-sample',
    'w7/Lec7.4.txt': [('w7-lincomb', 0.4), ('w7-wlln', 0.6)],
    'w7/Lec7.5.txt': [('w8-mgf', 0.5), ('w7-lincomb', 0.5)],
    'w7/Lec7.6.txt': 'w8-clt',
    'w7/Lec7.7.txt': [('w8-mgf', 0.5), ('w8-gamma', 0.5)],
    'w7/Lec7.8.txt': 'w8-mean',
}

# Pedagogical order for the fast-track path (prerequisites first, 70% block early once the continuous core is in place).
PATH_ORDER = [
    'w1-cond', 'w4-cdf', 'w5-transform', 'w5-expect', 'w5-mixed',
    'w6-joint', 'w6-marginal', 'w6-cond',
    'w2-functions', 'w3-expect', 'w3-var',
    'w7-sample', 'w7-lincomb', 'w7-wlln',
    'w8-mgf', 'w8-clt', 'w8-mean', 'w8-gamma',
]

# Repeating assignment patterns. `need` is a list of lowercase needles matched against concept + question text.
PATTERNS = [
    dict(id='cdf-read', lesson='w4-cdf', title='Read a CDF or get a PDF from it',
         template=r'From a piecewise CDF \(F\), probabilities are jumps or differences \(F(b)-F(a)\). The PDF is the derivative on intervals where \(F\) is continuous, and 0 where \(F\) is flat.',
         need=['cdf']),
    dict(id='mix-bayes', lesson='w5-mixed', title='Bayes with a discrete label and a continuous observation',
         template=r'Write \(f_Y(y)=\sum_x f_X(x)\,f_{Y\mid X=x}(y)\), then \(f_{X\mid Y=y}(x)=\dfrac{f_X(x)\,f_{Y\mid X=x}(y)}{f_Y(y)}\). Convert wording such as "average life" into a rate before you start.',
         need=['bayes']),
    dict(id='joint-k', lesson='w6-joint', title='Normalise a joint density, then integrate over a region',
         template=r'Find \(k\) from \(\iint k\,g=1\) (watch the support). Then \(\Pr((X,Y)\in A)=\iint_A f_{XY}\). If the density is constant, this is just an area ratio.',
         need=['normalis', '2d uniform', 'area ratio', 'triangular region']),
    dict(id='marg-indep', lesson='w6-marginal', title='Marginal by integrating out; independence on a rectangle',
         template=r'\(f_X(x)=\int f_{XY}(x,y)\,dy\) with the limits that apply at that \(x\). Independent if and only if the joint factors and the support is a rectangle.',
         need=['marginal', 'independen']),
    dict(id='cond-slice', lesson='w6-cond', title='Conditional density: slice, divide by the marginal',
         template=r'\(f_{Y\mid X=x}(y)=\dfrac{f_{XY}(x,y)}{f_X(x)}\). Then integrate the conditional over the requested set, or take \(\mathbb{E}[Y\mid X=x]\).',
         need=['conditional density', 'conditional probability', 'conditional expectation', 'conditioning on']),
    dict(id='e-g', lesson='w5-expect', title=r'Expected value of a function, \(\mathbb{E}[g(X)]\)',
         template=r'For a continuous variable, \(\mathbb{E}[g(X)]=\int g(x)\,f_X(x)\,dx\) on the support of \(X\). For variance, first get \(\mathbb{E}[X^2]\) and \(\mathbb{E}[X]\).',
         need=['expectation by', 'variance of a piecewise', 'e[g', 'mean of', 'optimising an expected']),
    dict(id='transform', lesson='w5-transform', title=r'PDF of a transformed variable \(Y=g(X)\)',
         template=r'CDF method: \(F_Y(y)=\Pr(g(X)\le y)\), then differentiate. If \(g\) is monotone, \(f_Y(y)=f_X(g^{-1}(y))/\lvert g^{\prime}(g^{-1}(y))\rvert\).',
         need=['transform', 'function of a continuous', 'monotone']),
    dict(id='wlln-n', lesson='w7-wlln', title=r'Chebyshev / WLLN bound, or the minimum \(n\)',
         template=r'\(\Pr(\lvert\overline{X}-\mu\rvert\ge\delta)\le\dfrac{\sigma^2}{n\delta^2}\). For a target probability, set the bound to the allowed miss and solve for \(n\), then round up. For a proportion, \(\sigma^2=p(1-p)\).',
         need=['wlln', 'minimum sample', 'chebyshev', 'weak law']),
    dict(id='sample-moments', lesson='w7-sample', title=r'Sample mean: centre \(\mu\), spread \(\sigma^2/n\)',
         template=r'\(\mathbb{E}[\overline{X}]=\mu\) and \(\operatorname{Var}(\overline{X})=\sigma^2/n\). Population parameters and \(\sigma^2/n\) are constants; \(\overline{X}\) and \(S^2\) are random. The course \(S^2\) divides by \(n-1\), so \(\mathbb{E}[S^2]=\sigma^2\).',
         need=['sample mean', 'empirical', 'parameters versus', 'sample variance']),
    dict(id='lincomb', lesson='w7-lincomb', title='Variance of a linear combination of independent variables',
         template=r'For independent \(X_i\), \(\operatorname{Var}(\sum a_i X_i)=\sum a_i^2\operatorname{Var}(X_i)\). Minus signs disappear because the coefficients are squared. A linear combination of independent normals is normal.',
         need=['linear combination', 'variance of', 'independent normal', 'sum of independent']),
    dict(id='clt', lesson='w8-clt', title='CLT: turn a sum or a mean into a standard normal probability',
         template=r'For i.i.d. variables with mean \(\mu\) and variance \(\sigma^2\), \(\dfrac{\overline{X}-\mu}{\sigma/\sqrt{n}}\approx\operatorname{Normal}(0,1)\) and \(\dfrac{S_n-n\mu}{\sigma\sqrt{n}}\approx\operatorname{Normal}(0,1)\). A count of successes is a sum of Bernoulli indicators.',
         need=['clt', 'central limit']),
    dict(id='mgf', lesson='w8-mgf', title='Read a distribution from an MGF, or the MGF of a sum',
         template=r'\(M_X(\lambda)=\mathbb{E}[e^{\lambda X}]\). The coefficient of \(\lambda^k/k!\) is \(\mathbb{E}[X^k]\). For independent variables, \(M_{X+Y}=M_X M_Y\). A shift: \(M_{X-a}(\lambda)=e^{-a\lambda}M_X(\lambda)\).',
         need=['mgf', 'moment generating']),
    dict(id='xbar-law', lesson='w8-mean', title='Exact distribution of the sample mean (normal samples)',
         template=r'If \(X_i\) are i.i.d. \(\operatorname{Normal}(\mu,\sigma^2)\), then \(\overline{X}\sim\operatorname{Normal}(\mu,\sigma^2/n)\) exactly (not only by the CLT). Related: a scaled sum of squares of standard normals is chi-square.',
         need=['sample mean', 'normal samples', 'chi-square', 'distribution of']),
    dict(id='gamma-chi', lesson='w8-gamma', title='Recognise a gamma or a chi-square',
         template=r'A sum of i.i.d. \(\operatorname{Exp}(\lambda)\) waiting times is gamma. A chi-square with \(k\) degrees of freedom is \(\operatorname{Gamma}(k/2,1/2)\) (rate form). Use the MGF or the representation as a sum of squares to identify it.',
         need=['gamma', 'chi-square', 'chi square', 'cauchy', 'beta']),
    dict(id='lin-e', lesson='w3-expect', title='Linearity of expectation',
         template=r'\(\mathbb{E}[aX+bY]=a\mathbb{E}[X]+b\mathbb{E}[Y]\) always holds, even when \(X\) and \(Y\) are dependent. Indicators turn counts into sums, so the same rule gives \(\mathbb{E}[X]=n p\) for a binomial count.',
         need=['linear', 'expected', 'expectation', 'indicator', 'lotu', 'binomial']),
    dict(id='cond-pmf', lesson='w1-cond', title='Conditional PMF or Bayes on a table',
         template=r'A conditional PMF is one row (or column) of the joint table, divided by that row (column) total. To flip a condition, use Bayes: prior times likelihood, over the total.',
         need=['conditional', 'bayes', 'chain rule', 'thinning']),
    dict(id='fn-two', lesson='w2-functions', title='PMF of a sum, max or min (count the cells)',
         template=r'List the pairs \((x,y)\) that give the value of \(g(X,Y)\), and add their joint probabilities. For a max or a min of independent variables, the CDF of the min is a product of tails.',
         need=['max', 'min', 'sum', 'function of two', 'difference', 'cells']),
    dict(id='cov-corr', lesson='w3-var', title='Variance, covariance and correlation from a joint table',
         template=r'\(\operatorname{Var}(X)=\mathbb{E}[X^2]-\mu^2\). \(\operatorname{Cov}(X,Y)=\mathbb{E}[XY]-\mu_X\mu_Y\). \(\rho=\operatorname{Cov}(X,Y)/(\sigma_X\sigma_Y)\). For a linear combination, include the covariance terms if the variables are not independent.',
         need=['covariance', 'correlation', 'variance']),
]


def base_n(n):
    s = str(n).strip()
    s = re.sub(r'\s*\([^)]*\)\s*$', '', s)
    return s.strip()


def slug_of(week, src, n):
    return f"w{week}-{src.lower().replace('+','x')}-{str(n).lower().replace('(','').replace(')','').replace(' ','')}"


def lecture_units():
    units = collections.defaultdict(float)
    used_live = False
    for rel, spec in LEC_MAP.items():
        parts = [(spec, 1.0)] if isinstance(spec, str) else list(spec)
        path = os.path.join(TRANSCRIPTS, rel)
        bonus = 0.0
        if os.path.isfile(path):
            used_live = True
            text = open(path, errors='ignore').read().lower()
            if 'most celebrated' in text:
                bonus += 0.5
            if 'shows up quite often' in text or 'show up quite often' in text:
                bonus += 0.25
            if 'recurring theme' in text:
                bonus += 0.15
        for les, sh in parts:
            units[les] += sh * (1.0 + bonus)
    if not used_live:
        return dict(LEC_UNITS_FALLBACK), False
    return dict(units), True


def analyse(weeks):
    lessons = {}
    rows = []
    for W in weeks:
        n = W['num']
        for l in W['lessons']:
            lessons[l['id']] = dict(id=l['id'], week=n, title=l['title'], subname=l.get('subname', l['title']),
                                    mins=l.get('mins', 20), formula=l.get('formula', ''), lead=l.get('lead', ''))
        for q in W['qs']:
            note = (q.get('note') or '')
            if n == 6 and q.get('src') == 'PA' and 'same question as week 5' in note.lower():
                continue
            rows.append(dict(week=n, src=q['src'], n=q['n'], base=base_n(q['n']), lesson=q['lesson'],
                             c=q.get('c', ''), q=q.get('q', ''), slug=q.get('slug') or slug_of(n, q['src'], q['n'])))

    probs = collections.defaultdict(list)
    for r in rows:
        probs[(r['week'], r['src'], r['base'])].append(r)
    nA = sum(1 for k in probs if k[0] <= 4)
    nB = sum(1 for k in probs if k[0] >= 5)
    wA, wB = 0.30 / nA, 0.70 / nB

    qshare = collections.defaultdict(float)
    nprob = collections.defaultdict(float)
    raw_items = collections.defaultdict(int)
    examples = collections.defaultdict(list)
    for k, parts in probs.items():
        w = wA if k[0] <= 4 else wB
        c = collections.Counter(p['lesson'] for p in parts)
        for les, cnt in c.items():
            qshare[les] += w * cnt / len(parts)
            nprob[les] += cnt / len(parts)
        for p in parts:
            raw_items[p['lesson']] += 1
            examples[p['lesson']].append(p)

    lec, lec_live = lecture_units()
    lec_tot = sum(lec.values()) or 1
    lshare = {k: lec.get(k, 0) / lec_tot for k in lessons}

    # Combined score.
    score = {k: 0.85 * qshare.get(k, 0) + 0.15 * lshare.get(k, 0) for k in lessons}
    ranked = sorted(lessons, key=lambda k: (-score[k], -qshare[k], k))

    cum, cutoff, running = 0.0, None, []
    for i, k in enumerate(ranked, 1):
        cum += score[k]
        running.append(cum)
        if cutoff is None and cum >= 0.80:
            cutoff = i
    if cutoff is None:
        cutoff = len(ranked)
    high = set(ranked[:cutoff])
    # Fast-track order: PATH_ORDER ∩ high, then any high not listed.
    path = [k for k in PATH_ORDER if k in high] + [k for k in ranked if k in high and k not in PATH_ORDER]

    def pick_example(need, lesson):
        pool = examples.get(lesson, [])
        # Prefer a graded question whose concept matches.
        def score_q(p):
            blob = (p['c'] + ' ' + p['q']).lower()
            hit = sum(1 for n in need if n in blob)
            pref = 2 if p['src'].startswith('GA') else 0
            return (hit, pref)
        if not pool:
            return None
        best = max(pool, key=score_q)
        return dict(slug=best['slug'], c=best['c'], src=best['src'], n=best['n'], week=best['week'])

    patterns = []
    for pat in PATTERNS:
        if pat['lesson'] not in high:
            continue
        ex = pick_example(pat['need'], pat['lesson'])
        patterns.append(dict(id=pat['id'], lesson=pat['lesson'], title=pat['title'],
                             template=pat['template'], example=ex, subname=lessons[pat['lesson']]['subname']))

    rows_out = []
    cum = 0.0
    for i, k in enumerate(ranked, 1):
        cum += score[k]
        rows_out.append(dict(
            id=k, rank=i, week=lessons[k]['week'], title=lessons[k]['title'],
            subname=lessons[k]['subname'], mins=lessons[k]['mins'], formula=lessons[k]['formula'],
            lead=lessons[k]['lead'], nprob=round(nprob[k], 2), nraw=raw_items[k],
            qshare=qshare[k], lshare=lshare.get(k, 0), score=score[k], cum=cum, high=k in high,
        ))

    # Pareto checkpoints for the copy.
    def cover(m):
        return sum(score[k] for k in ranked[:m])

    return dict(
        n_items=len(rows), n_problems=len(probs), nA=nA, nB=nB,
        n_topics=len(lessons), cutoff=cutoff, high=sorted(high, key=lambda k: path.index(k) if k in path else 99),
        path=path, ranked=ranked, rows=rows_out, patterns=patterns, lessons=lessons,
        lec_live=lec_live, cover80=cover(cutoff), cover20=cover(max(1, round(0.20 * len(lessons)))),
        n20=max(1, round(0.20 * len(lessons))),
        path_mins=sum(lessons[k]['mins'] for k in path),
        q_weight=0.85, lec_weight=0.15,
    )

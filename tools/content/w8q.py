"""Week 8 PA + GA, 8-step format. Every official number is recomputed here with scipy/sympy (asserts run at import)."""
from scipy import stats as _st
import sympy as _sp
_F = _st.norm.cdf
def _ceil(v): return int(_sp.ceiling(_sp.nsimplify(v) if not isinstance(v, float) else _sp.Float(v)))
def _ok(v, official, dp): assert round(float(v), dp) == official or abs(float(v) - official) <= 10 ** -dp, (v, official); return official
def _pmf(xs, ps):
    return r"\(\begin{array}{c|" + 'c' * len(xs) + r"}x&" + '&'.join(xs) + r"\\\hline \Pr(X=x)&" + '&'.join(ps) + r"\end{array}\)"
def _pmfy(xs, ps):
    return r"\(\begin{array}{c|" + 'c' * len(xs) + r"}y&" + '&'.join(xs) + r"\\\hline \Pr(Y=y)&" + '&'.join(ps) + r"\end{array}\)"

TH_MGF = r"""The **MGF** is \(M_X(\lambda)=\mathbb{E}[e^{\lambda X}]=\sum_xp_X(x)e^{\lambda x}\). Read it backwards: the coefficient of \(e^{a\lambda}\) is \(\Pr(X=a)\), and the constant term is \(\Pr(X=0)\).

Moments: \(M_X(\lambda)=1+\lambda\mathbb{E}[X]+\tfrac{\lambda^2}{2!}\mathbb{E}[X^2]+\cdots\), so \(\mathbb{E}[X^k]=k!\times\)(coefficient of \(\lambda^k\)) \(=M_X^{(k)}(0)\).

Sums of independent variables multiply: \(M_{X_1+\cdots+X_n}=M_X^n\). Linear maps: \(M_{aX+b}(\lambda)=e^{b\lambda}M_X(a\lambda)\). \(\operatorname{Normal}(\mu,\sigma^2)\) has \(M(\lambda)=e^{\mu\lambda+\sigma^2\lambda^2/2}\)."""
TH_CLT = r"""**CLT recipe.** (1) Write the quantity as a sum \(S=X_1+\cdots+X_n\) of i.i.d. pieces. (2) Find one piece's \(\mu\) and \(\sigma\). (3) \(\tfrac{S-n\mu}{\sigma\sqrt n}\approx\operatorname{Normal}(0,1)\), or for the mean \(\tfrac{\overline{X}-\mu}{\sigma/\sqrt n}\approx\operatorname{Normal}(0,1)\). (4) Read \(F_Z\).

Useful pieces: \(\operatorname{Bernoulli}(p)\) has \(\mu=p\), \(\sigma^2=p(1-p)\); \(\operatorname{Poisson}(m)\) has \(\mu=\sigma^2=m\); \(\operatorname{Exp}(\beta)\) has \(\mu=\sigma=\tfrac1\beta\). Symmetry: \(F_Z(-z)=1-F_Z(z)\). The course uses no continuity correction."""
TH_GAM = r"""**Family facts.** \(\operatorname{Gamma}(\alpha,\beta)\) (rate \(\beta\)) has mean \(\tfrac\alpha\beta\), variance \(\tfrac\alpha{\beta^2}\) and MGF \(\big(1-\tfrac\lambda\beta\big)^{-\alpha}\). Independent gammas with the **same rate** add their shapes. \(\operatorname{Exp}(\beta)=\operatorname{Gamma}(1,\beta)\).

\(Z^2\sim\operatorname{Gamma}(\tfrac12,\tfrac12)\) and \(Z_1^2+\cdots+Z_n^2\sim\chi^2_n=\operatorname{Gamma}(\tfrac n2,\tfrac12)\) (mean \(n\), variance \(2n\)).

Linear combinations of independent normals are normal: mean \(\sum a_i\mu_i\), variance \(\sum a_i^2\sigma_i^2\). Same-rate gammas give \(\tfrac{X}{X+Y}\sim\operatorname{Beta}(\alpha,\beta)\) with mean \(\tfrac{\alpha}{\alpha+\beta}\). I.i.d. zero-mean normals give \(\tfrac XY\sim\operatorname{Cauchy}(0,1)\), which has no mean or variance."""
TH_MEAN = r"""**Sample mean.** \(\overline{X}\) has mean \(\mu\) and SD \(\tfrac{\sigma}{\sqrt n}\). For normal data, \(\overline{X}\sim\operatorname{Normal}\big(\mu,\tfrac{\sigma^2}{n}\big)\) exactly; otherwise approximately (CLT).

**Sample size.** For \(\Pr(\lvert\overline{X}-\mu\rvert\le\delta)\ge1-\alpha\): CLT gives \(\tfrac{\delta\sqrt n}{\sigma}\ge z_{\alpha/2}\), that is \(n\ge\big(\tfrac{z_{\alpha/2}\sigma}{\delta}\big)^2\) (1.96 for 95%, 2.58 for 99%). Chebyshev (the 'weak law' method) gives \(\tfrac{\sigma^2}{n\delta^2}\le\alpha\), that is \(n\ge\tfrac{\sigma^2}{\alpha\delta^2}\). Round up."""

QUESTIONS = []
def Q(**k): QUESTIONS.append(k)

# ---------------- Practice assignment ----------------
Q(src='PA', n=1, lesson='w8-gamma', q=r"If \(X,Y\) are i.i.d. \(\operatorname{Normal}(0,4)\), what is the variance of \(\tfrac XY\)?", o=[r"4", r"2", r"1", r"Undefined"], a=3,
 c=r"The ratio of two i.i.d. zero-mean normals is Cauchy, which has no variance.", th=TH_GAM, h=r"Which named distribution is \(\tfrac XY\)? Does it have a mean?",
 s=[(r"For i.i.d. \(\operatorname{Normal}(0,\sigma^2)\), \(\tfrac XY\sim\operatorname{Cauchy}(0,1)\).", r"A standard result from the lectures; \(\sigma\) cancels in the ratio."), (r"The Cauchy density \(\tfrac{1}{\pi(1+x^2)}\) has tails so heavy that \(\int\lvert x\rvert f(x)\,dx=\infty\).", r"So even the mean does not exist."), (r"No mean means no variance: undefined.", r"The variance is built on the mean.")],
 w=r"Cauchy has no mean and no variance.", x=[r"That is \(\operatorname{Var}(X)\), not the variance of the ratio.", r"That is the SD of \(X\).", r"Guessing that the 4s cancel. The scale cancels, but the result still has no variance.", None],
 tr=r"Plugging numbers into a 'variance of a ratio' rule. There is none, and here the answer is 'undefined'.",
 v=[(r"Ask for \(\mathbb{E}[\tfrac XY]\)", r"Also undefined."), (r"Ask for the distribution of \(\tfrac XY\) when \(\sigma^2=9\)", r"Still \(\operatorname{Cauchy}(0,1)\); \(\sigma\) cancels."), (r"Ask for \(\operatorname{Var}(X+Y)\) instead", r"\(4+4=8\): a sum of normals is normal.")],
 p=dict(q=r"\(X,Y\) i.i.d. \(\operatorname{Normal}(0,1)\). Which is true?", o=[r"\(\tfrac XY\) has no mean", r"\(\tfrac XY\sim\operatorname{Normal}(0,1)\)", r"\(\mathbb{E}[\tfrac XY]=1\)", r"\(\operatorname{Var}(\tfrac XY)=2\)"], a=0, e=r"\(\tfrac XY\sim\operatorname{Cauchy}(0,1)\): mean and variance are undefined."),
 r=[r"Ratio of i.i.d. zero-mean normals is Cauchy.", r"Cauchy: no mean, no variance, no MGF.", r"'Undefined' can be the right option."], k=r"**'Cauchy can't be averaged.'**")

Q(src='PA', n=2, lesson='w8-clt', q=r"Daily sleep of teenagers has mean 10 hours and SD 2 hours. For a sample of 100 independent teenagers, what is the probability that their mean sleep is at least 0.4 hours away from the population mean? \(F_Z\) is the standard normal CDF.",
 o=[r"\(1+F_Z(-2)-F_Z(2)\)", r"\(1-F_Z(-2)+F_Z(2)\)", r"\(F_Z(2)-F_Z(-2)\)", r"\(F_Z(2)\)"], a=0,
 c=r"CLT for the sample mean, two-sided event.", th=TH_CLT, h=r"SD of the mean is \(\tfrac{2}{\sqrt{100}}\). 'At least 0.4 away' means both tails.",
 s=[(r"The event is \(\lvert\overline{X}-10\rvert\ge0.4\).", r"'Away from' in either direction."), (r"SD of \(\overline{X}\) is \(\tfrac{2}{10}=0.2\), so \(z=\tfrac{0.4}{0.2}=2\).", r"Standardise the distance."), (r"\(\Pr(\lvert Z\rvert\ge2)=\Pr(Z\ge2)+\Pr(Z\le-2)=1-F_Z(2)+F_Z(-2)\).", r"Two tails."), (r"Numerically about 0.0455.", r"Check with \(F_Z(2)\approx0.9772\).")],
 w=r"\(1+F_Z(-2)-F_Z(2)\), the two tails beyond \(\pm2\).", x=[None, r"Signs flipped: this is bigger than 1.", r"That is the probability of being **within** 0.4.", r"Only the probability below \(+2\)."],
 tr=r"Answering the 'within' probability (option C) for an 'at least away' question.",
 v=[(r"'Within 0.4 hours'", r"\(F_Z(2)-F_Z(-2)\approx0.954\)."), (r"Sample of 400", r"SD of mean 0.1, \(z=4\): \(1+F_Z(-4)-F_Z(4)\)."), (r"'More than 0.4 above the mean'", r"One tail: \(1-F_Z(2)\).")],
 p=dict(t='num', q=r"Same setting with \(n=64\) and distance 0.5. Find \(\Pr(\lvert\overline{X}-10\rvert\ge0.5)\) (4 decimals).", a=2*(1-_F(0.5/(2/8))), tol=0.001, e=r"SD of mean \(=0.25\), \(z=2\): \(2(1-F_Z(2))\approx0.0455\)."),
 r=[r"SD of the mean is \(\tfrac{\sigma}{\sqrt n}\).", r"'Away from' means two tails.", r"\(1-F_Z(z)+F_Z(-z)\)."], k=r"**'Away = two tails, within = middle.'**")

Q(src='PA', n=3, t='num', lesson='w8-mgf', q=r"What is the fourth moment \(\mathbb{E}[X^4]\) of \(X\sim\operatorname{Normal}(0,4)\)?", a=float(_sp.diff(_sp.exp(2*_sp.Symbol('l')**2), _sp.Symbol('l'), 4).subs(_sp.Symbol('l'), 0)), ans=r"\(48\)",
 c=r"Moments from the MGF (coefficient of \(\tfrac{\lambda^4}{4!}\)).", th=TH_MGF, h=r"\(M_X(\lambda)=e^{\sigma^2\lambda^2/2}=e^{2\lambda^2}\). Expand.",
 s=[(r"\(M_X(\lambda)=e^{4\lambda^2/2}=e^{2\lambda^2}\).", r"Normal(0, \(\sigma^2\)) MGF with \(\sigma^2=4\)."), (r"\(e^{2\lambda^2}=1+2\lambda^2+\tfrac{(2\lambda^2)^2}{2!}+\cdots=1+2\lambda^2+2\lambda^4+\cdots\)", r"Series for \(e^u\) with \(u=2\lambda^2\)."), (r"\(\mathbb{E}[X^4]=4!\times2=48\).", r"The \(\lambda^4\) coefficient is \(\tfrac{\mathbb{E}[X^4]}{4!}\)."), (r"Check: \(3\sigma^4=3\cdot16=48\) ✓.", r"General normal fourth moment.")],
 w=r"\(48=3\sigma^4\).", x=[(r"\(2\)", r"the raw coefficient of \(\lambda^4\), without the \(4!\)"), (r"\(16\)", r"\(\sigma^4\), forgetting the factor 3"), (r"\(768\)", r"\(3\cdot4^4\), using \(\sigma=4\) instead of \(\sigma^2=4\)")],
 tr=r"Treating the 4 in \(\operatorname{Normal}(0,4)\) as the SD.",
 v=[(r"\(\operatorname{Normal}(0,9)\)", r"\(3\cdot81=243\)."), (r"Third moment", r"0 (odd powers are missing)."), (r"Second moment", r"\(\sigma^2=4\): coefficient 2 of \(\lambda^2\) times \(2!\).")],
 p=dict(t='num', q=r"\(M_X(\lambda)=e^{3\lambda^2}\). Find \(\mathbb{E}[X^4]\).", a=108, e=r"\(\sigma^2=6\), so \(3\sigma^4=108\). Or: \(\lambda^4\) coefficient \(\tfrac92\), times 24."),
 r=[r"Normal MGF \(e^{\sigma^2\lambda^2/2}\).", r"Coefficient of \(\lambda^k\) times \(k!\).", r"\(\mathbb{E}[X^4]=3\sigma^4\)."], k=r"**'Three times the variance squared'**: \(3\sigma^4\).")

Q(src='PA', n=4, t='num', lesson='w8-gamma', q=r"\(X\sim\operatorname{Gamma}(2,\tfrac12)\) and \(Y\sim\operatorname{Gamma}(5,\tfrac12)\) are independent. Find \(\mathbb{E}\big[\tfrac{X}{X+Y}\big]\), correct to two decimal places.", a=2/7, tol=0.011, ans=r"\(\tfrac27\approx0.29\) (key: 0.28)",
 note=r"The question text prints the rates as '12' and '21'; they are \(\tfrac12\). The key prints 0.28, which truncates \(\tfrac27=0.2857\dots\). Rounded correctly it is 0.29. The accepted range very likely covers both.",
 c=r"Ratio of same-rate gammas is beta.", th=TH_GAM, h=r"Same rate \(\tfrac12\), so \(\tfrac{X}{X+Y}\sim\operatorname{Beta}(2,5)\).",
 s=[(r"Both have rate \(\tfrac12\).", r"The beta link needs equal rates."), (r"\(\tfrac{X}{X+Y}\sim\operatorname{Beta}(2,5)\).", r"Shapes become the beta parameters."), (r"Mean \(=\tfrac{2}{2+5}=\tfrac27\approx0.2857\).", r"Beta mean \(\tfrac{\alpha}{\alpha+\beta}\).")],
 w=r"\(\tfrac27\approx0.29\).", x=[(r"\(\tfrac{\mathbb{E}X}{\mathbb{E}X+\mathbb{E}Y}=\tfrac{4}{14}\)", r"happens to give the same value here, but the expectation of a ratio is not the ratio of expectations in general"), (r"\(0.4\)", r"\(\tfrac25\), dividing the shapes instead of using the total")],
 tr=r"The garbled '12' and '21' rates. Read them as \(\tfrac12\).",
 v=[(r"Shapes 3 and 3", r"\(\operatorname{Beta}(3,3)\), mean 0.5."), (r"Ask for the distribution of \(X+Y\)", r"\(\operatorname{Gamma}(7,\tfrac12)\)."), (r"Different rates", r"The beta result no longer applies.")],
 p=dict(t='num', q=r"\(X\sim\operatorname{Gamma}(3,2)\), \(Y\sim\operatorname{Gamma}(9,2)\) independent. Find \(\mathbb{E}\big[\tfrac{X}{X+Y}\big]\).", a=3/12, tol=0.002, e=r"\(\operatorname{Beta}(3,9)\): \(\tfrac3{12}=0.25\)."),
 r=[r"Same rate is required.", r"\(\tfrac{X}{X+Y}\sim\operatorname{Beta}(\alpha,\beta)\).", r"Mean \(\tfrac{\alpha}{\alpha+\beta}\)."], k=r"**'Share of the shapes.'**")

Q(src='PA', n=5, t='num', lesson='w8-mean', q=r"Egg weights are normal with mean 70 g and SD 2 g, independently. A package holds 4 eggs. Find the probability that the mean weight of the 4 eggs is greater than 68.5 g, to two decimal places. (Use \(F_Z(-1.5)=0.066\).)", a=_ok(1-_F(-1.5), 0.93, 2), tol=0.011, ans=r"\(0.93\)",
 c=r"Exact distribution of the sample mean of normal data.", th=TH_MEAN, h=r"\(\operatorname{Var}(\overline{X})=\tfrac{4}{4}\).",
 s=[(r"\(\overline{X}\sim\operatorname{Normal}(70,\tfrac{2^2}{4})=\operatorname{Normal}(70,1)\).", r"A linear combination of normals is normal; variance \(\tfrac{\sigma^2}{n}\)."), (r"\(z=\tfrac{68.5-70}{1}=-1.5\).", r"Standardise."), (r"\(\Pr(Z\gt-1.5)=1-0.066=0.934\approx0.93\).", r"'Greater than' is one minus the CDF.")],
 w=r"\(0.93\).", x=[(r"\(0.07\)", r"\(F_Z(-1.5)\): the 'less than' side"), (r"\(0.77\)", r"used \(\sigma=2\) for the mean: \(z=-0.75\)")],
 tr=r"Standardising with \(\sigma\) instead of \(\tfrac{\sigma}{\sqrt n}\).",
 v=[(r"Packages of 16", r"SD of mean 0.5, \(z=-3\): about 0.9987."), (r"'Less than 71 g'", r"\(F_Z(1)\approx0.84\)."), (r"Total weight above 274 g", r"Same as mean above 68.5: 0.93.")],
 p=dict(t='num', q=r"Same eggs, packages of 9. Find \(\Pr(\overline{X}\lt69)\) (4 decimals).", a=_F((69-70)/(2/3)), tol=0.001, e=r"SD \(\tfrac23\), \(z=-1.5\): \(F_Z(-1.5)\approx0.0668\)."),
 r=[r"Normal data: \(\overline{X}\) is exactly normal.", r"Variance \(\tfrac{\sigma^2}{n}\).", r"'Greater than' is \(1-F_Z\)."], k=r"**'Divide the variance by n.'**")

Q(src='PA', n=6, lesson='w8-mean', q=r"\(X_1,\dots,X_n\) are i.i.d. \(\operatorname{Poisson}(4)\). What should \(n\) be so that \(\Pr(3.8\le\overline{X}\le4.2)\ge0.95\)? (Use \(F_Z(1.96)=0.975\).)", o=[r"at least 200", r"at least 385", r"at least 450", r"at least 585"], a=1,
 c=r"CLT sample size for a two-sided accuracy target.", th=TH_MEAN, h=r"\(\sigma=2\), \(\delta=0.2\). Solve \(\tfrac{0.2\sqrt n}{2}\ge1.96\).",
 s=[(r"\(\mu=\sigma^2=4\), so \(\sigma=2\).", r"Poisson mean equals variance."), (r"Need \(\tfrac{\delta\sqrt n}{\sigma}=0.1\sqrt n\ge1.96\).", r"Two-sided 95% uses 1.96."), (r"\(\sqrt n\ge19.6\Rightarrow n\ge384.16\), so \(n\ge385\).", r"Round up.")],
 w=r"At least 385.", x=[r"Too small: gives \(0.1\sqrt{200}\approx1.41\lt1.96\).", None, r"Meets the target but is not the smallest threshold.", r"Meets the target but is not the smallest threshold."],
 tr=r"Using the variance 4 in place of the SD 2.",
 v=[(r"99% target", r"\((25.8)^2=665.64\), so 666."), (r"Interval \(3.9\) to \(4.1\)", r"\(0.05\sqrt n\ge1.96\): \(n\ge1536.64\), so 1537."), (r"\(\operatorname{Poisson}(9)\), interval \(\pm0.3\)", r"\(\sigma=3\): \(0.1\sqrt n\ge1.96\), same 385.")],
 p=dict(t='num', q=r"\(X_i\sim\operatorname{Poisson}(16)\). Smallest \(n\) with \(\Pr(\lvert\overline{X}-16\rvert\le0.5)\ge0.95\) (use 1.96)?", a=_ceil((1.96*4/0.5)**2), e=r"\(\big(\tfrac{1.96\cdot4}{0.5}\big)^2=245.86\), so 246."),
 r=[r"\(\sigma\) of one piece.", r"\(\tfrac{\delta\sqrt n}{\sigma}\ge z\).", r"Square and round up."], k=r"**\(\big(\tfrac{z\sigma}{\delta}\big)^2\), then round up.**")

Q(src='PA', n=7, lesson='w8-mgf', q=r"The MGF of \(X\) is \(M_X(\lambda)=\tfrac18e^{-4\lambda}+\tfrac16e^{-2\lambda}+\tfrac16e^{2\lambda}+\tfrac18e^{4\lambda}+\tfrac5{12}\). Find the distribution of \(X\).",
 o=[_pmf(['-4','-2','0','2','4'], [r'\tfrac18',r'\tfrac16',r'\tfrac16',r'\tfrac18',r'\tfrac5{12}']), _pmf(['-4','-2','0','2','4'], [r'\tfrac5{12}',r'\tfrac18',r'\tfrac16',r'\tfrac16',r'\tfrac18']), _pmf(['-4','-2','0','2','4'], [r'\tfrac18',r'\tfrac16',r'\tfrac5{12}',r'\tfrac16',r'\tfrac18']), _pmf(['-4','-2','0','2','4'], [r'\tfrac18',r'\tfrac16',r'\tfrac5{12}',r'\tfrac18',r'\tfrac16'])], a=2,
 c=r"Reading a PMF from an MGF.", th=TH_MGF, h=r"Which term has no \(e\)? That is \(\Pr(X=0)\).",
 s=[(r"Match each \(e^{a\lambda}\) to the value \(a\): \(-4\to\tfrac18\), \(-2\to\tfrac16\), \(2\to\tfrac16\), \(4\to\tfrac18\).", r"Exponent = value, coefficient = probability."), (r"The constant \(\tfrac5{12}\) is \(\Pr(X=0)\).", r"\(e^{0\lambda}=1\)."), (r"Check: \(\tfrac18+\tfrac16+\tfrac5{12}+\tfrac16+\tfrac18=1\) ✓.", r"A PMF must sum to 1.")],
 w=r"Option C: \(\tfrac18,\tfrac16,\tfrac5{12},\tfrac16,\tfrac18\).", x=[r"Copies the coefficients in the order written, so \(\tfrac5{12}\) lands on \(x=4\).", r"Puts the constant on \(x=-4\).", None, r"Swaps the values at \(x=2\) and \(x=4\)."],
 tr=r"The constant term is written last, to tempt you to put it on the last value.",
 v=[(r"Ask for \(\mathbb{E}[X]\)", r"0, by symmetry."), (r"Ask for \(\mathbb{E}[X^2]\)", r"\(2\big(\tfrac18\cdot16+\tfrac16\cdot4\big)=\tfrac{16}3\approx5.33\)."), (r"Ask for the MGF of \(2X\)", r"Replace \(\lambda\) by \(2\lambda\): exponents \(\pm8\lambda,\pm4\lambda\).")],
 p=dict(t='num', q=r"\(M_X(\lambda)=0.1e^{-3\lambda}+0.6+0.3e^{2\lambda}\). Find \(\mathbb{E}[X]\).", a=0.1*-3+0.3*2, e=r"\(-0.3+0.6=0.3\)."),
 r=[r"Exponent tells the value.", r"Coefficient tells the probability.", r"Constant term is \(\Pr(X=0)\)."], k=r"**'Read the exponent, not the position.'**")

Q(src='PA', n=8, t='num', lesson='w8-clt', q=r"A fair die is rolled 3600 times. Use the CLT to compute the probability that a six appears at most 630 times, to two decimal places. (Use \(F_Z(1.341)=0.91\).)", a=_ok(_F(30/(10*5**0.5)), 0.91, 2), tol=0.011, ans=r"\(0.91\)",
 c=r"CLT for a count (sum of indicators).", th=TH_CLT, h=r"One roll: \(\mu=\tfrac16\), \(\sigma^2=\tfrac{5}{36}\).",
 s=[(r"\(S=X_1+\cdots+X_{3600}\) with \(X_i=1\) for a six.", r"Count as a sum of indicators."), (r"Mean \(3600\cdot\tfrac16=600\); variance \(3600\cdot\tfrac5{36}=500\); SD \(10\sqrt5\approx22.36\).", r"Sum rules."), (r"\(z=\tfrac{630-600}{10\sqrt5}\approx1.342\).", r"Standardise."), (r"\(F_Z(1.342)\approx0.91\).", r"'At most' is the CDF.")],
 w=r"\(0.91\).", x=[(r"\(0.09\)", r"the 'more than 630' side"), (r"\(0.89\)", r"using the variance \(np=600\) instead of \(np(1-p)=500\)")],
 tr=r"Using \(np\) instead of \(np(1-p)\) for the variance.",
 v=[(r"At least 630 sixes", r"\(1-0.91=0.09\)."), (r"Between 570 and 630", r"\(2F_Z(1.342)-1\approx0.82\)."), (r"Sum of the faces above 12700", r"\(\mu=3.5\), \(\sigma^2=\tfrac{35}{12}\): mean 12600, SD \(\sqrt{10500}\approx102.5\), \(z\approx0.976\).")],
 p=dict(t='num', q=r"A fair die is rolled 720 times. Use the CLT to find \(\Pr(\text{at most 130 sixes})\) (4 decimals).", a=_F((130-120)/(720*5/36)**0.5), tol=0.002, e=r"Mean 120, SD 10, \(z=1\): \(F_Z(1)\approx0.8413\)."),
 r=[r"Count = sum of indicators.", r"Variance \(np(1-p)\).", r"\(z\), then \(F_Z\)."], k=r"**'Indicator in, normal out.'**")

Q(src='PA', n=9, lesson='w8-gamma', q=r"Match four PDF curves to distributions. Graph 1: on \([0,1]\), very high at both ends and low and flat in the middle (U-shaped). Graph 2: positive values only, a sharp peak near 2 and a long right tail to about 25. Graph 3: a symmetric bell centred at about 5, over roughly \(-20\) to \(30\). Graph 4: positive values only, rising from about 1 to a peak near 3, then a long right tail.",
 o=[r"Graph 1: Gamma; Graph 2: Normal; Graph 3: Gamma; Graph 4: Beta", r"Graph 1: Beta; Graph 2: Gamma; Graph 3: Normal; Graph 4: Gamma", r"Graph 1: Beta; Graph 2: Normal; Graph 3: Normal; Graph 4: Gamma", r"Graph 1: Gamma; Graph 2: Normal; Graph 3: Normal; Graph 4: Beta"], a=1,
 note=r"The four curves are images in the PDF. They are described here in words.",
 c=r"Recognising distributions from the shape and support of the PDF.", th=TH_GAM, h=r"Which curve lives only on \([0,1]\)? Which is symmetric?",
 s=[(r"Graph 1 lives on \([0,1]\): Beta (a beta with both parameters below 1 is U-shaped).", r"Only the beta has support \([0,1]\)."), (r"Graph 2: positive, skewed right: Gamma.", r"Long right tail."), (r"Graph 3: symmetric bell: Normal.", r"Symmetric about the mean."), (r"Graph 4: positive, skewed right: Gamma.", r"Same shape family as Graph 2.")],
 w=r"Beta, Gamma, Normal, Gamma.", x=[r"A gamma is never on \([0,1]\) with a U-shape, and Graph 2 is not symmetric.", None, r"Graph 2 is skewed, so it is not normal.", r"Graph 1 is on \([0,1]\) and Graph 4 extends far beyond 1."],
 tr=r"Calling every single-peaked curve 'normal'. Check symmetry and support first.",
 v=[(r"A curve starting at its peak at 0 and decaying", r"Exponential, which is \(\operatorname{Gamma}(1,\beta)\)."), (r"A bell with very fat tails", r"Cauchy."), (r"A straight rising line on \([0,1]\)", r"\(\operatorname{Beta}(2,1)\).")],
 p=dict(q=r"A PDF is positive only on \((0,1)\) and is a symmetric hump. It is most likely", o=[r"\(\operatorname{Beta}(2,2)\)", r"\(\operatorname{Normal}(0.5,1)\)", r"\(\operatorname{Gamma}(2,1)\)", r"\(\operatorname{Cauchy}(0,1)\)"], a=0, e=r"Support \((0,1)\) points to beta; equal parameters give symmetry."),
 r=[r"Support \([0,1]\): beta.", r"Symmetric bell on the line: normal.", r"Positive and right-skewed: gamma."], k=r"**'Box = beta, bell = normal, slide = gamma.'**")

Q(src='PA', n=10, lesson='w8-mgf', q=r"\(X_1,X_2,X_3\) are i.i.d. copies of \(X\), where \(\Pr(X=-1)=\tfrac23\) and \(\Pr(X=2)=\tfrac13\). Find the distribution of \(Y=X_1+X_2+X_3\).",
 o=[_pmfy(['-3','0','3','6'], [r'\tfrac16',r'\tfrac16',r'\tfrac13',r'\tfrac13']), _pmfy(['-3','0','3','6'], [r'\tfrac8{27}',r'\tfrac49',r'\tfrac29',r'\tfrac1{27}']), _pmfy(['-3','0','3','6'], [r'\tfrac8{27}',r'\tfrac1{27}',r'\tfrac49',r'\tfrac29']), _pmfy(['-3','0','3','6'], [r'\tfrac29',r'\tfrac8{27}',r'\tfrac1{27}',r'\tfrac49'])], a=1,
 c=r"MGF of a sum of i.i.d. variables, expanded back to a PMF.", th=TH_MGF, h=r"\(M_Y=\big(\tfrac23e^{-\lambda}+\tfrac13e^{2\lambda}\big)^3\). Use \((a+b)^3\).",
 s=[(r"\(M_X=\tfrac23e^{-\lambda}+\tfrac13e^{2\lambda}\), so \(M_Y=M_X^3\).", r"Independent sum."), (r"\(\big(a+b\big)^3=a^3+3a^2b+3ab^2+b^3\) with \(a=\tfrac23e^{-\lambda}\), \(b=\tfrac13e^{2\lambda}\).", r"Binomial expansion."), (r"\(M_Y=\tfrac8{27}e^{-3\lambda}+\tfrac{4}{9}+\tfrac29e^{3\lambda}+\tfrac1{27}e^{6\lambda}\).", r"\(3a^2b=3\cdot\tfrac49\cdot\tfrac13=\tfrac49\) at exponent 0; \(3ab^2=3\cdot\tfrac23\cdot\tfrac19=\tfrac29\) at exponent \(3\lambda\)."), (r"So \(\Pr(Y=-3,0,3,6)=\tfrac8{27},\tfrac49,\tfrac29,\tfrac1{27}\).", r"Read off.")],
 w=r"Option B.", x=[r"Made-up uniform-looking numbers; they ignore the \(\tfrac23\) and \(\tfrac13\) weights.", None, r"Right numbers, wrong values: \(\tfrac1{27}\) belongs to \(Y=6\).", r"Scrambled."],
 tr=r"Forgetting the 3 in \(3a^2b\) and \(3ab^2\).",
 v=[(r"Two copies only", r"\(\tfrac49,\tfrac49,\tfrac19\) at \(-2,1,4\)."), (r"\(\mathbb{E}[Y]\)", r"\(3\mathbb{E}[X]=3\cdot0=0\)."), (r"\(\Pr(Y\gt0)\)", r"\(\tfrac29+\tfrac1{27}=\tfrac7{27}\).")],
 p=dict(t='num', q=r"Same \(X\). Find \(\Pr(X_1+X_2=1)\) (4 decimals).", a=2*(2/3)*(1/3), tol=0.001, e=r"Middle term \(2ab\): \(2\cdot\tfrac23\cdot\tfrac13=\tfrac49\approx0.4444\)."),
 r=[r"Sum: raise the MGF to the power \(n\).", r"Expand with binomial coefficients.", r"Read exponents as values."], k=r"**'Cube it, expand it, read it.'**")

# ---------------- Graded assignment ----------------
Q(src='GA', n=1, t='num', lesson='w8-clt', q=r"\(X_1,\dots,X_{50}\) are i.i.d. \(\operatorname{Poisson}(0.04)\) and \(Y=\sum_{i=1}^{50}X_i\). Use the CLT to find \(\Pr(Y\gt3)\), to two decimal places.", a=_ok(1-_F(1/2**0.5), 0.24, 2), tol=0.011, ans=r"\(0.24\)",
 note=r"The CLT answer (0.24) is what the key wants. The exact value is \(\Pr(\operatorname{Poisson}(2)\gt3)\approx0.143\): with a mean of only 2, the normal approximation is rough.",
 c=r"CLT for a sum of Poisson variables.", th=TH_CLT, h=r"\(\mathbb{E}[Y]=\operatorname{Var}(Y)=50\cdot0.04\).",
 s=[(r"\(\mathbb{E}[Y]=2\), \(\operatorname{Var}(Y)=2\).", r"Poisson mean = variance; sums add."), (r"\(z=\tfrac{3-2}{\sqrt2}\approx0.707\).", r"Standardise with the SD \(\sqrt2\)."), (r"\(1-F_Z(0.707)\approx0.24\).", r"'Greater than'.")],
 w=r"\(0.24\).", x=[(r"\(0.76\)", r"\(F_Z(0.707)\), the 'at most 3' side"), (r"\(0.31\)", r"\(1-F_Z(0.5)\), dividing by the variance 2 instead of the SD")],
 tr=r"Dividing by the variance instead of the SD.",
 v=[(r"\(\Pr(Y\le1)\)", r"\(F_Z(-0.707)\approx0.24\)."), (r"500 variables", r"Mean = variance 20: \(\Pr(Y\gt25)\approx1-F_Z(1.118)\approx0.13\)."), (r"Exact answer", r"\(Y\sim\operatorname{Poisson}(2)\): \(1-e^{-2}(1+2+2+\tfrac43)\approx0.143\).")],
 p=dict(t='num', q=r"\(X_i\) i.i.d. \(\operatorname{Poisson}(0.5)\), \(n=50\). Use the CLT for \(\Pr(\sum X_i\gt30)\) (4 decimals).", a=1-_F(5/25**0.5), tol=0.002, e=r"Mean 25, SD 5, \(z=1\): \(1-F_Z(1)\approx0.1587\)."),
 r=[r"Poisson sums: mean = variance = \(nm\).", r"SD \(\sqrt{nm}\).", r"Small mean: the CLT is rough."], k=r"**'Poisson: one number for both.'**")

Q(src='GA', n=2, lesson='w8-mgf', q=r"The MGF of \(X\) is \(M_X(\lambda)=\tfrac14e^{-2\lambda}+\tfrac1{40}+\tfrac3{10}e^{-\lambda}+\tfrac3{40}e^{2\lambda}+\tfrac7{20}e^{\lambda}\). Find the distribution of \(X\).",
 o=[_pmf(['-2','-1','0','1','2'], [r'\tfrac14',r'\tfrac3{40}',r'\tfrac3{10}',r'\tfrac1{40}',r'\tfrac7{20}']), _pmf(['-2','-1','0','1','2'], [r'\tfrac14',r'\tfrac1{40}',r'\tfrac3{10}',r'\tfrac3{40}',r'\tfrac7{20}']), _pmf(['-2','-1','0','1','2'], [r'\tfrac14',r'\tfrac3{10}',r'\tfrac1{40}',r'\tfrac7{20}',r'\tfrac3{40}']), _pmf(['-2','-1','0','1','2'], [r'\tfrac14',r'\tfrac3{40}',r'\tfrac1{40}',r'\tfrac7{20}',r'\tfrac3{10}'])], a=2,
 c=r"Reading a PMF from a scrambled MGF.", th=TH_MGF, h=r"List the exponents: \(-2,0,-1,2,1\).",
 s=[(r"\(e^{-2\lambda}\to\tfrac14\); constant \(\to\Pr(X=0)=\tfrac1{40}\).", r"Constant is \(e^{0\lambda}\)."), (r"\(e^{-\lambda}\to\tfrac3{10}\), \(e^{\lambda}\to\tfrac7{20}\), \(e^{2\lambda}\to\tfrac3{40}\).", r"Match by exponent."), (r"Check the sum: \(\tfrac{10+12+1+14+3}{40}=1\) ✓.", r"A valid PMF.")],
 w=r"Option C.", x=[r"Copies the coefficients in written order.", r"Swaps several entries.", None, r"Puts \(\tfrac3{40}\) on \(-1\) and \(\tfrac3{10}\) on 2."],
 tr=r"The terms are deliberately out of order.",
 v=[(r"Find \(\mathbb{E}[X]\)", r"\(-\tfrac12-\tfrac3{10}+\tfrac7{20}+\tfrac3{20}=-0.3\)."), (r"Find \(\Pr(X\gt0)\)", r"\(\tfrac7{20}+\tfrac3{40}=\tfrac{17}{40}\)."), (r"MGF of \(X+1\)", r"Multiply by \(e^{\lambda}\): every exponent goes up by 1.")],
 p=dict(t='num', q=r"Same MGF. Find \(\Pr(X\lt0)\).", a=1/4+3/10, tol=0.002, e=r"\(\tfrac14+\tfrac3{10}=0.55\)."),
 r=[r"Sort the terms by exponent.", r"Constant term at 0.", r"Check the sum is 1."], k=r"**'Sort by exponent first.'**")

Q(src='GA', n=3, t='num', lesson='w8-clt', q=r"A fair coin is tossed 1000 times. Use the CLT to compute the probability that heads appears at most 520 times, to three decimal places.", a=0.896, tol=0.003, ans=r"\(0.896\) (unrounded \(z\): 0.897)",
 note=r"The key rounds \(z\) to 1.26 and reads 0.896 from the table. With \(z=1.2649\) the value is 0.897. Either should be inside the accepted range.",
 c=r"CLT for the number of heads.", th=TH_CLT, h=r"Mean 500, SD \(\sqrt{250}=5\sqrt{10}\).",
 s=[(r"One toss: \(\mu=\tfrac12\), \(\sigma^2=\tfrac14\).", r"Bernoulli(\(\tfrac12\))."), (r"Sum: mean 500, SD \(\sqrt{250}\approx15.81\).", r"\(\sigma\sqrt n=\tfrac12\sqrt{1000}\)."), (r"\(z=\tfrac{20}{15.81}\approx1.265\).", r"Standardise."), (r"\(F_Z(1.26)\approx0.896\).", r"Table value.")],
 w=r"About 0.896 to 0.897.", x=[(r"\(0.104\)", r"the 'more than 520' side"), (r"\(0.5\)", r"forgetting to standardise")],
 tr=r"Using SD 250 (the variance) gives \(z=0.08\) and a wrong answer near 0.53.",
 v=[(r"At most 540 heads", r"\(z\approx2.53\): about 0.994."), (r"At least 520 heads", r"About 0.104."), (r"Between 480 and 520", r"\(2F_Z(1.265)-1\approx0.794\).")],
 p=dict(t='num', q=r"A fair coin is tossed 400 times. Use the CLT for \(\Pr(\text{at most 210 heads})\) (4 decimals).", a=_F(10/10), tol=0.002, e=r"Mean 200, SD 10, \(z=1\): \(\approx0.8413\)."),
 r=[r"Bernoulli \(\sigma^2=\tfrac14\).", r"Sum SD \(\tfrac12\sqrt n\).", r"'At most' is \(F_Z(z)\)."], k=r"**'Half root n for a fair coin.'**")

Q(src='GA', n=4, t='num', lesson='w8-gamma', q=r"\(X_1,\dots,X_{500}\) are i.i.d. \(\operatorname{Normal}(0,1)\). Use the CLT to evaluate \(\Pr(X_1^2+\cdots+X_{500}^2\gt550)\), to two decimal places. Hint: the sum is \(\operatorname{Gamma}(250,0.5)\).", a=_ok(1-_F(50/1000**0.5), 0.06, 2), tol=0.011, ans=r"\(0.06\)",
 note=r"One line of the official working writes \(Y-550\) where it means \(Y-500\). The final answer 0.06 is correct (the exact chi-square value is also about 0.06).",
 c=r"Chi-square as a gamma, then the CLT.", th=TH_GAM, h=r"Each \(X_i^2\) has mean 1 and variance 2.",
 s=[(r"\(X_i^2\sim\operatorname{Gamma}(\tfrac12,\tfrac12)\): mean 1, variance 2.", r"\(\tfrac{\alpha}{\beta}=1\), \(\tfrac{\alpha}{\beta^2}=2\)."), (r"Sum: mean 500, variance 1000, SD \(10\sqrt{10}\approx31.62\).", r"Independent sum."), (r"\(z=\tfrac{50}{31.62}\approx1.58\).", r"Standardise."), (r"\(1-F_Z(1.58)\approx0.06\).", r"Upper tail.")],
 w=r"\(0.06\).", x=[(r"\(0.94\)", r"the lower tail"), (r"\(0.01\)", r"using variance 500 (forgetting \(\operatorname{Var}(X_i^2)=2\)) gives \(z=2.24\)")],
 tr=r"Thinking \(\operatorname{Var}(X_i^2)=1\). It is 2.",
 v=[(r"Threshold 520", r"\(z\approx0.632\): about 0.26."), (r"200 normals, threshold 220", r"Mean 200, SD 20, \(z=1\): about 0.16."), (r"Ask for the exact distribution", r"\(\chi^2_{500}=\operatorname{Gamma}(250,\tfrac12)\).")],
 p=dict(t='num', q=r"\(X_1,\dots,X_{200}\) i.i.d. \(\operatorname{Normal}(0,1)\). Use the CLT for \(\Pr(\sum X_i^2\gt220)\) (4 decimals).", a=1-_F(20/400**0.5), tol=0.002, e=r"Mean 200, SD 20, \(z=1\): \(\approx0.1587\)."),
 r=[r"\(Z^2\): mean 1, variance 2.", r"\(\chi^2_n\): mean \(n\), variance \(2n\).", r"Then the CLT."], k=r"**'Chi-square n: mean n, variance 2n.'**")

Q(src='GA', n=5, lesson='w8-mean', q=r"\(X\sim\operatorname{Gamma}(2n,1)\). Use the weak law of large numbers to find \(n\) such that \(\Pr\big(\big\lvert\tfrac{X}{2n}-1\big\rvert\gt0.01\big)\lt0.01\). (Hints: \(\operatorname{Gamma}(\alpha,\beta)\) has mean \(\tfrac\alpha\beta\) and variance \(\tfrac{\alpha}{\beta^2}\); a sum of \(n\) independent \(\operatorname{Gamma}(\alpha,\beta)\) is \(\operatorname{Gamma}(n\alpha,\beta)\).)", o=[r"505000", r"470000", r"498000", r"482000"], a=0,
 c=r"Chebyshev (WLLN) sample size, with a gamma written as a sum.", th=TH_MEAN, h=r"Write \(X\) as a sum of \(2n\) pieces \(\operatorname{Gamma}(1,1)\), each with mean 1 and variance 1.",
 s=[(r"\(X=X_1+\cdots+X_{2n}\) with \(X_i\sim\operatorname{Exp}(1)\): \(\mu=\sigma^2=1\).", r"Shapes add."), (r"\(\tfrac{X}{2n}\) is a sample mean of \(2n\) pieces: variance \(\tfrac1{2n}\).", r"\(\tfrac{\sigma^2}{\text{count}}\)."), (r"Chebyshev: \(\Pr(\cdot)\le\tfrac{1}{2n(0.01)^2}\lt0.01\Rightarrow2n\gt10^6\Rightarrow n\gt500000\).", r"Bound below the target."), (r"Only 505000 exceeds 500000.", r"Pick the option that works.")],
 w=r"505000 (any \(n\gt500000\) works; it is the only option that does).", x=[None, r"Below 500000.", r"Below 500000.", r"Below 500000."],
 tr=r"Using \(n\) pieces instead of \(2n\), which would give \(n\gt10^6\) and no matching option.",
 v=[(r"Use the CLT instead", r"\(n\gt33282\) (next question)."), (r"Tolerance 0.02", r"\(2n\gt\tfrac{1}{0.01\cdot0.0004}\): \(n\gt125000\)."), (r"Failure probability 0.05", r"\(2n\gt\tfrac{1}{0.05\cdot0.0001}\): \(n\gt100000\).")],
 p=dict(t='num', q=r"\(\sigma^2=4\), \(\delta=0.1\), \(\alpha=0.02\). Smallest \(n\) by Chebyshev?", a=_ceil(_sp.Rational(4)/(_sp.Rational(2,100)*_sp.Rational(1,100))), e=r"\(\tfrac{4}{0.02\cdot0.01}=20000\)."),
 r=[r"Write the gamma as a sum.", r"Chebyshev: \(\tfrac{\sigma^2}{m\delta^2}\le\alpha\).", r"Solve and pick the option above."], k=r"**'Chebyshev is cautious: big n.'**")

Q(src='GA', n=6, lesson='w8-mean', q=r"Same \(X\sim\operatorname{Gamma}(2n,1)\). Use the CLT to find \(n\) such that \(\Pr\big(\big\lvert\tfrac{X}{2n}-1\big\rvert\gt0.01\big)\lt0.01\). (Use \(F_Z(2.58)=0.995\), \(F_Z(1.96)=0.975\) if needed.)", o=[r"34570", r"33500", r"32500", r"30000"], a=1,
 note=r"The working gives \(n\gt33282\). Both 34570 and 33500 satisfy that, and the key does not name a letter. This site marks 33500, the smallest listed value that works. If your portal marks 34570, the method is the same.",
 c=r"CLT sample size (compare with Chebyshev).", th=TH_MEAN, h=r"\(\Pr(\lvert Z\rvert\gt0.01\sqrt{2n})\lt0.01\) needs \(0.01\sqrt{2n}\gt2.58\).",
 s=[(r"\(\tfrac{X-2n}{\sqrt{2n}}\approx Z\).", r"Mean \(2n\), variance \(2n\)."), (r"Event: \(\lvert Z\rvert\gt0.01\sqrt{2n}\). Two tails below 0.01 means \(F_Z(0.01\sqrt{2n})\gt0.995\).", r"Each tail below 0.005."), (r"\(0.01\sqrt{2n}\gt2.58\Rightarrow2n\gt66564\Rightarrow n\gt33282\).", r"Square."), (r"33500 is the smallest option above 33282.", r"34570 also works.")],
 w=r"33500 (34570 also satisfies the condition).", x=[r"Also satisfies \(n\gt33282\), but it is not the smallest listed value that works.", None, r"Below 33282.", r"Below 33282."],
 tr=r"Using 1.96 (a 95% target) for a 1% failure probability. That gives \(n\gt19208\).",
 v=[(r"Failure probability 0.05", r"\(0.01\sqrt{2n}\gt1.96\): \(n\gt19208\)."), (r"Compare with Chebyshev", r"500000: about 15 times more."), (r"Tolerance 0.02", r"\(n\gt8320.5\), so 8321.")],
 p=dict(t='num', q=r"\(\sigma=1\), \(\delta=0.05\), 95% two-sided. Smallest \(n\) by the CLT (use 1.96)?", a=_ceil((1.96/0.05)**2), e=r"\((39.2)^2=1536.64\), so 1537."),
 r=[r"Two tails: each \(\tfrac\alpha2\).", r"\(z\sqrt{\cdot}\) condition, then square.", r"CLT needs far fewer than Chebyshev."], k=r"**'99% two-sided means 2.58.'**")

Q(src='GA', n=7, lesson='w8-clt', q=r"Bulb lifetimes (hours) are \(\operatorname{Exp}(0.05)\). 100 bulbs \(L_1,\dots,L_{100}\) are used one after another: when \(L_i\) fails, \(L_{i+1}\) starts. \(T\) is the total operating time. Using the CLT, the probability that \(T\) exceeds 2500 hours is", o=[r"\(F_Z(1.5)\)", r"\(1-F_Z(1.5)\)", r"\(F_Z(2.5)\)", r"\(1-F_Z(2.5)\)"], a=3,
 c=r"CLT for a sum of exponential lifetimes (a gamma).", th=TH_CLT, h=r"One bulb: mean 20, SD 20.",
 s=[(r"\(T=L_1+\cdots+L_{100}\sim\operatorname{Gamma}(100,0.05)\).", r"Sum of exponentials."), (r"Mean \(100\cdot20=2000\); SD \(20\sqrt{100}=200\).", r"\(\mu=\sigma=\tfrac1{0.05}\)."), (r"\(z=\tfrac{2500-2000}{200}=2.5\).", r"Standardise."), (r"\(\Pr(T\gt2500)\approx1-F_Z(2.5)\).", r"Upper tail.")],
 w=r"\(1-F_Z(2.5)\approx0.0062\).", x=[r"Wrong \(z\) and wrong side.", r"Wrong \(z\): 1.5 would need SD \(\tfrac{1000}{3}\).", r"Right \(z\), wrong side.", None],
 tr=r"Using the variance \(400\) of one bulb times 100 as the SD.",
 v=[(r"Exceeds 1800 hours", r"\(z=-1\): \(1-F_Z(-1)=F_Z(1)\)."), (r"Rate 0.1", r"Mean 1000, SD 100."), (r"Exact gamma", r"\(\Pr(\operatorname{Gamma}(100,0.05)\gt2500)\approx0.0094\).")],
 p=dict(t='num', q=r"64 bulbs, each \(\operatorname{Exp}(0.1)\), used one after another. Use the CLT for \(\Pr(T\gt720)\) (4 decimals).", a=1-_F((720-640)/80), tol=0.002, e=r"Mean 640, SD \(10\cdot8=80\), \(z=1\): \(\approx0.1587\)."),
 r=[r"Back-to-back lifetimes add.", r"Exponential: mean = SD.", r"Sum SD \(\sigma\sqrt n\)."], k=r"**'Exponential: mean equals SD.'**")

Q(src='GA', n=8, lesson='w8-mean', q=r"Vehicle speeds are normal with mean 36 mph and SD 2 mph. Find the probability that the mean speed \(\overline{X}\) of 20 randomly selected vehicles is between 35 and 38 mph.", o=[r"\(F_Z(\sqrt5)-F_Z(-\sqrt5)\)", r"\(F_Z(\sqrt{20})-F_Z(-\sqrt{20})\)", r"\(F_Z(\sqrt{38})-F_Z(-\sqrt{35})\)", r"\(F_Z(\sqrt{20})-F_Z(-\sqrt5)\)"], a=3,
 c=r"Sample mean of normal data over an asymmetric interval.", th=TH_MEAN, h=r"SD of the mean is \(\tfrac{2}{\sqrt{20}}\).",
 s=[(r"\(\overline{X}\sim\operatorname{Normal}(36,\tfrac{4}{20})\).", r"Variance \(\tfrac{\sigma^2}{n}\)."), (r"Upper: \(\tfrac{2}{2/\sqrt{20}}=\sqrt{20}\).", r"Standardise 38."), (r"Lower: \(\tfrac{-1}{2/\sqrt{20}}=-\tfrac{\sqrt{20}}{2}=-\sqrt5\).", r"Standardise 35."), (r"Answer \(F_Z(\sqrt{20})-F_Z(-\sqrt5)\approx0.987\).", r"CDF difference.")],
 w=r"Option D.", x=[r"Uses \(-\sqrt5\) for both ends.", r"Uses \(\sqrt{20}\) for both ends.", r"Puts raw speeds under the root.", None],
 tr=r"Assuming the interval is symmetric about 36. It is 1 below and 2 above.",
 v=[(r"Between 35 and 37", r"\(F_Z(\sqrt5)-F_Z(-\sqrt5)\)."), (r"Above 37", r"\(1-F_Z(\sqrt5)\)."), (r"5 vehicles", r"SD of mean \(\tfrac{2}{\sqrt5}\): \(F_Z(\sqrt5)-F_Z(-\tfrac{\sqrt5}{2})\).")],
 p=dict(t='num', q=r"Same speeds, 16 vehicles. \(\Pr(35\lt\overline{X}\lt37)\) (4 decimals)?", a=_F(2)-_F(-2), tol=0.002, e=r"SD 0.5, \(z=\pm2\): \(\approx0.9545\)."),
 r=[r"SD of the mean \(\tfrac{\sigma}{\sqrt n}\).", r"Standardise each end separately.", r"Asymmetric intervals give different \(z\)."], k=r"**'Each end gets its own z.'**")

Q(src='GA', n=9, t='num', lesson='w8-mean', q=r"Delivery time is exponential with mean 30 minutes. A company delivers \(n\) packages a day. What is the minimum \(n\) so that the probability that the average delivery time \(\overline{T}\) lies between 28 and 32 minutes is at least 0.95? Use the CLT.", a=float(_ceil((1.96*15)**2)), ans=r"\(865\)",
 note=r"The official working writes \(\Pr(28\lt\overline{T}\lt30)\) once; it means 32. The answer 865 is right.",
 c=r"CLT sample size for an exponential mean.", th=TH_MEAN, h=r"Exponential: \(\sigma=\mu=30\). Here \(\delta=2\).",
 s=[(r"\(\mu=\sigma=30\).", r"Exponential mean equals SD."), (r"Need \(\tfrac{2\sqrt n}{30}=\tfrac{\sqrt n}{15}\ge1.96\).", r"95% two-sided."), (r"\(n\ge(1.96\cdot15)^2=864.36\).", r"Square."), (r"Minimum \(n=865\).", r"Round up.")],
 w=r"865.", x=[(r"864", r"rounded down"), (r"\(29.4\)", r"forgot to square"), (r"\(609\)", r"used the one-tail value 1.645 instead of 1.96")],
 tr=r"Rounding 864.36 down to 864.",
 v=[(r"Between 29 and 31", r"\((1.96\cdot30)^2=3457.44\), so 3458."), (r"99%", r"\((2.58\cdot15)^2=1497.69\), so 1498."), (r"Mean 20 minutes, \(\pm2\)", r"\((1.96\cdot10)^2=384.16\), so 385.")],
 p=dict(t='num', q=r"Exponential with mean 10, interval \(\pm1\), 95% (use 1.96). Minimum \(n\)?", a=_ceil((1.96*10)**2), e=r"\(19.6^2=384.16\), so 385."),
 r=[r"Exponential: \(\sigma=\mu\).", r"\(n\ge\big(\tfrac{z\sigma}{\delta}\big)^2\).", r"Round up."], k=r"**'Square it, then round up.'**")

Q(src='GA', n=10, t='msq', lesson='w8-mgf', q=r"Two fair dice are rolled; \(Y\) is the sum of the numbers shown. Determine the MGF of \(Y-\mathbb{E}[Y]\). Select all correct options.",
 o=[r"\(e^{-3.5\lambda}\cdot\tfrac16\big(e^{\lambda}+e^{2\lambda}+e^{3\lambda}+e^{4\lambda}+e^{5\lambda}+e^{6\lambda}\big)\)", r"\(\tfrac16\big(e^{\lambda}+e^{2\lambda}+e^{3\lambda}+e^{4\lambda}+e^{5\lambda}+e^{6\lambda}\big)\)", r"\(\Big[e^{-3.5\lambda}\cdot\tfrac16\big(e^{\lambda}+e^{2\lambda}+e^{3\lambda}+e^{4\lambda}+e^{5\lambda}+e^{6\lambda}\big)\Big]^2\)", r"\(e^{-7\lambda}\cdot\tfrac1{36}\big(e^{-5\lambda}+2e^{-4\lambda}+3e^{-3\lambda}+4e^{-2\lambda}+5e^{-\lambda}+6+5e^{\lambda}+4e^{2\lambda}+3e^{3\lambda}+2e^{4\lambda}+e^{5\lambda}\big)\)"], a=[2],
 note=r"The key marks (c) and (d). As printed, (d) has an extra \(e^{-7\lambda}\) in front of terms that are already centred, so it is really the MGF of \(Y-14\). Only (c) is correct as printed. If your portal shows (d) without the \(e^{-7\lambda}\) factor, or with exponents \(2\lambda\) to \(12\lambda\) inside, then (d) is correct too. The question uses \(t\); this site writes \(\lambda\).",
 c=r"MGF of a centred sum: shift and multiply.", th=TH_MGF, h=r"\(M_{Y-7}(\lambda)=e^{-7\lambda}M_X(\lambda)^2\).",
 s=[(r"One die: \(M_X=\tfrac16\sum_{k=1}^6e^{k\lambda}\); \(\mathbb{E}[X]=3.5\).", r"Uniform on 1 to 6."), (r"Centred die: \(M_{X-3.5}=e^{-3.5\lambda}M_X\).", r"Shift rule."), (r"\(Y-7=(X_1-3.5)+(X_2-3.5)\), so \(M_{Y-7}=\big[e^{-3.5\lambda}M_X\big]^2\): option C.", r"Independent sum."), (r"Expanding gives \(\tfrac1{36}\big(e^{-5\lambda}+2e^{-4\lambda}+\cdots+e^{5\lambda}\big)\), with no extra factor. Option D adds \(e^{-7\lambda}\) again.", r"The centred PMF runs from \(-5\) to 5.")],
 w=r"C is correct (the key also accepts D; see the note).", x=[r"MGF of one centred die, not of the sum.", r"MGF of one uncentred die.", None, r"As printed it shifts twice: exponents from \(-12\lambda\) to \(-2\lambda\)."],
 tr=r"Centring twice, or centring with 3.5 instead of 7 for the sum.",
 v=[(r"MGF of \(Y\) itself", r"\(M_X(\lambda)^2=\tfrac1{36}\big(e^{2\lambda}+2e^{3\lambda}+\cdots+e^{12\lambda}\big)\)."), (r"Three dice, centred", r"\(\big[e^{-3.5\lambda}M_X\big]^3\)."), (r"Find \(\operatorname{Var}(Y)\) from the MGF", r"Second derivative at 0 of the centred MGF: \(\tfrac{35}{6}\).")],
 p=dict(q=r"\(X\) is uniform on \(\{1,2\}\). The MGF of \(X_1+X_2-3\) is", o=[r"\(\tfrac14e^{-\lambda}+\tfrac12+\tfrac14e^{\lambda}\)", r"\(\tfrac14e^{2\lambda}+\tfrac12e^{3\lambda}+\tfrac14e^{4\lambda}\)", r"\(\tfrac12e^{-\lambda}+\tfrac12e^{\lambda}\)", r"\(e^{-3\lambda}\big(\tfrac14e^{-\lambda}+\tfrac12+\tfrac14e^{\lambda}\big)\)"], a=0, e=r"The sum is 2, 3, 4 with \(\tfrac14,\tfrac12,\tfrac14\); subtract 3 to get \(-1,0,1\). Option [[D]] shifts twice."),
 r=[r"Centre with \(e^{-\mu\lambda}\).", r"Sum: multiply MGFs.", r"Shift once only."], k=r"**'Shift once, multiply twice.'**")

# ---------------- Graded assignment: extra (new-term) set ----------------
Q(src='GA+', n='1(i)', lesson='w8-clt', q=r"20% of patients have side effects from a medication. 400 patients are chosen at random. \(X\) is the number of patients who do **not** have side effects. Which is true?", o=[r"\(X\sim\operatorname{Binomial}(400,0.20)\)", r"\(X\sim\operatorname{Binomial}(400,0.80)\)", r"\(X\sim\operatorname{Binomial}(400,0.5)\)", r"\(X\sim\operatorname{Binomial}(400,0.02)\)"], a=1,
 c=r"A count of successes is a sum of Bernoulli indicators: binomial.", th=TH_CLT, h=r"What is the probability that one patient has **no** side effects?",
 s=[(r"\(X_i=1\) if patient \(i\) has no side effects: \(\Pr(X_i=1)=0.8\).", r"Complement of 20%."), (r"\(X=X_1+\cdots+X_{400}\sim\operatorname{Binomial}(400,0.8)\).", r"Sum of i.i.d. Bernoulli.")],
 w=r"\(\operatorname{Binomial}(400,0.80)\).", x=[r"Counts patients **with** side effects.", None, r"No reason for 0.5.", r"Misreads 20% as 0.02."],
 tr=r"The word 'not'.",
 v=[(r"Count with side effects", r"\(\operatorname{Binomial}(400,0.2)\)."), (r"Mean of \(X\)", r"320."), (r"SD of \(X\)", r"\(\sqrt{400\cdot0.8\cdot0.2}=8\).")],
 p=dict(t='num', q=r"Same setting. Find \(\operatorname{Var}(X)\).", a=400*0.8*0.2, e=r"\(400\cdot0.8\cdot0.2=64\)."),
 r=[r"Define the indicator carefully.", r"Sum of indicators is binomial.", r"Read 'not' twice."], k=r"**'Count what the question counts.'**")

Q(src='GA+', n='1(ii)', t='num', lesson='w8-clt', q=r"Same trial. If more than 80 patients have side effects, the trial is suspended. Using the CLT, find the approximate probability that the trial is suspended, to one decimal place.", a=0.5, tol=0.051, ans=r"\(0.5\)",
 note=r"The key's 0.5 uses no continuity correction. The exact binomial value is about 0.470.",
 c=r"CLT for a binomial count at its mean.", th=TH_CLT, h=r"The expected number with side effects is \(400\cdot0.2\).",
 s=[(r"\(Y\sim\operatorname{Binomial}(400,0.2)\): mean 80, SD 8.", r"\(np\) and \(\sqrt{np(1-p)}\)."), (r"\(z=\tfrac{80-80}{8}=0\).", r"Standardise."), (r"\(\Pr(Z\gt0)=0.5\).", r"Symmetry.")],
 w=r"\(0.5\).", x=[(r"\(0.0\)", r"thinking 'more than the mean' is impossible"), (r"\(0.2\)", r"confusing the probability per patient with the answer")],
 tr=r"Overthinking: the threshold is exactly the mean.",
 v=[(r"More than 96", r"\(z=2\): about 0.02."), (r"Fewer than 72", r"\(z=-1\): about 0.16."), (r"Between 72 and 88", r"\(2F_Z(1)-1\approx0.68\).")],
 p=dict(t='num', q=r"Same trial. Use the CLT for \(\Pr(\text{more than 92 with side effects})\) (4 decimals).", a=1-_F(12/8), tol=0.002, e=r"\(z=1.5\): \(\approx0.0668\)."),
 r=[r"Mean \(np\), SD \(\sqrt{np(1-p)}\).", r"Threshold at the mean gives 0.5.", r"No continuity correction."], k=r"**'At the mean, it is a coin flip.'**")

Q(src='GA+', n=2, lesson='w8-mgf', q=r"The MGF of \(X\) is \(M_X(\lambda)=e^{8\lambda^2}\). \(X_1,X_2,X_3,X_4\) are i.i.d. copies of \(X\) and \(Y=2X_1-X_2+3X_3+X_4\). Which is true?", o=[r"\(Y\sim\operatorname{Normal}(0,112)\)", r"\(Y\sim\operatorname{Normal}(0,16)\)", r"\(Y\sim\operatorname{Normal}(0,80)\)", r"\(Y\sim\operatorname{Normal}(0,240)\)"], a=3,
 c=r"Identify a normal from its MGF, then a linear combination of normals.", th=TH_MGF, h=r"\(e^{\sigma^2\lambda^2/2}=e^{8\lambda^2}\) gives \(\sigma^2=16\).",
 s=[(r"\(\tfrac{\sigma^2}{2}=8\Rightarrow X\sim\operatorname{Normal}(0,16)\).", r"Match the normal MGF."), (r"\(\mathbb{E}[Y]=0\).", r"All means are 0."), (r"\(\operatorname{Var}(Y)=(4+1+9+1)\cdot16=240\).", r"Square each coefficient."), (r"\(Y\sim\operatorname{Normal}(0,240)\).", r"Linear combinations of normals are normal.")],
 w=r"\(\operatorname{Normal}(0,240)\).", x=[r"\(112=7\cdot16\): adds the sizes of the coefficients \(2+1+3+1\) instead of their squares.", r"Ignores the coefficients: that is just \(\operatorname{Var}(X)\).", r"\(80=5\cdot16\): adds the signed coefficients \(2-1+3+1\).", None],
 tr=r"Reading \(\sigma^2=8\) from \(e^{8\lambda^2}\), which gives 120.",
 v=[(r"\(M_X=e^{2\lambda^2}\)", r"\(\sigma^2=4\): \(\operatorname{Var}(Y)=60\)."), (r"\(Y=X_1-X_2\)", r"\(\operatorname{Normal}(0,32)\)."), (r"\(M_X=e^{\lambda+8\lambda^2}\)", r"Mean 1, so \(\mathbb{E}[Y]=2-1+3+1=5\).")],
 p=dict(t='num', q=r"\(M_X(\lambda)=e^{2\lambda^2}\), i.i.d. copies, \(Y=X_1+2X_2-2X_3\). Find \(\operatorname{Var}(Y)\).", a=(1+4+4)*4, e=r"\(\sigma^2=4\); \((1+4+4)\cdot4=36\)."),
 r=[r"\(e^{c\lambda^2}\) means \(\sigma^2=2c\).", r"Variance \(\sum a_i^2\sigma^2\).", r"Signs do not reduce variance."], k=r"**'Double the exponent's number to get the variance.'**")

Q(src='GA+', n=3, t='num', lesson='w8-clt', q=r"Online orders at a bookstore follow a Poisson distribution with mean 20 per hour. The store is open 10 hours a day. Using the CLT, estimate the probability that the number of orders in 10 hours is between 180 and 220, to two decimal places. (Hint: \(F_Z(0.1)=0.5398\), \(F_Z(1.41)=0.92\).)", a=_ok(2*_F(20/200**0.5)-1, 0.84, 2), tol=0.021, ans=r"\(0.84\)",
 c=r"CLT for a Poisson total.", th=TH_CLT, h=r"10 hours: mean 200, variance 200.",
 s=[(r"Total \(\sim\operatorname{Poisson}(200)\): mean 200, SD \(\sqrt{200}\approx14.14\).", r"Poisson means add over hours."), (r"\(z=\pm\tfrac{20}{14.14}\approx\pm1.41\).", r"Standardise both ends."), (r"\(F_Z(1.41)-F_Z(-1.41)=0.92-0.08=0.84\).", r"Symmetry.")],
 w=r"\(0.84\).", x=[(r"\(0.92\)", r"only the upper end"), (r"\(0.08\)", r"\(F_Z(-1.41)\) alone"), (r"\(0.0797\)", r"using the variance 200 as the SD: \(z=0.1\) and \(2F_Z(0.1)-1\)")],
 tr=r"The hint \(F_Z(0.1)\) is a distractor: it is what you get if you divide 20 by 200.",
 v=[(r"Between 190 and 210", r"\(z=\pm0.707\): about 0.52."), (r"More than 230", r"\(z\approx2.12\): about 0.017."), (r"8-hour day", r"Mean 160, SD \(\sqrt{160}\).")],
 p=dict(t='num', q=r"Orders are \(\operatorname{Poisson}(25)\) per hour, 4 hours. Use the CLT for \(\Pr(90\lt S\lt110)\) (4 decimals).", a=2*_F(10/10)-1, tol=0.002, e=r"Mean 100, SD 10, \(z=\pm1\): \(\approx0.6827\)."),
 r=[r"Poisson over time: means add.", r"SD is \(\sqrt{\text{mean}}\).", r"Watch out for distractor hints."], k=r"**'Poisson SD is root of the mean.'**")

Q(src='GA+', n='4(i)', lesson='w8-mgf', q=r"\(X_1,X_2\) are i.i.d. with \(\Pr(X=1)=\tfrac13\), \(\Pr(X=2)=\tfrac12\), \(\Pr(X=3)=\tfrac16\). \(Z=X_1+X_2\). What is the MGF of \(Z\)?",
 o=[r"\(\tfrac{e^{\lambda}}{3}+\tfrac{e^{2\lambda}}{2}+\tfrac{e^{3\lambda}}{6}\)", r"\(2\Big(\tfrac{e^{\lambda}}{3}+\tfrac{e^{2\lambda}}{2}+\tfrac{e^{3\lambda}}{6}\Big)\)", r"\(\tfrac{e^{2\lambda}}{9}+\tfrac{e^{3\lambda}}{6}+\tfrac{11e^{4\lambda}}{36}+\tfrac{e^{5\lambda}}{12}+\tfrac{e^{6\lambda}}{36}\)", r"\(\tfrac{e^{2\lambda}}{9}+\tfrac{e^{3\lambda}}{3}+\tfrac{13e^{4\lambda}}{36}+\tfrac{e^{5\lambda}}{6}+\tfrac{e^{6\lambda}}{36}\)"], a=3,
 note=r"The question uses \(t\); this site writes \(\lambda\).",
 c=r"MGF of a sum of two i.i.d. variables, expanded.", th=TH_MGF, h=r"Square \(\tfrac{e^{\lambda}}{3}+\tfrac{e^{2\lambda}}{2}+\tfrac{e^{3\lambda}}{6}\).",
 s=[(r"\(M_Z=M_X^2\).", r"Independent sum."), (r"\(e^{4\lambda}\) collects \(\big(\tfrac12\big)^2+2\cdot\tfrac13\cdot\tfrac16=\tfrac14+\tfrac19=\tfrac{13}{36}\).", r"Pairs \((2,2)\), \((1,3)\), \((3,1)\)."), (r"Other terms: \(\tfrac19e^{2\lambda}\), \(2\cdot\tfrac13\cdot\tfrac12=\tfrac13\) at \(e^{3\lambda}\), \(2\cdot\tfrac12\cdot\tfrac16=\tfrac16\) at \(e^{5\lambda}\), \(\tfrac1{36}e^{6\lambda}\).", r"Each cross term appears twice."), (r"Check: \(\tfrac{4+12+13+6+1}{36}=1\) ✓.", r"Coefficients sum to 1.")],
 w=r"Option D.", x=[r"MGF of one \(X\).", r"Adds the MGFs instead of multiplying; also \(M(0)=2\), impossible.", r"Close, but the coefficients do not sum to 1.", None],
 tr=r"Adding MGFs (option B). Check \(M(0)=1\) to rule it out instantly.",
 v=[(r"Find \(\Pr(Z=4)\)", r"\(\tfrac{13}{36}\)."), (r"MGF of \(2X_1\)", r"\(\tfrac{e^{2\lambda}}{3}+\tfrac{e^{4\lambda}}{2}+\tfrac{e^{6\lambda}}{6}\)."), (r"Three copies", r"\(M_X^3\).")],
 p=dict(t='num', q=r"Same \(X\). Find \(\Pr(Z=5)\) (4 decimals).", a=2*(1/2)*(1/6), tol=0.001, e=r"\((2,3)\) and \((3,2)\): \(2\cdot\tfrac12\cdot\tfrac16=\tfrac16\approx0.1667\)."),
 r=[r"Multiply MGFs for sums.", r"Cross terms twice.", r"Check \(M(0)=1\)."], k=r"**'M of zero is one: the quickest check.'**")

Q(src='GA+', n='4(ii)', t='num', lesson='w8-mgf', q=r"Same \(X_1,X_2\) and \(Z=X_1+X_2\). Calculate \(\mathbb{E}[Z]\), to two decimal places.", a=_ok(2*(1/3+2/2+3/6), 3.67, 2), tol=0.03, ans=r"\(\tfrac{11}{3}\approx3.67\)",
 c=r"Linearity of expectation (or the first derivative of the MGF).", th=TH_MGF, h=r"\(\mathbb{E}[Z]=2\mathbb{E}[X]\).",
 s=[(r"\(\mathbb{E}[X]=1\cdot\tfrac13+2\cdot\tfrac12+3\cdot\tfrac16=\tfrac{11}{6}\).", r"Weighted average."), (r"\(\mathbb{E}[Z]=2\cdot\tfrac{11}6=\tfrac{11}3\approx3.67\).", r"Linearity."), (r"Check with the MGF: \(M_Z'(0)=\tfrac{2\cdot4+3\cdot12+4\cdot13+5\cdot6+6\cdot1}{36}=\tfrac{132}{36}=\tfrac{11}{3}\).", r"Differentiating \(c\,e^{a\lambda}\) at 0 gives \(ca\).")],
 w=r"\(3.67\).", x=[(r"\(1.83\)", r"\(\mathbb{E}[X]\), not \(\mathbb{E}[Z]\)"), (r"\(4\)", r"the most likely value, not the mean")],
 tr=r"Expanding the MGF when linearity is instant.",
 v=[(r"\(\operatorname{Var}(Z)\)", r"\(2\operatorname{Var}(X)=2\cdot\tfrac{17}{36}=\tfrac{17}{18}\)."), (r"\(\mathbb{E}[X_1-X_2]\)", r"0."), (r"\(\mathbb{E}[Z^2]\)", r"\(\tfrac{17}{18}+\tfrac{121}{9}\approx14.39\).")],
 p=dict(t='num', q=r"Same \(X\). Find \(\operatorname{Var}(Z)\) (4 decimals).", a=2*((1/3+4/2+9/6)-(11/6)**2), tol=0.001, e=r"\(\mathbb{E}[X^2]=\tfrac{23}{6}\), \(\operatorname{Var}(X)=\tfrac{23}6-\tfrac{121}{36}=\tfrac{17}{36}\); double it: \(\approx0.9444\)."),
 r=[r"Linearity first.", r"\(\mathbb{E}[Z]=2\mathbb{E}[X]\).", r"MGF derivative as a check."], k=r"**'Means add, always.'**")

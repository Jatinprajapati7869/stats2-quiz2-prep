import sympy as sp
from scipy.stats import norm
from w7q import QUESTIONS
from w7p import PRACTICE
R = sp.Rational
def f(v): return float(v)
WEEK = dict(num=7, short='Samples and the WLLN', title='Statistics from samples: sample mean, sample variance, sample proportion, linear combinations and the weak law of large numbers',
 blurb=r"""Week 7 is where probability meets data. You get \(n\) **iid samples** \(X_1,\dots,X_n\) from an unknown distribution and compute **statistics** from them: the **sample mean** \(\overline{X}\), the **sample variance** \(S^2\) and the **sample proportion** \(S(A)\). Each statistic is itself a random variable. The big results: \(\mathbb{E}[\overline{X}]=\mu\), \(\operatorname{Var}(\overline{X})=\tfrac{\sigma^2}{n}\), \(\mathbb{E}[S^2]=\sigma^2\), variances of **linear combinations** use **squared** weights, and Chebyshev applied to \(\overline{X}\) gives the **weak law of large numbers**: \(\Pr(\lvert\overline{X}-\mu\rvert\ge\delta)\le\tfrac{\sigma^2}{n\delta^2}\). Most graded questions are one of these formulas plus careful reading.""",
 cheat=[r"\(\mathbb{E}[\overline{X}]=\mu\), \(\operatorname{Var}(\overline{X})=\dfrac{\sigma^2}{n}\), \(\operatorname{SD}(\overline{X})=\dfrac{\sigma}{\sqrt n}\)",
  r"\(S^2=\dfrac{1}{n-1}\sum(X_i-\overline{X})^2\), \(\mathbb{E}[S^2]=\sigma^2\). If a question divides by \(n\) instead: \(\mathbb{E}=\dfrac{n-1}{n}\sigma^2\)",
  r"Empirical distribution: \(p(t)=\dfrac{\#(X_i=t)}{n}\); its mean is the sample mean",
  r"\(\mathbb{E}\big[\sum a_iX_i\big]=\sum a_i\mathbb{E}[X_i]\); independent or uncorrelated: \(\operatorname{Var}\big(\sum a_iX_i\big)=\sum a_i^2\operatorname{Var}(X_i)\)",
  r"Independent normals: \(\sum a_iX_i\sim\operatorname{Normal}\big(\sum a_i\mu_i,\ \sum a_i^2\sigma_i^2\big)\)",
  r"Sample proportion: \(\mathbb{E}[S(A)]=p\), \(\operatorname{Var}(S(A))=\dfrac{p(1-p)}{n}\) with \(p=\Pr(A)\)",
  r"WLLN: \(\Pr(\lvert\overline{X}-\mu\rvert\ge\delta)\le\dfrac{\sigma^2}{n\delta^2}\), \(\Pr(\lvert\overline{X}-\mu\rvert\lt\delta)\ge1-\dfrac{\sigma^2}{n\delta^2}\)",
  r"Minimum \(n\): \(n\ge\dfrac{\sigma^2}{\delta^2(1-\text{target})}\), then round <b>up</b> (strict \(\gt\) on an exact integer needs the next integer)"],
 formulas=[('Sample mean', r"$$\overline{X}=\frac{X_1+\cdots+X_n}{n},\qquad \mathbb{E}[\overline{X}]=\mu,\qquad \operatorname{Var}(\overline{X})=\frac{\sigma^2}{n}$$"),
  ('Sample variance', r"$$S^2=\frac{1}{n-1}\sum_{i=1}^n\big(X_i-\overline{X}\big)^2,\qquad \mathbb{E}[S^2]=\sigma^2$$"),
  ('Divide-by-n version', r"$$\mathbb{E}\Big[\frac1n\sum_{i=1}^n\big(X_i-\overline{X}\big)^2\Big]=\frac{n-1}{n}\,\sigma^2$$"),
  ('Empirical distribution', r"$$p(t)=\frac{\#(X_i=t)}{n}$$"),
  ('Linear combination', r"$$\mathbb{E}\Big[\sum_{i}a_iX_i\Big]=\sum_ia_i\mathbb{E}[X_i],\qquad \operatorname{Var}\Big(\sum_ia_iX_i\Big)=\sum_ia_i^2\operatorname{Var}(X_i)\ \ (\text{uncorrelated})$$"),
  ('Sample proportion', r"$$S(A)=\frac{\#\{i:\ A\text{ true for }X_i\}}{n},\qquad \mathbb{E}[S(A)]=p,\qquad \operatorname{Var}(S(A))=\frac{p(1-p)}{n}$$"),
  ('Weak law of large numbers', r"$$\Pr\big(\lvert\overline{X}-\mu\rvert\ge\delta\big)\le\frac{\sigma^2}{n\delta^2}\xrightarrow[n\to\infty]{}0$$"),
  ('Minimum sample size', r"$$1-\frac{\sigma^2}{n\delta^2}\ge c\iff n\ge\frac{\sigma^2}{\delta^2(1-c)}$$")],
 lastnight=[r"Write down \(\mu\) and \(\sigma^2\) of <b>one</b> sample first. Uniform \([a,b]\): \(\tfrac{a+b}{2}\), \(\tfrac{(b-a)^2}{12}\). \(\operatorname{Exp}(\lambda)\): \(\tfrac1\lambda\), \(\tfrac1{\lambda^2}\). Bernoulli: \(p\), \(p(1-p)\).",
  r"Variance of the sample mean divides by \(n\); the standard deviation divides by \(\sqrt n\).",
  r"Linear combinations: square every coefficient. Minus signs vanish. Never subtract variances.",
  r"Sample variance: check the denominator. \(n-1\) gives \(\sigma^2\); \(n\) gives \(\tfrac{n-1}{n}\sigma^2\).",
  r"Chebyshev questions: turn 'between \(a\) and \(b\)' into \(\lvert\overline{X}-\mu\rvert\lt\delta\). The bound uses \(\delta^2\) and \(n\).",
  r"Minimum \(n\): solve, then round <b>up</b>. If the inequality is strict and the answer is a whole number, take the next integer."],
 unclear=[r"GA Q1: the key says 160. With \(\gt0.90\) (strict) the Chebyshev bound at \(n=160\) equals exactly \(0.90\), so strictly the minimum is 161. Both are accepted here.",
  r"GA Q6 defines \(S^2\) with denominator \(n\) (not the course's \(n-1\)), so the answer is \(\tfrac{n-1}{n}\sigma^2=3.2\), not 4.",
  r"GA Q13(a): the key is A and C (the two Chebyshev statements). Strictly, because \(\overline{X}\) always lies in \([4,10]\), the event \(\lvert\overline{X}-7\rvert\ge5\) is impossible, so B and D are also true statements. Answer A and C as the portal expects.",
  r"GA Q13(b) says the mean lies in \([5,9]\) (closed) but the solution uses \(\lvert\overline{X}-7\rvert\lt2\). The answer 16 does not change; the portal range is 15 to 17.",
  r"GA Q14: the solution prints \(\operatorname{Var}(Z_2)=\tfrac{62}{9}\); the correct value is \((9+4+16)\cdot\tfrac29=\tfrac{58}{9}\). The order and the answer (c) do not change.",
  r"GA Q12(c): the options are rounded. The exact new variance is \(\tfrac{120\cdot110}{230^3}\approx0.001085\), shown as 0.00108.",
  r"GA Q9: \(n=618.75\) is rounded up to 619 so that the standard deviation is at most 0.02.",
  r"Transcripts 7.6 to 7.8 (central limit theorem, normal samples) match the week 8 slides, so they are taught in week 8."],
 gloss=[(r"iid samples", r"Independent and identically distributed: \(X_1,\dots,X_n\) all have the same distribution as \(X\) and do not influence each other."),
  (r"Statistic", r"Any quantity computed from the samples, such as \(\overline{X}\), \(S^2\) or \(S(A)\). It is a random variable."),
  (r"Empirical distribution", r"The PMF \(p(t)=\#(X_i=t)/n\) that puts weight on each observed value in proportion to how often it occurs."),
  (r"Sample mean \(\overline{X}\)", r"\(\tfrac1n\sum X_i\). Centred at \(\mu\), with variance \(\sigma^2/n\)."),
  (r"Sample variance \(S^2\)", r"\(\tfrac{1}{n-1}\sum(X_i-\overline{X})^2\). Its expected value is \(\sigma^2\)."),
  (r"Sample proportion \(S(A)\)", r"The fraction of samples for which the event \(A\) is true. Centred at \(\Pr(A)\)."),
  (r"Linear combination", r"\(a_1X_1+\cdots+a_nX_n\) for constants \(a_i\)."),
  (r"Uncorrelated", r"\(\mathbb{E}[X_iX_j]=\mathbb{E}[X_i]\mathbb{E}[X_j]\) for \(i\ne j\). Independent variables are uncorrelated."),
  (r"Weak law of large numbers", r"For iid samples, \(\Pr(\lvert\overline{X}-\mu\rvert\ge\delta)\to0\) as \(n\to\infty\), for every \(\delta\gt0\)."),
  (r"Chebyshev bound for \(\overline{X}\)", r"\(\Pr(\lvert\overline{X}-\mu\rvert\ge\delta)\le\tfrac{\sigma^2}{n\delta^2}\). A guarantee, usually loose.")],
 pairs=[(r"\(\operatorname{Var}(\overline{X})=\tfrac{\sigma^2}{n}\)", r"\(\operatorname{SD}(\overline{X})=\tfrac{\sigma}{\sqrt n}\)", r"Variance divides by \(n\); standard deviation divides by \(\sqrt n\). Check which one the question asks for."),
  (r"\(\mu\), \(\sigma^2\)", r"\(\overline{X}\), \(S^2\)", r"The first pair are fixed numbers of the population. The second pair are random variables computed from the sample."),
  (r"\(S^2\) with \(n-1\)", r"Average squared deviation with \(n\)", r"\(\mathbb{E}[S^2]=\sigma^2\), but the divide-by-\(n\) version has expectation \(\tfrac{n-1}{n}\sigma^2\)."),
  (r"\(\operatorname{Var}(X+Y)\)", r"\(\operatorname{Var}(X-Y)\)", r"For independent \(X,Y\) both equal \(\operatorname{Var}(X)+\operatorname{Var}(Y)\). The minus sign is squared away."),
  (r"\(\Pr(\lvert\overline{X}-\mu\rvert\ge\delta)\le\tfrac{\sigma^2}{n\delta^2}\)", r"\(\Pr(\lvert\overline{X}-\mu\rvert\lt\delta)\ge1-\tfrac{\sigma^2}{n\delta^2}\)", r"Same fact, complementary events. 'At most' goes with the miss, 'at least' goes with the hit."),
  (r"Sample proportion \(S(A)\)", r"Count of successes", r"The proportion has mean \(p\) and variance \(\tfrac{p(1-p)}{n}\); the count has mean \(np\) and variance \(np(1-p)\).")],
 flash=[(r"\(\mathbb{E}[\overline{X}]\)?", r"\(\mu\)"), (r"\(\operatorname{Var}(\overline{X})\)?", r"\(\tfrac{\sigma^2}{n}\)"),
  (r"Why divide by \(n-1\) in \(S^2\)?", r"So that \(\mathbb{E}[S^2]=\sigma^2\) exactly."),
  (r"\(\mathbb{E}\big[\tfrac1n\sum(X_i-\overline{X})^2\big]\)?", r"\(\tfrac{n-1}{n}\sigma^2\)"),
  (r"\(\operatorname{Var}(aX+bY)\), independent?", r"\(a^2\operatorname{Var}(X)+b^2\operatorname{Var}(Y)\)"),
  (r"\(\operatorname{Var}(X-Y)\), independent?", r"\(\operatorname{Var}(X)+\operatorname{Var}(Y)\)"),
  (r"\(X_i\) iid \(\operatorname{Normal}(\mu,\sigma^2)\). Distribution of \(\sum a_iX_i\)?", r"\(\operatorname{Normal}\big(\mu\sum a_i,\ \sigma^2\sum a_i^2\big)\)"),
  (r"\(\mathbb{E}[S(A)]\) and \(\operatorname{Var}(S(A))\)?", r"\(p\) and \(\tfrac{p(1-p)}{n}\), with \(p=\Pr(A)\)"),
  (r"Weak law bound?", r"\(\Pr(\lvert\overline{X}-\mu\rvert\ge\delta)\le\tfrac{\sigma^2}{n\delta^2}\)"),
  (r"Minimum \(n\) for \(\Pr(\lvert\overline{X}-\mu\rvert\lt\delta)\ge c\)?", r"\(n\ge\tfrac{\sigma^2}{\delta^2(1-c)}\), rounded up"),
  (r"Largest possible \(p(1-p)\)?", r"\(\tfrac14\), at \(p=\tfrac12\)"),
  (r"Weights summing to 1: which weighted average of iid samples has the smallest variance?", r"Equal weights \(\tfrac1n\): variance \(\tfrac{\sigma^2}{n}\)"),
  (r"Uniform \([a,b]\): mean and variance?", r"\(\tfrac{a+b}{2}\) and \(\tfrac{(b-a)^2}{12}\)")],
)
PRE_E = (r"Expected value", r"\(\mathbb{E}[X]\) is the long-run average of \(X\). It is <b>linear</b>: \(\mathbb{E}[aX+bY]=a\,\mathbb{E}[X]+b\,\mathbb{E}[Y]\) for any constants \(a,b\), always.")
PRE_V = (r"Variance and standard deviation", r"\(\operatorname{Var}(X)=\mathbb{E}[X^2]-(\mathbb{E}[X])^2\) measures spread. Scaling squares: \(\operatorname{Var}(aX)=a^2\operatorname{Var}(X)\). The standard deviation is \(\sqrt{\operatorname{Var}(X)}\), in the same units as \(X\).")
PRE_IID = (r"iid", r"'Independent and identically distributed'. \(X_1,\dots,X_n\) all follow the same distribution as one \(X\) (same \(\mu\), same \(\sigma^2\)), and knowing one tells you nothing about the others. Think of \(n\) separate rolls of the same die.")
PRE_BERN = (r"Bernoulli variable", r"A 0/1 variable: 1 with probability \(p\), else 0. Mean \(p\), variance \(p(1-p)\). Example: \(p=0.6\) gives variance \(0.24\).")
PRE_CHEB = (r"Chebyshev's inequality (week 5)", r"For any \(Y\) with mean \(m\) and variance \(v\): \(\Pr(\lvert Y-m\rvert\ge\delta)\le\tfrac{v}{\delta^2}\). It needs only the mean and variance, not the shape.")
LESSONS = [
dict(id='w7-sample', sub='w7-sample', subname='Samples, sample mean and sample variance', title='iid samples, the sample mean and the sample variance', mins=35,
 lead=r'What a sample is, the empirical distribution, why \(\overline{X}\) is centred at \(\mu\) with variance \(\sigma^2/n\), and why \(S^2\) divides by \(n-1\).',
 pre=[PRE_E, PRE_V, PRE_IID, (r"Constant or random?", r"A <b>constant</b> is one fixed number, such as the population mean \(\mu\). A <b>random variable</b> changes from one repetition of the experiment to the next, such as the result of a die roll.")],
 big=r"""In real life you almost never know the distribution of \(X\). What you have is **data**: \(n\) numbers \(x_1,\dots,x_n\). We model them as the values of \(n\) **iid samples** \(X_1,\dots,X_n\), all with the same unknown mean \(\mu\) and variance \(\sigma^2\).

From the samples we compute **statistics**: the sample mean, the sample variance, the sample proportion. Collect the data again and you get different numbers, so every statistic is itself a **random variable**. Week 7 answers one question: how close are these statistics to the true \(\mu\) and \(\sigma^2\)? The headline: the sample mean is centred exactly at \(\mu\), and its spread shrinks as \(n\) grows.""",
 analogy=r"""Tasting soup. The pot has a true saltiness (\(\mu\)). Each spoonful is one sample. Average three spoonfuls and you get an estimate. Taste again and the average is a little different: it is random. But it is always aimed at the pot's saltiness, and the more spoonfuls you average, the less it wobbles.""",
 defn=r"""For iid samples \(X_1,\dots,X_n\) with mean \(\mu\) and variance \(\sigma^2\), the **sample mean** is the random variable \(\overline{X}=\frac{X_1+\cdots+X_n}{n}\); it has \(\mathbb{E}[\overline{X}]=\mu\) and \(\operatorname{Var}(\overline{X})=\frac{\sigma^2}{n}\).""",
 tiny=r"""Samples: \(0,0,1,1,1\) (five coin flips, 1 means heads).

Sample mean: \(\overline{x}=\frac{0+0+1+1+1}{5}=\frac35=0.6\).

Sample variance (divide by \(n-1=4\)): the deviations from \(0.6\) are \(-0.6,-0.6,0.4,0.4,0.4\). Their squares add to \(0.36+0.36+0.16+0.16+0.16=1.2\), so \(s^2=\frac{1.2}{4}=0.3\).

Flip five new coins and both numbers change. That is why we call \(\overline{X}\) and \(S^2\) random variables.""",
 layers=[('the empirical distribution', r"""List every value you saw and how often. The **empirical distribution** is the PMF
$$p(t)=\frac{\#(X_i=t)}{n},$$
where \(\#(X_i=t)\) counts the samples equal to \(t\).

Slides example (\(n=20\)): \(1,2,0,3,0,0,1,2,0,1,3,2,1,1,0,3,0,2,2,1\) gives \(p(0)=\tfrac{6}{20}\), \(p(1)=\tfrac{6}{20}\), \(p(2)=\tfrac{5}{20}\), \(p(3)=\tfrac{3}{20}\). The four values add to 1 ✓.

The mean of this PMF is \(0\cdot\tfrac{6}{20}+1\cdot\tfrac{6}{20}+2\cdot\tfrac{5}{20}+3\cdot\tfrac{3}{20}=\tfrac{25}{20}\), which is exactly the sample mean. The empirical distribution is random too: a new sampling gives new \(p(t)\) values."""),
  ('mean and variance of the sample mean', r"""Write \(\overline{X}=\tfrac1nX_1+\cdots+\tfrac1nX_n\). Linearity gives
$$\mathbb{E}[\overline{X}]=\frac1n(\mu+\cdots+\mu)=\frac{n\mu}{n}=\mu.$$
Independence lets variances add, and each coefficient \(\tfrac1n\) is squared:
$$\operatorname{Var}(\overline{X})=\frac{1}{n^2}(\sigma^2+\cdots+\sigma^2)=\frac{n\sigma^2}{n^2}=\frac{\sigma^2}{n}.$$
Example: population mean 50, standard deviation 5, \(n=25\). Then \(\mathbb{E}[\overline{X}]=50\) and \(\operatorname{Var}(\overline{X})=\tfrac{25}{25}=1\). The standard deviation of \(\overline{X}\) is \(\tfrac{\sigma}{\sqrt n}=\tfrac{5}{5}=1\).

Why it matters: four times as many samples halves the standard deviation of \(\overline{X}\)."""),
  ('the sample variance and why n minus 1', r"""The **sample variance** is
$$S^2=\frac{(X_1-\overline{X})^2+\cdots+(X_n-\overline{X})^2}{n-1}.$$
Dividing by \(n-1\) makes \(\mathbb{E}[S^2]=\sigma^2\) exactly. Reason in one line: the deviations are measured from \(\overline{X}\), which sits in the middle of the data, so they come out a little too small. On average \(\sum(X_i-\overline{X})^2\) equals \((n-1)\sigma^2\), not \(n\sigma^2\).

So if a question divides by \(n\) instead, the expected value is
$$\mathbb{E}\Big[\frac1n\sum(X_i-\overline{X})^2\Big]=\frac{n-1}{n}\sigma^2.$$
Example (graded Q6 type): \(n=5\), \(\sigma^2=4\), divide by \(n\): \(\tfrac45\cdot4=3.2\). With the course's \(n-1\) it would be 4."""),
  ('what is random and what is fixed', r"""Fixed numbers (constants): the population mean \(\mu\), the population variance \(\sigma^2\), and also \(\operatorname{Var}(\overline{X})=\tfrac{\sigma^2}{n}\), because it is just a formula in constants.

Random variables: \(\overline{X}\), \(S^2\), the empirical distribution, any sample proportion. Their values change with every new sampling.

The slides show this with Bernoulli\((\tfrac12)\) samples. With \(n=20\) the sample means were \(\tfrac{12}{20},\tfrac{13}{20},\tfrac{13}{20}\). With \(n=1000\) they were all within about \(0.01\) of \(0.5\). Bigger \(n\), smaller wobble.""")],
 formula=r"""$$\overline{X}=\frac1n\sum_{i=1}^nX_i,\qquad \mathbb{E}[\overline{X}]=\mu,\qquad \operatorname{Var}(\overline{X})=\frac{\sigma^2}{n},\qquad S^2=\frac{1}{n-1}\sum_{i=1}^n\big(X_i-\overline{X}\big)^2,\qquad \mathbb{E}[S^2]=\sigma^2$$""",
 symbols=[(r"\(X_1,\dots,X_n\)", r"the \(n\) iid samples"), (r"\(\mu\)", r"population mean, \(\mathbb{E}[X]\) (a constant)"), (r"\(\sigma^2\)", r"population variance, \(\operatorname{Var}(X)\) (a constant)"), (r"\(n\)", r"sample size"), (r"\(\overline{X}\)", r"sample mean (random)"), (r"\(S^2\)", r"sample variance (random)")],
 checks=dict(
  big=dict(q=r"You collect a fresh sample and recompute \(\overline{X}\). What happens?", o=[r"It usually changes, because \(\overline{X}\) is a random variable", r"It stays the same, because it equals \(\mu\)", r"It always moves closer to \(\mu\)", r"It becomes \(\sigma^2/n\)"], a=0, e=r"New data, new average. Only its distribution (centre \(\mu\), variance \(\sigma^2/n\)) is fixed."),
  tiny=dict(t='num', q=r"Samples \(2,4,4,6\). Find the sample variance \(s^2\) (divide by \(n-1\)).", a=f(R(4+0+0+4, 3)), tol=0.005, e=r"Mean 4. Squared deviations \(4,0,0,4\), total 8. Divide by 3: \(\tfrac83\approx2.667\)."),
  L1=dict(t='num', q=r"Sample \(1,0,1,1,0,1,1,1\). Find \(p(1)\) in the empirical distribution.", a=f(R(6, 8)), e=r"Six ones out of 8: \(\tfrac68=0.75\)."),
  L2=dict(t='num', q=r"Population standard deviation 12, \(n=36\). Find \(\operatorname{Var}(\overline{X})\).", a=f(R(144, 36)), e=r"\(\tfrac{144}{36}=4\). (The standard deviation of \(\overline{X}\) is 2.)"),
  L3=dict(t='num', q=r"iid samples with \(\sigma^2=10\), \(n=4\). \(T=\frac14\sum(X_i-\overline{X})^2\) divides by \(n\). Find \(\mathbb{E}[T]\).", a=f(R(3, 4)*10), e=r"\(\tfrac{n-1}{n}\sigma^2=\tfrac34\cdot10=7.5\)."),
  L4=dict(t='msq', q=r"Which are random variables?", o=[r"\(\overline{X}\)", r"\(\mu\)", r"\(S^2\)", r"\(\tfrac{\sigma^2}{n}\)"], a=[0, 2], e=r"Statistics computed from the samples are random. \(\mu\) and \(\tfrac{\sigma^2}{n}\) are constants."),
  formula=dict(q=r"Population variance 36, \(n=9\). The standard deviation of \(\overline{X}\) is", o=[r"\(2\)", r"\(4\)", r"\(\tfrac{6}{9}\)", r"\(\tfrac{36}{9}\)"], a=0, e=r"\(\operatorname{Var}(\overline{X})=\tfrac{36}{9}=4\), so the standard deviation is 2. Option [[D]] is the variance, not the standard deviation.")),
 traps=[r"Dividing \(\sigma\) (not \(\sigma^2\)) by \(n\). Variance divides by \(n\); standard deviation divides by \(\sqrt n\).", r"Mixing up variance and standard deviation in the question or in the answer.", r"Using \(n-1\) when the question defines \(S^2\) with \(n\) (or the other way round). Read the definition given.", r"Thinking \(\overline{X}\) is a fixed number. It is random; only its mean is \(\mu\)."],
 summary=[r"Samples are iid copies of \(X\); statistics computed from them are random.", r"\(\mathbb{E}[\overline{X}]=\mu\) and \(\operatorname{Var}(\overline{X})=\sigma^2/n\).", r"\(S^2\) with \(n-1\) has \(\mathbb{E}[S^2]=\sigma^2\); with \(n\) it is \(\tfrac{n-1}{n}\sigma^2\)."],
 trick=r"**'Same centre, spread over n.'** The average aims at \(\mu\); its variance is \(\sigma^2\) shared among \(n\) samples.",
 practice=dict(q=r"iid samples \(X_1,\dots,X_5\) with mean 20 and variance 4. Find \(\mathbb{E}[\overline{X}]\), \(\operatorname{Var}(\overline{X})\), \(\mathbb{E}[S^2]\) (with \(n-1\)), and the expected value of the divide-by-\(n\) version.", sol=r"""\(\mathbb{E}[\overline{X}]=20\). \(\operatorname{Var}(\overline{X})=\tfrac45=0.8\). \(\mathbb{E}[S^2]=\sigma^2=4\). Divide-by-\(n\): \(\tfrac{n-1}{n}\sigma^2=\tfrac45\cdot4=3.2\).""")),

dict(id='w7-lincomb', sub='w7-lincomb', subname='Linear combinations and sums', title='Sums and linear combinations of independent random variables', mins=30,
 lead=r'Mean and variance of \(a_1X_1+\cdots+a_nX_n\): means follow the weights, variances follow the squared weights, and normals stay normal.',
 pre=[PRE_E, PRE_V, (r"Independent means uncorrelated", r"\(X_i\) and \(X_j\) are <b>uncorrelated</b> if \(\mathbb{E}[X_iX_j]=\mathbb{E}[X_i]\mathbb{E}[X_j]\). Independent variables are always uncorrelated, so every result below holds for independent variables."), (r"Standardising a normal", r"If \(Y\sim\operatorname{Normal}(m,s^2)\) then \(Z=\tfrac{Y-m}{s}\sim\operatorname{Normal}(0,1)\), and \(\Pr(Y\le y)=F_Z\big(\tfrac{y-m}{s}\big)\).")],
 big=r"""Many things you care about are **weighted sums** of random pieces: a final grade (70% coursework plus 30% project), a total bill, a portfolio, and the sample mean itself (weights \(\tfrac1n\)). You need their mean and variance.

The mean is easy: it follows the weights. The variance is the one to watch: for independent pieces, each variance is multiplied by the **square** of its weight. That single rule explains why averaging reduces spread and why subtracting never cancels noise.""",
 analogy=r"""Think of independent speakers in a room making random noise. Turning on more speakers always makes the room noisier: noise power adds. Turning one speaker to half volume cuts its noise power to a quarter (\(\tfrac12\) squared). Playing a speaker 'in reverse' (a minus sign) is still noise: you cannot cancel an independent noise by subtracting it.""",
 defn=r"""A **linear combination** is \(S=a_1X_1+\cdots+a_nX_n\) with constants \(a_i\); then \(\mathbb{E}[S]=\sum a_i\mathbb{E}[X_i]\), and if the \(X_i\) are independent (or uncorrelated) \(\operatorname{Var}(S)=\sum a_i^2\operatorname{Var}(X_i)\).""",
 tiny=r"""\(X\) and \(Y\) are independent with \(\mathbb{E}[X]=3\), \(\mathbb{E}[Y]=5\), \(\operatorname{Var}(X)=\operatorname{Var}(Y)=1\).

\(\mathbb{E}[X-Y]=3-5=-2\).

\(\operatorname{Var}(X+Y)=1+1=2\) and \(\operatorname{Var}(X-Y)=1^2\cdot1+(-1)^2\cdot1=2\). Same answer: the minus sign is squared away.

\(\operatorname{Var}(2X)=2^2\cdot1=4\), not 2.""",
 layers=[('sums: means add, variances add when independent', r"""For \(S=X_1+\cdots+X_n\): \(\mathbb{E}[S]=\mathbb{E}[X_1]+\cdots+\mathbb{E}[X_n]\) <b>always</b>. If the \(X_i\) are pairwise uncorrelated (for example independent), \(\operatorname{Var}(S)=\operatorname{Var}(X_1)+\cdots+\operatorname{Var}(X_n)\).

Example: one fair die has mean \(3.5\) and variance \(\tfrac{35}{12}\). For the total of two dice: mean 7, variance \(\tfrac{35}{6}\approx5.83\).

Standard deviations do <b>not</b> add. The standard deviation of the total is \(\sqrt{35/6}\approx2.42\), not \(2\sqrt{35/12}\approx3.42\)."""),
  ('scaling and minus signs', r"""Each coefficient is squared:
$$\operatorname{Var}(3X_1+2X_2-4X_3)=9\operatorname{Var}(X_1)+4\operatorname{Var}(X_2)+16\operatorname{Var}(X_3).$$
With iid Bernoulli\((\tfrac23)\) samples (variance \(\tfrac29\)) this is \(29\cdot\tfrac29=\tfrac{58}{9}\).

Word problem (graded Q11): final score \(=0.7X+0.3Y\) with \(\operatorname{Var}(X)=15\), \(\operatorname{Var}(Y)=30\), uncorrelated:
$$0.49\cdot15+0.09\cdot30=7.35+2.7=10.05.$$"""),
  ('weighted averages: equal weights win', r"""Take iid \(X_1,X_2,X_3\) and weights that add to 1. Every such average has mean \(\mu\). The variance is \(\sigma^2\sum a_i^2\):
$$\tfrac13,\tfrac13,\tfrac13:\ \tfrac13\sigma^2\approx0.333\sigma^2,\qquad 0.2,0.3,0.5:\ 0.38\sigma^2,\qquad 0.1,0.3,0.6:\ 0.46\sigma^2.$$
For a fixed total of 1, \(\sum a_i^2\) is smallest when the weights are equal. That is why the plain sample mean is the best way to average iid data. The more unequal the weights, the bigger the variance."""),
  ('independent normals stay normal', r"""If the \(X_i\) are independent and normal, then \(\sum a_iX_i\) is <b>also normal</b>, with the mean and variance from the rules above. So you can standardise.

Example (practice Q2 type): \(X_1,\dots,X_5\) iid \(\operatorname{Normal}(2,25)\) and \(Y=2X_1+X_2+3X_3+X_4+X_5\).
$$\mathbb{E}[Y]=(2+1+3+1+1)\cdot2=16,\qquad \operatorname{Var}(Y)=(4+1+9+1+1)\cdot25=400.$$
So \(Y\sim\operatorname{Normal}(16,20^2)\) and \(\Pr(Y\ge10)=\Pr\big(Z\ge-0.3\big)=1-F_Z(-0.3)\approx0.618\).""")],
 formula=r"""$$\mathbb{E}\Big[\sum_{i=1}^na_iX_i\Big]=\sum_{i=1}^na_i\,\mathbb{E}[X_i],\qquad \operatorname{Var}\Big(\sum_{i=1}^na_iX_i\Big)=\sum_{i=1}^na_i^2\operatorname{Var}(X_i)\quad(\text{independent or uncorrelated})$$""",
 symbols=[(r"\(a_i\)", r"constant weight on \(X_i\) (can be negative)"), (r"\(a_i^2\)", r"the squared weight used for variances"), (r"\(\operatorname{Var}(X_i)\)", r"variance of the \(i\)-th piece")],
 checks=dict(
  big=dict(q=r"For independent \(X,Y\), \(\operatorname{Var}(X-Y)\) equals", o=[r"\(\operatorname{Var}(X)+\operatorname{Var}(Y)\)", r"\(\operatorname{Var}(X)-\operatorname{Var}(Y)\)", r"\(0\)", r"\(\lvert\operatorname{Var}(X)-\operatorname{Var}(Y)\rvert\)"], a=0, e=r"The weight \(-1\) is squared to \(+1\). Variances never subtract."),
  tiny=dict(t='num', q=r"\(X,Y\) independent, \(\operatorname{Var}(X)=2\), \(\operatorname{Var}(Y)=3\). Find \(\operatorname{Var}(X-Y)\).", a=5, e=r"\(2+3=5\)."),
  L1=dict(t='num', q=r"\(X_1,X_2,X_3\) independent, each with variance 4. Find \(\operatorname{Var}(X_1+X_2+X_3)\).", a=12, e=r"Variances add: \(4+4+4=12\)."),
  L2=dict(t='num', q=r"\(X,Y\) independent, \(\operatorname{Var}(X)=1\), \(\operatorname{Var}(Y)=2\). Find \(\operatorname{Var}(2X-3Y)\).", a=2**2*1+3**2*2, e=r"\(4\cdot1+9\cdot2=22\)."),
  L3=dict(q=r"\(X_1,X_2\) iid. Which estimator of \(\mu\) has the smallest variance?", o=[r"\(\tfrac12X_1+\tfrac12X_2\)", r"\(0.3X_1+0.7X_2\)", r"\(X_1\)", r"\(0.9X_1+0.1X_2\)"], a=0, e=r"\(\sum a_i^2\) is \(0.5\), \(0.58\), \(1\), \(0.82\). Equal weights give the smallest."),
  L4=dict(t='num', q=r"\(X_1,X_2\) iid \(\operatorname{Normal}(1,4)\). Find \(\Pr(X_1+X_2\gt2+\sqrt8)\) (4 decimals).", a=f(1-norm.cdf(1)), tol=0.001, e=r"\(X_1+X_2\sim\operatorname{Normal}(2,8)\). Standardise: \(\Pr(Z\gt1)=1-F_Z(1)\approx0.1587\)."),
  formula=dict(q=r"The sample mean uses weights \(a_i=\tfrac1n\). So \(\operatorname{Var}(\overline{X})=\)", o=[r"\(\tfrac{\sigma^2}{n}\)", r"\(\sigma^2\)", r"\(\tfrac{\sigma^2}{n^2}\)", r"\(n\sigma^2\)"], a=0, e=r"\(\sum a_i^2=n\cdot\tfrac1{n^2}=\tfrac1n\), so \(\tfrac{\sigma^2}{n}\). Option [[C]] forgets there are \(n\) terms.")),
 traps=[r"Forgetting to square the coefficient: \(\operatorname{Var}(3X)=9\operatorname{Var}(X)\), not \(3\operatorname{Var}(X)\).", r"Subtracting variances for \(X-Y\).", r"Adding standard deviations instead of variances.", r"Using the variance rule for dependent variables. It needs independence or zero correlation. (The mean rule always works.)"],
 summary=[r"Means follow the weights: \(\sum a_i\mathbb{E}[X_i]\).", r"Variances follow the squared weights (independent pieces): \(\sum a_i^2\operatorname{Var}(X_i)\).", r"Independent normals combine into a normal: compute mean and variance, then standardise."],
 trick=r"**'Means copy, variances square.'**",
 practice=dict(q=r"\(X_i\sim\operatorname{Normal}(0,\tfrac{1}{i^2})\) independently for \(i=1,\dots,4\), and \(Y=\sum_{i=1}^4iX_i\). Find \(\operatorname{Var}(Y)\) and \(\Pr(Y\gt2)\).", sol=r"""\(\operatorname{Var}(Y)=\sum i^2\cdot\tfrac1{i^2}=4\), and \(\mathbb{E}[Y]=0\). So \(Y\sim\operatorname{Normal}(0,4)\) and \(\Pr(Y\gt2)=\Pr(Z\gt1)=1-F_Z(1)\approx0.1587\).""")),

dict(id='w7-prop', sub='w7-prop', subname='Sample proportion', title='The sample proportion: estimating a probability from data', mins=25,
 lead=r'Count how often an event happens in the sample. The sample proportion \(S(A)\) is a sample mean of 0/1 values, so it has mean \(p\) and variance \(\tfrac{p(1-p)}{n}\).',
 pre=[PRE_BERN, (r"Indicator", r"For an event \(A\), the indicator is 1 when \(A\) happens and 0 otherwise. It is a Bernoulli variable with \(p=\Pr(A)\)."), (r"Sample mean facts", r"From the first lesson: \(\mathbb{E}[\overline{X}]=\mu\) and \(\operatorname{Var}(\overline{X})=\tfrac{\sigma^2}{n}\).")],
 big=r"""Often the unknown is a **probability**: the share of voters for a candidate, the defect rate of a machine, the chance that a measurement exceeds a limit. The natural estimate is the fraction of samples where the event happened: the **sample proportion** \(S(A)\).

The key insight: replace each sample by a 0/1 indicator of the event. Then \(S(A)\) is just the sample mean of those indicators. Every sample-mean fact applies with \(\mu=p\) and \(\sigma^2=p(1-p)\).""",
 analogy=r"""A jar of marbles at a polling booth. Each voter drops in a white marble (yes) or a black marble (no). The fraction of white marbles in the jar is the sample proportion. A bigger jar (more voters) gives a fraction that sits closer to the true share.""",
 defn=r"""For iid samples and an event \(A\), the sample proportion is \(S(A)=\frac{\#\{i:\ A\text{ true for }X_i\}}{n}\), with \(\mathbb{E}[S(A)]=\Pr(A)\) and \(\operatorname{Var}(S(A))=\frac{\Pr(A)(1-\Pr(A))}{n}\).""",
 tiny=r"""Slides example. Samples: \(-0.2,\ 1.1,\ 0.3,\ -1.2,\ 0.7\) (\(n=5\)).

\(S(X\le0)\): the values \(-0.2\) and \(-1.2\), so \(\tfrac25\).

\(S(0\lt X\lt1)\): the values \(0.3\) and \(0.7\), so \(\tfrac25\).

\(S(X\gt1)\): only \(1.1\), so \(\tfrac15\). The three events cover everything, and \(\tfrac25+\tfrac25+\tfrac15=1\) ✓.""",
 layers=[('turn the event into 0/1 values', r"""Define \(Y_i=1\) if \(A\) is true for \(X_i\), else \(Y_i=0\). Then \(Y_1,\dots,Y_n\) are iid Bernoulli\((p)\) with \(p=\Pr(A)\), and
$$S(A)=\frac{Y_1+\cdots+Y_n}{n}=\overline{Y}.$$
When the data are already 0/1 (a Bernoulli sample), the sample proportion of '1' is simply the sample mean. Example: \(1,0,1,0,1,1,0,1,1,1\) has sample mean \(\tfrac{7}{10}=0.7\), which is also \(p(1)\) in the empirical distribution."""),
  ('mean and variance of the sample proportion', r"""Apply the sample-mean rules with \(\mu=p\) and \(\sigma^2=p(1-p)\):
$$\mathbb{E}[S(A)]=p,\qquad \operatorname{Var}(S(A))=\frac{p(1-p)}{n},\qquad \operatorname{SD}(S(A))=\sqrt{\frac{p(1-p)}{n}}.$$
Example (graded Q12): 200 students, 120 prefer chips. The sample proportion is \(0.6\). Using \(p\approx0.6\): \(\operatorname{Var}=\tfrac{0.6\cdot0.4}{200}=0.0012\).

If you count successes instead of taking the proportion, the count has mean \(np\) and variance \(np(1-p)\)."""),
  ('sample size for a target standard deviation', r"""Want the standard deviation of \(S(A)\) to be at most \(s\)? Solve
$$\sqrt{\frac{p(1-p)}{n}}\le s\iff n\ge\frac{p(1-p)}{s^2}.$$
Example (graded Q9): \(p\approx0.45\), \(s=0.02\): \(n\ge\tfrac{0.45\cdot0.55}{0.0004}=618.75\), so \(n=619\). Always round <b>up</b>; 618 would give a standard deviation slightly above 0.02."""),
  ('worst case and updating a survey', r"""\(p(1-p)\) is largest at \(p=\tfrac12\), where it equals \(\tfrac14\). If \(p\) is unknown, using \(\tfrac14\) gives a safe (largest) variance.

If more people join a survey, recompute <b>both</b> the proportion and \(n\). Graded Q12(c): 30 more students, all preferring cookies. New proportion \(\tfrac{120}{230}\approx0.5217\), new variance \(\tfrac{0.5217\cdot0.4783}{230}\approx0.00108\).""")],
 formula=r"""$$S(A)=\frac{\#\{i:\ A\text{ true for }X_i\}}{n},\qquad \mathbb{E}[S(A)]=p,\qquad \operatorname{Var}(S(A))=\frac{p(1-p)}{n},\qquad p=\Pr(A)$$""",
 symbols=[(r"\(A\)", r"the event of interest, such as \(X\gt5\)"), (r"\(p=\Pr(A)\)", r"true probability of the event (a constant)"), (r"\(S(A)\)", r"fraction of the \(n\) samples where \(A\) happened (random)"), (r"\(n\)", r"sample size")],
 checks=dict(
  big=dict(q=r"The sample proportion \(S(A)\) is the sample mean of", o=[r"the 0/1 indicators of \(A\)", r"the raw samples \(X_i\)", r"the squared samples", r"the probabilities \(\Pr(A)\)"], a=0, e=r"Replace each sample by 1 if \(A\) is true and 0 otherwise, then average."),
  tiny=dict(t='num', q=r"Samples \(3,7,1,9,4,6\). Find \(S(X\gt5)\).", a=f(R(3, 6)), e=r"\(7,9,6\) exceed 5: \(\tfrac36=0.5\)."),
  L1=dict(t='num', q=r"Bernoulli sample \(1,1,0,1,0,1,1,1\). What is the sample mean?", a=f(R(6, 8)), e=r"Six ones out of eight: \(0.75\)."),
  L2=dict(t='num', q=r"\(p=0.2\), \(n=100\). Find \(\operatorname{Var}(S(A))\) (4 decimals).", a=f(R(2, 10)*R(8, 10)/100), tol=0.00005, e=r"\(\tfrac{0.2\cdot0.8}{100}=0.0016\)."),
  L3=dict(t='num', q=r"\(p\approx0.5\). Smallest \(n\) so that the standard deviation of \(S(A)\) is at most 0.05?", a=f(R(1, 4)/R(1, 400)), e=r"\(n\ge\tfrac{0.25}{0.0025}=100\)."),
  L4=dict(t='num', q=r"200 surveyed, 120 say yes. 30 more join and all say no. New sample proportion (4 decimals)?", a=f(R(120, 230)), tol=0.0005, e=r"\(\tfrac{120}{230}\approx0.5217\)."),
  formula=dict(t='num', q=r"\(p=0.3\), \(n=21\). Find \(\operatorname{Var}(S(A))\).", a=f(R(3, 10)*R(7, 10)/21), tol=0.0002, e=r"\(\tfrac{0.21}{21}=0.01\).")),
 traps=[r"Forgetting to divide \(p(1-p)\) by \(n\).", r"Mixing the count (mean \(np\)) with the proportion (mean \(p\)).", r"Setting the variance (not the standard deviation) equal to the target when solving for \(n\).", r"Rounding \(n\) down.", r"When new data arrive, updating \(n\) but not the proportion."],
 summary=[r"\(S(A)\) is the average of 0/1 indicators of \(A\).", r"\(\mathbb{E}[S(A)]=p\), \(\operatorname{Var}(S(A))=\tfrac{p(1-p)}{n}\).", r"For a target standard deviation \(s\): \(n\ge\tfrac{p(1-p)}{s^2}\), rounded up."],
 trick=r"**'Proportion = mean of zeros and ones.'** Then use \(\mu=p\), \(\sigma^2=p(1-p)\).",
 practice=dict(q=r"A machine makes defective parts with probability 0.1. You test 400 parts. Find the mean, the variance and the standard deviation of the sample proportion of defective parts.", sol=r"""Mean \(0.1\). Variance \(\tfrac{0.1\cdot0.9}{400}=0.000225\). Standard deviation \(\sqrt{0.000225}=0.015\).""")),

dict(id='w7-wlln', sub='w7-wlln', subname='Chebyshev for the sample mean (WLLN)', title='The weak law of large numbers: how close is the sample mean?', mins=35,
 lead=r'Apply Chebyshev to \(\overline{X}\) to bound \(\Pr(\lvert\overline{X}-\mu\rvert\ge\delta)\) by \(\tfrac{\sigma^2}{n\delta^2}\), and solve for the minimum sample size.',
 pre=[PRE_CHEB, (r"Absolute value as a distance", r"\(\lvert x-\mu\rvert\lt\delta\) means \(\mu-\delta\lt x\lt\mu+\delta\): \(x\) is within \(\delta\) of \(\mu\). Example: \(\lvert x-2\rvert\lt1\) is the interval \((1,3)\)."), (r"Complement rule", r"\(\Pr(\text{hit})=1-\Pr(\text{miss})\). An upper bound on the miss gives a lower bound on the hit."), (r"Variance of the sample mean", r"\(\operatorname{Var}(\overline{X})=\tfrac{\sigma^2}{n}\) (first lesson).")],
 big=r"""We know \(\overline{X}\) is centred at \(\mu\) with variance \(\tfrac{\sigma^2}{n}\). But in an exam (and in data science) you want a **guarantee**: 'with probability at least 0.95, the sample mean is within 1 of the true mean'.

Chebyshev's inequality gives exactly that, using only \(\sigma^2\). Applied to \(\overline{X}\), the bound is \(\tfrac{\sigma^2}{n\delta^2}\), which goes to 0 as \(n\) grows. That is the **weak law of large numbers**: with enough samples, the sample mean is almost surely close to \(\mu\). Exam questions ask for the bound, or for the smallest \(n\) that makes the bound good enough.""",
 analogy=r"""An archer aims at a bullseye (\(\mu\)). Single arrows scatter. Now look at the average position of \(n\) arrows. With more arrows, the average sits tighter around the bullseye. Chebyshev is a cautious referee: it guarantees 'at least this often inside the ring', and the real archer usually does better.""",
 defn=r"""For iid samples with mean \(\mu\) and variance \(\sigma^2\), and any \(\delta\gt0\): \(\Pr\big(\lvert\overline{X}-\mu\rvert\ge\delta\big)\le\frac{\sigma^2}{n\delta^2}\), which tends to 0 as \(n\to\infty\) (the weak law of large numbers).""",
 tiny=r"""\(\sigma^2=4\), \(n=100\), \(\delta=0.5\).

Miss bound: \(\dfrac{\sigma^2}{n\delta^2}=\dfrac{4}{100\cdot0.25}=0.16\). So \(\Pr(\lvert\overline{X}-\mu\rvert\ge0.5)\le0.16\).

Hit bound: \(\Pr(\lvert\overline{X}-\mu\rvert\lt0.5)\ge1-0.16=0.84\).

Where it comes from: Chebyshev on \(\overline{X}\) with variance \(\tfrac{\sigma^2}{n}=0.04\): \(\tfrac{0.04}{0.5^2}=0.16\).""",
 layers=[('bounds for a given n', r"""Two equivalent forms. Use the one the question asks for:
$$\Pr\big(\lvert\overline{X}-\mu\rvert\ge\delta\big)\le\frac{\sigma^2}{n\delta^2}\quad(\text{upper bound on a miss}),\qquad \Pr\big(\lvert\overline{X}-\mu\rvert\lt\delta\big)\ge1-\frac{\sigma^2}{n\delta^2}\quad(\text{lower bound on a hit}).$$
Example (graded Q8): \(n=50\) samples from Uniform\([0,12]\). One sample has \(\mu=6\) and \(\sigma^2=\tfrac{12^2}{12}=12\). Within 3 of the mean:
$$\Pr\big(\lvert\overline{X}-6\rvert\lt3\big)\ge1-\frac{12}{50\cdot9}=\frac{73}{75}\approx0.9733.$$"""),
  ('turning an interval into a distance', r"""Questions often say 'between \(a\) and \(b\)'. If the interval is centred at \(\mu\), rewrite it as a distance: \(a\lt\overline{X}\lt b\iff\lvert\overline{X}-\mu\rvert\lt\delta\) with \(\mu=\tfrac{a+b}{2}\) and \(\delta=\tfrac{b-a}{2}\).

Example (graded Q10): watch lifetimes are \(\operatorname{Exp}(\tfrac12)\), so \(\mu=2\) and \(\sigma^2=4\). With \(n=50\), 'between 1 and 3' is \(\lvert\overline{X}-2\rvert\lt1\):
$$\Pr\ge1-\frac{4}{50\cdot1}=0.92.$$"""),
  ('minimum sample size', r"""To make the hit probability at least \(c\), require the bound to be at least \(c\):
$$1-\frac{\sigma^2}{n\delta^2}\ge c\iff n\ge\frac{\sigma^2}{\delta^2(1-c)}.$$
Then round <b>up</b> to a whole number.

Example: \(\sigma^2=16\), \(\delta=1\), \(c=0.90\): \(n\ge\tfrac{16}{0.1}=160\). Careful with a <b>strict</b> requirement (\(\gt0.90\)): at \(n=160\) the bound is exactly 0.90, not more, so strictly you need \(n=161\). (The graded key for Q1 says 160.)

Halving \(\delta\) multiplies \(n\) by 4; halving the allowed miss \(1-c\) doubles \(n\)."""),
  ('Bernoulli samples and the k-standard-deviation form', r"""For Bernoulli\((p)\) samples, \(\sigma^2=p(1-p)\). Example (graded Q5): a fair die rolled 100 times, \(\overline{X}\) is the fraction of sixes, \(p=\tfrac16\), \(\sigma^2=\tfrac{5}{36}\):
$$\Pr\Big(\Big\lvert\overline{X}-\tfrac16\Big\rvert\lt0.1\Big)\ge1-\frac{5/36}{100\cdot0.01}=\frac{31}{36}.$$
Some solutions (Sept 2025 fill-in-the-blanks) write Chebyshev as \(\Pr\big(\lvert\overline{X}-\mu\rvert\lt k\operatorname{SD}(\overline{X})\big)\ge1-\tfrac1{k^2}\). Setting \(k\operatorname{SD}(\overline{X})=\delta\) gives \(k=\tfrac{\delta\sqrt n}{\sigma}\) and \(\tfrac1{k^2}=\tfrac{\sigma^2}{n\delta^2}\): the same bound.""")],
 formula=r"""$$\Pr\big(\lvert\overline{X}-\mu\rvert\ge\delta\big)\le\frac{\sigma^2}{n\delta^2},\qquad \Pr\big(\lvert\overline{X}-\mu\rvert\lt\delta\big)\ge1-\frac{\sigma^2}{n\delta^2},\qquad n\ge\frac{\sigma^2}{\delta^2(1-c)}$$""",
 symbols=[(r"\(\delta\)", r"allowed distance from \(\mu\) (the accuracy)"), (r"\(\sigma^2\)", r"variance of <b>one</b> sample"), (r"\(n\)", r"sample size"), (r"\(c\)", r"required probability of being within \(\delta\) (the confidence)"), (r"\(1-c\)", r"allowed probability of a miss")],
 checks=dict(
  big=dict(q=r"As \(n\) grows with \(\delta\) fixed, the bound \(\tfrac{\sigma^2}{n\delta^2}\)", o=[r"goes to 0", r"goes to 1", r"stays the same", r"goes to \(\sigma^2\)"], a=0, e=r"\(n\) is in the denominator. That is the weak law of large numbers."),
  tiny=dict(t='num', q=r"\(\sigma^2=9\), \(n=36\), \(\delta=1\). Upper bound on \(\Pr(\lvert\overline{X}-\mu\rvert\ge1)\)?", a=f(R(9, 36)), e=r"\(\tfrac{9}{36\cdot1}=0.25\)."),
  L1=dict(t='num', q=r"\(\sigma=5\), \(n=50\), \(\delta=10\). Upper bound on \(\Pr(\lvert\overline{X}-\mu\rvert\ge10)\) (3 decimals)?", a=f(R(25, 50*100)), tol=0.0005, e=r"\(\tfrac{25}{50\cdot100}=0.005\)."),
  L2=dict(t='num', q=r"Samples from Uniform\([4,10]\), \(n=30\). Lower bound on \(\Pr(5\lt\overline{X}\lt9)\) (3 decimals)?", a=f(1-R(3)/(30*4)), tol=0.0005, e=r"\(\mu=7\), \(\sigma^2=3\), \(\delta=2\): \(1-\tfrac{3}{30\cdot4}=0.975\)."),
  L3=dict(t='num', q=r"\(\sigma^2=9\), \(\delta=0.5\). Minimum \(n\) with \(\Pr(\lvert\overline{X}-\mu\rvert\lt0.5)\ge0.9\)?", a=f(R(9)/(R(1, 4)*R(1, 10))), e=r"\(n\ge\tfrac{9}{0.25\cdot0.1}=360\)."),
  L4=dict(t='num', q=r"Bernoulli\((0.3)\) samples, \(\delta=0.1\). Minimum \(n\) so that the hit probability is at least 0.79?", a=f(R(21, 100)/(R(1, 100)*R(21, 100))), e=r"\(\sigma^2=0.21\). \(n\ge\tfrac{0.21}{0.01\cdot0.21}=100\)."),
  formula=dict(q=r"Which is a correct lower bound for \(\Pr(\lvert\overline{X}-\mu\rvert\lt\delta)\)?", o=[r"\(1-\tfrac{\sigma^2}{n\delta^2}\)", r"\(\tfrac{\sigma^2}{n\delta^2}\)", r"\(1-\tfrac{\sigma^2}{\delta^2}\)", r"\(1-\tfrac{\sigma}{n\delta}\)"], a=0, e=r"Complement of the miss bound. [[C]] forgets \(n\); [[D]] forgets the squares.")),
 traps=[r"Forgetting \(n\): the variance of \(\overline{X}\) is \(\tfrac{\sigma^2}{n}\), not \(\sigma^2\).", r"Using \(\delta\) instead of \(\delta^2\).", r"Using the standard deviation where the formula needs \(\sigma^2\).", r"Rounding the minimum \(n\) down, or missing the next integer when the inequality is strict.", r"Treating the bound as the exact probability. Chebyshev is a guarantee, and usually loose."],
 summary=[r"Find \(\mu\), \(\sigma^2\) of one sample and \(\delta\) from the question.", r"Miss \(\le\tfrac{\sigma^2}{n\delta^2}\); hit \(\ge1-\tfrac{\sigma^2}{n\delta^2}\).", r"Minimum \(n\): \(n\ge\tfrac{\sigma^2}{\delta^2(1-c)}\), rounded up."],
 trick=r"**'Sigma squared over n delta squared.'** Say it out loud: it is the only formula in the WLLN questions.",
 practice=dict(q=r"A fair die is rolled \(n\) times and \(\overline{X}\) is the average face value. Find the minimum \(n\) such that Chebyshev guarantees \(\Pr(\lvert\overline{X}-3.5\rvert\lt0.5)\ge0.9\).", sol=r"""One roll: \(\mu=3.5\), \(\sigma^2=\tfrac{35}{12}\). Require \(\dfrac{35/12}{0.25n}\le0.1\), so \(n\ge\dfrac{35/12}{0.025}=116.67\). Round up: \(n=117\).""")),
]

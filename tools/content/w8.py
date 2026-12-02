from scipy import stats as _st
from w8q import QUESTIONS
from w8p import PRACTICE
_F = _st.norm.cdf
WEEK = dict(num=8, short='MGF, CLT, gamma family', title='Moment generating functions, the Central Limit Theorem, Chernoff bounds, gamma and chi-square, and the sample mean',
 blurb=r"""Week 8 is about **sums and averages of many independent random variables**. The **moment generating function (MGF)** \(M_X(\lambda)=\mathbb{E}[e^{\lambda X}]\) turns sums into products, stores every moment, and gives the very sharp **Chernoff bound**. The **Central Limit Theorem (CLT)** says a standardised sum is close to \(\operatorname{Normal}(0,1)\) whatever the shape of one variable. The named family (exponential, **gamma**, **chi-square**, beta, Cauchy) is linked by sums, squares and ratios. Finally, the **sample mean** \(\overline{X}\) has its own distribution, \(\operatorname{Normal}\big(\mu,\tfrac{\sigma^2}{n}\big)\), and that is how you answer every 'how many samples do I need?' question.""",
 cheat=[r"MGF: \(M_X(\lambda)=\mathbb{E}[e^{\lambda X}]=\sum_x p_X(x)e^{\lambda x}\) (discrete) or \(\int f_X(x)e^{\lambda x}\,dx\). Always \(M_X(0)=1\).",
  r"Read a PMF from an MGF: the coefficient of \(e^{a\lambda}\) is \(\Pr(X=a)\); the constant term is \(\Pr(X=0)\).",
  r"Moments: \(\mathbb{E}[X^k]\) is \(k!\) times the coefficient of \(\lambda^k\), or \(M_X^{(k)}(0)\). \(\operatorname{Normal}(0,\sigma^2)\): \(\mathbb{E}[X^4]=3\sigma^4\).",
  r"Independent sum: \(M_{X_1+\cdots+X_n}(\lambda)=M_X(\lambda)^n\). Shift and scale: \(M_{aX+b}(\lambda)=e^{b\lambda}M_X(a\lambda)\).",
  r"Chernoff: \(\Pr(X\gt t)\le e^{-\lambda t}M_X(\lambda)\) for every \(\lambda\gt0\). For \(\operatorname{Binomial}(n,\tfrac12)\): \(\Pr\big(Y\gt\tfrac n2+\tfrac{n\delta}{2}\big)\le e^{-n\delta^2/4}\).",
  r"CLT: \(\dfrac{S-n\mu}{\sigma\sqrt n}\approx\operatorname{Normal}(0,1)\) and \(\dfrac{\overline{X}-\mu}{\sigma/\sqrt n}\approx\operatorname{Normal}(0,1)\). No continuity correction in this course.",
  r"\(\operatorname{Gamma}(\alpha,\beta)\) (rate \(\beta\)): mean \(\tfrac{\alpha}{\beta}\), variance \(\tfrac{\alpha}{\beta^2}\), MGF \(\big(1-\tfrac{\lambda}{\beta}\big)^{-\alpha}\). Sum of \(n\) i.i.d. \(\operatorname{Exp}(\beta)\) is \(\operatorname{Gamma}(n,\beta)\).",
  r"\(Z^2\sim\chi^2_1=\operatorname{Gamma}\big(\tfrac12,\tfrac12\big)\); \(Z_1^2+\cdots+Z_n^2\sim\chi^2_n\) with mean \(n\) and variance \(2n\).",
  r"Ratios: \(\tfrac{X}{X+Y}\sim\operatorname{Beta}(\alpha,\beta)\) (same rate, mean \(\tfrac{\alpha}{\alpha+\beta}\)); \(\tfrac XY\sim\operatorname{Cauchy}(0,1)\) for i.i.d. zero-mean normals (no mean, no variance).",
  r"Normal samples: \(\overline{X}\sim\operatorname{Normal}\big(\mu,\tfrac{\sigma^2}{n}\big)\) exactly, \(\tfrac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1}\), and \(\overline{X}\), \(S^2\) are independent.",
  r"Sample size: CLT gives \(n\ge\big(\tfrac{z\sigma}{\delta}\big)^2\); Chebyshev gives \(n\ge\tfrac{\sigma^2}{\alpha\delta^2}\). Always round up."],
 formulas=[('MGF', r"$$M_X(\lambda)=\mathbb{E}\big[e^{\lambda X}\big]=\sum_x p_X(x)\,e^{\lambda x}\quad\text{or}\quad\int f_X(x)\,e^{\lambda x}\,dx$$"),
  ('Moments from the MGF', r"$$M_X(\lambda)=1+\lambda\,\mathbb{E}[X]+\frac{\lambda^2}{2!}\mathbb{E}[X^2]+\frac{\lambda^3}{3!}\mathbb{E}[X^3]+\cdots,\qquad \mathbb{E}[X^k]=M_X^{(k)}(0)$$"),
  ('MGF of a sum and of a linear function', r"$$M_{X_1+\cdots+X_n}(\lambda)=\prod_{i=1}^nM_{X_i}(\lambda),\qquad M_{aX+b}(\lambda)=e^{b\lambda}M_X(a\lambda)$$"),
  ('Common MGFs', r"$$\begin{aligned}\operatorname{Bernoulli}(p)&:\ 1-p+pe^{\lambda} & \operatorname{Poisson}(m)&:\ e^{m(e^{\lambda}-1)}\\ \operatorname{Normal}(\mu,\sigma^2)&:\ e^{\mu\lambda+\sigma^2\lambda^2/2} & \operatorname{Gamma}(\alpha,\beta)&:\ \Big(1-\frac{\lambda}{\beta}\Big)^{-\alpha},\ \lambda\lt\beta\end{aligned}$$"),
  ('Chernoff bound', r"$$\Pr(X\gt t)\le\frac{\mathbb{E}[e^{\lambda X}]}{e^{\lambda t}}\ \text{ for every }\lambda\gt0$$"),
  ('Central Limit Theorem', r"$$\frac{X_1+\cdots+X_n-n\mu}{\sigma\sqrt n}\approx\operatorname{Normal}(0,1),\qquad \Pr(S\le s)\approx F_Z\Big(\frac{s-n\mu}{\sigma\sqrt n}\Big)$$"),
  ('Gamma density', r"$$f_X(x)=\frac{\beta^{\alpha}}{\Gamma(\alpha)}x^{\alpha-1}e^{-\beta x},\ x\gt0,\qquad \mathbb{E}[X]=\frac{\alpha}{\beta},\ \operatorname{Var}(X)=\frac{\alpha}{\beta^2}$$"),
  ('Chi-square', r"$$Z_1^2+\cdots+Z_n^2\sim\chi^2_n=\operatorname{Gamma}\Big(\frac n2,\frac12\Big),\qquad \mathbb{E}=n,\ \operatorname{Var}=2n$$"),
  ('Sample mean and variance of normal samples', r"$$\overline{X}\sim\operatorname{Normal}\Big(\mu,\frac{\sigma^2}{n}\Big),\qquad \frac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1}$$"),
  ('Sample size', r"$$\text{CLT: } n\ge\Big(\frac{z_{\alpha/2}\,\sigma}{\delta}\Big)^2,\qquad \text{Chebyshev: } n\ge\frac{\sigma^2}{\alpha\,\delta^2}$$")],
 lastnight=[r"MGF to PMF: every term \(c\,e^{a\lambda}\) means \(\Pr(X=a)=c\). Match the exponents, not the order the terms are written in.",
  r"Sum of i.i.d. variables: raise the MGF to the power \(n\). Expand only if you must.",
  r"CLT recipe: one-variable \(\mu,\sigma\) → sum \(n\mu,\ \sigma\sqrt n\) (or mean \(\mu,\ \tfrac{\sigma}{\sqrt n}\)) → \(z\) → \(F_Z\).",
  r"Bernoulli \(\sigma^2=p(1-p)\); Poisson \(\sigma^2=m\); \(\operatorname{Exp}(\beta)\) \(\sigma=\tfrac1\beta\) (mean equals SD).",
  r"Two-sided: \(\Pr(\lvert\overline{X}-\mu\rvert\ge\delta)\approx2\big(1-F_Z(\tfrac{\delta\sqrt n}{\sigma})\big)\). 95% uses 1.96, 99% uses 2.58.",
  r"\(\operatorname{Gamma}(\alpha,\beta)\): \(\alpha\) is the shape, \(\beta\) is the rate. Same rate: shapes add.",
  r"\(\chi^2_n\): mean \(n\), variance \(2n\). Sum of squared standard normals.",
  r"Cauchy has no mean and no variance. 'Undefined' is a real answer option."],
 unclear=[r"PA Q4: the question text prints the rates as '12' and '21'. They are the fraction \(\tfrac12\) garbled by the PDF. The exact answer is \(\tfrac27\approx0.2857\), which rounds to 0.29. The key prints 0.28 (it truncates). Both are probably inside the accepted range.",
  r"PA Q9: the four PDF curves are images. The site describes them in words, taken from the PDF.",
  r"GA Q1: the CLT answer (the key's 0.24) is what the portal wants, but the exact Poisson probability is only about 0.143. A sum with mean 2 is too small for the CLT to be accurate.",
  r"GA Q3: the key rounds \(z\) to 1.26 and gets 0.896. With the unrounded \(z=1.2649\), \(F_Z\) gives 0.897 (the exact binomial value is 0.903).",
  r"GA Q4: one line of the official working writes \(Y-550\) where it means \(Y-500\). The final answer 0.06 is right.",
  r"GA Q6: the working gives \(n\gt33282\), and two options (34570 and 33500) both satisfy it. The key does not name a letter. This site marks 33500, the smallest listed value that works.",
  r"GA Q9: the official working writes \(\Pr(28\lt\overline{T}\lt30)\); it means \(\Pr(28\lt\overline{T}\lt32)\). The answer 865 is right.",
  r"GA Q10: the key marks (c) and (d). As printed, (d) has an extra factor \(e^{-7\lambda}\) in front of the centred terms, which would make it the MGF of \(Y-14\). Only (c) is right as printed. If your portal shows (d) without that factor, (d) is right too.",
  r"GA (extra set) Q1(ii): the key's 0.5 uses no continuity correction (exact binomial value 0.470). Follow the key.",
  r"Lecture transcripts for this week's topics sit in the older 'week 7' transcript folder (lectures 7.4 to 7.8)."],
 gloss=[(r"Moment generating function (MGF)", r"\(M_X(\lambda)=\mathbb{E}[e^{\lambda X}]\). One function that encodes the whole distribution."),
  (r"\(k\)-th moment", r"\(\mathbb{E}[X^k]\). The first moment is the mean; the second moment minus the mean squared is the variance."),
  (r"Centralised variable", r"\(X-\mathbb{E}[X]\): the same shape, shifted to have mean 0."),
  (r"Chernoff bound", r"\(\Pr(X\gt t)\le e^{-\lambda t}M_X(\lambda)\). It falls exponentially in \(n\) for sums."),
  (r"Central Limit Theorem", r"A standardised sum of many i.i.d. variables is approximately \(\operatorname{Normal}(0,1)\)."),
  (r"Standardising", r"Subtract the mean and divide by the SD, so the result has mean 0 and variance 1."),
  (r"\(F_Z\)", r"The CDF of \(\operatorname{Normal}(0,1)\). \(F_Z(-z)=1-F_Z(z)\)."),
  (r"Gamma distribution", r"\(\operatorname{Gamma}(\alpha,\beta)\): density proportional to \(x^{\alpha-1}e^{-\beta x}\) on \(x\gt0\). Shape \(\alpha\), rate \(\beta\)."),
  (r"Chi-square \(\chi^2_n\)", r"\(\operatorname{Gamma}(\tfrac n2,\tfrac12)\): the sum of \(n\) squared independent standard normals."),
  (r"Beta distribution", r"\(\operatorname{Beta}(\alpha,\beta)\) on \((0,1)\), density proportional to \(x^{\alpha-1}(1-x)^{\beta-1}\)."),
  (r"Cauchy distribution", r"A bell-like but heavy-tailed distribution with no mean and no variance. The ratio of two i.i.d. zero-mean normals."),
  (r"Sample mean \(\overline{X}\)", r"\(\tfrac{X_1+\cdots+X_n}{n}\). A random variable with mean \(\mu\) and variance \(\tfrac{\sigma^2}{n}\)."),
  (r"Sample variance \(S^2\)", r"\(\tfrac{1}{n-1}\sum(X_i-\overline{X})^2\). For normal samples \(\tfrac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1}\).")],
 pairs=[(r"\(\dfrac{S-n\mu}{\sigma\sqrt n}\) (sum)", r"\(\dfrac{\overline{X}-\mu}{\sigma/\sqrt n}\) (mean)", r"They are the same number. Divide the top and bottom of the first one by \(n\) to get the second. Use whichever matches the question."),
  (r"Chebyshev: \(\tfrac{\sigma^2}{n\delta^2}\)", r"Chernoff: \(e^{-cn}\)", r"Both are upper bounds. Chebyshev falls like \(\tfrac1n\); Chernoff falls exponentially and is far sharper for large \(n\)."),
  (r"WLLN scaling \(\tfrac{S}{n}\)", r"CLT scaling \(\tfrac{S-n\mu}{\sqrt n}\)", r"Dividing by \(n\) squashes the sum to a constant \(\mu\). Dividing the centred sum by \(\sqrt n\) keeps a normal spread."),
  (r"\(\operatorname{Gamma}(\alpha,\beta)\) with rate \(\beta\)", r"Gamma with scale \(\theta=\tfrac1\beta\)", r"This course uses the rate. Mean \(\tfrac\alpha\beta\), not \(\alpha\beta\)."),
  (r"\(\operatorname{Normal}(0,4)\)", r"\(\sigma=4\)", r"The second parameter is the variance, so \(\sigma=2\)."),
  (r"\(\operatorname{Var}(X_1+X_2)=2\sigma^2\)", r"\(\operatorname{Var}(2X_1)=4\sigma^2\)", r"Two independent copies add variances; doubling one copy multiplies the variance by 4."),
  (r"\(\tfrac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1}\)", r"\(\sum\tfrac{(X_i-\mu)^2}{\sigma^2}\sim\chi^2_n\)", r"Using \(\overline{X}\) instead of the true \(\mu\) costs one degree of freedom.")],
 flash=[(r"Definition of the MGF?", r"\(M_X(\lambda)=\mathbb{E}[e^{\lambda X}]\)"),
  (r"\(M_X(0)\) for any \(X\)?", r"1 (the probabilities add to 1)"),
  (r"How do you get \(\mathbb{E}[X^k]\) from an MGF?", r"\(k!\) times the coefficient of \(\lambda^k\), or the \(k\)-th derivative at 0"),
  (r"MGF of \(\operatorname{Normal}(0,\sigma^2)\)?", r"\(e^{\sigma^2\lambda^2/2}\)"),
  (r"MGF of a sum of \(n\) i.i.d. copies?", r"\(M_X(\lambda)^n\)"),
  (r"\(M_X(\lambda)=e^{8\lambda^2}\). Distribution?", r"\(\operatorname{Normal}(0,16)\)"),
  (r"Chernoff bound for \(\Pr(X\gt t)\)?", r"\(\min_{\lambda\gt0}e^{-\lambda t}M_X(\lambda)\)"),
  (r"CLT statement for the sum \(S\)?", r"\(\tfrac{S-n\mu}{\sigma\sqrt n}\approx\operatorname{Normal}(0,1)\)"),
  (r"SD of the sample mean?", r"\(\tfrac{\sigma}{\sqrt n}\)"),
  (r"Sum of \(n\) i.i.d. \(\operatorname{Exp}(\beta)\)?", r"\(\operatorname{Gamma}(n,\beta)\)"),
  (r"Mean and variance of \(\operatorname{Gamma}(\alpha,\beta)\)?", r"\(\tfrac\alpha\beta\) and \(\tfrac{\alpha}{\beta^2}\)"),
  (r"\(Z^2\) for \(Z\sim\operatorname{Normal}(0,1)\)?", r"\(\chi^2_1=\operatorname{Gamma}(\tfrac12,\tfrac12)\)"),
  (r"Mean and variance of \(\chi^2_n\)?", r"\(n\) and \(2n\)"),
  (r"\(X\sim\operatorname{Gamma}(\alpha,\beta)\), \(Y\sim\operatorname{Gamma}(\gamma,\beta)\) independent. \(\tfrac{X}{X+Y}\)?", r"\(\operatorname{Beta}(\alpha,\gamma)\), mean \(\tfrac{\alpha}{\alpha+\gamma}\)"),
  (r"\(\tfrac XY\) for i.i.d. \(\operatorname{Normal}(0,\sigma^2)\)?", r"\(\operatorname{Cauchy}(0,1)\): variance undefined"),
  (r"Distribution of \(\tfrac{(n-1)S^2}{\sigma^2}\) for normal samples?", r"\(\chi^2_{n-1}\)"),
  (r"CLT sample size for \(\Pr(\lvert\overline{X}-\mu\rvert\le\delta)\ge0.95\)?", r"\(n\ge\big(\tfrac{1.96\sigma}{\delta}\big)^2\), rounded up")],
)

PRE_E = (r"Expectation of a function", r"\(\mathbb{E}[g(X)]=\sum_xg(x)\,p_X(x)\) for a discrete variable, or \(\int g(x)f_X(x)\,dx\) for a continuous one. You weight each value of \(g\) by its probability.")
PRE_SUM = (r"Mean and variance of a sum", r"For independent \(X_1,\dots,X_n\) each with mean \(\mu\) and variance \(\sigma^2\): \(\mathbb{E}[X_1+\cdots+X_n]=n\mu\) and \(\operatorname{Var}(X_1+\cdots+X_n)=n\sigma^2\). Variances add only because they are independent.")
PRE_STD = (r"Standardising and \(F_Z\)", r"If \(W\) has mean \(m\) and SD \(s\), then \(\tfrac{W-m}{s}\) has mean 0 and SD 1. \(F_Z(z)=\Pr(Z\le z)\) for \(Z\sim\operatorname{Normal}(0,1)\), and by symmetry \(F_Z(-z)=1-F_Z(z)\).")

LESSONS = [
dict(id='w8-mgf', sub='w8-mgf', subname='Moment generating functions and Chernoff bounds', title='Moment generating functions: one function that stores a whole distribution', mins=40,
 lead=r'What \(M_X(\lambda)=\mathbb{E}[e^{\lambda X}]\) is, how to read a PMF back from it, how to pull out moments, why sums become products, and how it gives the Chernoff bound.',
 pre=[PRE_E, (r"Rules for \(e\)", r"\(e^0=1\), \(e^ae^b=e^{a+b}\) and \((e^a)^n=e^{na}\). So \(e^{2\lambda}\cdot e^{3\lambda}=e^{5\lambda}\)."),
  (r"The series for \(e^u\)", r"\(e^u=1+u+\tfrac{u^2}{2!}+\tfrac{u^3}{3!}+\cdots\). For example \(e^{0.1}\approx1+0.1+0.005=1.105\)."),
  (r"Independence and products", r"If \(U\) and \(V\) are independent, \(\mathbb{E}[UV]=\mathbb{E}[U]\,\mathbb{E}[V]\). This one fact makes MGFs of sums easy.")],
 big=r"""A distribution is a list of values and their probabilities. The **moment generating function** packs that whole list into one function of a helper variable \(\lambda\):
$$M_X(\lambda)=\mathbb{E}\big[e^{\lambda X}\big].$$
Why bother? Three reasons. (1) Its series expansion contains **every moment** \(\mathbb{E}[X],\mathbb{E}[X^2],\dots\). (2) For **independent sums** the MGF is just a **product**, so you never need messy convolutions. (3) It gives **Chernoff bounds** and the proof of the **CLT**. Two variables with the same MGF have the same distribution, so the MGF is a true fingerprint.""",
 analogy=r"""Think of a barcode on a parcel. Each value \(x\) of \(X\) becomes one stripe \(e^{\lambda x}\), and its thickness is the probability \(p_X(x)\). Scanning the barcode (reading the exponents and the coefficients) tells you exactly what is inside. Joining two independent parcels multiplies their barcodes.""",
 defn=r"""The MGF of \(X\) is \(M_X(\lambda)=\mathbb{E}[e^{\lambda X}]\), which is \(\sum_x p_X(x)e^{\lambda x}\) for a discrete \(X\) and \(\int f_X(x)e^{\lambda x}\,dx\) for a continuous \(X\).""",
 tiny=r"""\(X\) takes \(-1,0,2\) with probabilities \(\tfrac12,\tfrac14,\tfrac14\). Weight each \(e^{\lambda x}\) by its probability:
$$M_X(\lambda)=\tfrac12e^{-\lambda}+\tfrac14e^{0}+\tfrac14e^{2\lambda}=0.5e^{-\lambda}+0.25+0.25e^{2\lambda}.$$
Check: at \(\lambda=0\) every \(e^{\dots}\) is 1, so \(M_X(0)=0.5+0.25+0.25=1\) ✓. This is true for every MGF.""",
 layers=[('reading the PMF back from an MGF', r"""Go backwards: each term \(c\,e^{a\lambda}\) says '\(X=a\) with probability \(c\)'. A term with no \(e\) is \(e^{0\cdot\lambda}\), so it is \(\Pr(X=0)\).

Example: \(M_X(\lambda)=\tfrac15e^{-3\lambda}+\tfrac12+\tfrac{3}{10}e^{\lambda}\). So \(\Pr(X=-3)=\tfrac15\), \(\Pr(X=0)=\tfrac12\), \(\Pr(X=1)=\tfrac3{10}\). The coefficients add to 1 ✓.

Exam setters **scramble the order of the terms** (for example they write \(e^{-\lambda}\) after the constant). Always match by the exponent, never by position."""),
  ('moments from the MGF', r"""Expand \(e^{\lambda X}=1+\lambda X+\tfrac{\lambda^2X^2}{2!}+\cdots\) and take expectations term by term:
$$M_X(\lambda)=1+\lambda\,\mathbb{E}[X]+\frac{\lambda^2}{2!}\mathbb{E}[X^2]+\frac{\lambda^3}{3!}\mathbb{E}[X^3]+\cdots$$
So \(\mathbb{E}[X^k]\) is the coefficient of \(\tfrac{\lambda^k}{k!}\). Equivalently \(\mathbb{E}[X^k]=M_X^{(k)}(0)\), the \(k\)-th derivative at 0.

Example: \(X\sim\operatorname{Normal}(0,\sigma^2)\) has \(M_X(\lambda)=e^{\sigma^2\lambda^2/2}=1+\tfrac{\sigma^2\lambda^2}{2}+\tfrac{\sigma^4\lambda^4}{8}+\cdots\). The \(\lambda^4\) coefficient is \(\tfrac{\sigma^4}{8}=\tfrac{3\sigma^4}{4!}\), so \(\mathbb{E}[X^4]=3\sigma^4\). Odd moments are 0 (no odd powers)."""),
  ('sums of independent variables: multiply', r"""If \(X_1,X_2\) are independent, \(e^{\lambda(X_1+X_2)}=e^{\lambda X_1}e^{\lambda X_2}\), and independence lets the expectation split:
$$M_{X_1+X_2}(\lambda)=M_{X_1}(\lambda)\,M_{X_2}(\lambda),\qquad M_{X_1+\cdots+X_n}(\lambda)=M_X(\lambda)^n\ \text{(i.i.d.)}.$$
Example: \(X\) is \(1\) or \(2\) with probability \(\tfrac12\) each, so \(M_X=\tfrac12e^{\lambda}+\tfrac12e^{2\lambda}\). For two copies,
$$M_{X_1+X_2}=\tfrac14e^{2\lambda}+\tfrac12e^{3\lambda}+\tfrac14e^{4\lambda},$$
so the sum is 2, 3, 4 with probabilities \(\tfrac14,\tfrac12,\tfrac14\).

Shift and scale: \(M_{aX+b}(\lambda)=e^{b\lambda}M_X(a\lambda)\). In particular the centred variable has \(M_{X-\mu}(\lambda)=e^{-\mu\lambda}M_X(\lambda)\)."""),
  ('the Chernoff bound', r"""Markov's inequality on the positive variable \(e^{\lambda X}\) gives, for any \(\lambda\gt0\),
$$\Pr(X\gt t)=\Pr\big(e^{\lambda X}\gt e^{\lambda t}\big)\le\frac{M_X(\lambda)}{e^{\lambda t}}.$$
You then pick the \(\lambda\) that makes the bound smallest. For a centred \(\operatorname{Bernoulli}(\tfrac12)\) (values \(\pm\tfrac12\)) the MGF is \(\tfrac{e^{\lambda/2}+e^{-\lambda/2}}{2}\le e^{\lambda^2/4}\) (the bound used in the lectures). For a sum of \(n\) copies, choosing the best \(\lambda\) gives, for \(Y\sim\operatorname{Binomial}(n,\tfrac12)\):
$$\Pr\Big(Y\gt\frac n2+\frac{n\delta}{2}\Big)\le e^{-n\delta^2/4}\qquad\text{versus Chebyshev }\ \frac{1}{n\delta^2}.$$
With \(n=100\) and \(\delta=0.6\): Chebyshev gives \(0.028\), Chernoff gives \(e^{-9}\approx1.23\times10^{-4}\), and the true value is about \(1.35\times10^{-10}\). Chernoff falls **exponentially** in \(n\); Chebyshev only like \(\tfrac1n\).""")],
 formula=r"""$$M_X(\lambda)=\mathbb{E}\big[e^{\lambda X}\big],\qquad \mathbb{E}[X^k]=M_X^{(k)}(0),\qquad M_{X_1+\cdots+X_n}(\lambda)=M_X(\lambda)^n,\qquad \Pr(X\gt t)\le e^{-\lambda t}M_X(\lambda)$$""",
 symbols=[(r"\(\lambda\)", r"a helper number (not a parameter of \(X\)); the MGF is a function of it"), (r"\(M_X(\lambda)\)", r"the MGF of \(X\) evaluated at \(\lambda\)"), (r"\(M_X^{(k)}(0)\)", r"the \(k\)-th derivative of the MGF at \(\lambda=0\)"), (r"\(\mathbb{E}[X^k]\)", r"the \(k\)-th moment"), (r"\(t\)", r"the threshold in the tail probability \(\Pr(X\gt t)\)")],
 checks=dict(
  big=dict(q=r"Why is the MGF so useful for sums of independent variables?", o=[r"The MGF of the sum is the product of the MGFs", r"The MGF of the sum is the sum of the MGFs", r"Sums have no MGF", r"It only works for normal variables"], a=0, e=r"\(e^{\lambda(X_1+X_2)}=e^{\lambda X_1}e^{\lambda X_2}\) and independence splits the expectation into a product."),
  tiny=dict(t='num', q=r"\(X\) is 1 with probability 0.3 and 0 otherwise. What is \(M_X(0)\)?", a=1, e=r"\(M_X(0)=0.7+0.3=1\). Every MGF equals 1 at \(\lambda=0\)."),
  L1=dict(t='num', q=r"\(M_X(\lambda)=0.2e^{-2\lambda}+0.5+0.3e^{4\lambda}\). Find \(\Pr(X=0)\).", a=0.5, e=r"The constant term is the coefficient of \(e^{0\cdot\lambda}\): \(\Pr(X=0)=0.5\)."),
  L2=dict(t='num', q=r"\(X\sim\operatorname{Normal}(0,9)\). Find \(\mathbb{E}[X^4]\).", a=3*81, e=r"\(\mathbb{E}[X^4]=3\sigma^4=3\cdot81=243\)."),
  L3=dict(q=r"\(M_X(\lambda)=0.4+0.6e^{\lambda}\) and \(X_1,X_2,X_3\) are i.i.d. copies. The MGF of \(X_1+X_2+X_3\) is", o=[r"\((0.4+0.6e^{\lambda})^3\)", r"\(3(0.4+0.6e^{\lambda})\)", r"\(0.4+0.6e^{3\lambda}\)", r"\(0.4^3+0.6^3e^{3\lambda}\)"], a=0, e=r"Independent sum: multiply, so cube. This is the MGF of \(\operatorname{Binomial}(3,0.6)\). Option [[C]] is the MGF of \(3X\), not of a sum of three copies."),
  L4=dict(q=r"Which statement about the Chernoff bound is true?", o=[r"It holds for every \(\lambda\gt0\), so you choose the best \(\lambda\)", r"It only holds at \(\lambda=1\)", r"It is always weaker than Chebyshev", r"It gives the exact probability"], a=0, e=r"\(\Pr(X\gt t)\le e^{-\lambda t}M_X(\lambda)\) for every positive \(\lambda\). Minimising over \(\lambda\) gives the sharpest bound, which for sums falls exponentially in \(n\)."),
  formula=dict(t='num', q=r"\(M_X(\lambda)=e^{2\lambda+3\lambda^2}\). Find \(\operatorname{Var}(X)\).", a=6, e=r"This is \(e^{\mu\lambda+\sigma^2\lambda^2/2}\) with \(\mu=2\) and \(\tfrac{\sigma^2}{2}=3\), so \(\sigma^2=6\).")),
 traps=[r"Matching PMF entries by the **position** of terms instead of their **exponents**. Setters reorder the terms on purpose.",
  r"Forgetting the \(k!\): the coefficient of \(\lambda^4\) is \(\tfrac{\mathbb{E}[X^4]}{4!}\), not \(\mathbb{E}[X^4]\).",
  r"Adding MGFs for a sum. You **multiply** them. And \(M_{2X}(\lambda)=M_X(2\lambda)\) is not \(M_X(\lambda)^2\).",
  r"Reading \(e^{8\lambda^2}\) as variance 8. It is \(\tfrac{\sigma^2}{2}=8\), so \(\sigma^2=16\)."],
 summary=[r"\(M_X(\lambda)=\mathbb{E}[e^{\lambda X}]\): coefficient of \(e^{a\lambda}\) is \(\Pr(X=a)\).", r"Moments: \(k!\) times the coefficient of \(\lambda^k\); independent sums multiply MGFs.", r"Chernoff: \(\Pr(X\gt t)\le e^{-\lambda t}M_X(\lambda)\), best \(\lambda\), exponential decay."],
 trick=r"**'Exponent = value, coefficient = probability; sums multiply.'**",
 practice=dict(q=r"\(X\) is \(-1\) or \(1\) with probability \(\tfrac12\) each. \(Y=X_1+X_2\) for i.i.d. copies. Find \(M_Y(\lambda)\), the PMF of \(Y\), and \(\mathbb{E}[Y^2]\) from the MGF.", sol=r"""\(M_X=\tfrac12e^{-\lambda}+\tfrac12e^{\lambda}\), so
$$M_Y=\Big(\tfrac12e^{-\lambda}+\tfrac12e^{\lambda}\Big)^2=\tfrac14e^{-2\lambda}+\tfrac12+\tfrac14e^{2\lambda}.$$
So \(Y=-2,0,2\) with probabilities \(\tfrac14,\tfrac12,\tfrac14\). Second derivative at 0: \(\tfrac14\cdot4+\tfrac14\cdot4=2\), so \(\mathbb{E}[Y^2]=2\) (which matches \(\operatorname{Var}(Y)=1+1\)).""")),

dict(id='w8-clt', sub='w8-clt', subname='The Central Limit Theorem', title='The Central Limit Theorem: why sums and averages turn normal', mins=40, widget='clt',
 lead=r'Turn any question about a sum or an average of many i.i.d. variables into a \(\operatorname{Normal}(0,1)\) question in four steps.',
 pre=[PRE_SUM, PRE_STD, (r"Mean and variance of common variables", r"\(\operatorname{Bernoulli}(p)\): \(p\) and \(p(1-p)\). \(\operatorname{Poisson}(m)\): \(m\) and \(m\). \(\operatorname{Exp}(\beta)\): \(\tfrac1\beta\) and \(\tfrac1{\beta^2}\). Fair die: 3.5 and \(\tfrac{35}{12}\)."),
  (r"Counting with indicators", r"'Number of sixes in 3600 rolls' is \(X_1+\cdots+X_{3600}\), where \(X_i=1\) if roll \(i\) is a six and 0 otherwise.")],
 big=r"""Add up many independent random pieces and something surprising happens: the total has a **bell-shaped (normal) distribution**, whatever shape one piece had. A single die is flat, a single exponential is lopsided, a single coin has only two values, but the sum of 100 of them looks normal.

This is the **Central Limit Theorem (CLT)**. It lets you answer 'probability that 1000 tosses give at most 520 heads' with one \(z\)-value and the normal table, instead of adding up hundreds of binomial terms.""",
 analogy=r"""Think of a bag of 1 kg of rice. Each grain's weight is a little random, and the grains are all different. But the bag's total weight wobbles in a smooth bell shape around the average, because the many small ups and downs mostly cancel. Thousands of small independent nudges always produce a bell.""",
 defn=r"""If \(X_1,\dots,X_n\) are i.i.d. with mean \(\mu\) and variance \(\sigma^2\), then for large \(n\) the standardised sum \(\dfrac{X_1+\cdots+X_n-n\mu}{\sigma\sqrt n}\) is approximately \(\operatorname{Normal}(0,1)\).""",
 tiny=r"""Toss a fair coin 100 times. \(S\) is the number of heads. One toss: \(\mu=\tfrac12\), \(\sigma^2=\tfrac14\), \(\sigma=\tfrac12\).

Sum: mean \(n\mu=50\), SD \(\sigma\sqrt n=\tfrac12\cdot10=5\).

\(\Pr(S\le55)\approx F_Z\big(\tfrac{55-50}{5}\big)=F_Z(1)\approx0.8413\).""",
 layers=[('the four-step recipe for sums', r"""1. Write the count or total as a sum \(S=X_1+\cdots+X_n\) of i.i.d. pieces.
2. Find \(\mu\) and \(\sigma\) for **one** piece.
3. The sum has mean \(n\mu\) and SD \(\sigma\sqrt n\). Standardise: \(z=\tfrac{s-n\mu}{\sigma\sqrt n}\).
4. Read \(F_Z(z)\). Use \(1-F_Z(z)\) for 'more than'.

Example: a fair die is rolled 3600 times; \(S\) is the number of sixes. One roll: \(\mu=\tfrac16\), \(\sigma^2=\tfrac16\cdot\tfrac56=\tfrac5{36}\). Sum: mean 600, SD \(\sqrt{3600\cdot\tfrac5{36}}=10\sqrt5\approx22.36\).
$$\Pr(S\le630)\approx F_Z\Big(\frac{30}{10\sqrt5}\Big)=F_Z(1.342)\approx0.91.$$"""),
  ('the same recipe for averages', r"""The sample mean \(\overline{X}=\tfrac Sn\) has mean \(\mu\) and SD \(\tfrac{\sigma}{\sqrt n}\). So
$$\frac{\overline{X}-\mu}{\sigma/\sqrt n}\approx\operatorname{Normal}(0,1).$$
This is the same number as the sum version (divide top and bottom by \(n\)).

Two-sided questions ('at least 0.4 away from the mean') use both tails:
$$\Pr(\lvert\overline{X}-\mu\rvert\ge\delta)\approx2\Big(1-F_Z\Big(\frac{\delta\sqrt n}{\sigma}\Big)\Big)=1-F_Z(z)+F_Z(-z).$$
Example: sleep hours with \(\mu=10\), \(\sigma=2\), \(n=100\), \(\delta=0.4\): \(z=\tfrac{0.4\cdot10}{2}=2\), so the probability is \(1-F_Z(2)+F_Z(-2)\approx0.0455\)."""),
  ('counts and waiting times', r"""- **Binomial** \((n,p)\) is a sum of \(n\) Bernoulli pieces: mean \(np\), variance \(np(1-p)\).
- **Poisson**: a sum of independent Poissons is Poisson, with the means adding. A big Poisson mean \(m\) is roughly \(\operatorname{Normal}(m,m)\).
- **Exponential lifetimes used one after another**: the total time is a sum of \(\operatorname{Exp}(\beta)\) pieces with \(\mu=\sigma=\tfrac1\beta\). For 100 bulbs with rate 0.05: mean 2000 hours, SD \(20\cdot10=200\).

The course answers **do not** use a continuity correction, so use the boundary value as given. The CLT is accurate when \(n\) is large and the sum's mean is not tiny. A sum with mean 2 (such as 50 pieces of \(\operatorname{Poisson}(0.04)\)) is still very skewed, so the CLT answer is rough."""),
  ('why it works: the MGF view', r"""Take a centred piece (mean 0, variance \(\sigma^2\)) and \(Y=\tfrac{X_1+\cdots+X_n}{\sqrt n}\). Then
$$M_Y(\lambda)=M_X\Big(\frac{\lambda}{\sqrt n}\Big)^n=\Big(1+\frac{\sigma^2\lambda^2}{2n}+\cdots\Big)^n\longrightarrow e^{\sigma^2\lambda^2/2},$$
which is the MGF of \(\operatorname{Normal}(0,\sigma^2)\). The scaling matters:
- divide the sum by \(n\) and the MGF goes to 1, the MGF of the constant 0 (this is the weak law of large numbers);
- divide by \(\sqrt n\) and you get a normal spread (the CLT).

Use the simulator below. Start with the skewed exponential at \(n=1\), then slide \(n\) up to 30. Watch the histogram of averages become a bell that matches the curve.""")],
 formula=r"""$$\frac{S-n\mu}{\sigma\sqrt n}\approx\operatorname{Normal}(0,1),\qquad \frac{\overline{X}-\mu}{\sigma/\sqrt n}\approx\operatorname{Normal}(0,1),\qquad \Pr(S\le s)\approx F_Z\Big(\frac{s-n\mu}{\sigma\sqrt n}\Big)$$""",
 symbols=[(r"\(S\)", r"the sum \(X_1+\cdots+X_n\)"), (r"\(\overline{X}\)", r"the sample mean \(\tfrac Sn\)"), (r"\(\mu,\ \sigma\)", r"mean and SD of **one** piece"), (r"\(n\)", r"number of pieces"), (r"\(F_Z\)", r"CDF of \(\operatorname{Normal}(0,1)\)")],
 checks=dict(
  big=dict(q=r"The CLT says the sum of many i.i.d. variables is approximately normal", o=[r"whatever the distribution of one variable (if it has a finite variance)", r"only if each variable is normal", r"only for Bernoulli variables", r"only when \(n\lt30\)"], a=0, e=r"That is the surprise: the shape of one piece does not matter, as long as the variance is finite."),
  tiny=dict(t='num', q=r"Fair coin, 400 tosses. What is the SD of the number of heads?", a=10, e=r"\(\sigma\sqrt n=\tfrac12\cdot20=10\)."),
  L1=dict(t='num', q=r"A fair coin is tossed 100 times. Use the CLT to find \(\Pr(S\gt60)\) (4 decimals).", a=1-_F(2), tol=0.001, e=r"Mean 50, SD 5, \(z=2\): \(1-F_Z(2)\approx0.0228\)."),
  L2=dict(q=r"\(\mu=50\), \(\sigma=10\), \(n=25\). The SD of \(\overline{X}\) is", o=[r"\(2\)", r"\(10\)", r"\(0.4\)", r"\(50\)"], a=0, e=r"\(\tfrac{\sigma}{\sqrt n}=\tfrac{10}{5}=2\). Option [[B]] forgets to divide by \(\sqrt n\)."),
  L3=dict(t='num', q=r"100 bulbs with lifetimes \(\operatorname{Exp}(0.05)\) are used one after another. What is the SD of the total time (hours)?", a=200, e=r"One bulb: \(\sigma=\tfrac1{0.05}=20\). Total: \(20\sqrt{100}=200\)."),
  L4=dict(q=r"\(X_i\) i.i.d. with mean 0 and variance \(\sigma^2\). Which scaling of \(X_1+\cdots+X_n\) converges to \(\operatorname{Normal}(0,\sigma^2)\)?", o=[r"Divide by \(\sqrt n\)", r"Divide by \(n\)", r"No scaling", r"Divide by \(n^2\)"], a=0, e=r"Dividing by \(n\) gives the constant 0 (the law of large numbers). Dividing by \(\sqrt n\) keeps the variance at \(\sigma^2\)."),
  formula=dict(t='num', q=r"\(X_i\sim\operatorname{Poisson}(4)\), \(n=100\). Using the CLT, find \(\Pr(\overline{X}\gt4.3)\) (4 decimals).", a=1-_F(0.3/(2/10)), tol=0.001, e=r"\(\sigma=2\), SD of the mean \(=0.2\), \(z=\tfrac{0.3}{0.2}=1.5\): \(1-F_Z(1.5)\approx0.0668\).")),
 traps=[r"Using \(\sigma\) for the sum instead of \(\sigma\sqrt n\) (or \(\tfrac{\sigma}{\sqrt n}\) for the mean).",
  r"Using the variance where the SD belongs: \(z=\tfrac{30}{125}\) is wrong when the variance is 125 and the SD is about 11.18.",
  r"Using one tail for a two-sided event 'at least \(\delta\) away'. That needs both tails.",
  r"Bernoulli variance is \(p(1-p)\), not \(p\). Poisson variance equals its mean."],
 summary=[r"Write the quantity as a sum of i.i.d. pieces; find one piece's \(\mu\) and \(\sigma\).", r"Sum: mean \(n\mu\), SD \(\sigma\sqrt n\). Mean: \(\mu\) and \(\tfrac{\sigma}{\sqrt n}\).", r"Standardise, then read \(F_Z\); two tails for 'away from'."],
 trick=r"**'Root n for the sum on top, root n for the mean below.'** Sum SD is \(\sigma\sqrt n\); mean SD is \(\tfrac{\sigma}{\sqrt n}\).",
 practice=dict(q=r"A call centre gets \(\operatorname{Poisson}(3)\) calls per minute, independently. Use the CLT to estimate the probability of more than 200 calls in one hour.", sol=r"""One minute: \(\mu=\sigma^2=3\). One hour (60 minutes): mean 180, SD \(\sqrt{180}\approx13.42\).
$$\Pr(S\gt200)\approx1-F_Z\Big(\frac{20}{13.42}\Big)=1-F_Z(1.49)\approx0.068.$$""")),

dict(id='w8-gamma', sub='w8-gamma', subname='Gamma, chi-square, beta and Cauchy', title='The distribution family: gamma, chi-square, beta, Cauchy and sums of normals', mins=40,
 lead=r'How the named distributions connect through sums, squares and ratios, and how to recognise each one from its shape.',
 pre=[(r"Exponential distribution", r"\(\operatorname{Exp}(\beta)\) has density \(\beta e^{-\beta x}\) for \(x\gt0\), mean \(\tfrac1\beta\) and variance \(\tfrac1{\beta^2}\). It models a waiting time."),
  (r"The gamma function", r"\(\Gamma(\alpha)=\int_0^\infty x^{\alpha-1}e^{-x}dx\). It is a smooth factorial: \(\Gamma(n)=(n-1)!\), so \(\Gamma(4)=6\). Also \(\Gamma(\tfrac12)=\sqrt\pi\)."),
  (r"Proportional to", r"'\(f_X(x)\propto x^2e^{-x}\)' means \(f_X(x)=c\,x^2e^{-x}\) for the one constant \(c\) that makes the area 1."),
  (r"Variance of a linear combination", r"For independent \(X,Y\): \(\operatorname{Var}(aX+bY)=a^2\operatorname{Var}(X)+b^2\operatorname{Var}(Y)\). The signs of \(a,b\) do not matter.")],
 big=r"""The named distributions are not a random list. They form a **family tree**:
- add exponentials → **gamma**;
- square a standard normal → **chi-square with 1 degree of freedom**; add \(n\) of those → \(\chi^2_n\) (a gamma);
- combine normals linearly → **normal** again;
- the share \(\tfrac{X}{X+Y}\) of two gammas → **beta**;
- the ratio of two normals → **Cauchy**.

Quiz questions test these links ('what is the distribution of this sum?') and the mean and variance of each member.""",
 analogy=r"""Think of LEGO. The exponential is the basic brick. Stack \(n\) bricks and you get a gamma tower of height \(n\). A squared normal is a half-brick, so \(n\) of them make a tower of height \(\tfrac n2\): the chi-square. The beta asks 'what fraction of the total height is the first tower?'""",
 defn=r"""\(X\sim\operatorname{Gamma}(\alpha,\beta)\) means \(f_X(x)=\tfrac{\beta^\alpha}{\Gamma(\alpha)}x^{\alpha-1}e^{-\beta x}\) for \(x\gt0\), with shape \(\alpha\gt0\), rate \(\beta\gt0\), mean \(\tfrac\alpha\beta\) and variance \(\tfrac{\alpha}{\beta^2}\).""",
 tiny=r"""\(\operatorname{Gamma}(1,\beta)\) has density \(\beta e^{-\beta x}\): it **is** \(\operatorname{Exp}(\beta)\).

\(\operatorname{Gamma}(3,2)\): mean \(\tfrac32=1.5\), variance \(\tfrac{3}{4}=0.75\). It behaves like the total of 3 waiting times, each \(\operatorname{Exp}(2)\) with mean 0.5.""",
 layers=[('sums of exponentials and gammas', r"""With the **same rate** \(\beta\), shapes add:
$$\operatorname{Gamma}(\alpha_1,\beta)+\operatorname{Gamma}(\alpha_2,\beta)\sim\operatorname{Gamma}(\alpha_1+\alpha_2,\beta)\quad\text{(independent)}.$$
Proof by MGF: \(\big(1-\tfrac\lambda\beta\big)^{-\alpha_1}\big(1-\tfrac\lambda\beta\big)^{-\alpha_2}=\big(1-\tfrac\lambda\beta\big)^{-(\alpha_1+\alpha_2)}\).

So the sum of \(n\) i.i.d. \(\operatorname{Exp}(\beta)\) is \(\operatorname{Gamma}(n,\beta)\). Example: 100 bulbs with rate 0.05 give a total life \(\sim\operatorname{Gamma}(100,0.05)\), mean \(\tfrac{100}{0.05}=2000\), variance \(\tfrac{100}{0.0025}=40000\)."""),
  ('squares of normals: chi-square', r"""If \(Z\sim\operatorname{Normal}(0,1)\), then \(Z^2\sim\operatorname{Gamma}(\tfrac12,\tfrac12)\), called \(\chi^2_1\). More generally \(X\sim\operatorname{Normal}(0,\sigma^2)\) gives \(X^2\sim\operatorname{Gamma}\big(\tfrac12,\tfrac{1}{2\sigma^2}\big)\).

Adding \(n\) independent ones (same rate \(\tfrac12\)):
$$Z_1^2+\cdots+Z_n^2\sim\operatorname{Gamma}\Big(\frac n2,\frac12\Big)=\chi^2_n,\qquad \text{mean }\frac{n/2}{1/2}=n,\quad\text{variance }\frac{n/2}{1/4}=2n.$$
Example: for \(n=500\), the sum of squares has mean 500 and SD \(\sqrt{1000}\approx31.6\). The CLT then gives \(\Pr(\text{sum}\gt550)\approx1-F_Z(1.58)\approx0.06\)."""),
  ('linear combinations of normals', r"""If \(X_i\sim\operatorname{Normal}(\mu_i,\sigma_i^2)\) are independent and \(Y=a_1X_1+\cdots+a_nX_n\), then \(Y\) is **exactly** normal with
$$\mathbb{E}[Y]=\sum a_i\mu_i,\qquad \operatorname{Var}(Y)=\sum a_i^2\sigma_i^2.$$
Example: \(X_i\) i.i.d. \(\operatorname{Normal}(0,16)\) and \(Y=2X_1-X_2+3X_3+X_4\). Mean 0; variance \((4+1+9+1)\cdot16=240\). So \(Y\sim\operatorname{Normal}(0,240)\). A minus sign still adds variance."""),
  ('beta, Cauchy, and recognising shapes', r"""**Beta.** \(\operatorname{Beta}(\alpha,\beta)\) lives on \((0,1)\) with density \(\propto x^{\alpha-1}(1-x)^{\beta-1}\) and mean \(\tfrac{\alpha}{\alpha+\beta}\). If \(X\sim\operatorname{Gamma}(\alpha,\theta)\) and \(Y\sim\operatorname{Gamma}(\beta,\theta)\) are independent with the same rate, then \(\tfrac{X}{X+Y}\sim\operatorname{Beta}(\alpha,\beta)\). Example: shapes 2 and 5 give mean \(\tfrac27\approx0.286\).

**Cauchy.** If \(X,Y\) are i.i.d. \(\operatorname{Normal}(0,\sigma^2)\), then \(\tfrac XY\sim\operatorname{Cauchy}(0,1)\). It looks like a bell but its tails are so heavy that the **mean, variance and MGF are all undefined**.

**Recognising a PDF plot:** support inside \([0,1]\) → beta (it can even be U-shaped); symmetric bell on the whole line → normal (Cauchy if the tails are very fat); positive values with a long right tail → gamma (or exponential if it starts at its peak).""")],
 formula=r"""$$\begin{aligned}&\textstyle\sum_{i=1}^n\operatorname{Exp}(\beta)\sim\operatorname{Gamma}(n,\beta), && Z_1^2+\cdots+Z_n^2\sim\chi^2_n=\operatorname{Gamma}\big(\tfrac n2,\tfrac12\big),\\ &\textstyle\sum a_iX_i\sim\operatorname{Normal}\big(\sum a_i\mu_i,\ \sum a_i^2\sigma_i^2\big), && \tfrac{X}{X+Y}\sim\operatorname{Beta}(\alpha,\beta),\quad \tfrac{X}{Y}\sim\operatorname{Cauchy}(0,1)\end{aligned}$$""",
 symbols=[(r"\(\alpha\)", r"shape parameter of a gamma (first parameter of a beta)"), (r"\(\beta\)", r"rate parameter of a gamma (second parameter of a beta)"), (r"\(\chi^2_n\)", r"chi-square with \(n\) degrees of freedom"), (r"\(a_i\)", r"the constant multiplying \(X_i\) in a linear combination"), (r"\(\Gamma(\alpha)\)", r"the gamma function, \((\alpha-1)!\) for whole numbers")],
 checks=dict(
  big=dict(q=r"Adding \(n\) i.i.d. exponential waiting times gives", o=[r"a gamma distribution", r"a beta distribution", r"an exponential with rate \(n\beta\)", r"a Cauchy distribution"], a=0, e=r"\(\operatorname{Gamma}(n,\beta)\). Option [[C]] is the **minimum** of \(n\) exponentials, not the sum."),
  tiny=dict(t='num', q=r"Find the variance of \(\operatorname{Gamma}(6,3)\).", a=6/9, tol=0.002, e=r"\(\tfrac{\alpha}{\beta^2}=\tfrac69\approx0.667\)."),
  L1=dict(q=r"\(X\sim\operatorname{Gamma}(2,4)\) and \(Y\sim\operatorname{Gamma}(5,4)\), independent. \(X+Y\) is", o=[r"\(\operatorname{Gamma}(7,4)\)", r"\(\operatorname{Gamma}(7,8)\)", r"\(\operatorname{Gamma}(10,4)\)", r"not a gamma"], a=0, e=r"Same rate, so the shapes add: \(2+5=7\). The rate stays 4."),
  L2=dict(t='num', q=r"\(Z_1,\dots,Z_{20}\) i.i.d. \(\operatorname{Normal}(0,1)\). Find \(\operatorname{Var}(Z_1^2+\cdots+Z_{20}^2)\).", a=40, e=r"\(\chi^2_{20}\) has variance \(2n=40\)."),
  L3=dict(t='num', q=r"\(X,Y\) i.i.d. \(\operatorname{Normal}(1,4)\). Find \(\operatorname{Var}(3X-2Y)\).", a=9*4+4*4, e=r"\(9\cdot4+4\cdot4=52\). The minus sign is squared away."),
  L4=dict(q=r"\(X,Y\) i.i.d. \(\operatorname{Normal}(0,9)\). The variance of \(\tfrac XY\) is", o=[r"undefined", r"1", r"9", r"0"], a=0, e=r"\(\tfrac XY\sim\operatorname{Cauchy}(0,1)\), which has no mean and no variance."),
  formula=dict(t='num', q=r"\(X\sim\operatorname{Gamma}(3,\tfrac12)\) and \(Y\sim\operatorname{Gamma}(1,\tfrac12)\), independent. Find \(\mathbb{E}\big[\tfrac{X}{X+Y}\big]\).", a=3/4, tol=0.002, e=r"\(\operatorname{Beta}(3,1)\): mean \(\tfrac{3}{4}=0.75\).")),
 traps=[r"Using the scale instead of the rate: \(\operatorname{Gamma}(\alpha,\beta)\) has mean \(\tfrac\alpha\beta\), not \(\alpha\beta\).",
  r"Adding gammas with **different** rates. The shape rule needs the same rate.",
  r"Subtracting variances for \(X-Y\). Variances always add.",
  r"Giving a number for the variance of a Cauchy. It is undefined."],
 summary=[r"Exponentials add to gamma; same rate means the shapes add.", r"Squared standard normals add to \(\chi^2_n\): mean \(n\), variance \(2n\).", r"Linear combinations of normals are normal; \(\tfrac{X}{X+Y}\) is beta; \(\tfrac XY\) is Cauchy."],
 trick=r"**'Add exps, get gamma; square normals, get chi; share of gammas, get beta; ratio of normals, get Cauchy.'**",
 practice=dict(q=r"\(X_1,\dots,X_8\) i.i.d. \(\operatorname{Normal}(0,1)\). Name the distribution of \(W=X_1^2+\cdots+X_8^2\), give its mean and variance, and say whether \(\Pr(W\gt8)\) is above or below \(\tfrac12\).", sol=r"""\(W\sim\chi^2_8=\operatorname{Gamma}(4,\tfrac12)\). Mean \(\tfrac{4}{1/2}=8\), variance \(\tfrac{4}{1/4}=16\).

A gamma has a long right tail, so its median is below its mean, and \(\Pr(W\gt8)\) is a little **below** \(\tfrac12\) (it is about 0.43).""")),

dict(id='w8-mean', sub='w8-mean', subname='Distribution of the sample mean and sample size', title='The sample mean: its distribution, and how many samples you need', mins=40,
 lead=r'\(\overline{X}\) is a random variable with SD \(\tfrac{\sigma}{\sqrt n}\). Use that to find probabilities about averages and the smallest \(n\) that meets an accuracy target, by the CLT or by Chebyshev.',
 pre=[(r"Sample mean and sample variance", r"\(\overline{X}=\tfrac{X_1+\cdots+X_n}{n}\) and \(S^2=\tfrac{1}{n-1}\sum(X_i-\overline{X})^2\). Each changes from sample to sample, so each is a random variable."),
  (r"Scaling the variance", r"\(\operatorname{Var}(cX)=c^2\operatorname{Var}(X)\). So \(\operatorname{Var}\big(\tfrac Sn\big)=\tfrac{1}{n^2}\cdot n\sigma^2=\tfrac{\sigma^2}{n}\)."),
  (r"Chebyshev's inequality", r"\(\Pr(\lvert W-\mathbb{E}W\rvert\ge\delta)\le\tfrac{\operatorname{Var}(W)}{\delta^2}\) for any \(W\) with a finite variance."),
  (r"Critical values", r"\(F_Z(1.645)=0.95\), \(F_Z(1.96)=0.975\), \(F_Z(2.58)\approx0.995\). So \(\Pr(\lvert Z\rvert\le1.96)=0.95\) and \(\Pr(\lvert Z\rvert\le2.58)\approx0.99\).")],
 big=r"""When you average \(n\) measurements, the average itself is random: a new sample gives a new \(\overline{X}\). Its centre is the true mean \(\mu\), and its spread is \(\tfrac{\sigma}{\sqrt n}\), which **shrinks** as \(n\) grows. If the data are normal, \(\overline{X}\) is exactly normal; otherwise the CLT makes it approximately normal.

This answers two kinds of quiz questions: 'what is the chance the average lands in this range?' and 'how large must \(n\) be so that the average is within \(\delta\) of \(\mu\) with probability at least \(1-\alpha\)?'""",
 analogy=r"""A cheap bathroom scale is off by up to a kilogram each time. Weigh yourself 4 times and average: the error halves. Weigh 100 times: the error is a tenth. To halve the error again you need **four times** as many readings, because of the square root.""",
 defn=r"""For i.i.d. normal samples, \(\overline{X}\sim\operatorname{Normal}\big(\mu,\tfrac{\sigma^2}{n}\big)\) exactly; for other i.i.d. samples with a finite variance, this holds approximately for large \(n\) (CLT).""",
 tiny=r"""Egg weights are \(\operatorname{Normal}(70,4)\) grams, packed 4 to a box. The box mean has \(\mathbb{E}[\overline{X}]=70\) and \(\operatorname{Var}(\overline{X})=\tfrac44=1\), so \(\overline{X}\sim\operatorname{Normal}(70,1)\).
$$\Pr(\overline{X}\gt68.5)=\Pr(Z\gt-1.5)=1-F_Z(-1.5)=F_Z(1.5)\approx0.933.$$""",
 layers=[('probabilities about an average', r"""Standardise each end with the SD of the mean, \(\tfrac{\sigma}{\sqrt n}\):
$$\Pr(a\lt\overline{X}\lt b)\approx F_Z\Big(\frac{b-\mu}{\sigma/\sqrt n}\Big)-F_Z\Big(\frac{a-\mu}{\sigma/\sqrt n}\Big).$$
Example: speeds \(\operatorname{Normal}(36,4)\), \(n=20\). SD of the mean \(=\tfrac{2}{\sqrt{20}}\). Then \(\tfrac{38-36}{2/\sqrt{20}}=\sqrt{20}\) and \(\tfrac{35-36}{2/\sqrt{20}}=-\sqrt5\), so the answer is \(F_Z(\sqrt{20})-F_Z(-\sqrt5)\approx0.987\). The interval is not symmetric, so the two \(z\)-values differ."""),
  ('how many samples: the CLT method', r"""Target: \(\Pr(\lvert\overline{X}-\mu\rvert\le\delta)\ge1-\alpha\). By the CLT this is \(2F_Z\big(\tfrac{\delta\sqrt n}{\sigma}\big)-1\ge1-\alpha\), so
$$\frac{\delta\sqrt n}{\sigma}\ge z_{\alpha/2}\quad\Longrightarrow\quad n\ge\Big(\frac{z_{\alpha/2}\,\sigma}{\delta}\Big)^2,$$
where \(z_{\alpha/2}\) is 1.96 for 95% and 2.58 for 99%. **Round up** to the next whole number.

Example: delivery times \(\operatorname{Exp}\) with mean 30 (so \(\sigma=30\)), \(\delta=2\), 95%: \(n\ge\big(\tfrac{1.96\cdot30}{2}\big)^2=864.36\), so \(n=865\)."""),
  ('how many samples: the Chebyshev (WLLN) method', r"""Chebyshev on \(\overline{X}\) gives \(\Pr(\lvert\overline{X}-\mu\rvert\ge\delta)\le\tfrac{\sigma^2}{n\delta^2}\). To make this at most \(\alpha\):
$$n\ge\frac{\sigma^2}{\alpha\,\delta^2}.$$
It is guaranteed (no approximation) but very cautious. Example with \(\sigma=1\), \(\delta=0.01\), \(\alpha=0.01\): Chebyshev needs \(n\ge\tfrac{1}{0.01\cdot0.0001}=1{,}000{,}000\), while the CLT needs only \(\big(\tfrac{2.58}{0.01}\big)^2=66{,}564\). When a question says 'use the weak law of large numbers', it means this Chebyshev method."""),
  ('the sample variance and chi-square', r"""For normal samples the theorem says:
- \(\overline{X}\sim\operatorname{Normal}\big(\mu,\tfrac{\sigma^2}{n}\big)\);
- \(\tfrac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1}\) (one degree of freedom is used up by \(\overline{X}\));
- \(\overline{X}\) and \(S^2\) are independent.

So \(\mathbb{E}[S^2]=\sigma^2\) (because \(\chi^2_{n-1}\) has mean \(n-1\)) and \(\operatorname{Var}(S^2)=\tfrac{2\sigma^4}{n-1}\). Example: \(n=10\), \(\sigma^2=4\): \(\Pr(S^2\gt6)=\Pr\big(\chi^2_9\gt\tfrac{9\cdot6}{4}\big)=\Pr(\chi^2_9\gt13.5)\approx0.141\).""")],
 formula=r"""$$\overline{X}\sim\operatorname{Normal}\Big(\mu,\frac{\sigma^2}{n}\Big),\qquad n_{\text{CLT}}\ge\Big(\frac{z_{\alpha/2}\sigma}{\delta}\Big)^2,\qquad n_{\text{Cheb}}\ge\frac{\sigma^2}{\alpha\delta^2},\qquad \frac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1}$$""",
 symbols=[(r"\(\delta\)", r"the allowed error \(\lvert\overline{X}-\mu\rvert\)"), (r"\(\alpha\)", r"the allowed failure probability (for example 0.05)"), (r"\(z_{\alpha/2}\)", r"the value with \(F_Z(z)=1-\tfrac\alpha2\): 1.96 for 95%, 2.58 for 99%"), (r"\(\tfrac{\sigma}{\sqrt n}\)", r"the SD of \(\overline{X}\) (the 'standard error')"), (r"\(S^2\)", r"the sample variance with divisor \(n-1\)")],
 checks=dict(
  big=dict(q=r"To halve the SD of \(\overline{X}\), you must multiply \(n\) by", o=[r"4", r"2", r"\(\sqrt2\)", r"8"], a=0, e=r"The SD is \(\tfrac{\sigma}{\sqrt n}\). Halving it needs \(\sqrt n\) to double, so \(n\) must be 4 times larger."),
  tiny=dict(t='num', q=r"Egg example: find \(\Pr(\overline{X}\lt71)\) (4 decimals).", a=_F(1), tol=0.001, e=r"\(z=\tfrac{71-70}{1}=1\): \(F_Z(1)\approx0.8413\)."),
  L1=dict(t='num', q=r"\(\operatorname{Normal}(100,225)\) data, \(n=9\). Find \(\Pr(95\lt\overline{X}\lt105)\) (4 decimals).", a=_F(1)-_F(-1), tol=0.001, e=r"SD of the mean \(=\tfrac{15}{3}=5\); \(z=\pm1\): \(2F_Z(1)-1\approx0.6827\)."),
  L2=dict(t='num', q=r"\(\sigma=10\), \(\delta=1\), 95% confidence. Smallest \(n\) by the CLT (use 1.96)?", a=385, e=r"\((19.6)^2=384.16\), round up to 385."),
  L3=dict(t='num', q=r"\(\sigma=10\), \(\delta=1\), \(\alpha=0.05\). Smallest \(n\) by Chebyshev?", a=2000, e=r"\(\tfrac{100}{0.05\cdot1}=2000\). Compare 385 from the CLT."),
  L4=dict(t='num', q=r"Normal samples with \(\sigma^2=5\) and \(n=11\). Find \(\mathbb{E}\big[\tfrac{10S^2}{5}\big]\).", a=10, e=r"\(\tfrac{(n-1)S^2}{\sigma^2}\sim\chi^2_{10}\), mean 10."),
  formula=dict(q=r"For normal samples, which of these is exactly \(\chi^2_{n-1}\)?", o=[r"\(\tfrac{(n-1)S^2}{\sigma^2}\)", r"\(\tfrac{S^2}{\sigma^2}\)", r"\(\tfrac{nS^2}{\sigma^2}\)", r"\(\tfrac{(n-1)S^2}{\sigma}\)"], a=0, e=r"Multiply by \(n-1\) and divide by the variance \(\sigma^2\), not the SD.")),
 traps=[r"Using \(\sigma\) instead of \(\tfrac{\sigma}{\sqrt n}\) when standardising an average.",
  r"Rounding \(n\) down. 384.16 means 385, not 384.",
  r"Using 1.96 for a 99% target. 99% two-sided needs 2.58.",
  r"Mixing up \(\alpha\) and \(1-\alpha\) in Chebyshev: the bound \(\tfrac{\sigma^2}{n\delta^2}\) must be at most the **failure** probability."],
 summary=[r"\(\overline{X}\) has mean \(\mu\) and SD \(\tfrac{\sigma}{\sqrt n}\); exactly normal for normal data.", r"CLT sample size \(\big(\tfrac{z\sigma}{\delta}\big)^2\); Chebyshev \(\tfrac{\sigma^2}{\alpha\delta^2}\) is larger; round up.", r"\(\tfrac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1}\), independent of \(\overline{X}\)."],
 trick=r"**'Four times the data, half the error.'**",
 practice=dict(q=r"Battery lives have \(\sigma=12\) hours. How many batteries must you test so that the sample mean is within 2 hours of the true mean with probability at least 99%? Answer by the CLT (use 2.58) and by Chebyshev.", sol=r"""CLT: \(n\ge\big(\tfrac{2.58\cdot12}{2}\big)^2=15.48^2=239.63\), so \(n=240\).

Chebyshev: \(n\ge\tfrac{144}{0.01\cdot4}=3600\).

The Chebyshev guarantee costs 15 times as many batteries.""")),
]

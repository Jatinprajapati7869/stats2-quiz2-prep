"""Week 3: every practice (PA) and graded (GA) assignment question, 8-step format. All numbers are recomputed below with sympy."""
import sympy as sp
from sympy import Rational as Rt, binomial, sqrt
TH_E = r"""**Expected value** is the long-run average: \(\mathbb{E}[X]=\sum_t t\,p_X(t)\). For a function, \(\mathbb{E}[g(X)]=\sum_t g(t)\,p_X(t)\), and for two variables \(\mathbb{E}[g(X,Y)]=\sum_{x,y}g(x,y)\,p_{XY}(x,y)\).
**Linearity always holds**, even without independence: \(\mathbb{E}[aX+bY+c]=a\mathbb{E}[X]+b\mathbb{E}[Y]+c\). If \(X,Y\) are independent then \(\mathbb{E}[XY]=\mathbb{E}[X]\,\mathbb{E}[Y]\).
Standard means: \(\operatorname{Bernoulli}(p)\): \(p\). \(\operatorname{Binomial}(n,p)\): \(np\). \(\operatorname{Geometric}(p)\): \(\tfrac1p\). \(\operatorname{Poisson}(\lambda)\): \(\lambda\). \(\operatorname{Uniform}\{a,\dots,b\}\): \(\tfrac{a+b}2\)."""
TH_V = r"""**Variance** measures the spread: \(\operatorname{Var}(X)=\mathbb{E}[X^2]-(\mathbb{E}[X])^2\), and \(\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)\).
**Covariance** measures how two variables move together: \(\operatorname{Cov}(X,Y)=\mathbb{E}[XY]-\mathbb{E}[X]\mathbb{E}[Y]\). It is bilinear, \(\operatorname{Cov}(X,X)=\operatorname{Var}(X)\), and \(\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)+2\operatorname{Cov}(X,Y)\). For independent variables the covariance is 0, so variances simply add.
**Correlation** is \(\rho=\tfrac{\operatorname{Cov}(X,Y)}{\sqrt{\operatorname{Var}(X)\operatorname{Var}(Y)}}\in[-1,1]\). Standard variances: \(\operatorname{Binomial}(n,p)\): \(np(1-p)\). \(\operatorname{Geometric}(p)\): \(\tfrac{1-p}{p^2}\). \(\operatorname{Poisson}(\lambda)\): \(\lambda\)."""
TH_C = r"""**Markov** (for \(X\ge0\) only): \(\Pr(X\ge c)\le\tfrac{\mathbb{E}[X]}{c}\).
**Chebyshev** (any \(X\) with mean \(\mu\) and variance \(\sigma^2\)): \(\Pr(\lvert X-\mu\rvert\ge c)\le\tfrac{\sigma^2}{c^2}\), or equivalently \(\Pr(\lvert X-\mu\rvert\lt c)\ge1-\tfrac{\sigma^2}{c^2}\). It is a bound, not the exact probability. To use it, centre the event at \(\mu\) and read off \(c\)."""
E_, V_, C_ = 'w3-expect', 'w3-var', 'w3-cheb'
QUESTIONS = []
def Q(**k): QUESTIONS.append(k)
def fl(v): return float(v)
def same(a, b): assert abs(float(a) - float(b)) < 1e-9, (a, b)

# ---------- verified numbers ----------
_n, _p = sp.symbols('n p', positive=True)
_s = sp.solve([_n * _p - Rt(5, 2), _n * _p * (1 - _p) - Rt(15, 8)], [_n, _p], dict=True)[0]; assert _s[_n] == 10 and _s[_p] == Rt(1, 4)
_EZ4 = sum((x * y + y**2) * Rt(x + y, 9) for x in range(3) for y in range(2)); assert _EZ4 == Rt(14, 9)
_f6 = lambda x, y: Rt(x * y + x + y + 1, 27); _S6 = [(x, y) for x in range(2) for y in range(1, 4)]
assert sum(_f6(*s) for s in _S6) == 1
_EX6 = sum(x * _f6(x, y) for x, y in _S6); _EY6 = sum(y * _f6(x, y) for x, y in _S6); _EXY6 = sum(x * y * _f6(x, y) for x, y in _S6)
assert (_EX6, _EY6, _EXY6, _EXY6 - _EX6 * _EY6) == (Rt(2, 3), Rt(20, 9), Rt(40, 27), 0)
_Xb = [(k, Rt(binomial(4, k), 16)) for k in range(5)]
def _cov7(U, V):
    pr = [(x, y, px * Rt(1, 3)) for x, px in _Xb for y in (1, 2, 3)]
    e = lambda g: sum(g(x, y) * q for x, y, q in pr)
    return e(lambda x, y: U(x, y) * V(x, y)) - e(U) * e(V)
_C7 = _cov7(lambda x, y: 2 * x + y, lambda x, y: x + y * y * x); assert _C7 == Rt(50, 3)
_T8 = {(1, -1): Rt(2, 17), (2, -1): Rt(5, 17), (0, 0): Rt(1, 17), (1, 0): Rt(2, 17), (0, 1): Rt(3, 17), (2, 1): Rt(4, 17)}; assert sum(_T8.values()) == 1
_e1 = sum(x * y * v for (x, y), v in _T8.items()); _e2 = sum((x * y)**2 * v for (x, y), v in _T8.items())
assert _e1 == Rt(-4, 17) and _e2 == Rt(38, 17) and _e2 - _e1**2 == Rt(630, 289); _SD8 = sqrt(_e2 - _e1**2)
assert 60 * (30 * Rt(1, 2) + 40 * Rt(3, 10) + 50 * Rt(1, 5)) == 2220 and 6 * Rt(11, 2) == 33

Q(src='PA', n=1, lesson=E_, q=r"If the expected value and variance of a binomial random variable \(X\) are \(\tfrac52\) and \(\tfrac{15}{8}\), find \(\Pr(X=10)\).",
 o=[r"\(\big(\tfrac34\big)^{10}\)", r"\(10\big(\tfrac34\big)^{10}\)", r"\(\big(\tfrac14\big)^{10}\)", r"\(10\big(\tfrac14\big)^{10}\)"], a=2,
 plain=r"Two facts about a binomial (its mean and its variance) pin down both of its settings. Find them, then compute one probability.",
 c=r"Binomial mean \(np\) and variance \(np(1-p)\); solve for \(n\) and \(p\).", th=TH_E + "\n\n" + TH_V,
 h=r"Divide the variance by the mean: you get \(1-p\).",
 s=[(r"\(np=\tfrac52\) and \(np(1-p)=\tfrac{15}{8}\).", r"These are the binomial mean and variance."), (r"Divide: \(1-p=\tfrac{15/8}{5/2}=\tfrac34\), so \(p=\tfrac14\).", r"The \(np\) cancels."), (r"\(n=\tfrac{5/2}{1/4}=10\).", r"Use the mean again."), (r"\(\Pr(X=10)=\binom{10}{10}\big(\tfrac14\big)^{10}\big(\tfrac34\big)^0=\big(\tfrac14\big)^{10}\).", r"All 10 trials must succeed. \(\binom{10}{10}=1\).")],
 w=r"\(\big(\tfrac14\big)^{10}\approx 9.5\times10^{-7}\) (all ten trials are successes).",
 x=[r"Uses \(p=\tfrac34\). That is \(1-p\), not \(p\).", r"Uses \(p=\tfrac34\) and a stray factor 10.", None, r"The factor \(\binom{10}{10}\) is 1, not 10. (The factor 10 would be \(\binom{10}{9}\).)"],
 tr=r"Mixing up \(p\) and \(1-p\), and writing \(\binom{10}{1}\) for \(\binom{10}{10}\). Check: the chance of ten successes cannot exceed the chance of any single success, \(\tfrac14\).",
 v=[(r"Mean \(3\), variance \(2.4\)", r"\(1-p=0.8\), \(p=0.2\), \(n=15\)."), (r"Ask \(\Pr(X=0)\) instead", r"\(\big(\tfrac34\big)^{10}\approx0.0563\)."), (r"Only the mean \(5\) is given and \(n=20\)", r"\(p=\tfrac14\). Same method with the mean alone.")],
 p=dict(t='num', q=r"A binomial has mean \(6\) and variance \(4.2\). Find \(n\).", a=20, e=r"\(1-p=0.7\), \(p=0.3\), \(n=\tfrac{6}{0.3}=20\)."),
 r=[r"Mean \(np\), variance \(np(1-p)\).", r"Variance over mean gives \(1-p\).", r"Then get \(n\), then use the pmf."], k=r"**'Divide to find the failure chance.'**")

Q(src='PA', n=2, t='num', lesson=V_, q=r"\(X\) and \(Y\) are independent geometric random variables with parameters \(\tfrac12\) and \(\tfrac14\). Find \(\operatorname{Var}(X+2Y)\).", a=50, ans=r"\(50\)",
 plain=r"Find the spread of a sum when the two parts are independent.", c=r"Variance of a geometric variable, and the variance of an independent sum \(\operatorname{Var}(aX+bY)=a^2\operatorname{Var}X+b^2\operatorname{Var}Y\).", th=TH_V,
 h=r"\(\operatorname{Var}(X)=\tfrac{1-p}{p^2}\). The coefficient 2 gets squared.",
 s=[(r"\(\operatorname{Var}(X)=\dfrac{1-\frac12}{(\frac12)^2}=2\).", r"Geometric variance with \(p=\tfrac12\)."), (r"\(\operatorname{Var}(Y)=\dfrac{1-\frac14}{(\frac14)^2}=12\).", r"Same formula with \(p=\tfrac14\)."), (r"\(\operatorname{Var}(X+2Y)=\operatorname{Var}(X)+2^2\operatorname{Var}(Y)=2+4\cdot12=50\).", r"Independent, so no covariance term. The constant 2 is squared.")],
 w=r"\(50\).", x=[(r"\(26\)", r"forgot to square the 2: \(2+2\cdot12\) (or similar)"), (r"\(14\)", r"used \(\operatorname{Var}(X)+\operatorname{Var}(Y)\)")],
 tr=r"Variance does not scale like the mean: \(\operatorname{Var}(2Y)=4\operatorname{Var}(Y)\), not \(2\operatorname{Var}(Y)\).",
 v=[(r"\(\operatorname{Var}(X-2Y)\)", r"Still \(50\): the minus sign is squared away when independent."), (r"\(\mathbb{E}[X+2Y]\)", r"\(\tfrac1{1/2}+2\cdot\tfrac1{1/4}=2+8=10\)."), (r"\(X\) and \(Y\) not independent with \(\operatorname{Cov}=1\)", r"Add \(2\cdot1\cdot2\cdot\operatorname{Cov}=4\): the result is 54.")],
 p=dict(t='num', q=r"\(X\sim\operatorname{Geometric}(\tfrac13)\) and \(Y\sim\operatorname{Poisson}(5)\) are independent. Find \(\operatorname{Var}(3X-Y)\).", a=9 * 6 + 5, e=r"\(\operatorname{Var}(X)=\tfrac{2/3}{1/9}=6\). So \(9\cdot6+1\cdot5=59\)."),
 r=[r"Know each variance formula.", r"Independent: add the variances.", r"Square every coefficient, including minus signs."], k=r"**'Coefficients get squared.'**")
same(2 + 4 * 12, 50)

Q(src='PA', n=3, t='num', lesson=E_, q=r"The number of spam messages \(X\) sent to a server in a day is \(\operatorname{Poisson}(21)\). Each message independently has probability \(\tfrac13\) of not being detected. Let \(Y\) be the number detected. Find \(\mathbb{E}[X+Y]\).", a=35, ans=r"\(35\)",
 plain=r"21 spam messages come in on average. Two thirds of them are caught. How many in total, counting messages and caught messages?",
 c=r"Linearity of expectation and conditional expectation of a binomial thinning.", th=TH_E + r"""

Tower rule: if \(Y\mid X\sim\operatorname{Binomial}(X,q)\), then \(\mathbb{E}[Y\mid X]=qX\), so \(\mathbb{E}[Y]=q\,\mathbb{E}[X]\).""",
 h=r"Given \(X=x\) messages, the detected count is \(\operatorname{Binomial}(x,\tfrac23)\). Its mean is \(\tfrac23x\).",
 s=[(r"\(\mathbb{E}[X]=21\) (Poisson mean).", r"Mean of a Poisson is \(\lambda\)."), (r"Detection chance is \(1-\tfrac13=\tfrac23\). Given \(X\), the mean of \(Y\) is \(\tfrac23X\).", r"Binomial mean \(np\)."), (r"\(\mathbb{E}[Y]=\tfrac23\cdot21=14\).", r"Average over \(X\). (In fact \(Y\sim\operatorname{Poisson}(14)\).)"), (r"\(\mathbb{E}[X+Y]=21+14=35\).", r"Linearity.")],
 w=r"\(35\).", x=[(r"\(21\)", r"only counted \(X\)"), (r"\(7\)", r"used the undetected share \(\tfrac13\) for \(Y\)"), (r"\(42\)", r"added \(\mathbb{E}[X]\) twice")],
 tr=r"Using the wrong probability. \(Y\) counts **detected** messages, and the given \(\tfrac13\) is for **not** detected.",
 v=[(r"\(\mathbb{E}[X-Y]\)", r"\(21-14=7\), the expected undetected count."), (r"\(X\sim\operatorname{Poisson}(30)\), detection \(0.9\)", r"\(\mathbb{E}[X+Y]=30+27=57\)."), (r"\(\operatorname{Var}(Y)\) when \(Y\sim\operatorname{Poisson}(14)\)", r"Equal to the mean: 14.")],
 p=dict(t='num', q=r"Orders per hour \(N\sim\operatorname{Poisson}(8)\). Each order is independently a gift with probability \(0.25\). Let \(G\) be the number of gift orders. Find \(\mathbb{E}[N+G]\).", a=10, e=r"\(\mathbb{E}[G]=0.25\cdot8=2\). So \(8+2=10\)."),
 r=[r"Linearity needs no independence.", r"Thinned count has mean \(q\,\mathbb{E}[X]\).", r"Check which probability is for detected."], k=r"**'Keep share times total.'**")
same(21 + Rt(2, 3) * 21, 35)

Q(src='PA', n=4, lesson=E_, q=r"Two random variables \(X\) and \(Y\) have joint pmf \(f_{XY}(x,y)=\tfrac19(x+y)\), for integers \(0\le x\le2\) and \(0\le y\le1\). Let \(Z=XY+Y^2\). Find \(\mathbb{E}[Z]\).",
 o=[r"\(\tfrac13\)", r"\(\tfrac43\)", r"\(\tfrac23\)", r"\(\tfrac{14}{9}\)"], a=3,
 plain=r"List all six \((x,y)\) pairs, compute \(Z\) for each, and average with the given probabilities.",
 c=r"Expectation of a function of two discrete variables.", th=TH_E, h=r"\(\mathbb{E}[Z]=\sum(xy+y^2)\cdot\tfrac19(x+y)\) over the six pairs. Pairs with \(y=0\) give \(Z=0\).",
 s=[(r"Probabilities \(\tfrac{x+y}{9}\): \((0,0)\to0\), \((1,0)\to\tfrac19\), \((2,0)\to\tfrac29\), \((0,1)\to\tfrac19\), \((1,1)\to\tfrac29\), \((2,1)\to\tfrac39\). They add to 1 ✓.", r"Always check the pmf is valid."), (r"\(Z=xy+y^2\): zero when \(y=0\). For \(y=1\): \(Z=x+1\), that is 1, 2, 3 for \(x=0,1,2\).", r"Substitute."), (r"\(\mathbb{E}[Z]=1\cdot\tfrac19+2\cdot\tfrac29+3\cdot\tfrac39=\tfrac{1+4+9}{9}=\tfrac{14}9\).", r"Weighted sum.")],
 w=r"\(\tfrac{14}{9}\).", x=[r"Not derived from the sum.", r"Missed the weight on the \(x=2\) term.", r"Dropped the \(y^2\) part of \(Z\).", None],
 tr=r"Averaging the \(Z\) values without weights, or forgetting that the pmf is \(\tfrac{x+y}9\), not \(\tfrac16\).",
 v=[(r"\(Z=XY\) only", r"Only \(y=1\) matters: \(\tfrac{1\cdot2+2\cdot3}{9}=\tfrac89\)."), (r"\(\mathbb{E}[X]\) from the same pmf", r"\(\tfrac{1\cdot1+1\cdot2+2\cdot2+2\cdot3}{9}=\tfrac{13}{9}\)."), (r"\(\Pr(Z=3)\)", r"Only the pair \((2,1)\) gives \(Z=3\): \(\tfrac39=\tfrac13\).")],
 p=dict(t='num', q=r"Same pmf \(\tfrac19(x+y)\) on \(x\in\{0,1,2\}\), \(y\in\{0,1\}\). Find \(\mathbb{E}[XY]\) (3 decimals).", a=float(sum(x * y * Rt(x + y, 9) for x in range(3) for y in range(2))), tol=0.002, e=r"Only \(y=1\) matters: \(\tfrac{1\cdot2+2\cdot3}{9}=\tfrac89\approx0.889\)."),
 r=[r"List the support and check the pmf sums to 1.", r"Compute \(Z\) per pair.", r"Weight and add."], k=r"**'Value times probability, pair by pair.'**")

Q(src='PA', n=5, lesson=C_, q=r"A company's monthly salaries have mean Rs. 60000 and standard deviation Rs. 20000. The probability that a randomly chosen employee has salary at least Rs. 100000 or at most Rs. 20000 is:",
 o=[r"at least \(\tfrac14\)", r"at most \(\tfrac14\)", r"at least \(\tfrac12\)", r"at most \(\tfrac12\)"], a=1,
 plain=r"We know only the mean and the spread. How likely is a very high or very low salary?", c=r"Chebyshev's inequality for a two-sided tail.", th=TH_C,
 h=r"How many standard deviations away from 60000 are 100000 and 20000?",
 s=[(r"Both cut-offs are \(40000\) away from the mean: \(100000-60000=40000\) and \(60000-20000=40000\).", r"Chebyshev needs an event centred at \(\mu\)."), (r"So the event is \(\lvert X-60000\rvert\ge40000=2\sigma\), with \(\sigma=20000\).", r"Write the distance in units of \(\sigma\)."), (r"Chebyshev: \(\Pr(\lvert X-\mu\rvert\ge2\sigma)\le\tfrac1{2^2}=\tfrac14\).", r"The bound is \(\tfrac1{k^2}\) with \(k=2\).")],
 w=r"At most \(\tfrac14\).", x=[r"Chebyshev gives an upper bound, never a lower bound.", None, r"Wrong direction, and the wrong number (\(\tfrac12\) would be \(k=\sqrt2\)).", r"A true statement (since \(\tfrac14\lt\tfrac12\)) but not the sharpest bound. The expected answer is the tight one."],
 tr=r"Choosing 'at least'. A tail probability bounded by Chebyshev can only be **at most** something.",
 v=[(r"Cut-offs Rs. 110000 and Rs. 10000", r"Distance \(50000=2.5\sigma\), bound \(\tfrac1{6.25}=0.16\)."), (r"Probability of being **within** Rs. 20000 of the mean", r"At least \(1-\tfrac{\sigma^2}{c^2}=1-1=0\). Useless: Chebyshev says nothing within one \(\sigma\)."), (r"Cut-offs not symmetric: at least 100000 or at most 30000", r"Not centred. Use the closer side \(30000\) away, and the bound for \(\lvert X-\mu\rvert\ge30000\) still covers the event: \(\tfrac{4}{9}\).")],
 p=dict(t='num', q=r"Marks have mean 50 and standard deviation 10. Upper bound on \(\Pr(X\ge70\text{ or }X\le30)\)?", a=0.25, e=r"Distance \(20=2\sigma\), so \(\tfrac1{4}=0.25\)."),
 r=[r"Centre the event at the mean.", r"Write the distance as \(k\sigma\).", r"Tail probability \(\le\tfrac1{k^2}\)."], k=r"**'Tails are at most one over k squared.'**")

Q(src='PA', n=6, t='num', lesson=V_, q=r"\(X\) and \(Y\) have joint pmf \(f_{XY}(x,y)=\tfrac1{27}(xy+x+y+1)\) for integers \(0\le x\le1\) and \(1\le y\le3\). Find the correlation coefficient of \(X\) and \(Y\).", a=0, ans=r"\(0\)",
 plain=r"Do the two variables tend to rise and fall together? Give the answer as a number between \(-1\) and \(1\).", c=r"Covariance and correlation from a joint pmf; the factoring trick.", th=TH_V,
 h=r"Factor: \(xy+x+y+1=(x+1)(y+1)\). A product of a function of \(x\) and a function of \(y\) on a rectangle means independence.",
 s=[(r"\(xy+x+y+1=(x+1)(y+1)\), so \(f_{XY}=\tfrac{x+1}{3}\cdot\tfrac{y+1}{9}\) with \(\tfrac{x+1}{3}\) summing to \(\tfrac{1+2}3=1\) and \(\tfrac{y+1}9\) summing to \(\tfrac{2+3+4}9=1\).", r"The pmf splits into a valid pmf for \(X\) times a valid pmf for \(Y\)."), (r"The support is a rectangle, so \(X\) and \(Y\) are independent.", r"Product form on a rectangle."), (r"Independent gives \(\operatorname{Cov}(X,Y)=0\), so \(\rho=0\).", r"Check by hand: \(\mathbb{E}[XY]=\tfrac{40}{27}\), \(\mathbb{E}[X]=\tfrac23\), \(\mathbb{E}[Y]=\tfrac{20}9\), and \(\tfrac23\cdot\tfrac{20}{9}=\tfrac{40}{27}\) ✓.")],
 w=r"\(\rho=0\).", x=[(r"\(1\)", r"would need \(Y\) to be a linear function of \(X\)"), (r"\(\tfrac{40}{27}\)", r"this is \(\mathbb{E}[XY]\), not the correlation")],
 tr=r"Grinding through all the sums when factoring shows independence in one line. Note that zero correlation does not imply independence in general, but independence always implies zero correlation.",
 v=[(r"\(f_{XY}=\tfrac1{27}(xy+x+y)\)", r"No longer factors; you need the full computation."), (r"Ask \(\mathbb{E}[X]\)", r"\(\tfrac23\)."), (r"Support is \(x\le y\) instead of a rectangle", r"Dependent in general; compute directly.")],
 p=dict(q=r"\(f_{XY}(x,y)=\tfrac1{36}(x+1)(y+1)\) for \(x,y\in\{0,1,2\}\). The correlation of \(X\) and \(Y\) is:", o=[r"\(0\)", r"\(-1\)", r"\(\tfrac12\)", r"cannot be determined"], a=0, e=r"The pmf factors and the support is a rectangle, so \(X\) and \(Y\) are independent and the correlation is 0."),
 r=[r"Factor the pmf first.", r"Product form on a rectangle: independent.", r"Independent gives correlation 0."], k=r"**'Factor, rectangle, zero.'**")
same(_EXY6 - _EX6 * _EY6, 0)

Q(src='PA', n=7, lesson=V_, q=r"\(X\) and \(Y\) are independent, \(X\sim\operatorname{Binomial}(4,\tfrac12)\) and \(Y\sim\operatorname{Uniform}\{1,2,3\}\). Find \(\operatorname{Cov}(2X+Y,\ X+Y^2X)\).",
 o=[r"\(16.67\)", r"\(6.67\)", r"\(13.37\)", r"\(0\)"], a=0,
 plain=r"Expand the covariance with the bilinear rule, then use independence to split every product.",
 c=r"Properties of covariance and independence of functions of independent variables.", th=TH_V,
 h=r"\(X\) and \(Y\) independent means any function of \(X\) is independent of any function of \(Y\). Use \(\operatorname{Cov}(U,V)=\mathbb{E}[UV]-\mathbb{E}[U]\mathbb{E}[V]\) directly.",
 s=[(r"Moments: \(\mathbb{E}[X]=2\), \(\operatorname{Var}(X)=1\), \(\mathbb{E}[X^2]=5\). \(\mathbb{E}[Y]=2\), \(\mathbb{E}[Y^2]=\tfrac{14}3\), \(\mathbb{E}[Y^3]=12\).", r"Binomial and uniform formulas."), (r"Expand \(\operatorname{Cov}(2X+Y,\,X+Y^2X)=2\operatorname{Var}(X)+2\operatorname{Cov}(X,XY^2)+\operatorname{Cov}(Y,X)+\operatorname{Cov}(Y,XY^2)\).", r"Bilinearity."), (r"\(\operatorname{Cov}(Y,X)=0\). \(\operatorname{Cov}(X,XY^2)=\mathbb{E}[X^2]\mathbb{E}[Y^2]-\mathbb{E}[X]^2\mathbb{E}[Y^2]=(5-4)\tfrac{14}3=\tfrac{14}3\). \(\operatorname{Cov}(Y,XY^2)=\mathbb{E}[X]\mathbb{E}[Y^3]-\mathbb{E}[X]\mathbb{E}[Y]\mathbb{E}[Y^2]=2\big(12-\tfrac{28}3\big)=\tfrac{16}3\).", r"Each product splits because \(X\) is independent of every function of \(Y\)."), (r"Total \(=2+2\cdot\tfrac{14}3+0+\tfrac{16}3=2+\tfrac{44}{3}=\tfrac{50}3\approx16.67\).", r"Add up.")],
 w=r"\(\tfrac{50}3\approx16.67\).", x=[None, r"Drops the \(\operatorname{Cov}(Y,XY^2)\) piece (it is not zero).", r"An arithmetic slip in the \(Y\) moments.", r"Assumes independence of \(2X+Y\) and \(X+Y^2X\). They share \(X\) and \(Y\), so they are dependent."],
 tr=r"Calling the two big expressions independent because \(X\) and \(Y\) are. They both contain \(X\) and \(Y\), so only the **individual** pieces split.",
 v=[(r"\(\operatorname{Cov}(X,2X+Y)\)", r"\(2\operatorname{Var}(X)=2\)."), (r"Make \(Y\sim\operatorname{Uniform}\{1,2\}\)", r"Recompute \(\mathbb{E}[Y^k]\) and repeat."), (r"\(\operatorname{Var}(2X+Y)\)", r"\(4\operatorname{Var}(X)+\operatorname{Var}(Y)=4+\tfrac23\) when independent.")],
 p=dict(t='num', q=r"\(X\) and \(Y\) are independent with \(\operatorname{Var}(X)=3\). Find \(\operatorname{Cov}(X+Y,\,2X-Y)\) if also \(\operatorname{Var}(Y)=4\).", a=6 - 4, e=r"\(=2\operatorname{Var}(X)-\operatorname{Var}(Y)+(\text{cross terms }=0)=6-4=2\)."),
 r=[r"Expand by bilinearity.", r"Independent pieces split, shared pieces do not.", r"Compute the small moments first."], k=r"**'Expand, split, plug.'**")
same(_C7, Rt(50, 3))

Q(src='PA', n=8, t='num', lesson=V_, q=r"""The joint distribution of \(X\) and \(Y\) is given by the table. Find the standard deviation of \(XY\), to two decimal places.

$$\begin{array}{c|ccc} Y\backslash X & 0 & 1 & 2\\ \hline -1 & 0 & \tfrac2{17} & \tfrac5{17}\\ 0 & \tfrac1{17} & \tfrac2{17} & 0\\ 1 & \tfrac3{17} & 0 & \tfrac4{17}\end{array}$$""", a=fl(_SD8), tol=0.011, ans=r"\(\sqrt{630}/17\approx1.4765\)",
 note=r"The official key prints 1.47. The exact value is \(\sqrt{630/289}=1.4765\), which rounds to 1.48. Both lie inside the usual accepted range, so enter 1.48 (or 1.47).",
 plain=r"Find the spread of the product \(XY\), using the table.", c=r"Variance of a function of two variables from a joint table: \(\operatorname{Var}(XY)=\mathbb{E}[(XY)^2]-(\mathbb{E}[XY])^2\).", th=TH_E + "\n\n" + TH_V,
 h=r"List the value of \(XY\) in each non-zero cell. Cells where \(x=0\) or \(y=0\) give \(XY=0\).",
 s=[(r"Non-zero cells: \((1,-1)\): \(XY=-1\), prob \(\tfrac2{17}\). \((2,-1)\): \(XY=-2\), prob \(\tfrac5{17}\). \((2,1)\): \(XY=2\), prob \(\tfrac4{17}\). All other cells give \(XY=0\).", r"Zero cells contribute nothing."), (r"\(\mathbb{E}[XY]=\tfrac{-2-10+8}{17}=-\tfrac4{17}\).", r"Value times probability."), (r"\(\mathbb{E}[(XY)^2]=\tfrac{2+20+16}{17}=\tfrac{38}{17}\).", r"Square the values first."), (r"\(\operatorname{Var}(XY)=\tfrac{38}{17}-\tfrac{16}{289}=\tfrac{630}{289}\), so \(\operatorname{SD}=\sqrt{\tfrac{630}{289}}=\tfrac{\sqrt{630}}{17}\approx1.4765\).", r"Variance, then square root.")],
 w=r"\(\approx1.48\) (the key shows 1.47).", x=[(r"\(2.18\)", r"that is the variance \(\tfrac{630}{289}\), not the SD"), (r"\(0.24\)", r"used \(\mathbb{E}[XY]\) squared only"), (r"\(2.24\)", r"forgot to subtract \(\big(\mathbb{E}[XY]\big)^2\) before the root")],
 tr=r"Stopping at the variance, or using \(\operatorname{Var}(X)\operatorname{Var}(Y)\) for \(\operatorname{Var}(XY)\). That product rule is false in general.",
 v=[(r"Ask \(\mathbb{E}[XY]\)", r"\(-\tfrac4{17}\approx-0.235\)."), (r"Ask \(\operatorname{Cov}(X,Y)\)", r"\(\mathbb{E}[X]=\tfrac{22}{17}\) and \(\mathbb{E}[Y]=0\), so \(\operatorname{Cov}=-\tfrac4{17}-0=-\tfrac4{17}\)."), (r"Ask \(\Pr(XY=0)\)", r"\(1-\tfrac{11}{17}=\tfrac6{17}\).")],
 p=dict(t='num', q=r"A variable \(W\) is \(-1,0,2\) with probabilities \(0.2,0.5,0.3\). Find \(\operatorname{Var}(W)\).", a=float(Rt(1, 5) * 1 + Rt(3, 10) * 4 - (Rt(-1, 5) + Rt(6, 10))**2), tol=0.002, e=r"\(\mathbb{E}[W]=-0.2+0.6=0.4\), \(\mathbb{E}[W^2]=0.2+1.2=1.4\), so \(1.4-0.16=1.24\)."),
 r=[r"List the values of the product.", r"Get \(\mathbb{E}[XY]\) and \(\mathbb{E}[(XY)^2]\).", r"Variance, then the square root."], k=r"**'Square inside first, then subtract the mean squared.'**")

assert sum(x*v for (x,y),v in _T8.items())>=0
_EXm = Rt(0*4+1*4+2*9,17); assert _EXm == Rt(22,17)

Q(src='PA', n=9, t='num', lesson=E_, q=r"An ice-cream seller sells at three prices: Rs. 30, Rs. 40 and Rs. 50. A random customer buys at these prices with probabilities \(0.5,0.3,0.2\). The number of customers per day is \(\operatorname{Poisson}(60)\). Find the expected daily sales in rupees.", a=2220, ans=r"Rs. \(2220\)",
 plain=r"Average spend per customer times average number of customers.", c=r"Expectation of a random sum \(\sum_{i=1}^{N}Y_i\) (Wald's identity), using conditioning on \(N\).", th=TH_E + r"""

Random sum: if each customer spends \(Y_i\) with mean \(m\) and there are \(N\) customers, then \(\mathbb{E}[\text{total}\mid N=n]=nm\), so \(\mathbb{E}[\text{total}]=m\,\mathbb{E}[N]\).""",
 h=r"First find the mean spend of one customer.",
 s=[(r"\(m=30(0.5)+40(0.3)+50(0.2)=15+12+10=37\).", r"Expected value of one purchase."), (r"If \(N=n\) customers come, the expected sales are \(37n\).", r"Linearity: \(n\) purchases each with mean 37."), (r"\(\mathbb{E}[N]=60\), so \(\mathbb{E}[\text{sales}]=37\cdot60=2220\).", r"Average over \(N\).")],
 w=r"Rs. \(2220\).", x=[(r"\(60\)", r"only the average number of customers"), (r"\(37\)", r"only the average purchase"), (r"\(2400\)", r"used the unweighted middle price 40 as the average")],
 tr=r"Averaging the three prices without weights gives \(40\), not \(37\).",
 v=[(r"Customers \(\operatorname{Poisson}(100)\)", r"\(3700\)."), (r"Customers always exactly 60", r"Same \(2220\): Wald's identity does not need Poisson."), (r"\(\operatorname{Var}\) of sales", r"Needs the compound formula \(\mathbb{E}[N]\operatorname{Var}(Y)+\operatorname{Var}(N)\mathbb{E}[Y]^2\)." )],
 p=dict(t='num', q=r"Tickets sell at Rs. 100 (prob \(0.6\)) or Rs. 200 (prob \(0.4\)). Buyers per hour are \(\operatorname{Poisson}(30)\). Expected hourly revenue in rupees?", a=30 * (100 * 0.6 + 200 * 0.4), e=r"Mean ticket \(60+80=140\). \(30\cdot140=4200\)."),
 r=[r"Mean of one purchase.", r"Times mean number of purchases.", r"Independence of \(N\) and the amounts is assumed."], k=r"**'Average spend times average crowd.'**")
same(37 * 60, 2220)

Q(src='PA', n=10, t='num', lesson=E_, q=r"An urn has balls numbered 1 to 10. Six balls are removed at random (without replacement) and their numbers are added. Let \(X\) be the sum. Find \(\mathbb{E}[X]\).", a=33, ans=r"\(33\)",
 plain=r"Add up six random draws. The average draw is 5.5, so six draws give 33.", c=r"Linearity of expectation: it works even when the draws are dependent (without replacement).", th=TH_E,
 h=r"Write \(X=X_1+\dots+X_6\). Each \(X_i\) has the same distribution.",
 s=[(r"Let \(X_i\) be the number on the \(i\)th removed ball. Then \(X=\sum_{i=1}^6X_i\).", r"Break the sum into pieces."), (r"By symmetry each \(X_i\) is uniform on \(\{1,\dots,10\}\), so \(\mathbb{E}[X_i]=\tfrac{1+10}{2}=\tfrac{11}2\).", r"Every position is equally likely to hold any ball."), (r"Linearity gives \(\mathbb{E}[X]=6\cdot\tfrac{11}2=33\).", r"No independence needed.")],
 w=r"\(33\).", x=[(r"\(55\)", r"sum of all ten balls, not six"), (r"\(5.5\)", r"mean of one ball"), (r"\(30\)", r"used \(5\) as the mean of one draw")],
 tr=r"Thinking you must work out the dependence between draws. Linearity ignores it.",
 v=[(r"Draws **with** replacement", r"Still \(33\)."), (r"\(\operatorname{Var}(X)\) (without replacement)", r"Needs covariances: \(\operatorname{Var}=6\cdot8.25\cdot\tfrac{10-6}{10-1}=22\)."), (r"Remove 4 balls from 1 to 20", r"\(4\cdot10.5=42\).")],
 p=dict(t='num', q=r"Five cards are drawn without replacement from cards numbered 1 to 13. Find the expected sum.", a=5 * 7, e=r"Mean of one card is \(7\), so \(5\cdot7=35\)."),
 r=[r"Write the total as a sum of pieces.", r"Each piece has the same mean.", r"Linearity: multiply."], k=r"**'Mean of one, times the count.'**")
same(6 * Rt(11, 2), 33)
_VX = Rt(33, 4) * 0 + Rt(sum(k * k for k in range(1, 11)), 10) - Rt(11, 2)**2; same(6 * _VX * Rt(10 - 6, 10 - 1), 22)

# ============ Graded assignment ============
Q(src='GA', n=1, t='num', lesson=C_, q=r"Ten unbiased coins are tossed independently. Let \(X\) be the number of heads. Using Chebyshev's inequality, find an upper bound on the probability that the number of heads deviates from its expected value of 5 by 2 or more. Give two decimals.", a=0.625, tol=0.04, ans=r"\(\tfrac{5/2}{4}=0.625\approx0.63\)",
 note=r"The official answer is 0.63 with range 0.60 to 0.66 (the exact bound is 0.625).",
 plain=r"Use only the mean and the variance to bound how often the number of heads is 3 or fewer, or 7 or more.", c=r"Chebyshev's inequality with a binomial.", th=TH_C + "\n\n" + TH_V,
 h=r"\(X\sim\operatorname{Binomial}(10,\tfrac12)\). Find its variance first.",
 s=[(r"\(\mathbb{E}[X]=np=5\) and \(\operatorname{Var}(X)=np(1-p)=10\cdot\tfrac12\cdot\tfrac12=2.5\).", r"Binomial mean and variance."), (r"The event is \(\lvert X-5\rvert\ge2\), so \(c=2\).", r"It is centred at the mean."), (r"\(\Pr(\lvert X-5\rvert\ge2)\le\tfrac{2.5}{2^2}=0.625\).", r"Chebyshev with \(\sigma^2=2.5\).")],
 w=r"\(0.625\approx0.63\).", x=[(r"\(0.25\)", r"used \(\tfrac1{k^2}\) with \(k=2\); here \(c=2\) is a distance in heads, not a number of standard deviations"), (r"\(2.5\)", r"forgot to divide by \(c^2\)"), (r"\(1.25\)", r"divided by \(c\) instead of \(c^2\)")],
 tr=r"Writing \(\tfrac1{k^2}\) with \(k=2\). That \(k\) counts **standard deviations**; here \(c=2\) is a distance in units of heads, so use \(\tfrac{\sigma^2}{c^2}\).",
 v=[(r"Deviation of 3 or more", r"\(\tfrac{2.5}{9}\approx0.278\)."), (r"Exact binomial probability for \(\lvert X-5\rvert\ge2\)", r"\(1-\Pr(4\le X\le6)=1-\tfrac{672}{1024}=0.344\): much smaller than the bound."), (r"20 coins, deviation 4", r"\(\sigma^2=5\), bound \(\tfrac{5}{16}=0.3125\).")],
 p=dict(t='num', q=r"\(X\sim\operatorname{Binomial}(100,\tfrac12)\). Chebyshev upper bound on \(\Pr(\lvert X-50\rvert\ge10)\)?", a=0.25, e=r"\(\sigma^2=25\), so \(\tfrac{25}{100}=0.25\)."),
 r=[r"Get the mean and variance.", r"Read \(c\), the distance from the mean.", r"Bound \(=\tfrac{\sigma^2}{c^2}\)."], k=r"**'Variance over distance squared.'**")
_b = sp.Rational(5, 2) / 4; assert _b == Rt(5, 8)
_ex = 1 - sum(Rt(binomial(10, k), 1024) for k in (4, 5, 6)); assert _ex == Rt(352, 1024)

Q(src='GA', n=2, t='num', lesson=V_, q=r"""The joint pmf of \(X\) and \(Y\) has some missing entries \(a,b,c,d\):

$$\begin{array}{c|ccc|c} Y\backslash X & 0 & 1 & 2 & f_Y(y)\\ \hline 0 & a & \tfrac19 & d & \tfrac13\\ 1 & \tfrac13 & b & \tfrac19 & c\\ \hline f_X(x) & \tfrac12 & \tfrac13 & \tfrac16 & 1\end{array}$$

Find the correlation coefficient of \(X\) and \(Y\).""", a=0, ans=r"\(0\)",
 plain=r"Fill in the gaps using the row and column totals. Then decide whether \(X\) and \(Y\) move together.", c=r"Completing a joint table from marginals, then independence implies zero correlation.", th=TH_V,
 h=r"Rows and columns must add to their totals. Then test whether every cell equals (row total) times (column total).",
 s=[(r"\(f_Y(1)=1-\tfrac13=\tfrac23=c\).", r"Total probability."), (r"Column \(X=0\): \(a+\tfrac13=\tfrac12\), so \(a=\tfrac16\). Column \(X=1\): \(\tfrac19+b=\tfrac13\), so \(b=\tfrac29\). Column \(X=2\): \(d+\tfrac19=\tfrac16\), so \(d=\tfrac1{18}\).", r"Column sums equal \(f_X\)."), (r"Check rows: \(\tfrac16+\tfrac19+\tfrac1{18}=\tfrac13\) ✓ and \(\tfrac13+\tfrac29+\tfrac19=\tfrac23\) ✓.", r"Every row also adds up."), (r"Every cell equals row total times column total. Example: \(f(0,0)=\tfrac16=\tfrac12\cdot\tfrac13\). So \(X\) and \(Y\) are independent and \(\operatorname{Cov}=0\), which gives \(\rho=0\).", r"Independence gives zero covariance.")],
 w=r"\(0\).", x=[(r"\(1\)", r"would mean a perfect upward line"), (r"\(\tfrac29\)", r"this is the value of \(b\), not a correlation")],
 tr=r"Computing the whole covariance by hand. Testing the product rule on a few cells is faster, and one failing cell proves dependence.",
 v=[(r"Ask \(\operatorname{Cov}(X,Y)\) directly", r"\(\mathbb{E}[XY]=\tfrac29+\tfrac{2}{9}=\tfrac49\), and \(\mathbb{E}[X]\mathbb{E}[Y]=\tfrac23\cdot\tfrac23=\tfrac49\), so \(\operatorname{Cov}=0\)."), (r"Ask \(\mathbb{E}[X]\)", r"\(\tfrac13+\tfrac26=\tfrac23\)."), (r"Ask \(\Pr(X=2\mid Y=1)\)", r"\(\tfrac{1/9}{2/3}=\tfrac16\), the same as \(f_X(2)\), as independence predicts.")],
 p=dict(t='num', q=r"Rows of a joint table are \((0.1,0.2)\) and \((0.3,0.4)\) for \(Y=0,1\) and \(X=0,1\). Find \(\Pr(X=1\mid Y=1)\) (3 decimals).", a=4 / 7, tol=0.002, e=r"\(\tfrac{0.4}{0.3+0.4}=\tfrac47\approx0.571\)."),
 r=[r"Missing cells from row and column sums.", r"Check product rule on cells.", r"Independent means correlation 0."], k=r"**'Fill, test cells, then zero.'**")
_fx = [Rt(1, 2), Rt(1, 3), Rt(1, 6)]; _fy = [Rt(1, 3), Rt(2, 3)]
_tab = [[Rt(1, 6), Rt(1, 9), Rt(1, 18)], [Rt(1, 3), Rt(2, 9), Rt(1, 9)]]
assert all(_tab[j][i] == _fx[i] * _fy[j] for i in range(3) for j in range(2))

Q(src='GA', n=3, lesson=V_, q=r"Suppose 1 in 100 products from a line is defective. Products are picked and kept aside until the first defective one is found (that defective item is also kept aside). Let \(X\) be the number kept aside. Find \(\operatorname{Var}(X)\).",
 o=[r"\(\tfrac1{100}\)", r"\(\tfrac{99}{100}\)", r"\(100\)", r"\(9900\)"], a=3,
 plain=r"Count trials until the first success. How spread out is that count?", c=r"Variance of a geometric random variable.", th=TH_V,
 h=r"\(X\sim\operatorname{Geometric}(p)\) with \(p=\tfrac1{100}\). Variance is \(\tfrac{1-p}{p^2}\).",
 s=[(r"The count includes the first defective item, so \(X\sim\operatorname{Geometric}(p)\), \(p=\tfrac1{100}\).", r"Geometric counts trials up to and including the first success."), (r"\(\operatorname{Var}(X)=\tfrac{1-p}{p^2}=\tfrac{0.99}{0.0001}=9900\).", r"Plug in.")],
 w=r"\(9900\).", x=[r"This is \(p\), not a variance.", r"This is \(1-p\), not a variance.", r"This is the mean \(\tfrac1p\), not the variance.", None],
 tr=r"Giving the mean \(\tfrac1p=100\) (option C) because it looks like a nice number. The variance has \(p^2\) in the denominator.",
 v=[(r"\(p=\tfrac1{10}\)", r"\(\tfrac{0.9}{0.01}=90\)."), (r"Ask the mean", r"\(100\)."), (r"Count only the good items before the first defective", r"The shifted variable \(X-1\) has the same variance \(9900\).")],
 p=dict(q=r"A fair die is rolled until the first six. \(\operatorname{Var}\) of the number of rolls is", o=[r"\(30\)", r"\(6\)", r"\(5\)", r"\(36\)"], a=0, e=r"\(p=\tfrac16\), so \(\tfrac{5/6}{1/36}=30\)."),
 r=[r"Waiting for the first success is geometric.", r"Mean \(\tfrac1p\), variance \(\tfrac{1-p}{p^2}\).", r"Small \(p\) gives huge variance."], k=r"**'Variance has p squared underneath.'**")
same(Rt(99, 100) / Rt(1, 100)**2, 9900)

Q(src='GA', n=4, t='num', lesson=E_, q=r"Two coins are tossed. The probability of a tail is \(0.6\) on the first coin and \(0.4\) on the second. Let \(X\) be the number of heads. Find \(\mathbb{E}[X]\) (two decimals).", a=1, ans=r"\(1\)",
 plain=r"Add the chance of a head on each coin.", c=r"Linearity of expectation with indicator variables.", th=TH_E,
 h=r"Head probabilities are \(1-0.6\) and \(1-0.4\). Write \(X=X_1+X_2\) with indicators.",
 s=[(r"\(\Pr(\text{head on coin 1})=0.4\), \(\Pr(\text{head on coin 2})=0.6\).", r"Heads are the complements of tails."), (r"\(X=X_1+X_2\) where \(X_i\) is 1 if coin \(i\) shows a head.", r"Indicator decomposition."), (r"\(\mathbb{E}[X]=0.4+0.6=1\).", r"The mean of an indicator is its probability."), (r"Check with the pmf: \(\Pr(X=0)=0.6\cdot0.4=0.24\), \(\Pr(X=1)=0.4\cdot0.4+0.6\cdot0.6=0.52\), \(\Pr(X=2)=0.4\cdot0.6=0.24\). \(0.52+2\cdot0.24=1\) ✓.", r"Both routes agree.")],
 w=r"\(1\).", x=[(r"\(0.52\)", r"used \(\Pr(X=1)\) only"), (r"\(0.76\)", r"added \(\Pr(X=1)+\Pr(X=2)\) and forgot the weight 2 on \(X=2\)")],
 tr=r"Reading the tail probabilities as head probabilities. Also, there is no need to build the whole pmf. Indicators are enough.",
 v=[(r"Tails \(0.7\) and \(0.5\)", r"\(0.3+0.5=0.8\)."), (r"Three coins with heads \(0.2,0.5,0.9\)", r"\(1.6\)."), (r"\(\operatorname{Var}(X)\) for the original problem", r"Independent: \(0.4\cdot0.6+0.6\cdot0.4=0.48\).")],
 p=dict(t='num', q=r"Three independent coins land heads with probabilities \(0.3,0.5,0.8\). Find the expected number of heads.", a=1.6, e=r"\(0.3+0.5+0.8=1.6\)."),
 r=[r"Read heads versus tails carefully.", r"Break the count into indicators.", r"Add the probabilities."], k=r"**'Mean of a count is the sum of the chances.'**")
same(0.4 + 0.6, 1)

Q(src='GA', n=5, t='num', lesson=V_, q=r"\(X\) and \(Y\) are independent with means 10 and 20 and variances 2 and 4. Find \(\operatorname{Var}(XY)\).", a=1208, ans=r"\(1208\)",
 plain=r"The variance of a product of independent variables is not the product of variances. Use the definition.", c=r"Variance of a product of independent variables: \(\mathbb{E}[X^2]\mathbb{E}[Y^2]-\mathbb{E}[X]^2\mathbb{E}[Y]^2\).", th=TH_V,
 h=r"\(\mathbb{E}[X^2]=\operatorname{Var}(X)+(\mathbb{E}X)^2\). Independence lets \(\mathbb{E}[X^2Y^2]\) split.",
 s=[(r"\(\mathbb{E}[X^2]=2+10^2=102\) and \(\mathbb{E}[Y^2]=4+20^2=404\).", r"\(\mathbb{E}[X^2]=\operatorname{Var}+\text{mean}^2\)."), (r"\(\mathbb{E}[X^2Y^2]=\mathbb{E}[X^2]\mathbb{E}[Y^2]=102\cdot404=41208\) because \(X^2\) and \(Y^2\) are independent.", r"Functions of independent variables are independent."), (r"\(\big(\mathbb{E}[XY]\big)^2=(10\cdot20)^2=40000\).", r"Independence again."), (r"\(\operatorname{Var}(XY)=41208-40000=1208\).", r"Definition of variance.")],
 w=r"\(1208\).", x=[(r"\(8\)", r"\(\operatorname{Var}(X)\operatorname{Var}(Y)\), a wrong shortcut"), (r"\(41208\)", r"forgot to subtract \((\mathbb{E}[XY])^2\)"), (r"\(2000\)", r"mixed up means and variances")],
 tr=r"Using \(\operatorname{Var}(XY)=\operatorname{Var}(X)\operatorname{Var}(Y)\). The correct identity is \(\operatorname{Var}(XY)=\operatorname{Var}X\operatorname{Var}Y+\operatorname{Var}X(\mathbb{E}Y)^2+\operatorname{Var}Y(\mathbb{E}X)^2\) (check: \(8+800+400=1208\)).",
 v=[(r"Means 0 and 0", r"\(\operatorname{Var}(XY)=\operatorname{Var}X\operatorname{Var}Y=8\). This is the only case the wrong shortcut works."), (r"\(\operatorname{Var}(X+Y)\)", r"\(2+4=6\) (independent)."), (r"\(\mathbb{E}[(XY)^2]\)", r"\(41208\).")],
 p=dict(t='num', q=r"\(X,Y\) independent, \(\mathbb{E}X=3,\operatorname{Var}X=1\), \(\mathbb{E}Y=2,\operatorname{Var}Y=1\). Find \(\operatorname{Var}(XY)\).", a=(1 + 9) * (1 + 4) - 36, e=r"\((1+9)(1+4)-6^2=50-36=14\)."),
 r=[r"Square-mean identity: \(\mathbb{E}X^2=\operatorname{Var}+\text{mean}^2\).", r"Independent: \(\mathbb{E}[X^2Y^2]\) splits.", r"Subtract the squared mean of the product."], k=r"**'Product of second moments minus product of squared means.'**")
same((2 + 100) * (4 + 400) - 100 * 400, 1208); same(2 * 4 + 2 * 400 + 4 * 100, 1208)

Q(src='GA', n=6, t='num', lesson=V_, q=r"\(X\) and \(Y\) are independent discrete random variables. Let \(U=\dfrac{X-\mathbb{E}[X]}{\operatorname{SD}(X)}\) and \(V=\dfrac{Y-\mathbb{E}[Y]}{\operatorname{SD}(Y)}\). Find \(\operatorname{Cov}(U,V)\).", a=0, ans=r"\(0\)",
 plain=r"Standardise each variable. Are the standardised versions related?", c=r"Covariance is unchanged by shifting and scales by constants; independence gives 0.", th=TH_V,
 h=r"Independence gives zero covariance. Standardising only shifts and rescales.",
 s=[(r"\(\mathbb{E}[U]=\mathbb{E}[V]=0\) by construction.", r"Subtracting the mean centres the variable."), (r"\(\operatorname{Cov}(U,V)=\mathbb{E}[UV]=\dfrac{\mathbb{E}\big[(X-\mathbb{E}X)(Y-\mathbb{E}Y)\big]}{\operatorname{SD}(X)\operatorname{SD}(Y)}=\dfrac{\operatorname{Cov}(X,Y)}{\operatorname{SD}(X)\operatorname{SD}(Y)}\).", r"This is the correlation."), (r"Independent gives \(\operatorname{Cov}(X,Y)=\mathbb{E}[XY]-\mathbb{E}X\,\mathbb{E}Y=0\). So \(\operatorname{Cov}(U,V)=0\).", r"Independence: \(\mathbb{E}[XY]=\mathbb{E}X\,\mathbb{E}Y\).")],
 w=r"\(0\).", x=[(r"\(1\)", r"this is \(\operatorname{Var}(U)=\operatorname{Cov}(U,U)\), not \(\operatorname{Cov}(U,V)\)"), (r"\(-1\)", r"would need \(V\) to be a negative multiple of \(U\)")],
 tr=r"Confusing \(\operatorname{Var}(U)=1\) with \(\operatorname{Cov}(U,V)\). The first is about one variable, the second links two independent ones.",
 v=[(r"\(\operatorname{Cov}(U,U)\)", r"\(1\)."), (r"\(Y=X\) (not independent)", r"\(\operatorname{Cov}(U,V)=1\), the correlation."), (r"\(\operatorname{Cov}(2X+1,3Y-4)\) for independent \(X,Y\)", r"\(0\): constants never change covariance structure.")],
 p=dict(t='num', q=r"\(X\) and \(Y\) are independent. Find \(\operatorname{Cov}(5X+2,\,-3Y+7)\).", a=0, e=r"Independent variables have zero covariance, and constants and scales cannot create dependence."),
 r=[r"Standardised variables have mean 0 and variance 1.", r"Their covariance equals the correlation.", r"Independent gives 0."], k=r"**'Standardise, then correlation equals covariance.'**")

Q(src='GA', n=7, lesson=C_, q=r"The number of people \(X\) who book a table in a restaurant per day has mean 10 and variance 2. Using Markov's inequality, find a bound on the probability that the number of bookings **exceeds 30**. (Assume \(X\) takes integer values.)",
 o=[r"\(\Pr(X\gt30)\le\tfrac14\)", r"\(\Pr(X\gt30)\ge\tfrac13\)", r"\(\Pr(X\gt30)\le\tfrac{10}{31}\)", r"\(\Pr(X\gt30)\gt\tfrac{10}{31}\)"], a=2,
 plain=r"Only the average (10) is allowed. How likely is a day with 31 or more bookings?", c=r"Markov's inequality for a non-negative integer variable; strict versus non-strict inequality.", th=TH_C,
 h=r"For integers, \(X\gt30\) is the same as \(X\ge31\).",
 s=[(r"Bookings are integers, so \(\Pr(X\gt30)=\Pr(X\ge31)\).", r"There is nothing between 30 and 31."), (r"Markov (\(X\ge0\)): \(\Pr(X\ge31)\le\tfrac{\mathbb{E}[X]}{31}=\tfrac{10}{31}\).", r"Use the cut-off 31 in the denominator.")],
 w=r"\(\Pr(X\gt30)\le\tfrac{10}{31}\).", x=[r"\(\tfrac14\) is not a Markov bound for this data. It would need a mean of 7.5 at cut-off 30.", r"Markov gives an upper bound, never a lower bound.", None, r"Wrong direction again: Markov cannot give 'greater than'."],
 tr=r"Using the cut-off 30 (bound \(\tfrac13\)) when the event is strictly greater than 30 for integers, so the tight cut-off is 31.",
 v=[(r"\(\Pr(X\ge30)\)", r"\(\tfrac{10}{30}=\tfrac13\)."), (r"Chebyshev instead (using variance 2)", r"\(\Pr(\lvert X-10\rvert\ge21)\le\tfrac2{441}\), much tighter."), (r"Mean 5, event \(X\ge50\)", r"\(\tfrac{5}{50}=0.1\).")],
 p=dict(t='num', q=r"A non-negative \(X\) has mean 8. Markov upper bound on \(\Pr(X\ge40)\)?", a=0.2, e=r"\(\tfrac{8}{40}=0.2\)."),
 r=[r"Markov needs non-negative \(X\) and only the mean.", r"Bound \(=\tfrac{\text{mean}}{\text{cut-off}}\).", r"For integers, \(\gt30\) means \(\ge31\)."], k=r"**'Mean over the bar.'**")

Q(src='GA', n=8, lesson=C_, q=r"Using the same data (mean 10, variance 2 for \(X\)), find a bound on the probability that the number of bookings lies **strictly between 6 and 14** using Chebyshev's inequality.",
 o=[r"\(\Pr(6\lt X\lt14)\le\tfrac78\)", r"\(\Pr(6\lt X\lt14)\ge\tfrac78\)", r"\(\Pr(6\lt X\lt14)\gt\tfrac78\)", r"\(\Pr(6\lt X\lt14)\le\tfrac18\)"], a=1,
 plain=r"Chebyshev can also say how likely it is to stay **near** the mean.", c=r"Chebyshev's lower bound for a centred interval.", th=TH_C,
 h=r"The interval \((6,14)\) is \(10\pm4\). Use \(\Pr(\lvert X-\mu\rvert\lt c)\ge1-\tfrac{\sigma^2}{c^2}\).",
 s=[(r"\(6\lt X\lt14\iff\lvert X-10\rvert\lt4\), so \(c=4\).", r"Centred at 10, half-width 4."), (r"\(\Pr(\lvert X-10\rvert\lt4)\ge1-\tfrac{2}{16}=\tfrac78\).", r"Chebyshev with \(\sigma^2=2\).")],
 w=r"\(\Pr(6\lt X\lt14)\ge\tfrac78\).", x=[r"A lower bound, not an upper bound, is what Chebyshev gives for the inside of the interval.", None, r"Strict '\(\gt\)' is not guaranteed: equality can occur.", r"\(\tfrac18\) is the bound for the **outside**, \(\Pr(\lvert X-10\rvert\ge4)\le\tfrac18\)."],
 tr=r"Mixing the inside and outside events. Outside: at most \(\tfrac18\). Inside: at least \(\tfrac78\) (they are complements).",
 v=[(r"Interval \((4,16)\)", r"\(c=6\), \(\ge1-\tfrac2{36}=\tfrac{17}{18}\)."), (r"Closed interval \([6,14]\)", r"Chebyshev still gives \(\ge\tfrac78\) because \([6,14]\supseteq(6,14)\)."), (r"Smallest symmetric interval with probability at least 0.99", r"\(1-\tfrac{2}{c^2}\ge0.99\Rightarrow c\ge\sqrt{200}\approx14.14\).")],
 p=dict(t='num', q=r"\(\mu=20\), \(\sigma^2=9\). Chebyshev lower bound on \(\Pr(14\lt X\lt26)\)?", a=1 - 9 / 36, e=r"\(c=6\): \(1-\tfrac9{36}=0.75\)."),
 r=[r"Write the interval as \(\mu\pm c\).", r"Inside: at least \(1-\tfrac{\sigma^2}{c^2}\).", r"Outside: at most \(\tfrac{\sigma^2}{c^2}\)."], k=r"**'Inside is at least, outside is at most.'**")
same(1 - Rt(2, 16), Rt(7, 8)); same(sqrt(200), 14.142135623730951)

Q(src='GA', n=9, lesson=V_, q=r"The joint pmf of \(X,Y,Z\) is \(p(0,1,2)=p(0,2,3)=p(1,0,-2)=\tfrac13\). Find \(\operatorname{Var}(XY+2Z)\).",
 o=[r"\(\tfrac{52}{9}\)", r"\(\tfrac{32}{9}\)", r"\(\tfrac{80}{3}\)", r"\(\tfrac{56}{3}\)"], a=3,
 plain=r"Make a single new variable \(W=XY+2Z\), list its values, then take its variance.", c=r"Variance of a function of several variables from a joint pmf.", th=TH_E + "\n\n" + TH_V,
 h=r"Compute \(XY+2Z\) for each of the three triples.",
 s=[(r"\((0,1,2)\): \(0\cdot1+4=4\). \((0,2,3)\): \(0\cdot2+6=6\). \((1,0,-2)\): \(0-4=-4\). Each has probability \(\tfrac13\).", r"Substitute in each triple."), (r"\(\mathbb{E}[W]=\tfrac{4+6-4}3=2\).", r"Average."), (r"\(\mathbb{E}[W^2]=\tfrac{16+36+16}3=\tfrac{68}3\).", r"Average of squares."), (r"\(\operatorname{Var}(W)=\tfrac{68}3-4=\tfrac{56}3\).", r"\(\mathbb{E}[W^2]-(\mathbb{E}W)^2\).")],
 w=r"\(\tfrac{56}{3}\approx18.67\).", x=[r"Denominator 9 is a slip: each probability is \(\tfrac13\), so the answer has denominator 3.", r"Denominator 9 is a slip: each probability is \(\tfrac13\), so the answer has denominator 3.", r"This is \(\tfrac{68}3+4\): the squared mean was added instead of subtracted.", None],
 tr=r"Splitting as \(\operatorname{Var}(XY)+4\operatorname{Var}(Z)\) as if independent. They are not independent here, so build \(W\) directly.",
 v=[(r"\(\mathbb{E}[XY+2Z]\)", r"\(2\)."), (r"\(\operatorname{Var}(Z)\) alone", r"\(Z\in\{2,3,-2\}\): \(\tfrac{17}{3}-1=\tfrac{14}3\)."), (r"\(\operatorname{Var}(XY)\)", r"\(XY\in\{0,0,0\}\): \(0\).")],
 p=dict(t='num', q=r"\(W\) takes the values \(1,3,8\) with probability \(\tfrac13\) each. Find \(\operatorname{Var}(W)\) (2 decimals).", a=float(Rt(1 + 9 + 64, 3) - 16), tol=0.011, e=r"\(\mathbb{E}[W]=4\), \(\mathbb{E}[W^2]=\tfrac{74}3\), so \(\tfrac{74}{3}-16=8.67\)."),
 r=[r"Compute the new variable on each triple.", r"Find \(\mathbb{E}[W]\) and \(\mathbb{E}[W^2]\).", r"Subtract."], k=r"**'Build one variable, then do mean and mean of squares.'**")
_W9 = [4, 6, -4]; same(Rt(sum(w * w for w in _W9), 3) - Rt(sum(_W9), 3)**2, Rt(56, 3))

Q(src='GA', n=10, lesson=V_, q=r"An urn has 5 white and 5 red balls. Two balls are drawn at random. Let \(X\) be the number of red and \(Y\) the number of white balls drawn. Find the correlation coefficient of \(X\) and \(Y\).",
 o=[r"\(\rho=1\)", r"\(\rho=-1\)", r"\(\rho=0\)", r"\(\rho=-0.5\)"], a=1,
 plain=r"Two balls are drawn. More red means fewer white. How strongly are the counts linked?", c=r"Correlation of variables that add to a constant.", th=TH_V,
 h=r"What is \(X+Y\) always equal to?",
 s=[(r"Two balls are drawn, so \(X+Y=2\) always, that is \(Y=2-X\).", r"Every ball is red or white."), (r"\(Y=2-X\) is a straight line with negative slope, so \(\operatorname{Cov}(X,Y)=-\operatorname{Var}(X)\) and \(\operatorname{Var}(Y)=\operatorname{Var}(X)\).", r"\(\operatorname{Cov}(X,2-X)=-\operatorname{Cov}(X,X)\)."), (r"\(\rho=\tfrac{-\operatorname{Var}(X)}{\operatorname{Var}(X)}=-1\).", r"Perfect negative linear relation."), (r"Check with numbers: \(\mathbb{E}X=\mathbb{E}Y=1\), \(\operatorname{Var}X=\operatorname{Var}Y=\tfrac{20}{45}\), \(\mathbb{E}[XY]=\tfrac{25}{45}\); \(\operatorname{Cov}=\tfrac{25}{45}-1=-\tfrac{20}{45}\), so \(\rho=-1\) ✓.", r"Matches the table method.")],
 w=r"\(\rho=-1\).", x=[r"Positive correlation would mean red and white rise together.", None, r"They are certainly dependent: knowing one gives the other.", r"Not possible for an exact linear relation."],
 tr=r"Building the entire joint table. A fixed total makes one variable a linear function of the other, so \(\rho=\pm1\) at once.",
 v=[(r"Three draws, \(X\) red and \(Y\) white", r"\(Y=3-X\): still \(-1\)."), (r"\(X\) red and \(Z\) = number of balls (red or white) drawn", r"\(Z\) is constant, correlation undefined."), (r"Draw 2 from 5 white, 5 red, 5 blue; \(X\) red, \(Y\) white", r"No longer linear; the correlation is negative but not \(-1\).")],
 p=dict(q=r"A coin is tossed 10 times. \(H\) is the number of heads and \(T\) the number of tails. The correlation is", o=[r"\(-1\)", r"\(0\)", r"\(1\)", r"\(-0.5\)"], a=0, e=r"\(T=10-H\), a decreasing straight line."),
 r=[r"Fixed total means a linear relation.", r"Decreasing line gives \(\rho=-1\).", r"Always check for a hidden exact relation."], k=r"**'Sum fixed means correlation minus one.'**")
_px = {0: Rt(10, 45), 1: Rt(25, 45), 2: Rt(10, 45)}; _vx = sum(k * k * v for k, v in _px.items()) - 1; assert _vx == Rt(20, 45)

Q(src='GA', n=11, t='num', lesson=E_, q=r"Five students each from classes 8, 9 and 10 are nominated. Girls and boys: class 8 has 2 girls and 3 boys, class 9 has 2 girls and 3 boys, class 10 has 3 girls and 2 boys. The committee has two students from each class. Find the expected number of girls on the committee (one decimal).", a=2.8, ans=r"\(2.8\)",
 plain=r"Find the expected number of girls from each class and add them.", c=r"Linearity of expectation with a hypergeometric count per class.", th=TH_E + r"""

Hypergeometric mean: drawing \(n\) items from a population with \(K\) successes out of \(N\), the expected number of successes is \(n\tfrac{K}{N}\).""",
 h=r"For each class, choosing 2 from 5 with \(K\) girls. Use \(\mathbb{E}=2\cdot\tfrac{K}{5}\).",
 s=[(r"Class 8: \(2\cdot\tfrac25=\tfrac45\). Class 9: \(2\cdot\tfrac25=\tfrac45\). Class 10: \(2\cdot\tfrac35=\tfrac65\).", r"Hypergeometric mean \(n\tfrac KN\)."), (r"Check class 8 with the pmf: \(\Pr(0)=\tfrac{3}{10}\), \(\Pr(1)=\tfrac{6}{10}\), \(\Pr(2)=\tfrac1{10}\). \(\mathbb{E}=\tfrac{6+2}{10}=\tfrac45\) ✓.", r"The pmf and the formula agree."), (r"Total: \(\tfrac45+\tfrac45+\tfrac65=\tfrac{14}5=2.8\).", r"Linearity: sum the three means.")],
 w=r"\(2.8\).", x=[(r"\(3\)", r"assumed girls and boys are equally likely"), (r"\(1.4\)", r"averaged the classes instead of adding them"), (r"\(2.4\)", r"used 2 girls for class 10")],
 tr=r"Averaging across classes. The committee total is the **sum** of three class counts.",
 v=[(r"Committee takes 3 from each class", r"\(3\cdot\tfrac{7}{5}=4.2\)."), (r"Only classes 8 and 9", r"\(1.6\)."), (r"Expected boys", r"\(6-2.8=3.2\).")],
 p=dict(t='num', q=r"Two groups of 6 people have 2 and 4 women. One person from each group is chosen. Find the expected number of women chosen.", a=2 / 6 + 4 / 6, e=r"\(\tfrac26+\tfrac46=1\)."),
 r=[r"Split into classes.", r"Each class: \(n\cdot\tfrac KN\).", r"Add."], k=r"**'Share times pick, then sum.'**")
_hy = lambda K: sum(Rt(binomial(K, j) * binomial(5 - K, 2 - j), 10) * j for j in range(3)); assert _hy(2) * 2 + _hy(3) == Rt(14, 5)

Q(src='GA', n=12, lesson=E_, q=r"A share costs Rs. 1000. Today it goes up 50% with probability 0.6 or down 50% with probability 0.4. Independently tomorrow it goes up 20% with probability 0.2 or down 30% with probability 0.8. If you buy 3 shares today, what is the expected profit after 2 days (in rupees)?",
 o=[r"\(-120\)", r"\(360\)", r"\(120\)", r"\(-360\)"], a=3,
 plain=r"Find the average price after two days, subtract the buying price, multiply by 3.", c=r"Expected value from a two-stage multiplicative model.", th=TH_E,
 h=r"Independent stages: multiply the growth factors, and the expectations multiply too.",
 s=[(r"Day 1 factor: \(1.5\) with 0.6, \(0.5\) with 0.4. Mean factor \(=0.9+0.2=1.1\).", r"Average of the day-1 factor."), (r"Day 2 factor: \(1.2\) with 0.2, \(0.7\) with 0.8. Mean factor \(=0.24+0.56=0.8\).", r"Average of the day-2 factor."), (r"Independent, so \(\mathbb{E}[\text{price}]=1000\cdot1.1\cdot0.8=880\).", r"\(\mathbb{E}[AB]=\mathbb{E}A\,\mathbb{E}B\)."), (r"Profit per share \(=880-1000=-120\); for 3 shares \(-360\).", r"Linearity.")],
 w=r"\(-360\).", x=[r"This is the loss for **one** share, not three.", r"The sign is flipped (loss for three shares written as a gain).", r"The sign is flipped and only one share is counted.", None],
 tr=r"Forgetting to multiply by 3, or adding the percentages (+10% on average after two days). Growth factors **multiply**.",
 v=[(r"Buy 5 shares", r"\(-600\)."), (r"Day 2: up 30% w.p. 0.5, down 10% w.p. 0.5", r"Mean factor \(1.1\), so \(1000\cdot1.1\cdot1.1=1210\) and the profit per share is \(+210\)."), (r"Only the first day matters", r"Expected price \(1100\), profit \(+100\) per share.")],
 p=dict(t='num', q=r"A price goes up 10% w.p. 0.5 or down 10% w.p. 0.5 each day, independently. Expected price after 2 days from Rs. 100?", a=100 * (1.1 * 0.5 + 0.9 * 0.5)**2, e=r"Mean factor per day is \(1\). So 100."),
 r=[r"Growth factors multiply.", r"Independent: expectations multiply.", r"Profit \(=\) expected price \(-\) cost, times shares."], k=r"**'Average factor each day, multiply them.'**")

Q(src='GA', n=13, t='num', lesson=E_, q=r"A lottery has 500 tickets; only 2 have prizes, worth Rs. 500 and Rs. 1000, and the rest are worth 0. If someone buys 2 tickets, what is the expected prize value in rupees?", a=6, ans=r"Rs. \(6\)",
 plain=r"Each ticket is worth on average Rs. 3. Two tickets are worth Rs. 6 on average.", c=r"Linearity of expectation versus a full hypergeometric pmf.", th=TH_E,
 h=r"Let \(T_i\) be the value of ticket \(i\). Each ticket is equally likely to be any of the 500.",
 s=[(r"One ticket: \(\mathbb{E}[T_i]=\tfrac{500+1000}{500}=3\).", r"Each ticket is a uniformly random one of the 500."), (r"\(X=T_1+T_2\), so \(\mathbb{E}[X]=2\cdot3=6\).", r"Linearity, even though the tickets are drawn without replacement."), (r"Check by the long way: \(\Pr(\text{prizes }500\text{ and }0)=\tfrac{\binom{498}{1}}{\binom{500}{2}}\), etc. \(\tfrac{500\cdot498+1000\cdot498+1500}{124750}=\tfrac{748500}{124750}=6\) ✓.", r"Both methods agree.")],
 w=r"Rs. \(6\).", x=[(r"\(3\)", r"value of one ticket"), (r"\(1500\)", r"total prize money, not the expectation"), (r"\(0\)", r"most tickets are worth 0 but not all")],
 tr=r"Enumerating all four outcomes with combinations. Linearity gets the answer in one line.",
 v=[(r"Buy 10 tickets", r"\(30\)."), (r"Prizes 500, 1000, 2000", r"\(\tfrac{3500}{500}\cdot2=14\) for two tickets."), (r"The probability of winning anything with 2 tickets", r"\(1-\tfrac{\binom{498}{2}}{\binom{500}{2}}=\tfrac{997}{124750}\approx0.008\).")],
 p=dict(t='num', q=r"A raffle has 200 tickets with 3 prizes of Rs. 100, Rs. 200, Rs. 300. You buy 4 tickets. Expected winnings in rupees?", a=4 * 600 / 200, e=r"One ticket: \(\tfrac{600}{200}=3\). Four tickets: 12."),
 r=[r"Value of one ticket.", r"Multiply by the number of tickets.", r"No need for the full pmf."], k=r"**'One ticket's average, times how many.'**")

assert 1-Rt(binomial(498,2),binomial(500,2))==Rt(997,124750)
assert Rt(500*498+1000*498+1500,binomial(500,2))==6

Q(src='GA', n=14, t='num', lesson=V_, q=r"\(X\) and \(Y\) are independent with \(\mathbb{E}[X]=1\), \(\operatorname{Var}(X)=2\), \(\mathbb{E}[Y]=3\), \(\operatorname{Var}(Y)=4\). Find \(\mathbb{E}[(2X+3Y)^2]\).", a=165, ans=r"\(165\)",
 plain=r"Square the combination and take the average. You need the second moments, not just the means.", c=r"Second moment of a linear combination: \(\mathbb{E}[W^2]=\operatorname{Var}(W)+(\mathbb{E}W)^2\).", th=TH_E + "\n\n" + TH_V,
 h=r"Let \(W=2X+3Y\). Find \(\mathbb{E}W\) and \(\operatorname{Var}W\), then add \(\operatorname{Var}W+(\mathbb{E}W)^2\).",
 s=[(r"\(\mathbb{E}[W]=2\cdot1+3\cdot3=11\).", r"Linearity."), (r"\(\operatorname{Var}(W)=4\cdot2+9\cdot4=44\) (independent).", r"Square the coefficients."), (r"\(\mathbb{E}[W^2]=44+11^2=165\).", r"\(\mathbb{E}[W^2]=\operatorname{Var}+\text{mean}^2\)."), (r"Check by expansion: \(4\mathbb{E}X^2+9\mathbb{E}Y^2+12\mathbb{E}X\,\mathbb{E}Y=4\cdot3+9\cdot13+36=165\) ✓.", r"The long route agrees.")],
 w=r"\(165\).", x=[(r"\(121\)", r"squared the mean only: \(11^2\)"), (r"\(44\)", r"variance only"), (r"\(129\)", r"left out the cross term \(12\mathbb{E}[XY]=36\)")],
 tr=r"Squaring the mean and stopping: \(\mathbb{E}[W^2]\ne(\mathbb{E}W)^2\). The gap is exactly \(\operatorname{Var}(W)\).",
 v=[(r"\(\mathbb{E}[(X-Y)^2]\)", r"\(\operatorname{Var}=2+4=6\), mean \(=-2\), so \(6+4=10\)."), (r"\(\operatorname{Var}(2X+3Y)\)", r"\(44\)."), (r"\(X,Y\) not independent with \(\operatorname{Cov}=1\)", r"\(\operatorname{Var}\) gains \(2\cdot2\cdot3\cdot1=12\): \(177\).")],
 p=dict(t='num', q=r"\(X,Y\) independent, \(\mathbb{E}X=2,\operatorname{Var}X=1,\mathbb{E}Y=1,\operatorname{Var}Y=3\). Find \(\mathbb{E}[(X+2Y)^2]\).", a=(1 + 4 * 3) + (2 + 2)**2, e=r"Mean \(=4\), variance \(=1+12=13\), so \(13+16=29\)."),
 r=[r"\(\mathbb{E}[W^2]=\operatorname{Var}W+(\mathbb{E}W)^2\).", r"Independent: coefficients squared in the variance.", r"Do not drop the mean-squared term."], k=r"**'Spread plus centre squared.'**")
same(4 * (2 + 1) + 9 * (4 + 9) + 12 * 1 * 3, 165)

Q(src='GA', n=15, t='num', lesson=V_, q=r"\(X\sim\operatorname{Uniform}\{0,1\}\) and \(Y=X^2\). Find \(\operatorname{Cov}(X,Y)\) (two decimals).", a=0.25, ans=r"\(0.25\)",
 plain=r"\(Y\) copies \(X\) exactly when \(X\) is 0 or 1. How strongly are they linked?", c=r"Covariance of dependent variables from a tiny pmf.", th=TH_V,
 h=r"On \(\{0,1\}\), \(X^2=X\), so \(Y=X\).",
 s=[(r"\(\mathbb{E}[X]=0\cdot\tfrac12+1\cdot\tfrac12=\tfrac12\).", r"Bernoulli-type mean."), (r"\(Y=X^2\) gives \(Y=0\) when \(X=0\) and \(Y=1\) when \(X=1\), so \(\mathbb{E}[Y]=\tfrac12\).", r"Same distribution as \(X\)."), (r"\(XY\) is \(0\cdot0=0\) or \(1\cdot1=1\), so \(\mathbb{E}[XY]=\tfrac12\).", r"Only two outcomes."), (r"\(\operatorname{Cov}(X,Y)=\tfrac12-\tfrac12\cdot\tfrac12=\tfrac14\).", r"Here \(\operatorname{Cov}=\operatorname{Var}(X)\) since \(Y=X\).")],
 w=r"\(0.25\).", x=[(r"\(0\)", r"assumed that because \(Y\) is non-linear it is uncorrelated; here it is exactly equal to \(X\)"), (r"\(0.5\)", r"\(\mathbb{E}[XY]\) alone"), (r"\(1\)", r"this is the correlation, not the covariance")],
 tr=r"Believing that \(Y=X^2\) is 'non-linear, so zero covariance'. That holds only for symmetric \(X\) (like uniform on \(\{-1,0,1\}\)).",
 v=[(r"\(X\sim\operatorname{Uniform}\{-1,0,1\}\), \(Y=X^2\)", r"\(\operatorname{Cov}=\mathbb{E}[X^3]-\mathbb{E}X\,\mathbb{E}X^2=0\): uncorrelated yet clearly dependent."), (r"Correlation for the original problem", r"\(1\)."), (r"\(\operatorname{Var}(X)\)", r"\(\tfrac14\).")],
 p=dict(t='num', q=r"\(X\sim\operatorname{Uniform}\{0,1,2\}\) and \(Y=X^2\). Find \(\operatorname{Cov}(X,Y)\) (3 decimals).", a=float(Rt(0 + 1 + 8, 3) - Rt(1) * Rt(5, 3)), tol=0.002, e=r"\(\mathbb{E}[XY]=\tfrac{0+1+8}3=3\), \(\mathbb{E}X=1\), \(\mathbb{E}Y=\tfrac53\), so \(3-\tfrac53=\tfrac43\approx1.333\)."),
 r=[r"Write out the few outcomes.", r"Compute \(\mathbb{E}X\), \(\mathbb{E}Y\), \(\mathbb{E}XY\).", r"Dependent can still have zero covariance, but here it is positive."], k=r"**'Covariance is average of product minus product of averages.'**")

Q(src='GA', n='16(i)', t='num', lesson=V_, q=r"Riya and Kabir each roll a fair die. \(X_1\) is Riya's roll and \(X_2\) is Kabir's roll. The prize score is \(Z=\max(X_1,X_2)\). Find \(\operatorname{Var}(Z)\) (two decimals).", a=float(Rt(2555, 1296)), tol=0.04, ans=r"\(\tfrac{2555}{1296}\approx1.97\)",
 note=r"The official answer is 1.97 with the accepted range 1.93 to 2.01.",
 plain=r"First find how likely each maximum is. Then use the variance formula.", c=r"The distribution of a maximum and its variance.", th=TH_E + "\n\n" + TH_V,
 h=r"\(\Pr(Z\le z)=\big(\tfrac z6\big)^2\). So \(\Pr(Z=z)=\tfrac{z^2-(z-1)^2}{36}=\tfrac{2z-1}{36}\).",
 s=[(r"\(\Pr(Z=z)=\tfrac{2z-1}{36}\): \(\tfrac1{36},\tfrac3{36},\tfrac5{36},\tfrac7{36},\tfrac9{36},\tfrac{11}{36}\) for \(z=1,\dots,6\).", r"The max is at most \(z\) only if both dice are."), (r"\(\mathbb{E}[Z]=\tfrac{1+6+15+28+45+66}{36}=\tfrac{161}{36}\approx4.472\).", r"Value times probability."), (r"\(\mathbb{E}[Z^2]=\tfrac{1+12+45+112+225+396}{36}=\tfrac{791}{36}\).", r"Squared values times probabilities."), (r"\(\operatorname{Var}(Z)=\tfrac{791}{36}-\big(\tfrac{161}{36}\big)^2=\tfrac{2555}{1296}\approx1.97\).", r"\(\mathbb{E}Z^2-(\mathbb{E}Z)^2\).")],
 w=r"\(\approx1.97\).", x=[(r"\(2.92\)", r"variance of a single die, not of the maximum"), (r"\(4.47\)", r"this is \(\mathbb{E}[Z]\)"), (r"\(1.40\)", r"standard deviation instead of variance")],
 tr=r"Using \(\mathbb{E}[Z^2]=763/36\) (a misprint in the official solution). The correct sum is \(\tfrac{791}{36}\). The official final number \(1.97\) is right because it was computed from the right value.",
 v=[(r"\(\mathbb{E}[\max]\) for two dice", r"\(\tfrac{161}{36}\approx4.47\)."), (r"\(\mathbb{E}[\min]\) for two dice", r"\(7-\tfrac{161}{36}=\tfrac{91}{36}\approx2.53\)."), (r"\(\max\) of three dice, \(\mathbb{E}\)", r"\(\tfrac{1}{216}\sum z(3z^2-3z+1)=\tfrac{1071}{216}\approx4.96\).")],
 p=dict(t='num', q=r"Two fair four-sided dice (values 1 to 4). Find \(\mathbb{E}[\max]\) (3 decimals).", a=float(sum(Rt(2 * z - 1, 16) * z for z in range(1, 5))), tol=0.002, e=r"\(\Pr(\max=z)=\tfrac{2z-1}{16}\): \(\tfrac{1+6+15+28}{16}=\tfrac{50}{16}=3.125\)."),
 r=[r"Find \(\Pr(\max\le z)=\big(\tfrac z6\big)^2\).", r"Difference gives \(\Pr(Z=z)\).", r"Then mean and variance."], k=r"**'Max is below z only if both are.'**")
_Pz = {z: Rt(2 * z - 1, 36) for z in range(1, 7)}; _EZ = sum(z * v for z, v in _Pz.items()); _EZ2 = sum(z * z * v for z, v in _Pz.items())
assert _EZ == Rt(161, 36) and _EZ2 == Rt(791, 36) and _EZ2 - _EZ**2 == Rt(2555, 1296)

Q(src='GA', n='16(ii)', t='num', lesson=V_, q=r"Same setup: \(Z=\max(X_1,X_2)\). Find \(\operatorname{Cov}(X_1,Z)\) (two decimals).", a=float(Rt(35, 24)), tol=0.04, ans=r"\(\tfrac{35}{24}\approx1.46\)",
 note=r"The official answer is 1.46 with the accepted range 1.43 to 1.49.",
 plain=r"Does Riya's roll move together with the prize score?", c=r"Covariance of a variable with a function of it and another variable.", th=TH_V,
 h=r"\(\mathbb{E}[X_1Z]\) sums \(x_1\cdot\max(x_1,x_2)\) over all 36 equally likely pairs.",
 s=[(r"\(\mathbb{E}[X_1]=3.5\) and \(\mathbb{E}[Z]=\tfrac{161}{36}\).", r"From part (i)."), (r"\(\mathbb{E}[X_1Z]=\tfrac1{36}\sum_{a=1}^6\sum_{b=1}^6a\max(a,b)=\tfrac{154}{9}\approx17.111\).", r"Add over the 36 pairs."), (r"\(\operatorname{Cov}=\tfrac{154}{9}-\tfrac72\cdot\tfrac{161}{36}=\tfrac{35}{24}\approx1.458\).", r"\(\mathbb{E}[XY]-\mathbb{E}X\,\mathbb{E}Y\).")],
 w=r"\(\approx1.46\).", x=[(r"\(0\)", r"assumed independence; the max includes \(X_1\)"), (r"\(17.11\)", r"this is \(\mathbb{E}[X_1Z]\)"), (r"\(2.92\)", r"\(\operatorname{Var}(X_1)\); note \(\operatorname{Cov}(X_1,Z)\le\operatorname{Var}(X_1)\)")],
 tr=r"Treating \(X_1\) and \(\max(X_1,X_2)\) as independent. \(Z\) is built from \(X_1\), so they move together.",
 v=[(r"\(\operatorname{Cov}(X_1,X_2)\)", r"\(0\)."), (r"\(\operatorname{Cov}(X_1,\min)\)", r"\(\operatorname{Cov}(X_1,X_1+X_2-\max)=\operatorname{Var}X_1-\operatorname{Cov}(X_1,\max)=\tfrac{35}{12}-\tfrac{35}{24}=\tfrac{35}{24}\)."), (r"Correlation of \(X_1\) and \(Z\)", r"\(\tfrac{35/24}{\sqrt{(35/12)(2555/1296)}}\approx0.608\).")],
 p=dict(t='num', q=r"Two fair 4-sided dice, \(Z=\max\). Find \(\operatorname{Cov}(X_1,Z)\) (3 decimals).", a=float(sum(Rt(a * max(a, b), 16) for a in range(1, 5) for b in range(1, 5)) - Rt(5, 2) * Rt(25, 8)), tol=0.002, e=r"\(\mathbb{E}[X_1Z]=\tfrac{135}{16}\), \(\mathbb{E}X_1=\tfrac52\), \(\mathbb{E}Z=\tfrac{25}8\). So \(\tfrac{135}{16}-\tfrac{125}{16}=\tfrac58=0.625\)."),
 r=[r"Get \(\mathbb{E}X_1\) and \(\mathbb{E}Z\).", r"Sum over all pairs for \(\mathbb{E}[X_1Z]\).", r"Subtract."], k=r"**'Max shares a die with X1, so they are linked.'**")
_EXZ = sum(Rt(a * max(a, b), 36) for a in range(1, 7) for b in range(1, 7)); assert _EXZ == Rt(154, 9) and _EXZ - Rt(7, 2) * _EZ == Rt(35, 24)

Q(src='GA', n='17(i)', t='num', lesson=V_, q=r"""The joint pmf of \(X\) and \(Y\) is

$$\begin{array}{c|cc} Y\backslash X & -1 & 0\\ \hline -1 & k & \tfrac16\\ 0 & \tfrac16 & \tfrac13\\ 1 & k & \tfrac16\end{array}$$

Find \(\operatorname{Cov}(X,Y)\).""", a=0, ans=r"\(0\)",
 plain=r"First find the missing number \(k\). Then compute the covariance.", c=r"Normalising a joint pmf and computing covariance.", th=TH_V,
 h=r"All entries add to 1: \(2k+\tfrac56=1\).",
 s=[(r"Total: \(2k+\tfrac16+\tfrac16+\tfrac13+\tfrac16=2k+\tfrac56=1\), so \(k=\tfrac1{12}\).", r"A pmf sums to 1."), (r"Marginal of \(X\): \(\Pr(X=-1)=\tfrac1{12}+\tfrac16+\tfrac1{12}=\tfrac13\), \(\Pr(X=0)=\tfrac23\). So \(\mathbb{E}X=-\tfrac13\).", r"Add down the columns."), (r"Marginal of \(Y\): \(\tfrac14,\tfrac12,\tfrac14\) for \(-1,0,1\), so \(\mathbb{E}Y=0\).", r"Symmetric about 0."), (r"\(\mathbb{E}[XY]=\tfrac{(-1)(-1)}{12}+\tfrac{(-1)(1)}{12}=0\) (every other term has \(x=0\) or \(y=0\)).", r"Only two cells have a non-zero product."), (r"\(\operatorname{Cov}=0-(-\tfrac13)(0)=0\).", r"\(\mathbb{E}XY-\mathbb{E}X\mathbb{E}Y\).")],
 w=r"\(0\).", x=[(r"\(-\tfrac13\)", r"this is \(\mathbb{E}[X]\)"), (r"\(\tfrac1{12}\)", r"this is \(k\)")],
 tr=r"Reading the table the wrong way round. Here **columns are \(X\)** and **rows are \(Y\)**. Also do not try anything before finding \(k\): it sits in two cells.",
 v=[(r"\(\mathbb{E}[Y]\)", r"\(\tfrac14(-1)+\tfrac14(1)=0\)."), (r"\(\operatorname{Cov}(X,Y^2)\)", r"\(\mathbb{E}[XY^2]=-\tfrac1{12}-\tfrac1{12}=-\tfrac16\) and \(\mathbb{E}X\,\mathbb{E}Y^2=-\tfrac13\cdot\tfrac12=-\tfrac16\), so \(0\). (Indeed every cell equals row total times column total, so \(X\) and \(Y\) are independent.)"), (r"\(\Pr(X=0\mid Y=0)\)", r"\(\tfrac{1/3}{1/2}=\tfrac23\), the same as \(\Pr(X=0)\).")],
 p=dict(t='num', q=r"A joint pmf has entries \(k,\tfrac14\) in the top row and \(\tfrac14,\tfrac14\) in the bottom. Find \(k\).", a=0.25, e=r"\(k+\tfrac34=1\), so \(k=\tfrac14\)."),
 r=[r"Normalise first.", r"Get the marginals by adding rows and columns.", r"Cov \(=\mathbb{E}XY-\mathbb{E}X\mathbb{E}Y\)."], k=r"**'Total first, marginals next, then covariance.'**")

assert Rt(1,12)*2+Rt(5,6)==1

Q(src='GA', n='17(ii)', t='num', lesson=V_, q=r"Using the same joint pmf (with \(k=\tfrac1{12}\)), define \(U=X+Y\). Find \(\operatorname{Cov}(X,U)\) (two decimals).", a=float(Rt(2, 9)), tol=0.04, ans=r"\(\tfrac29\approx0.22\)",
 note=r"The official answer is 0.22 with the accepted range 0.19 to 0.25.",
 plain=r"Covariance of \(X\) with a sum that contains \(X\) itself.", c=r"Bilinearity: \(\operatorname{Cov}(X,X+Y)=\operatorname{Var}(X)+\operatorname{Cov}(X,Y)\).", th=TH_V,
 h=r"Split the covariance: \(\operatorname{Cov}(X,X+Y)=\operatorname{Cov}(X,X)+\operatorname{Cov}(X,Y)\).",
 s=[(r"\(\operatorname{Cov}(X,U)=\operatorname{Cov}(X,X)+\operatorname{Cov}(X,Y)=\operatorname{Var}(X)+0\).", r"Bilinearity, and part (i) gave \(\operatorname{Cov}(X,Y)=0\)."), (r"\(\mathbb{E}[X^2]=1\cdot\tfrac13+0\cdot\tfrac23=\tfrac13\) and \(\mathbb{E}[X]=-\tfrac13\).", r"From the marginal of \(X\)."), (r"\(\operatorname{Var}(X)=\tfrac13-\tfrac19=\tfrac29\approx0.222\).", r"\(\mathbb{E}X^2-(\mathbb{E}X)^2\)."), (r"Check the long way: \(\mathbb{E}[XU]=\tfrac13\), \(\mathbb{E}[X]\mathbb{E}[U]=\tfrac19\); \(\tfrac13-\tfrac19=\tfrac29\) ✓.", r"Agrees with the official table method.")],
 w=r"\(\tfrac29\approx0.22\).", x=[(r"\(0\)", r"this is \(\operatorname{Cov}(X,Y)\) from part (i)"), (r"\(\tfrac13\)", r"\(\mathbb{E}[X^2]\) or \(\mathbb{E}[XU]\), not subtracting the mean term"), (r"\(\tfrac19\)", r"\(\big(\mathbb{E}X\big)^2\) only")],
 tr=r"Building the full pmf of \(U\) when a one-line bilinearity step does it.",
 v=[(r"\(\operatorname{Cov}(Y,U)\)", r"\(\operatorname{Var}(Y)+\operatorname{Cov}(X,Y)=\tfrac12\)."), (r"\(\operatorname{Var}(U)\)", r"\(\tfrac29+\tfrac12+0=\tfrac{13}{18}\)."), (r"\(\operatorname{Cov}(X,2X-3Y)\)", r"\(2\cdot\tfrac29=\tfrac49\).")],
 p=dict(t='num', q=r"\(\operatorname{Var}(X)=4\), \(\operatorname{Var}(Y)=9\), \(\operatorname{Cov}(X,Y)=2\). Find \(\operatorname{Cov}(X,\,X+3Y)\).", a=4 + 3 * 2, e=r"\(4+3\cdot2=10\)."),
 r=[r"Expand by bilinearity.", r"\(\operatorname{Cov}(X,X)=\operatorname{Var}(X)\).", r"Reuse earlier parts."], k=r"**'Cov with a sum is a sum of Covs.'**")
_EX2 = Rt(1, 3); assert _EX2 - Rt(1, 9) == Rt(2, 9)
_pm = {(-1, -1): Rt(1, 12), (0, -1): Rt(1, 6), (-1, 0): Rt(1, 6), (0, 0): Rt(1, 3), (-1, 1): Rt(1, 12), (0, 1): Rt(1, 6)}; assert sum(_pm.values()) == 1
_eu = sum((x + y) * v for (x, y), v in _pm.items()); _exu = sum(x * (x + y) * v for (x, y), v in _pm.items()); _ex = sum(x * v for (x, y), v in _pm.items())
assert _exu - _ex * _eu == Rt(2, 9) and _exu == Rt(1, 3) and _ex * _eu == Rt(1, 9)
_vy = sum(y * y * v for (x, y), v in _pm.items()); assert _vy == Rt(1, 2)

Q(src='GA', n=18, t='msq', lesson=C_, q=r"\(X\) has mean \(\mu=10\) and standard deviation \(\sigma=8\). Let \(Z=\dfrac{X-\mu}{\sigma}\). Which statements are true?",
 o=[r"\(\mathbb{E}[Z]=0\)", r"\(\operatorname{Var}(Z)=1\)", r"Using Markov's inequality, \(\Pr(Z\ge2)\le0.25\)", r"Using Markov's inequality, \(\Pr(X\ge64)\le0.16\)", r"\(\Pr(Z\gt2)=0.25\)"], a=[0, 1, 3],
 plain=r"Standardise, then check each claim about \(Z\) and about Markov's bound.", c=r"Standardisation, and when Markov's inequality may be applied.", th=TH_C + "\n\n" + TH_V,
 h=r"Markov needs a non-negative variable and only uses the mean. Is \(Z\) non-negative?",
 s=[(r"(A) \(\mathbb{E}Z=\tfrac{\mathbb{E}X-\mu}{\sigma}=0\). True.", r"Centring."), (r"(B) \(\operatorname{Var}Z=\tfrac{\operatorname{Var}X}{\sigma^2}=1\). True.", r"Scaling by \(\tfrac1\sigma\) divides the variance by \(\sigma^2\)."), (r"(C) \(Z\) takes negative values, so Markov's inequality does not apply to it. False.", r"Markov needs \(Z\ge0\)."), (r"(D) \(X\) may be treated as non-negative here, and \(\Pr(X\ge64)\le\tfrac{10}{64}=0.15625\le0.16\). True.", r"Markov with mean 10 and bar 64."), (r"(E) The distribution of \(X\) is not given, so \(\Pr(Z\gt2)\) is not 0.25. (It would be \(0.0228\) only if \(X\) were normal.) False.", r"No distribution, no exact probability.")],
 w=r"A, B and D.", x=[None, None, r"Markov is not valid for a variable that takes negative values.", None, r"The distribution is unknown; 0.25 is also not the normal tail value."],
 note=r"Option D assumes \(X\ge0\), as the official solution does (Markov needs a non-negative variable). The official answer is A, B, D.",
 tr=r"Applying Markov's inequality to any variable. It needs \(X\ge0\). Chebyshev is the tool for a standardised variable: \(\Pr(\lvert Z\rvert\ge2)\le\tfrac14\).",
 v=[(r"Chebyshev on \(Z\)", r"\(\Pr(\lvert Z\rvert\ge2)\le\tfrac14\), a true statement."), (r"Markov: \(\Pr(X\ge20)\)", r"\(\tfrac{10}{20}=0.5\)."), (r"If \(X\sim\operatorname{Normal}(10,64)\), then \(\Pr(Z\gt2)\)", r"\(0.0228\).")],
 p=dict(q=r"\(Y\ge0\) has mean 4. Which is a valid Markov bound?", o=[r"\(\Pr(Y\ge8)\le\tfrac12\)", r"\(\Pr(Y\ge8)\ge\tfrac12\)", r"\(\Pr(Y\le8)\le\tfrac12\)", r"\(\Pr(Y\ge2)\le\tfrac12\)"], a=0, e=r"\(\tfrac48=\tfrac12\), an upper bound on a **tail**."),
 r=[r"Standardised variables have mean 0, variance 1.", r"Markov needs a non-negative variable.", r"No distribution, no exact probability."], k=r"**'Markov: non-negative only.'**")

Q(src='GA', n=19, t='num', lesson=C_, q=r"\(X\) has mean 25 and variance 16. Using Chebyshev's inequality, find the smallest \(k\) such that \(\Pr(25-k\lt X\lt25+k)\ge0.90\). (Two decimals.)", a=float(4 * sqrt(10)), tol=0.02, ans=r"\(4\sqrt{10}\approx12.65\)",
 note=r"The official version is a fill-in-the-blank with options. Its blanks are (A) \(\lvert X-25\rvert\lt k\), (B) \(1-\tfrac{\sigma^2}{k^2}\), (C) \(1-\tfrac{16}{k^2}\), (D) \(0.90\), (E) \(\le\), (F) \(12.65\). The numeric answer is \(k\ge12.65\).",
 plain=r"How wide an interval around 25 is needed so that, no matter the distribution, at least 90% of the probability is inside?", c=r"Using Chebyshev's inequality in reverse to find the interval half-width.", th=TH_C,
 h=r"Set the Chebyshev lower bound \(1-\tfrac{16}{k^2}\) equal to \(0.9\).",
 s=[(r"The event is \(\lvert X-25\rvert\lt k\). Blank (A).", r"Centred at the mean."), (r"Chebyshev: \(\Pr(\lvert X-25\rvert\lt k)\ge1-\tfrac{\sigma^2}{k^2}=1-\tfrac{16}{k^2}\). Blanks (B), (C).", r"\(\sigma^2=16\)."), (r"We need \(1-\tfrac{16}{k^2}\ge0.90\), so \(\tfrac{16}{k^2}\le0.10\). Blanks (D), (E).", r"Rearrange."), (r"\(k^2\ge160\), so \(k\ge\sqrt{160}=4\sqrt{10}\approx12.65\). Blank (F).", r"Smallest allowed \(k\).")],
 w=r"\(k=4\sqrt{10}\approx12.65\).", x=[(r"\(4\)", r"this is \(\sigma\); \(k\) is a multiple \(\sqrt{10}\) of \(\sigma\)"), (r"\(160\)", r"this is \(k^2\)"), (r"\(17.89\)", r"this is the answer for a 95% target: \(\sqrt{320}\)")],
 tr=r"Leaving \(k^2\) unsolved (answering 160) or reversing the inequality when dividing. Because \(\tfrac{16}{k^2}\le0.1\) and \(k\gt0\), larger \(k\) is allowed, so the smallest is the equality value.",
 v=[(r"At least 95%", r"\(k\ge\sqrt{320}\approx17.89\)."), (r"Variance 25, at least 90%", r"\(k\ge\sqrt{250}\approx15.81\)."), (r"Variance 16, at least 75%", r"\(k\ge\sqrt{64}=8\).")],
 p=dict(t='num', q=r"\(\sigma^2=9\). Smallest \(k\) so that \(\Pr(\lvert X-\mu\rvert\lt k)\ge0.96\) by Chebyshev (2 decimals)?", a=float(sqrt(9 / 0.04)), tol=0.02, e=r"\(k^2\ge\tfrac{9}{0.04}=225\), so \(k=15\)."),
 r=[r"Write the interval as \(\lvert X-\mu\rvert\lt k\).", r"Set \(1-\tfrac{\sigma^2}{k^2}\) to the target.", r"Solve for \(k\)."], k=r"**'Target gap equals variance over k squared.'**")
same(4 * sqrt(10), sqrt(160)); same(sqrt(16 / Rt(1, 10)), 4 * sqrt(10))

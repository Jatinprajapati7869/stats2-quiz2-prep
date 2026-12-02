from qh import *
import scipy.stats as st
import math
E_, V_, C_ = 'w3-expect', 'w3-var', 'w3-cheb'
_k = sp.symbols('k', integer=True)
_lam = sp.Integer(3)
_ex2 = sp.summation(_k**2 * sp.exp(-_lam) * _lam**_k / sp.factorial(_k), (_k, 0, sp.oo))
_bet = 3 * sp.Rational(1, 6) - sp.Rational(5, 6)
# table: rows y=0,1 ; cols x=0,1,2
_T = {(0, 0): sp.Rational(1, 10), (1, 0): sp.Rational(2, 10), (2, 0): sp.Rational(1, 10), (0, 1): sp.Rational(3, 10), (1, 1): sp.Rational(1, 10), (2, 1): sp.Rational(2, 10)}
assert sum(_T.values()) == 1
_EX = sum(x * v for (x, y), v in _T.items()); _EY = sum(y * v for (x, y), v in _T.items()); _EXY = sum(x * y * v for (x, y), v in _T.items())
_cov = _EXY - _EX * _EY
_exact = st.binom.cdf(35, 100, .5) + st.binom.sf(64, 100, .5)
PRACTICE = [
num(E_, 1, r"A fair die is rolled 5 times. Find the expected sum of the rolls.", 5 * 3.5, r"Each roll has mean \(3.5\). Linearity gives \(5\cdot3.5={A}\)."),
num(E_, 1, r"A raffle ticket is worth Rs. 200 with probability \(0.001\), Rs. 20 with probability \(0.027\) and 0 otherwise. Find its expected value in rupees (2 decimals).", 200 * 0.001 + 20 * 0.027, r"\(200(0.001)+20(0.027)=0.2+0.54={A}\).", tol=0.005),
num(E_, 2, r"\(X\sim\operatorname{Poisson}(3)\). Find \(\mathbb{E}[X^2]\).", _ex2, r"\(\mathbb{E}[X^2]=\operatorname{Var}(X)+(\mathbb{E}X)^2=3+9={A}\)."),
num(E_, 2, r"Two dice are rolled and you bet 1 unit on the sum being 7, receiving 4 units back (a net gain of 3) if it is 7, and losing your unit otherwise. Find the expected net gain (3 decimals).", _bet, r"\(3\cdot\tfrac16-1\cdot\tfrac56=-\tfrac13\approx{A}\). On average you lose a third of a unit per bet.", tol=0.002),
num(E_, 3, r"The number of customers per hour is \(N\sim\operatorname{Geometric}(0.2)\) (counting trials to the first success). Each customer spends Rs. 12 on average. Find the expected hourly takings in rupees.", 12 / 0.2, r"\(\mathbb{E}[N]=\tfrac1{0.2}=5\). Takings \(=5\cdot12={A}\)."),
msq(E_, 2, r"Select all statements that are true for any random variables \(X,Y\) with finite means.", [r"\(\mathbb{E}[X+Y]=\mathbb{E}X+\mathbb{E}Y\)", r"\(\mathbb{E}[XY]=\mathbb{E}X\,\mathbb{E}Y\)", r"\(\mathbb{E}[3X-2]=3\mathbb{E}X-2\)", r"\(\mathbb{E}[X^2]=(\mathbb{E}X)^2\)"], [0, 2], r"Linearity (A and C) always holds. The product rule needs independence, and \(\mathbb{E}X^2=(\mathbb{E}X)^2+\operatorname{Var}X\)."),
num(V_, 1, r"\(\operatorname{Var}(X)=3\). Find \(\operatorname{Var}(5-2X)\).", 4 * 3, r"The constant 5 does not matter and \((-2)^2=4\): \(4\cdot3={A}\)."),
num(V_, 2, r"\(X\sim\operatorname{Binomial}(20,0.4)\) and \(Y\sim\operatorname{Poisson}(5)\) are independent. Find \(\operatorname{Var}(2X-Y)\) (1 decimal).", 4 * 20 * 0.4 * 0.6 + 5, r"\(\operatorname{Var}X=4.8\), \(\operatorname{Var}Y=5\). So \(4\cdot4.8+5={A}\).", tol=0.05),
num(V_, 2, r"Joint pmf: \(f(0,0)=0.1\), \(f(1,0)=0.2\), \(f(2,0)=0.1\), \(f(0,1)=0.3\), \(f(1,1)=0.1\), \(f(2,1)=0.2\) (first index \(x\), second \(y\)). Find \(\operatorname{Cov}(X,Y)\) (3 decimals).", _cov, r"\(\mathbb{E}X=0.9\), \(\mathbb{E}Y=0.6\), \(\mathbb{E}[XY]=1\cdot0.1+2\cdot0.2=0.5\). So \(\operatorname{Cov}=0.5-0.54={A}\).", tol=0.002),
num(V_, 3, r"\(X\) and \(Y\) are independent with variances 9 and 16. Find the correlation of \(X\) and \(X+Y\) (2 decimals).", 9 / math.sqrt(9 * 25), r"\(\operatorname{Cov}(X,X+Y)=9\) and \(\operatorname{Var}(X+Y)=25\). So \(\rho=\tfrac{9}{3\cdot5}={A}\).", tol=0.011),
mcq(V_, 2, r"\(\rho(X,Y)=0.7\). What is \(\rho(2X+1,\,-3Y)\)?", [r"\(-0.7\)", r"\(0.7\)", r"\(-2.1\)", r"\(-6\)"], 0, r"Scaling by positive 2 changes nothing, the negative factor \(-3\) flips the sign, and shifts do not matter. Correlation stays in \([-1,1]\)."),
msq(V_, 2, r"Select all that are true.", [r"\(\operatorname{Cov}(X,X)=\operatorname{Var}(X)\)", r"Independent variables always have \(\operatorname{Cov}=0\)", r"\(\operatorname{Cov}(X,Y)=0\) always implies independence", r"\(\operatorname{Cov}(aX,Y)=a\operatorname{Cov}(X,Y)\)"], [0, 1, 3], r"Zero covariance does not force independence (for example \(Y=X^2\) with symmetric \(X\))."),
num(C_, 1, r"A non-negative \(X\) has mean 5. Markov's upper bound on \(\Pr(X\ge20)\)?", 5 / 20, r"\(\tfrac{5}{20}={A}\)."),
num(C_, 2, r"\(\mu=100\), \(\sigma=10\). Chebyshev lower bound on \(\Pr(80\lt X\lt120)\)?", 1 - 100 / 400, r"\(c=20\): \(1-\tfrac{100}{400}={A}\)."),
num(C_, 2, r"What is the smallest \(k\) such that Chebyshev guarantees \(\Pr(\lvert X-\mu\rvert\lt k\sigma)\ge0.96\)?", math.sqrt(1 / 0.04), r"\(1-\tfrac1{k^2}\ge0.96\Rightarrow k^2\ge25\Rightarrow k={A}\)."),
mcq(C_, 3, r"A variable has mean 10 and standard deviation 2. For \(\Pr(X\ge16)\), which bound is smaller (better), if \(X\ge0\)?", [r"Markov: \(\tfrac{10}{16}\)", r"Chebyshev: \(\tfrac{4}{36}\)", r"They are equal", r"Neither applies"], 1, r"Markov gives \(0.625\). Chebyshev (using \(\lvert X-10\rvert\ge6\)) gives \(\tfrac4{36}\approx0.111\). More information (the variance) gives a tighter bound.", check=lambda: 10 / 16 > 4 / 36),
num(C_, 3, r"\(X\sim\operatorname{Binomial}(100,\tfrac12)\). Find the Chebyshev upper bound on \(\Pr(\lvert X-50\rvert\ge15)\) minus the exact probability (4 decimals).", 25 / 225 - _exact, r"The bound is \(\tfrac{25}{225}=0.1111\). The exact probability is about \(0.0035\). The difference is \({A}\): Chebyshev is very loose.", tol=0.001),
]

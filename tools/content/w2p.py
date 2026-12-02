from qh import *
from fractions import Fraction as F
import itertools, math
from scipy import stats
from w1tab import tab, tx
IND, FUN, GEO = 'w2-indep', 'w2-functions', 'w2-geom'
def dice(): return itertools.product(range(1, 7), repeat=2)
def pairs(n): return itertools.product(range(1, n + 1), repeat=2)
# independence test by brute force on a dict of (u,v) -> prob
def indep(d):
    us = {u for u, v in d}; vs = {v for u, v in d}
    fu = {u: sum(p for (a, b), p in d.items() if a == u) for u in us}; fv = {v: sum(p for (a, b), p in d.items() if b == v) for v in vs}
    return all(abs(d.get((u, v), 0) - fu[u] * fv[v]) < 1e-12 for u in us for v in vs)
def pair_dist(f, g):
    d = {}
    for x, y in itertools.product((0, 1), repeat=2): d[(f(x, y), g(x, y))] = d.get((f(x, y), g(x, y)), 0) + 0.25
    return d
IS_ = [indep(pair_dist(lambda x, y: x, lambda x, y: y)), indep(pair_dist(lambda x, y: x, lambda x, y: 1 - y)), indep(pair_dist(lambda x, y: x, lambda x, y: x + y)),
       indep(pair_dist(lambda x, y: x + y, lambda x, y: x - y)), indep(pair_dist(lambda x, y: x, lambda x, y: abs(x - y)))]
assert IS_ == [True, True, False, False, True]
def shape_indep(f):
    d = {(x, y): f(x, y) for x in (1, 2, 3) for y in (1, 2, 3)}; t = sum(d.values()); d = {k: v / t for k, v in d.items()}
    return indep({k: float(v) for k, v in d.items()})
SH = [shape_indep(lambda x, y: x * y), shape_indep(lambda x, y: F(x + y)), shape_indep(lambda x, y: F(x * x + y * y)), shape_indep(lambda x, y: F((x + y) ** 2))]
assert SH == [True, False, False, False]
U3 = {}
for x, y in pairs(3): U3[x + y - 2] = U3.get(x + y - 2, 0) + F(1, 9)
assert U3 == {0: F(1, 9), 1: F(2, 9), 2: F(3, 9), 3: F(2, 9), 4: F(1, 9)} and sum(v for k, v in U3.items() if k >= 3) == F(3, 9)
g = stats.geom
PRACTICE = [
# ---------------- independence ----------------
num(IND, 1, r"\(X\sim\operatorname{Bernoulli}(0.3)\) and \(Y\sim\operatorname{Bernoulli}(0.4)\) are independent. Find \(f_{XY}(1,1)\) (2 decimals).", 0.3 * 0.4,
    r"Independence means a cell is the product of the margins: \(0.3\times0.4={A}\).", tol=0.006),
mcq(IND, 1, r"Which single fact proves that \(X\) and \(Y\) are **not** independent?", [r"\(f_{XY}(0,0)=0\) while \(f_X(0)\gt0\) and \(f_Y(0)\gt0\)", r"\(f_X(0)=f_Y(0)\)", r"\(X\) and \(Y\) have the same range", r"The table has no zero cell"], 0,
    r"[[A]] contradicts \(f_{XY}(0,0)=f_X(0)f_Y(0)\gt0\). [[B]] and [[C]] say nothing about the cells, and [[D]] does not prove independence either."),
msq(IND, 2, r"\(X\) and \(Y\) are independent fair bits (each is 0 or 1 with chance \(\tfrac12\)). Select every pair that is independent.", [r"\(X\) and \(Y\)", r"\(X\) and \(1-Y\)", r"\(X\) and \(X+Y\)", r"\(X+Y\) and \(X-Y\)", r"\(X\) and \(|X-Y|\)"], [0, 1, 4],
    r"[[A]] holds by assumption, and [[B]] is a function of \(Y\) alone. For [[C]]: \(\Pr(X=1,X+Y=0)=0\) but both margins are positive. For [[D]]: \(X+Y=0\) forces \(X-Y=0\), so the cell \((0,1)\) is empty. For [[E]]: \(\Pr(|X-Y|=1\mid X=x)=\tfrac12\) for both \(x\), so [[E]] is independent.", check=lambda: IS_ == [True, True, False, False, True]),
num(IND, 2, r"\(X\sim\operatorname{Poisson}(2)\) and \(Y\sim\operatorname{Poisson}(3)\) are independent. Find \(\Pr(X=1,Y=2)\) (4 decimals).", stats.poisson.pmf(1, 2) * stats.poisson.pmf(2, 3),
    r"\(\Pr(X=1)\Pr(Y=2)=2e^{-2}\cdot\tfrac92e^{-3}=9e^{-5}\approx{A}\).", tol=0.0005),
num(IND, 2, r"Three independent \(\operatorname{Bernoulli}(0.3)\) variables. Find the probability that exactly two of them equal 1 (4 decimals).", 3 * 0.3 ** 2 * 0.7,
    r"Choose which two: \(\binom32=3\). Each arrangement has chance \(0.3^2\cdot0.7\). Total \({A}\).", tol=0.0005),
num(IND, 3, r"A fair die is rolled 4 times. Find the probability that exactly one roll is a 6 and exactly one roll is a 1 (4 decimals).", F(4 * 3 * 4 ** 2, 6 ** 4),
    r"Arrange the 6 and the 1: \(4\cdot3=12\) ways. The other two rolls are from 2 to 5: \(\big(\tfrac46\big)^2\). Chance \(12\cdot\tfrac1{36}\cdot\tfrac49=\tfrac{4}{27}\approx{A}\).", tol=0.0005),
mcq(IND, 2, r"\(f_{XY}(x,y)\) is proportional to the expression below on \(x,y\in\{1,2,3\}\). For which expression are \(X\) and \(Y\) independent?", [r"\(xy\)", r"\(x+y\)", r"\(x^2+y^2\)", r"\((x+y)^2\)"], 0,
    r"Only [[A]] splits into a factor in \(x\) times a factor in \(y\). The others do not split, so they are dependent.", check=lambda: SH == [True, False, False, False]),
# ---------------- functions ----------------
num(FUN, 1, r"Two fair dice are rolled and \(Z\) is the sum. Find \(\Pr(Z=9)\) (4 decimals).", F(sum(1 for a_, b_ in dice() if a_ + b_ == 9), 36),
    r"The pairs are \((3,6),(4,5),(5,4),(6,3)\): \(\tfrac4{36}\approx{A}\).", tol=0.0006),
num(FUN, 2, r"\(X,Y\) are independent and each is \(\operatorname{Uniform}\{1,2,3,4\}\). Find \(\Pr(\max\{X,Y\}=3)\) (4 decimals).", F(sum(1 for a_, b_ in pairs(4) if max(a_, b_) == 3), 16),
    r"Corner \((3,3)\), plus the arms \((3,1),(3,2)\) and \((1,3),(2,3)\): 5 cells of \(\tfrac1{16}\). So \(\tfrac5{16}={A}\).", tol=0.0006),
num(FUN, 2, r"\(X,Y\) are independent \(\operatorname{Geometric}(0.2)\) variables. Find \(\Pr(\min\{X,Y\}\gt3)\) (4 decimals).", 0.8 ** 6,
    r"The min exceeds 3 only if both exceed 3: \((0.8^3)(0.8^3)=0.8^6\approx{A}\).", tol=0.0005),
mcq(FUN, 1, r"\(X\) and \(Y\) are independent with CDFs \(F_X\) and \(F_Y\). What is \(\Pr(\max\{X,Y\}\gt z)\)?", [r"\(1-F_X(z)F_Y(z)\)", r"\(F_X(z)F_Y(z)\)", r"\((1-F_X(z))(1-F_Y(z))\)", r"\(F_X(z)+F_Y(z)\)"], 0,
    r"The max is at most \(z\) only if both are, with chance \(F_XF_Y\). So the tail is the complement, [[A]]. [[B]] is the CDF of the max, [[C]] is the chance that the min exceeds \(z\)."),
num(FUN, 2, r"\(X\sim\operatorname{Poisson}(1.5)\) and \(Y\sim\operatorname{Poisson}(2.5)\) are independent. Find \(\Pr(X+Y=4)\) (4 decimals).", stats.poisson.pmf(4, 4),
    r"The sum is \(\operatorname{Poisson}(4)\): \(e^{-4}\tfrac{4^4}{4!}\approx{A}\).", tol=0.0006),
msq(FUN, 3, r"\(X,Y\) are independent \(\operatorname{Uniform}\{0,1,2\}\) and \(Z=X+Y\). Select all true statements.", [r"The range of \(Z\) is \(\{0,1,2,3,4\}\).", r"\(f_Z(2)=\tfrac39\)", r"\(Z\) is uniformly distributed.", r"\(f_Z(4)=\tfrac19\)", r"\(\Pr(Z\ge3)=\tfrac39\)"], [0, 1, 3, 4],
    r"The diagonals have 1, 2, 3, 2, 1 cells of \(\tfrac19\), so \(f_Z=\tfrac19,\tfrac29,\tfrac39,\tfrac29,\tfrac19\). [[A]], [[B]], [[D]] are true. [[C]] is false because the PMF is not flat. [[E]] is true: \(\tfrac29+\tfrac19=\tfrac39\).", check=lambda: U3 == {0: F(1, 9), 1: F(2, 9), 2: F(3, 9), 3: F(2, 9), 4: F(1, 9)}),
num(FUN, 3, r"Two fair dice give \(X\) and \(Y\). Find \(\Pr(X=3\mid X+Y=8)\) (4 decimals).", F(1, 5),
    r"The pairs with sum 8 are \((2,6),(3,5),(4,4),(5,3),(6,2)\), five equally likely cells. Only \((3,5)\) has \(X=3\): \(\tfrac15={A}\).", tol=0.0006),
num(FUN, 3, r"Two fair dice give \(X\) and \(Y\). Find \(\Pr(|X-Y|=2)\) (4 decimals).", F(sum(1 for a_, b_ in dice() if abs(a_ - b_) == 2), 36),
    r"Differences of 2 (in either direction): \(\{1,3\},\{2,4\},\{3,5\},\{4,6\}\), each in 2 orders: 8 cells. \(\tfrac8{36}\approx{A}\).", tol=0.0006),
mcq(FUN, 3, r"\(X\sim\operatorname{Poisson}(1)\) and \(Y\sim\operatorname{Poisson}(4)\) are independent. Given \(X+Y=10\), the distribution of \(X\) is", [r"\(\operatorname{Binomial}(10,\tfrac15)\)", r"\(\operatorname{Binomial}(10,\tfrac45)\)", r"\(\operatorname{Poisson}(5)\)", r"\(\operatorname{Uniform}\{0,\dots,10\}\)"], 0,
    r"Given the total, each of the 10 events belongs to \(X\) with chance \(\tfrac{\lambda_X}{\lambda_X+\lambda_Y}=\tfrac15\): [[A]]. [[B]] is the share of \(Y\)."),
# ---------------- geometric ----------------
num(GEO, 1, r"\(X\sim\operatorname{Geometric}(0.3)\). Find \(\Pr(X=4)\) (4 decimals).", g(0.3).pmf(4),
    r"Three failures then a success: \(0.7^3\cdot0.3\approx{A}\).", tol=0.0005),
num(GEO, 1, r"\(X\sim\operatorname{Geometric}(0.3)\). Find \(\Pr(X\gt5)\) (4 decimals).", 0.7 ** 5,
    r"More than 5 trials means the first 5 all fail: \(0.7^5\approx{A}\).", tol=0.0005),
num(GEO, 2, r"\(X\sim\operatorname{Geometric}(0.25)\). Find \(\Pr(X\gt10\mid X\gt6)\) (4 decimals).", 0.75 ** 4,
    r"Memorylessness: it equals \(\Pr(X\gt4)=0.75^4\approx{A}\).", tol=0.0005),
msq(GEO, 2, r"\(X\sim\operatorname{Geometric}(0.1)\). Select all true statements.", [r"\(\Pr(X\gt7\mid X\gt3)=\Pr(X\gt4)\)", r"\(\Pr(X=7\mid X\gt3)=\Pr(X=4)\)", r"\(\Pr(X\gt7\mid X\gt3)=\Pr(X\gt7)\)", r"\(\Pr(X=7\mid X\gt3)=\Pr(X=7)\)", r"\(\Pr(X\gt7\mid X\gt3)=0.9^4\)"], [0, 1, 4],
    r"Memorylessness subtracts the past: [[A]] and [[B]] are exactly that. [[E]] equals [[A]] because \(\Pr(X\gt4)=0.9^4\). [[C]] and [[D]] ignore the condition and are false.",
    check=lambda: close(g(0.1).sf(7) / g(0.1).sf(3), g(0.1).sf(4)) and close(g(0.1).pmf(7) / g(0.1).sf(3), g(0.1).pmf(4)) and not close(g(0.1).sf(7), g(0.1).sf(4))),
num(GEO, 3, r"\(X\sim\operatorname{Geometric}(0.3)\) and \(Y\sim\operatorname{Geometric}(0.5)\) are independent. Find \(\Pr(X\lt Y)\) (4 decimals).", 0.3 * 0.5 / (1 - 0.7 * 0.5),
    r"\(\Pr(X\lt Y)=\sum_k\Pr(X=k)\Pr(Y\gt k)=\sum_k0.3\cdot0.7^{k-1}\cdot0.5^k=\dfrac{0.3\cdot0.5}{1-0.7\cdot0.5}={A}\).", tol=0.001),
num(GEO, 3, r"\(X,Y\) are i.i.d. \(\operatorname{Geometric}(\tfrac14)\). Find \(\Pr(X+Y=6)\) (4 decimals).", 5 * 0.25 ** 2 * 0.75 ** 4,
    r"Five splits \((i,6-i)\), each of chance \(\tfrac1{16}\big(\tfrac34\big)^4\). Total \(5\cdot\tfrac1{16}\cdot\tfrac{81}{256}\approx{A}\).", tol=0.0005),
]

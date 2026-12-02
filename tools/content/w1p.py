from qh import *
from fractions import Fraction as F
import itertools, math
from w1tab import tab, tx
J, M, C = 'w1-joint', 'w1-marginal', 'w1-cond'
def T(d, xs, ys, **kw): return '\n\n$$' + tab(d, xs, ys, **kw) + '$$'
def comb(n, k): return math.comb(n, k)
def dice():
    for a_, b_ in itertools.product(range(1, 7), repeat=2): yield a_, b_
tabP = {(0, 1): F(1, 10), (1, 1): F(2, 10), (2, 1): F(1, 10), (0, 2): F(3, 10), (1, 2): F(1, 10), (2, 2): F(2, 10)}
assert sum(tabP.values()) == 1
tabP2 = {(0, 0): F(1, 8), (1, 0): F(1, 4), (0, 1): F(1, 4), (1, 1): F(1, 8), (0, 2): F(1, 8), (1, 2): F(1, 8)}
assert sum(tabP2.values()) == 1
k5 = F(1, sum(x + y for x in range(4) for y in range(3)))
spam = lambda a_, b_: sp.exp(-2) * 2 ** a_ / sp.factorial(a_) * sp.exp(-8) * 8 ** b_ / sp.factorial(b_)
n_to = lambda n_t: sum(F(comb(4, n), 16) * F(comb(n, n_t - n), 2 ** n) for n in range(0, 5) if 0 <= n_t - n <= n)
PRACTICE = [
num(J, 1, r"\(f_{XY}(x,y)=\tfrac{x+2y}{c}\) for \(x\in\{0,1,2\}\) and \(y\in\{0,1\}\). Find \(c\).", sum(x + 2 * y for x in range(3) for y in range(2)),
    r"Numerators: \(0,1,2\) for \(y=0\) and \(2,3,4\) for \(y=1\). They add to \({A}\), so \(c={A}\).", tol=0.01),
num(J, 1, r"Two fair dice are rolled. \(X\) is the smaller and \(Y\) the larger number. Find \(f_{XY}(2,5)\) (4 decimals).", F(sum(1 for a_, b_ in dice() if min(a_, b_) == 2 and max(a_, b_) == 5), 36),
    r"Two different values, so two orders: \((2,5)\) and \((5,2)\). \(\tfrac2{36}\approx{A}\).", tol=0.0006),
mcq(J, 2, r"Which table could be a joint PMF? (Cells listed row by row.)", [r"\(0.1,\ 0.2,\ 0.3,\ 0.4\)", r"\(0.3,\ 0.3,\ 0.3,\ 0.3\)", r"\(0.5,\ 0.5,\ 0.2,\ -0.2\)", r"\(0.25,\ 0.25,\ 0.25,\ 0.35\)"], 0,
    r"Only [[A]] has non-negative cells adding to exactly 1. [[B]] adds to 1.2, [[C]] has a negative cell, [[D]] adds to 1.1.", check=lambda: close(0.1 + 0.2 + 0.3 + 0.4, 1) and close(sum([.3] * 4), 1.2)),
num(J, 2, r"A bag has 2 red, 3 blue and 4 green balls. Three are drawn without replacement. \(X\) is the number of red and \(Y\) the number of blue. Find \(f_{XY}(1,1)\) (4 decimals).", F(comb(2, 1) * comb(3, 1) * comb(4, 1), comb(9, 3)),
    r"\(\tfrac{\binom21\binom31\binom41}{\binom93}=\tfrac{24}{84}\approx{A}\).", tol=0.001),
num(J, 3, r"\(f_{XY}(x,y)=k(x+y)\) for \(x\in\{0,1,2,3\}\), \(y\in\{0,1,2\}\). Find \(\Pr(X\ge2,\ Y\ge1)\) (4 decimals).", sum(k5 * (x + y) for x in (2, 3) for y in (1, 2)),
    r"The numerators over all 12 cells add to 42, so \(k=\tfrac1{42}\). The cells with \(x\in\{2,3\},y\in\{1,2\}\) have numerators \(3,4,4,5\), adding to 16: \(\tfrac{16}{42}\approx{A}\).", tol=0.001),
msq(J, 3, r"Three fair coins are tossed. \(X\) is the number of heads in the first two tosses and \(Y\) the number of heads in the last two. Select all true statements.",
    [r"\(f_{XY}(1,1)=\tfrac14\)", r"\(f_{XY}(0,2)=0\)", r"\(f_{XY}(2,2)=\tfrac18\)", r"\(\Pr(X=Y)=\tfrac14\)"], [0, 1, 2],
    r"List the 8 outcomes as \((X,Y)\): \(HHH(2,2)\), \(HHT(2,1)\), \(HTH(1,1)\), \(HTT(1,0)\), \(THH(1,2)\), \(THT(1,1)\), \(TTH(0,1)\), \(TTT(0,0)\). So [[A]]: \(\tfrac28\) true; [[B]]: no outcome gives \((0,2)\), true; [[C]]: \(\tfrac18\), true. [[D]] is false: \(X=Y\) for \(HHH,HTH,THT,TTT\), which is \(\tfrac48=\tfrac12\).",
    check=lambda: (lambda o: o.count((1, 1)) == 2 and (0, 2) not in o and o.count((2, 2)) == 1 and sum(1 for p in o if p[0] == p[1]) == 4)([(c[:2].count('H'), c[1:].count('H')) for c in itertools.product('HT', repeat=3)])),
num(M, 1, r"A joint table (rows \(Y\), columns \(X\)) is" + T(tabP, [0, 1, 2], [1, 2]) + "\n\n" + r"Find \(f_X(1)\) (2 decimals).", tabP[(1, 1)] + tabP[(1, 2)], r"Column \(X=1\): \(0.2+0.1={A}\).", tol=0.006),
mcq(M, 2, r"\(f_{XY}(x,y)=(1-p)^2p^{x+y}\) for \(x,y\ge0\). The marginal \(f_X(x)\) is", [r"\((1-p)\,p^{x}\)", r"\((1-p)^2p^{x}\)", r"\(p^{x}\)", r"\((1-p)^2p^{x+1}\)"], 0,
    r"Sum out \(y\): \((1-p)^2p^x\sum_yp^y=(1-p)^2p^x\cdot\tfrac1{1-p}=(1-p)p^x\)."),
num(M, 2, r"\(f_{XY}(x,y)=\tfrac{x+y}{18}\) for \(x,y\in\{0,1,2\}\). Find \(f_Y(2)\) (4 decimals).", F(sum(x + 2 for x in range(3)), 18),
    r"Row \(Y=2\): \(\tfrac{2+3+4}{18}=\tfrac9{18}={A}\).", tol=0.001),
num(M, 3, r"\(f_{XY}(x,y)=\tfrac1{2^{x+y+2}}\) for integers \(x,y\ge0\). Find \(\Pr(X\ge2)\) (4 decimals).", sp.summation(sp.Rational(1, 2) ** (sp.Symbol('x', integer=True) + 1), (sp.Symbol('x', integer=True), 2, sp.oo)),
    r"The marginal is \(f_X(x)=\tfrac1{2^{x+1}}\). \(\sum_{x\ge2}\tfrac1{2^{x+1}}=\tfrac18+\tfrac1{16}+\cdots=\tfrac14={A}\).", tol=0.001),
msq(M, 3, r"A fair die is rolled 4 times. \(X\) is the number of 1s and \(Y\) the number of 6s. Select all true statements.",
    [r"\(X\sim\operatorname{Binomial}(4,\tfrac16)\)", r"\(f_{XY}(2,3)=0\)", r"\(f_{XY}(1,1)=\tfrac{4\cdot3\cdot16}{6^4}\)", r"\(f_X(1)=f_{XY}(1,0)\)"], [0, 1, 2],
    r"[[A]] a roll is a 1 or not. [[B]] two 1s and three 6s need 5 rolls. [[C]] choose the 1, choose the 6, the other two rolls are 'other' (chance \(\tfrac46\) each): \(\tfrac{12\cdot16}{1296}\). [[D]] is false: \(f_X(1)\) adds \(f_{XY}(1,y)\) over all \(y\), not just \(y=0\)."),
num(C, 1, r"A joint table (rows \(Y\), columns \(X\)) is" + T(tabP2, [0, 1], [0, 1, 2]) + "\n\n" + r"Find \(f_{Y\mid X=1}(0)\) (4 decimals).", F(tabP2[(1, 0)], sum(tabP2[(1, y)] for y in range(3))),
    r"Column \(X=1\): \(\tfrac14,\tfrac18,\tfrac18\), total \(\tfrac12\). So \(\tfrac{1/4}{1/2}={A}\).", tol=0.001),
num(C, 2, r"Bag \(A\) (chosen with chance 0.6) has 3 red and 1 blue ball. Bag \(B\) (chance 0.4) has 1 red and 3 blue. A bag is chosen at random and one ball is drawn: it is red. Find the probability the bag was \(A\) (4 decimals).", F(6, 10) * F(3, 4) / (F(6, 10) * F(3, 4) + F(4, 10) * F(1, 4)),
    r"Bayes: \(\tfrac{0.6\cdot0.75}{0.6\cdot0.75+0.4\cdot0.25}=\tfrac{0.45}{0.55}\approx{A}\).", tol=0.001),
mcq(C, 2, r"The number of texts per hour is \(\operatorname{Poisson}(10)\) and each is spam with chance 0.2, independently. The probability of exactly 2 spam and 3 non-spam in an hour is", [r"\(\dfrac{e^{-2}2^2}{2!}\cdot\dfrac{e^{-8}8^3}{3!}\)", r"\(\dfrac{e^{-10}10^5}{5!}\)", r"\(\dbinom52(0.2)^2(0.8)^3\)", r"\(\dfrac{e^{-10}2^28^3}{2!\,3!}\cdot e^{10}\)"], 0,
    r"Spam and non-spam are independent \(\operatorname{Poisson}(2)\) and \(\operatorname{Poisson}(8)\), so their joint is the product. [[C]] is the binomial part only: it omits the Poisson chance that exactly 5 texts arrive."),
num(C, 3, r"A fair coin is tossed 4 times, and the number of heads \(N\) is counted. The coin is then tossed \(N\) more times. Find the probability of exactly 3 heads in total (4 decimals).", n_to(3),
    r"\((N,\text{second-stage heads})=(2,1),(3,0)\): \(\tfrac{6}{16}\cdot\tfrac12+\tfrac4{16}\cdot\tfrac18=\tfrac{3}{16}+\tfrac1{32}=\tfrac{7}{32}\approx{A}\).", tol=0.001),
num(C, 3, r"\(X_1,X_2,X_3\) are binary. \(\Pr(X_1=1)=0.5\), \(\Pr(X_2=1\mid X_1=1)=0.6\) and \(\Pr(X_3=1\mid X_1=1,X_2=1)=0.7\). Find \(\Pr(X_1=1,X_2=1,X_3=1)\) (3 decimals).", 0.5 * 0.6 * 0.7,
    r"Chain rule: \(0.5\times0.6\times0.7={A}\).", tol=0.002),
msq(C, 2, r"Select all statements that always hold for a joint PMF \(f_{XY}\).", [r"\(f_{Y\mid X=x}(y)\ge0\) for every \(y\)", r"\(\sum_yf_{Y\mid X=x}(y)=1\) when \(f_X(x)\gt0\)", r"\(\sum_xf_{Y\mid X=x}(y)=1\) for each \(y\)", r"\(f_{XY}(x,y)=f_X(x)\,f_{Y\mid X=x}(y)\)"], [0, 1, 3],
    r"A conditional PMF adds to 1 over its free variable ([[B]]), not over the conditioning variable ([[C]] is false). [[A]] and [[D]] hold always."),
num(J, 2, r"Toss a fair coin 3 times. \(X\) is the number of heads and \(Y\) is 1 if the first toss is a head, otherwise 0. Find \(f_{XY}(2,1)\) (4 decimals).", F(2, 8),
    r"First toss \(H\) and exactly one more head among the last two: \(HHT\) and \(HTH\). \(\tfrac28={A}\).", tol=0.001),
num(C, 1, r"Using the table with rows \(Y\) and columns \(X\)" + T(tabP, [0, 1, 2], [1, 2]) + "\n\n" + r"Find \(\Pr(Y=2\mid X\ge1)\) (4 decimals).", sum(tabP[(x, 2)] for x in (1, 2)) / sum(tabP[(x, y)] for x in (1, 2) for y in (1, 2)),
    r"Event \(X\ge1\): columns \(X=1,2\). Cells in row \(Y=2\): \(0.1+0.2=0.3\). All cells of those columns: \(0.2+0.1+0.1+0.2=0.6\). So \(\tfrac{0.3}{0.6}={A}\).", tol=0.001),
]

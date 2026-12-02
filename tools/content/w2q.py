from fractions import Fraction as F
import itertools, math
import numpy as np
import sympy as sp
from scipy import stats
from w1tab import *
from w2q_th import *
QUESTIONS = []
def Q(**k): QUESTIONS.append(k)
def T(d, xs, ys, **kw): return '\n\n$$' + tab(d, xs, ys, **kw) + '$$'
def chk(c, msg=''): assert c, msg
IND, FUN, GEO = 'w2-indep', 'w2-functions', 'w2-geom'
def dice():
    return itertools.product(range(1, 7), repeat=2)
# ================= Practice assignment, week 2 =================
# ---- PA1: two coin tosses, X heads and Y tails
P1 = {(0, 2): F(1, 4), (1, 1): F(1, 2), (2, 0): F(1, 4)}
chk(total(P1) == 1 and P1.get((0, 0), 0) == 0)
Q(src='PA', n=1, t='msq', lesson=IND, q=r"A fair coin is tossed twice. \(X\) is the number of heads and \(Y\) is the number of tails. Choose the correct statements.",
 o=[r"\(X\) and \(Y\) are independent.", r"\(X\) and \(Y\) are dependent.", r"\(f_{XY}(1,1)=\tfrac12\)", r"\(f_{Y\mid X=0}(1)=\tfrac14\)"], a=[1, 2],
 c=r"Build the table, then test independence on one cell.", th=TH_IND + " " + TH_FUN, h=r"Write the three possible outcomes \((X,Y)\) first. Which cell is empty?",
 s=[(r"The outcomes are \(HH\to(2,0)\), \(HT\) or \(TH\to(1,1)\), \(TT\to(0,2)\). So the table has three non-zero cells: \(\tfrac14,\tfrac12,\tfrac14\).", r"Since \(Y=2-X\), only three pairs happen."),
    (r"The margins are \(f_X(0)=\tfrac14\) and \(f_Y(0)=\tfrac14\), but the cell \(f_{XY}(0,0)=0\).", r"Compare the cell with the product of margins."),
    (r"\(0\ne\tfrac14\cdot\tfrac14=\tfrac1{16}\), so the variables are **dependent**. One failing cell is enough.", r"A is false, B is true."),
    (r"From the table \(f_{XY}(1,1)=\tfrac12\), so C is true.", r"Read the cell."),
    (r"\(f_{Y\mid X=0}(1)=\dfrac{f_{XY}(0,1)}{f_X(0)}=\dfrac{0}{1/4}=0\), so D is false.", r"The cell \((0,1)\) is empty: no heads means two tails.")],
 w=r"B and C.", x=[r"The cell \((0,0)\) is 0, but the product of the margins is \(\tfrac1{16}\).", None, None, r"The cell \(f_{XY}(0,1)\) is 0, so the conditional is 0, not \(\tfrac14\)."],
 tr=r"Checking one cell that happens to match (for example \((1,1)\)) and declaring independence. You need every cell, and a single failure settles dependence.",
 v=[(r"\(\Pr(X=Y)\)", r"Only \((1,1)\): \(\tfrac12\)."), (r"\(f_{X\mid Y=1}(1)\)", r"Row \(Y=1\) has just the cell \(\tfrac12\), so the conditional is 1."), (r"Toss 3 times instead", r"Still dependent, because \(Y=3-X\) is fixed by \(X\).")],
 p=dict(t='num', q=r"Toss a fair coin 3 times. \(X\) is the number of heads and \(Y\) the number of tails. Find \(f_{XY}(1,2)\) (4 decimals).", a=round(float(F(math.comb(3, 1), 8)), 4), tol=0.001, e=r"One head and two tails: \(\binom31\tfrac18=\tfrac38=0.375\)."),
 r=[r"One failing cell proves dependence.", r"A zero cell with non-zero margins always fails.", r"Check every cell to prove independence."], k=r"**'One bad cell breaks independence.'**")
# ---- PA2: dice, Y-X is second die
n_ = sum(1 for a_, b_ in dice() if (a_ + b_) - a_ >= 6)
chk(F(n_, 36) == F(1, 6))
Q(src='PA', n=2, lesson=FUN, q=r"Two fair dice are thrown. \(X\) is the outcome on the first die and \(Y\) is the sum of both dice. Find \(\Pr(Y-X\ge6)\).",
 o=[I_(tx(F(1, 6))), I_(tx(F(1, 12))), I_(tx(F(5, 12))), I_(tx(F(1, 24)))], a=0,
 c=r"A function of two variables that turns out to be a simple one.", th=TH_FUN, h=r"What is \(Y-X\) in words?",
 s=[(r"\(Y=X+(\text{second die})\), so \(Y-X\) is just the second die.", r"Simplify the function first."),
    (r"\(Z=Y-X\) takes the values \(1,\dots,6\), each with chance \(\tfrac16\).", r"A fair die is uniform."),
    (r"\(\Pr(Z\ge6)=\Pr(Z=6)=\tfrac16\).", r"Only one value satisfies it.")],
 w=r"\(\tfrac16\).", x=[None, r"Would need 3 of the 36 pairs, but exactly 6 pairs have second die 6.", r"Would need 15 of the 36 pairs. Only the 6 pairs with second die 6 count.", r"Would need 1.5 pairs out of 36."],
 tr=r"Starting a 36-cell table when one line of algebra (\(Y-X\) is the second die) gives the answer.",
 v=[(r"\(\Pr(Y-X\le2)\)", r"Second die is 1 or 2: \(\tfrac26=\tfrac13\)."), (r"\(\Pr(Y\ge11)\)", r"Pairs \((5,6),(6,5),(6,6)\): \(\tfrac3{36}=\tfrac1{12}\)."), (r"\(\Pr(2Y-2X\ge10)\)", r"Same as second die \(\ge5\): \(\tfrac26\).")],
 p=dict(t='num', q=r"Same two dice. Find \(\Pr(Y-X\le2)\) (4 decimals).", a=round(2 / 6, 4), tol=0.001, e=r"\(Y-X\) is the second die, so \(\Pr(\le2)=\tfrac26=0.3333\)."),
 r=[r"Simplify the function.", r"\(Y-X\) is the second die.", r"A fair die is uniform."], k=r"**'Look for the shortcut before the table.'**")
# ---- PA3: product form
x_, y_ = sp.symbols('x y', integer=True, nonnegative=True)
f3 = sp.Rational(9, 16) / 4 ** (x_ + y_)
fx3 = sp.simplify(sp.summation(f3, (y_, 0, sp.oo)))
chk(sp.simplify(fx3 - sp.Rational(3, 4) / 4 ** x_ * 1) == 0 or sp.simplify(fx3 - 3 / (4 ** (x_ + 1))) == 0)
chk(sp.simplify(sp.summation(3 / 4 ** (x_ + 1), (x_, 0, sp.oo)) - 1) == 0 and sp.simplify(sp.summation(3 / 4 ** x_, (x_, 0, sp.oo)) - 4) == 0)
Q(src='PA', n=3, t='msq', lesson=IND, q=r"The numbers of cars \(X\) and bikes \(Y\) reaching a corner in 15 minutes have joint PMF \(f_{XY}(x,y)=\dfrac{9}{16\cdot4^{x+y}}\) for \(x,y=0,1,2,\dots\). Choose the correct options.",
 o=[r"The marginal is \(f_X(x)=\dfrac{3}{4^{x+1}}\).", r"The marginal is \(f_X(x)=\dfrac{3}{4^{x}}\).", r"\(X\) and \(Y\) are independent.", r"\(X\) and \(Y\) are dependent."], a=[0, 2],
 c=r"A joint PMF given by a formula: sum out one variable, then compare with the product.", th=TH_IND + " " + TH_FUN, h=r"Pull the \(x\) part out of the sum over \(y\). What geometric series is left?",
 s=[(r"\(f_X(x)=\sum_{y\ge0}\dfrac{9}{16\cdot4^x\cdot4^y}=\dfrac{9}{16\cdot4^x}\sum_{y\ge0}\Big(\tfrac14\Big)^y\).", r"Factor out what does not depend on \(y\)."),
    (r"The series is \(\dfrac1{1-1/4}=\tfrac43\), so \(f_X(x)=\dfrac{9}{16\cdot4^x}\cdot\dfrac43=\dfrac{3}{4\cdot4^x}=\dfrac3{4^{x+1}}\).", r"Geometric series."),
    (r"By symmetry \(f_Y(y)=\dfrac3{4^{y+1}}\).", r"The formula treats \(x\) and \(y\) alike."),
    (r"\(f_X(x)f_Y(y)=\dfrac{3}{4^{x+1}}\cdot\dfrac{3}{4^{y+1}}=\dfrac{9}{16\cdot4^{x+y}}=f_{XY}(x,y)\) for every \((x,y)\).", r"The product of margins equals the joint everywhere."),
    (r"So the variables are independent. A and C are correct.", r"Independent, not dependent.")],
 w=r"A and C.", x=[None, r"These do not add to 1: \(\sum_x3/4^x=4\). The extra factor \(\tfrac14\) is needed.", None, r"The product of margins matches the joint at every point, so they are independent."],
 tr=r"Forgetting that the infinite sum over \(y\) starts at \(y=0\), so the series is \(\tfrac43\) and not \(\tfrac13\).",
 v=[(r"\(f_{XY}(x,y)\propto 2^{-x}3^{-y}\)", r"Splits into a part in \(x\) times a part in \(y\) on a rectangle, so independent."), (r"\(f_{XY}(x,y)\propto x+y\)", r"Does not split into two parts, so dependent."), (r"The same \(9/(16\cdot4^{x+y})\) but only on \(x\ge y\)", r"The range is not a rectangle, so dependent.")],
 p=dict(t='num', q=r"\(f_{XY}(x,y)=c\,(1/2)^{x+y}\) for \(x,y=0,1,2,\dots\). Find \(c\) (4 decimals).", a=0.25, tol=0.001, e=r"The sum is \(c\cdot2\cdot2=4c=1\), so \(c=\tfrac14=0.25\). It splits as \(\tfrac12(1/2)^x\cdot\tfrac12(1/2)^y\), so \(X,Y\) are independent."),
 r=[r"Sum out the other variable.", r"Compare joint with the product of margins.", r"A product form on a rectangle means independent."], k=r"**'Joint splits, variables split.'**")
# ---- PA4: four iid Poisson(4)
lam = 4
p0 = stats.poisson.pmf(0, lam); p1 = stats.poisson.pmf(1, lam); po = 1 - p0 - p1
val4 = 12 * p0 * p1 * po ** 2
# brute force over four variables
pm = stats.poisson.pmf(np.arange(0, 41), lam)
cat = np.array([0, 1] + [2] * 39)
tot4 = 0.0
for c4 in itertools.product(range(3), repeat=4):
    if c4.count(0) == 1 and c4.count(1) == 1:
        w_ = 1.0
        for cc in c4: w_ *= (p0 if cc == 0 else p1 if cc == 1 else po)
        tot4 += w_
chk(abs(tot4 - val4) < 1e-12 and abs(val4 - 48 * math.exp(-8) * (1 - 5 * math.exp(-4)) ** 2) < 1e-12)
Q(src='PA', n=4, lesson=IND, q=r"Let \(X_1,X_2,X_3,X_4\) be independent and identically distributed \(\operatorname{Poisson}\) random variables with \(\lambda=4\). Find the probability that exactly one of the \(X_i\) equals 0 and exactly one of the \(X_i\) equals 1.",
 o=[r"\(24e^{-8}\,(1-25e^{-8})\)", r"\(24e^{-8}\,(1-5e^{-4})^2\)", r"\(48e^{-8}\,(1-e^{-8})\)", r"\(48e^{-8}\,(1-5e^{-4})^2\)"], a=3,
 c=r"Independence lets you multiply, then you count which variables play which role.", th=TH_IND, h=r"Each variable is in one of three groups: equals 0, equals 1, or something else. Compute those three chances.",
 s=[(r"\(\Pr(X_i=0)=e^{-4}\), \(\Pr(X_i=1)=4e^{-4}\), and \(\Pr(X_i\notin\{0,1\})=1-5e^{-4}\).", r"Poisson PMF \(e^{-\lambda}\lambda^k/k!\)."),
    (r"One fixed arrangement, say \(X_1=0,X_2=1\), and \(X_3,X_4\) neither: by independence \(e^{-4}\cdot4e^{-4}\cdot(1-5e^{-4})^2\).", r"Multiply the four chances."),
    (r"Choose which variable is the 0 and which is the 1. They play different roles, so order matters: \(4\times3=12\) arrangements.", r"That is \({}^4P_2\), not \(\binom42\)."),
    (r"\(12\cdot4e^{-8}(1-5e^{-4})^2=48e^{-8}(1-5e^{-4})^2\).", r"Arrangements times one arrangement.")],
 w=r"Option D.", x=[r"Wrong factor for the two 'other' variables: each is \(1-5e^{-4}\), and the pair gives its square, not \(1-25e^{-8}\). The count 24 is also off.", r"The counting factor is 12, not 6: the 0 and the 1 are different roles, so you must not divide by \(2!\).", r"Treats the 'other' factor as \(1-e^{-8}\): wrong, since each of two variables is \(1-5e^{-4}\) and the factors multiply.", None],
 tr=r"Using \(\binom42=6\) arrangements. Picking 'who is the 0' and 'who is the 1' is an ordered choice: \(4\cdot3=12\).",
 v=[(r"Numerical value", r"\(\approx" + dec(val4, 4) + r"\)."), (r"Exactly two equal 0 and none equal 1", r"Choose the two zeros (\(\binom42=6\) ways, they play the same role); the other two avoid 0 and 1: \(6e^{-8}(1-5e^{-4})^2\)."), (r"Three variables, \(\lambda=3\)", r"\(3\cdot2\cdot e^{-3}\cdot3e^{-3}(1-4e^{-3})=18e^{-6}(1-4e^{-3})\).")],
 p=dict(t='num', q=r"Three independent \(\operatorname{Poisson}(2)\) variables. Find the probability that exactly one equals 0 and exactly one equals 1 (4 decimals).", a=round(6 * stats.poisson.pmf(0, 2) * stats.poisson.pmf(1, 2) * (1 - stats.poisson.pmf(0, 2) - stats.poisson.pmf(1, 2)), 4), tol=0.001, e=r"\(3\cdot2\cdot e^{-2}\cdot2e^{-2}(1-3e^{-2})=12e^{-4}(1-3e^{-2})\approx{A}\)."),
 r=[r"Three groups: 0, 1, other.", r"Multiply the chances for one arrangement.", r"Count arrangements as ordered roles."], k=r"**'One arrangement times how many ways to assign roles.'**")
# ---- PA5: P(X=Y), Geo(1/2) vs Geo(1/6)
i_ = sp.symbols('i', integer=True, positive=True)
v5 = sp.summation(sp.Rational(1, 2) ** i_ * sp.Rational(1, 6) * sp.Rational(5, 6) ** (i_ - 1), (i_, 1, sp.oo))
chk(v5 == sp.Rational(1, 7))
chk(sum(F(1, 2) ** i * F(1, 6) * F(5, 6) ** (i - 1) for i in range(1, 200)) - F(1, 7) < F(1, 10 ** 15))
Q(src='PA', n=5, t='num', lesson=GEO, q=r"A person tosses a fair coin until the first head and, independently, rolls a fair die until the first six. What is the probability that the number of tosses equals the number of rolls? Write the answer correct to two decimal places.",
 a=float(F(1, 7)), tol=0.006, ans=r"\(\tfrac17\approx0.14\)",
 c=r"Two independent geometrics: add up the matching values, which is a geometric series.", th=TH_GEOM + " " + TH_IND, h=r"Write the event as 'both are 1, or both are 2, or both are 3, and so on', then use independence.",
 s=[(r"\(X\) (tosses) is \(\operatorname{Geometric}(\tfrac12)\) and \(Y\) (rolls) is \(\operatorname{Geometric}(\tfrac16)\), independent.", r"Name the distributions."),
    (r"\(\Pr(X=Y)=\sum_{i\ge1}\Pr(X=i)\Pr(Y=i)\).", r"Disjoint events (one for each \(i\)), and independence inside each."),
    (r"\(\Pr(X=i)\Pr(Y=i)=\Big(\tfrac12\Big)^{i}\cdot\tfrac16\Big(\tfrac56\Big)^{i-1}=\tfrac1{12}\Big(\tfrac5{12}\Big)^{i-1}\).", r"Combine the powers."),
    (r"The sum is \(\tfrac1{12}\cdot\dfrac{1}{1-5/12}=\tfrac1{12}\cdot\tfrac{12}{7}=\tfrac17\).", r"Geometric series with ratio \(\tfrac5{12}\)."),
    (r"\(\tfrac17=0.142857\ldots\approx0.14\).", r"Round to two decimals.")],
 w=r"\(\tfrac17\approx0.14\).", x=[(r"0.08", r"that is \(\Pr(X=Y=1)=\tfrac1{12}\) only, the first term of the series"), (r"0.50", r"the chance of a head on one toss; it ignores the die entirely")],
 tr=r"Stopping after the first term, or forgetting that the series has ratio \(\tfrac5{12}\) (the product of the two 'failure' chances \(\tfrac12\cdot\tfrac56\)).",
 v=[(r"Two fair coins, \(\Pr(X=Y)\)", r"\(\sum(\tfrac12)^i(\tfrac12)^i=\tfrac{1/4}{1-1/4}=\tfrac13\)."), (r"Geo\((\tfrac16)\) vs Geo\((\tfrac13)\)", r"\(\tfrac{pq}{1-(1-p)(1-q)}=\tfrac{1/18}{8/18}=\tfrac18\)."), (r"General formula", r"\(\Pr(X=Y)=\dfrac{pq}{1-(1-p)(1-q)}\).")],
 p=dict(t='num', q=r"\(X\sim\operatorname{Geometric}(\tfrac16)\) and \(Y\sim\operatorname{Geometric}(\tfrac13)\) are independent. Find \(\Pr(X=Y)\) (4 decimals).", a=float(F(1, 8)), tol=0.001, e=r"\(\dfrac{pq}{1-(1-p)(1-q)}=\dfrac{1/18}{1-10/18}=\tfrac18=0.125\)."),
 r=[r"Sum over the matching value \(i\).", r"Independent: multiply the two PMFs.", r"The series ratio is the product of the failure chances."], k=r"**'Match the value, multiply, sum the series.'**")
# ---- PA6: P(X=6 | X+Y=10) iid geometric
pp = sp.symbols('p', positive=True)
g = lambda k: (1 - pp) ** (k - 1) * pp
ratio = sp.simplify(g(6) * g(4) / sum(g(i) * g(10 - i) for i in range(1, 10)))
chk(ratio == sp.Rational(1, 9))
Q(src='PA', n=6, t='num', lesson=GEO, q=r"Let \(X\) and \(Y\) be i.i.d. \(\operatorname{Geometric}(p)\), where \(p\) is a constant in \((0,1)\). Find \(\Pr(X=6\mid X+Y=10)\), correct to two decimal places.",
 a=float(F(1, 9)), tol=0.006, ans=r"\(\tfrac19\approx0.11\)",
 c=r"Conditioning a pair of iid geometrics on their sum: the \(p\) cancels.", th=TH_POI + " " + TH_GEOM, h=r"Write numerator and denominator as joint probabilities. How many pairs \((i,10-i)\) add up to 10?",
 s=[(r"\(\Pr(X=6\mid X+Y=10)=\dfrac{\Pr(X=6,\ Y=4)}{\Pr(X+Y=10)}\).", r"Conditional = joint over the chance of the condition."),
    (r"Numerator, by independence: \((1-p)^5p\cdot(1-p)^3p=p^2(1-p)^8\).", r"\(\Pr(X=6)\Pr(Y=4)\)."),
    (r"Denominator: the pairs \((i,10-i)\) for \(i=1,\dots,9\) each have chance \(p^2(1-p)^{8}\), and there are 9 of them: \(9p^2(1-p)^8\).", r"The exponents always add to \(10-2=8\)."),
    (r"The ratio is \(\dfrac{p^2(1-p)^8}{9p^2(1-p)^8}=\tfrac19\approx0.11\).", r"\(p\) cancels, so the answer does not depend on it.")],
 w=r"\(\tfrac19\approx0.11\).", x=[(r"0.10", r"rounds \(\tfrac1{10}\): that would be 10 equally likely pairs, but \(i\) runs over 1 to 9 only"), (r"0.17", r"that is \(\tfrac16\), which would need 6 equally likely pairs, but \(i\) runs over 9 values")],
 tr=r"Counting 10 pairs (including \(i=0\) or \(i=10\)). Geometric starts at 1, so \(i=1,\dots,9\): 9 pairs.",
 v=[(r"\(\Pr(X=3\mid X+Y=7)\)", r"6 pairs, so \(\tfrac16\)."), (r"\(\Pr(X\le3\mid X+Y=10)\)", r"Pairs \(i=1,2,3\): \(\tfrac39=\tfrac13\)."), (r"Is it still uniform if \(X\sim\operatorname{Geo}(p)\), \(Y\sim\operatorname{Geo}(q)\) with \(p\ne q\)?", r"No: the factors \((1-p)^{i-1}(1-q)^{n-i-1}\) change with \(i\).")],
 p=dict(t='num', q=r"\(X,Y\) are i.i.d. \(\operatorname{Geometric}(p)\). Find \(\Pr(X=3\mid X+Y=7)\) (4 decimals).", a=float(F(1, 6)), tol=0.001, e=r"Six pairs \((i,7-i)\), all equally likely: \(\tfrac16=0.1667\)."),
 r=[r"Joint over the condition.", r"Every pair \((i,n-i)\) has the same chance.", r"There are \(n-1\) pairs, so the answer is \(\tfrac1{n-1}\)."], k=r"**'Given the sum, the split is uniform.'**")
# ---- PA7: max and min of two dice
M7 = {}
for a_, b_ in dice():
    key = (max(a_, b_), min(a_, b_)); M7[key] = M7.get(key, 0) + F(1, 36)
fxm = {x: marg_x(M7, x) for x in range(1, 7)}; fym = {y: marg_y(M7, y) for y in range(1, 7)}
chk(fxm[1] == F(1, 36) and fxm[2] == F(3, 36) and fym[1] == F(11, 36) and fym[2] == F(9, 36) and M7[(2, 1)] == F(2, 36) and M7.get((1, 2), 0) == 0)
Q(src='PA', n=7, t='msq', lesson=FUN, q=r"Two dice are rolled. \(X\) is the greater outcome and \(Y\) is the lower outcome (if both are equal, both are that value). Choose the correct options.",
 o=[r"\(X\) is uniformly distributed.", r"\(Y\) is uniformly distributed.", r"\(X\) and \(Y\) are independent.", r"\(X\) and \(Y\) are not independent.", r"The joint distribution of \((X,Y)\) is uniform."], a=[3],
 note=r"The official solution labels two different options 'Option (a)' by mistake. The second one is option (b).",
 c=r"Max and min of the same two dice: build the table, read the margins, test one cell.", th=TH_FUN + " " + TH_IND + r" The joint table here, with the greater outcome across the top and the lower outcome down the side:" + T(M7, range(1, 7), range(1, 7), margins=True), h=r"Each pair \((x,y)\) with \(x\gt y\) can occur in two orders. What about \(x=y\)? What about \(x\lt y\)?",
 s=[(r"If \(x\gt y\) the cell is \(\tfrac2{36}\) (two orders). If \(x=y\) it is \(\tfrac1{36}\). If \(x\lt y\) it is 0, since the greater cannot be below the lower.", r"Count orders of the two dice."),
    (r"Margins: \(f_X(1)=\tfrac1{36}\), \(f_X(2)=\tfrac3{36}\) and so on, which grows with \(x\). So \(X\) is not uniform.", r"A is false."),
    (r"\(f_Y(1)=\tfrac{11}{36}\), \(f_Y(2)=\tfrac9{36}\), which shrinks with \(y\). So \(Y\) is not uniform.", r"B is false."),
    (r"The cell \(f_{XY}(1,2)=0\), but \(f_X(1)f_Y(2)=\tfrac1{36}\cdot\tfrac9{36}\ne0\). So the variables are dependent. C is false and D is true.", r"One failing cell."),
    (r"The cells are not all equal (they are \(\tfrac1{36}\), \(\tfrac2{36}\) or 0), so the joint is not uniform. E is false.", r"A uniform table has equal cells.")],
 w=r"Only D.", x=[r"\(f_X(1)=\tfrac1{36}\) but \(f_X(6)=\tfrac{11}{36}\).", r"\(f_Y(1)=\tfrac{11}{36}\) but \(f_Y(6)=\tfrac1{36}\).", r"The zero cell \((1,2)\) has non-zero margins.", None, r"The cells take three different values."],
 tr=r"Thinking max and min of two independent dice are independent. They come from the same dice, and \(\max\ge\min\) always, so zero cells appear.",
 v=[(r"\(\Pr(X=Y)\)", r"The diagonal: \(6\cdot\tfrac1{36}=\tfrac16\)."), (r"\(\Pr(X-Y\ge4)\)", r"Differences 4 and 5: \(\tfrac{4+2}{36}=\tfrac16\)."), (r"\(f_X(x)\) formula", r"\(\tfrac{2x-1}{36}\).")],
 p=dict(t='num', q=r"Same set-up. Find \(\Pr(X-Y\ge4)\) (4 decimals).", a=float(F(sum(1 for a_, b_ in dice() if abs(a_ - b_) >= 4), 36)), tol=0.001, e=r"A difference of 4 happens for \(\{1,5\},\{2,6\}\) (2 orders each), a difference of 5 for \(\{1,6\}\) (2 orders): \(\tfrac{6}{36}=0.1667\)."),
 r=[r"Greater and lower are tied to the same dice.", r"\(x\lt y\) cells are 0.", r"A zero cell with positive margins means dependent."], k=r"**'Max and min share the dice, so they are tied.'**")
# ---- PA8: iid Uniform{-1,0,1}
cells8 = [(x, y) for x in (-1, 0, 1) for y in (-1, 0, 1)]
num8 = [c for c in cells8 if c[0] == 0 and abs(c[0] + c[1]) == 1]; den8 = [c for c in cells8 if abs(c[0] + c[1]) == 1]
chk(F(len(num8), len(den8)) == F(1, 2) and len(den8) == 4)
Q(src='PA', n=8, t='num', lesson=FUN, q=r"Let \(X\) and \(Y\) be i.i.d. \(\operatorname{Uniform}\{-1,0,1\}\). Find \(\Pr\big(X=0\mid |X+Y|=1\big)\).",
 a=0.5, tol=0.01, ans=r"\(\tfrac12\)",
 c=r"Conditioning on a function of the pair: list the cells with that value.", th=TH_FUN, h=r"List all pairs \((x,y)\) with \(|x+y|=1\). How many cells are there?",
 s=[(r"There are 9 equally likely pairs, each of chance \(\tfrac19\).", r"Independent uniform variables."),
    (r"\(|X+Y|=1\) for \((0,1),(0,-1),(1,0),(-1,0)\): four cells. (The pairs \((1,1)\) and \((-1,-1)\) give 2, and the others give 0.)", r"Check each of the nine."),
    (r"Of these four, the ones with \(X=0\) are \((0,1),(0,-1)\): two cells.", r"The numerator."),
    (r"\(\Pr=\dfrac{2/9}{4/9}=\tfrac12\).", r"Cells over cells.")],
 w=r"\(\tfrac12\).", x=[(r"0.25", r"counted only one of the two cells with \(X=0\)"), (r"0.33", r"that would be \(\tfrac13\), the chance \(X=0\) in the unconditioned problem")],
 tr=r"Including \((1,1)\) or \((-1,-1)\) in the denominator: the absolute value is 2 there, not 1.",
 v=[(r"\(\Pr(X=0\mid X+Y=0)\)", r"Cells \((-1,1),(0,0),(1,-1)\): one has \(X=0\), so \(\tfrac13\)."), (r"\(\Pr(|X+Y|=1)\)", r"\(\tfrac49\)."), (r"\(\Pr(X=1\mid |X+Y|=1)\)", r"Only \((1,0)\): \(\tfrac14\).")],
 p=dict(t='num', q=r"Same variables. Find \(\Pr(X=0\mid X+Y=0)\) (4 decimals).", a=float(F(1, 3)), tol=0.001, e=r"The cells with sum 0 are \((-1,1),(0,0),(1,-1)\). Only \((0,0)\) has \(X=0\): \(\tfrac13=0.3333\)."),
 r=[r"List the cells of the condition.", r"Equal cells: count them.", r"Cells with the target over cells of the condition."], k=r"**'List the contour, then count.'**")
# ---- PA9: pmf of max for f=1/2^(x+y)
def fmax9(k):
    return F(1, 4 ** k) + 2 * sum(F(1, 2 ** (k + i)) for i in range(1, k))
for k in range(1, 12):
    assert fmax9(k) == F(1, 4 ** k) + F(2 ** (k - 1) - 1, 2 ** (2 * k - 2)), k
assert sum(fmax9(k) for k in range(1, 80)) > 1 - F(1, 10 ** 15)
alt = lambda k: F(1, 4 ** k) + F(2 ** (k - 1) - 1, 2 ** (k - 2)) if k >= 2 else None
chk(fmax9(3) != alt(3))
Q(src='PA', n=9, lesson=FUN, q=r"The joint PMF of \(X\) and \(Y\) is \(f_{XY}(x,y)=\dfrac1{2^{x+y}}\) for \(x,y\in\{1,2,3,\dots\}\). Find the PMF of \(\max\{X,Y\}\).",
 o=[r"\(\dfrac1{4^{k}}+\dfrac{2^{k}-1}{2^{k-1}}\)", r"\(\dfrac1{2^{k}}+\dfrac{2^{k}-1}{2^{k-1}}\)", r"\(\dfrac1{2^{2k}}+\dfrac{2^{k-1}-1}{2^{k-2}}\)", r"\(\dfrac1{2^{2k}}+\dfrac{2^{k-1}-1}{2^{2k-2}}\)"], a=3,
 note=r"In the official PDF the printed forms of options (c) and (d) are hard to tell apart. The solution ends with the form of option (d), \(\tfrac1{2^{2k}}+\tfrac{2^{k-1}-1}{2^{2k-2}}\), and we verified it by exact sums for \(k=1,\dots,11\).",
 c=r"The max of a pair: count the cells where the bigger one equals \(k\).", th=TH_FUN, h=r"\(\max=k\) means \(X=Y=k\), or \(X=k\) and \(Y\lt k\), or \(Y=k\) and \(X\lt k\).",
 s=[(r"\(Z=\max\{X,Y\}\) takes the values \(1,2,3,\dots\).", r"Range first."),
    (r"For \(k\) in the range: \(f_Z(k)=f_{XY}(k,k)+\sum_{i=1}^{k-1}f_{XY}(k,i)+\sum_{i=1}^{k-1}f_{XY}(i,k)\).", r"The three groups of cells. The last two are equal by symmetry."),
    (r"The corner is \(\dfrac1{2^{2k}}\). Each of the other two sums is \(\dfrac1{2^k}\sum_{i=1}^{k-1}\dfrac1{2^i}\), so together \(\dfrac2{2^k}\sum_{i=1}^{k-1}\dfrac1{2^i}\).", r"Factor out the \(k\) part."),
    (r"\(\sum_{i=1}^{k-1}2^{-i}=1-2^{-(k-1)}=\dfrac{2^{k-1}-1}{2^{k-1}}\). Then \(\dfrac{2}{2^k}\cdot\dfrac{2^{k-1}-1}{2^{k-1}}=\dfrac{2^{k-1}-1}{2^{2k-2}}\).", r"Finite geometric sum."),
    (r"\(f_Z(k)=\dfrac1{2^{2k}}+\dfrac{2^{k-1}-1}{2^{2k-2}}\): option D. Check \(k=1\): \(\tfrac14+0=\tfrac14=f_{XY}(1,1)\) ✓.", r"Test the smallest \(k\).")],
 w=r"Option D.", x=[r"At \(k=1\) this gives \(\tfrac14+1=\tfrac54\), more than 1.", r"At \(k=1\) this gives \(\tfrac12+1=\tfrac32\), more than 1.", r"At \(k=3\) the second term is \(\tfrac{3}{2}\), already above 1. The denominator must be \(2^{2k-2}\).", None],
 tr=r"Counting only one of the two 'one equals \(k\), the other is smaller' groups, which loses the factor 2.",
 v=[(r"\(f_Z(3)\)", r"\(\tfrac1{64}+\tfrac{3}{16}=\tfrac{13}{64}\)."), (r"\(\Pr(\min\{X,Y\}=k)\)", r"\(f(k,k)+2\sum_{i\gt k}f(k,i)=\tfrac1{4^k}+\tfrac{2}{4^k}=\tfrac3{4^k}\)."), (r"Sanity check", r"The PMF must add to 1: \(\tfrac14+\tfrac{3}{16}+\tfrac{13}{64}+\cdots\to1\).")],
 p=dict(t='num', q=r"Same joint PMF. Find \(\Pr(\min\{X,Y\}=2)\) (4 decimals).", a=float(F(3, 16)), tol=0.001, e=r"\(f(2,2)=\tfrac1{16}\), and \(2\sum_{i\ge3}2^{-(2+i)}=2\cdot\tfrac{1}{4}\cdot\tfrac14=\tfrac18\). Total \(\tfrac3{16}=0.1875\)."),
 r=[r"Corner plus two equal arms.", r"Finite geometric sum.", r"Test \(k=1\)."], k=r"**'Corner plus two arms.'**")
chk(F(1, 4 ** 2) + 2 * sum(F(1, 2 ** (2 + i)) for i in range(3, 200)) - F(3, 16) < F(1, 10 ** 15))
# ---- PA10: max of independent binomials
X10 = stats.binom(5, 0.5); Y10 = stats.binom(4, 0.25)
v10 = X10.pmf(1) * Y10.pmf(1) + X10.pmf(0) * Y10.pmf(1) + X10.pmf(1) * Y10.pmf(0)
v10b = X10.cdf(1) * Y10.cdf(1) - X10.cdf(0) * Y10.cdf(0)
chk(abs(v10 - v10b) < 1e-12 and abs(v10 - 1053 / 8192) < 1e-12)
Q(src='PA', n=10, t='num', lesson=FUN, q=r"Let \(X\sim\operatorname{Binomial}(5,\tfrac12)\) and \(Y\sim\operatorname{Binomial}(4,\tfrac14)\) be independent. Find \(\Pr(\max\{X,Y\}=1)\), correct to two decimal places.",
 a=float(v10), tol=0.006, ans=r"\(\tfrac{1053}{8192}\approx0.13\)",
 note=r"The key prints 0.128 (truncated). The exact value is \(\tfrac{1053}{8192}=0.12854\), which is 0.13 to two decimals.",
 c=r"Max of independent variables: the cells with max 1 are an L-shape.", th=TH_FUN, h=r"\(\max=1\) means \((1,1)\), \((0,1)\) or \((1,0)\). Use independence on each.",
 s=[(r"\(\max\{X,Y\}=1\) happens for \((X,Y)\in\{(1,1),(0,1),(1,0)\}\).", r"Both at most 1, not both 0."),
    (r"By independence the chance is \(f_X(1)f_Y(1)+f_X(0)f_Y(1)+f_X(1)f_Y(0)\).", r"Multiply margins in each cell."),
    (r"\(f_X(1)=\tfrac5{32}\), \(f_X(0)=\tfrac1{32}\); \(f_Y(1)=4\cdot\tfrac14\cdot\tfrac{27}{64}=\tfrac{27}{64}\), \(f_Y(0)=\tfrac{81}{256}\).", r"Binomial PMF \(\binom nk p^k(1-p)^{n-k}\)."),
    (r"The sum is \(\tfrac5{32}\cdot\tfrac{27}{64}+\tfrac1{32}\cdot\tfrac{27}{64}+\tfrac5{32}\cdot\tfrac{81}{256}=\tfrac{1053}{8192}\approx0.1285\).", r"Add the three products."),
    (r"Rounded to two decimals, 0.13. (Shortcut: \(F_X(1)F_Y(1)-F_X(0)F_Y(0)\), the same number.)", r"CDF check.")],
 w=r"\(\tfrac{1053}{8192}\approx0.13\).", x=[(r"0.07", r"only the cell \((1,1)\): \(\tfrac5{32}\cdot\tfrac{27}{64}\approx0.066\); the two arms of the L are missing"), (r"0.06", r"left out the cell \((1,1)\) and added only the two arms: \(0.0132+0.0494\approx0.0626\)")],
 tr=r"Leaving out \((1,1)\) or one arm of the L-shape. Equivalent safe route: \(\Pr(\max\le1)-\Pr(\max\le0)\).",
 v=[(r"\(\Pr(\max\{X,Y\}=0)\)", r"\(f_X(0)f_Y(0)=\tfrac1{32}\cdot\tfrac{81}{256}\approx0.0099\)."), (r"\(\Pr(\max\le1)\)", r"\(F_X(1)F_Y(1)=\tfrac6{32}\cdot\tfrac{189}{256}\approx0.1384\)."), (r"\(\Pr(\min\ge1)\)", r"\(\Pr(X\ge1)\Pr(Y\ge1)=\tfrac{31}{32}\cdot\tfrac{175}{256}\).")],
 p=dict(t='num', q=r"\(X\sim\operatorname{Binomial}(3,\tfrac12)\) and \(Y\sim\operatorname{Binomial}(2,\tfrac12)\) are independent. Find \(\Pr(\max\{X,Y\}=2)\) (4 decimals).", a=round(float(stats.binom(3, .5).cdf(2) * stats.binom(2, .5).cdf(2) - stats.binom(3, .5).cdf(1) * stats.binom(2, .5).cdf(1)), 4), tol=0.001, e=r"\(F_X(2)F_Y(2)-F_X(1)F_Y(1)=\tfrac78\cdot1-\tfrac12\cdot\tfrac34=\tfrac12\). Value \({A}\)."),
 r=[r"List the L-shaped cells.", r"Multiply margins.", r"Or use CDFs: \(F_XF_Y\) at \(k\) minus at \(k-1\)."], k=r"**'Max is at most k, but not at most k minus one.'**")
from w2ga import GA
QUESTIONS += GA

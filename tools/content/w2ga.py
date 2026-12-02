from fractions import Fraction as F
import itertools, math
import numpy as np
import sympy as sp
from scipy import stats
from w1tab import *
from w2q_th import *
GA = []
def Q(**k): GA.append(k)
def T(d, xs, ys, **kw): return '\n\n$$' + tab(d, xs, ys, **kw) + '$$'
def chk(c, msg=''): assert c, msg
IND, FUN, GEO = 'w2-indep', 'w2-functions', 'w2-geom'
def dice(): return itertools.product(range(1, 7), repeat=2)
# ---- GA1: memoryless
g1 = 0.85 ** 2
chk(abs(g1 - 0.7225) < 1e-12 and abs(stats.geom(0.15).sf(5) / stats.geom(0.15).sf(3) - g1) < 1e-12)
Q(src='GA', n=1, t='num', lesson=GEO, q=r"Each run of a program has a 15% chance of finding a bug. \(X\) is the number of runs until the first bug is found. The program has already been run 3 times with no bug. What is the probability that the first bug is found after the 5th run? Answer correct to two decimal places.",
 a=g1, tol=0.03, ans=r"\(0.85^2=0.7225\approx0.72\)",
 c=r"A conditional geometric probability, which memorylessness turns into a tail probability.", th=TH_GEOM, h=r"Write the question as \(\Pr(X\gt5\mid X\gt3)\). How many extra runs without a bug are needed?",
 s=[(r"\(X\sim\operatorname{Geometric}(0.15)\), and we want \(\Pr(X\gt5\mid X\gt3)\).", r"'After the 5th run' means \(X\gt5\); 'already 3 runs without a bug' means \(X\gt3\)."),
    (r"Memorylessness: \(\Pr(X\gt3+2\mid X\gt3)=\Pr(X\gt2)\). Three failures are forgotten; only 2 more are needed.", r"The past runs do not count."),
    (r"\(\Pr(X\gt k)=(1-p)^k\), so \(\Pr(X\gt2)=0.85^2=0.7225\).", r"Tail formula."),
    (r"To two decimals the answer is 0.72.", r"The portal accepts 0.69 to 0.75.")],
 w=r"\(0.7225\approx0.72\).", x=[(r"0.85", r"that is one more run without a bug (\(\Pr(X\gt1)\)), but 2 more are needed"), (r"0.61", r"that is \(0.85^3=\Pr(X\gt3)\), the chance of the first 3 runs being clean (the thing that is already known)")],
 tr=r"Multiplying in the three past failures, \(0.85^5\). Those are already given and drop out of the conditional.",
 v=[(r"\(\Pr(X\gt7\mid X\gt4)\)", r"\(0.85^3\approx0.614\)."), (r"\(\Pr(X=6\mid X\gt3)\)", r"\(\Pr(X=3)=0.85^2\cdot0.15\approx0.1084\)."), (r"Without the condition, \(\Pr(X\gt5)\)", r"\(0.85^5\approx0.4437\).")],
 p=dict(t='num', q=r"Each run finds a bug with probability 0.2. Given 4 runs with no bug, what is the probability that the first bug appears after run 7 (4 decimals)?", a=round(0.8 ** 3, 4), tol=0.001, e=r"Memorylessness: \(\Pr(X\gt7\mid X\gt4)=\Pr(X\gt3)=0.8^3=0.512\)."),
 r=[r"Write the question with \(\gt\).", r"Subtract the past: \(7-4=3\) more.", r"Tail: \((1-p)^k\)."], k=r"**'Forget the past, count the future.'**")
# ---- GA2: table with unknowns
a2, b2, k2 = F(1, 4), F(1, 2), F(1, 8)
chk(a2 + F(1, 8) == F(3, 8) and a2 == b2 / 2 and F(3, 8) + k2 + b2 == 1)
fx = {1: a2 + k2, 2: b2 + F(1, 8)}; fy = {1: F(3, 8), 2: k2 + b2}
chk(fx[2] == fy[2] == F(5, 8) and fx[1] == fy[1] == F(3, 8) and F(1, 8) != fx[1] * fy[2])
T2 = r"\begin{array}{c|cc|c} Y\backslash X & 1 & 2 & f_Y(y)\\ \hline 1 & a & \tfrac18 & \tfrac38\\ 2 & k & b & k+b\\ \hline f_X(x) & a+k & b+\tfrac18 & 1 \end{array}"
Q(src='GA', n=2, t='msq', lesson=IND, q=r"The joint PMF of \(X\) and \(Y\) is given with some unknown entries." + "\n\n$$" + T2 + r"$$" + "\n\n" + r"If \(a=\tfrac b2\), which of the options is/are true?",
 o=[r"\(f_X(2)=f_Y(2)\)", r"\(f_X(1)\ne f_Y(1)\)", r"\(X\) and \(Y\) are independent.", r"\(X\) and \(Y\) are not independent."], a=[0, 3],
 c=r"Fill in the table from its margins, then compare.", th=TH_IND + " " + TH_FUN, h=r"The margin \(f_Y(1)=\tfrac38\) must equal the sum of its row. That gives \(a\).",
 s=[(r"Row \(Y=1\): \(a+\tfrac18=\tfrac38\), so \(a=\tfrac14\).", r"A row total equals the margin."),
    (r"\(a=\tfrac b2\) gives \(b=2a=\tfrac12\).", r"Use the given relation."),
    (r"All cells add to 1: \(\tfrac38+k+b=1\), so \(k=1-\tfrac38-\tfrac12=\tfrac18\).", r"Cells add to 1."),
    (r"\(f_X(2)=b+\tfrac18=\tfrac58\) and \(f_Y(2)=k+b=\tfrac58\). Option A is true.", r"Column and row totals."),
    (r"\(f_X(1)=a+k=\tfrac38=f_Y(1)\), so option B is false.", r"They are equal."),
    (r"\(f_{XY}(1,2)=\tfrac18\) but \(f_X(1)f_Y(2)=\tfrac38\cdot\tfrac58=\tfrac{15}{64}\). Not equal, so \(X\) and \(Y\) are dependent: D is true and C is false.", r"One failing cell.")],
 w=r"A and D.", x=[None, r"\(f_X(1)=\tfrac14+\tfrac18=\tfrac38\), the same as \(f_Y(1)\).", r"The cell \((1,2)\) fails the product test: \(\tfrac18\ne\tfrac{15}{64}\).", None],
 tr=r"Finding \(a\) from the column instead of the row: the margin \(f_Y(1)\) is the total of the **row**.",
 v=[(r"\(f_{X\mid Y=2}(2)\)", r"\(\tfrac{b}{k+b}=\tfrac{1/2}{5/8}=\tfrac45\)."), (r"If \(a\) were \(\tfrac15\)", r"Then the row total \(\tfrac15+\tfrac18\ne\tfrac38\): the table would be inconsistent."), (r"\(\Pr(X=Y)\)", r"\(a+b=\tfrac34\).")],
 p=dict(t='num', q=r"Same completed table. Find \(f_{X\mid Y=2}(2)\) (4 decimals).", a=float(b2 / (k2 + b2)), tol=0.001, e=r"\(\tfrac{1/2}{1/8+1/2}=\tfrac45=0.8\)."),
 r=[r"Margins equal totals.", r"Cells add to 1.", r"One failing cell means dependent."], k=r"**'Margins first, then cells.'**")
# ---- GA3: CDF of min
Fx, Fy = sp.symbols('F_X F_Y')
chk(sp.simplify(1 - (1 - Fx) * (1 - Fy) - (Fx + Fy - Fx * Fy)) == 0)
Q(src='GA', n=3, lesson=FUN, q=r"Let \(X\) and \(Y\) be independent discrete random variables with CDFs \(F_X\) and \(F_Y\). Let \(Z=\min(X,Y)\). The CDF of \(Z\) is",
 o=[r"\(\min(F_X,F_Y)\)", r"\(F_XF_Y\)", r"\(F_X+F_Y+F_XF_Y\)", r"\(F_X+F_Y-F_XF_Y\)"], a=3,
 c=r"The CDF of a minimum, from the tail.", th=TH_FUN, h=r"The min is above \(z\) only if both are above \(z\). Use that.",
 s=[(r"\(F_Z(z)=\Pr(\min(X,Y)\le z)=1-\Pr(\min(X,Y)\gt z)\).", r"Complement."),
    (r"\(\min(X,Y)\gt z\) means \(X\gt z\) and \(Y\gt z\). By independence: \(\Pr(X\gt z)\Pr(Y\gt z)\).", r"The min is large only if both are large."),
    (r"\(\Pr(X\gt z)=1-F_X(z)\), so \(F_Z=1-(1-F_X)(1-F_Y)\).", r"Tail from the CDF."),
    (r"Expand: \(1-(1-F_X-F_Y+F_XF_Y)=F_X+F_Y-F_XF_Y\). Option D.", r"Multiply out.")],
 w=r"Option D.", x=[r"The min of the CDFs is not the CDF of the min.", r"\(F_XF_Y\) is the CDF of the **max**: the max is at most \(z\) only if both are.", r"The sign of the product term is wrong: at \(F_X=F_Y=1\) this would give 3.", None],
 tr=r"Mixing up the two: product of CDFs is the max; one minus product of tails is the min.",
 v=[(r"The CDF of \(\max(X,Y)\)", r"\(F_XF_Y\)."), (r"\(F_Z\) when \(F_X=F_Y=0.5\) at a point", r"\(0.5+0.5-0.25=0.75\)."), (r"Check at the extremes", r"If \(F_X=F_Y=1\) then \(F_Z=1\), and if both are 0 then \(F_Z=0\).")],
 p=dict(t='num', q=r"\(X,Y\) are independent, each \(\operatorname{Uniform}\{1,\dots,6\}\). Find \(\Pr(\min(X,Y)\le2)\) (4 decimals).", a=round(float(1 - F(4, 6) ** 2), 4), tol=0.001, e=r"\(F=\tfrac26\): \(F_Z=2\cdot\tfrac13-\tfrac19=\tfrac59=0.5556\)."),
 r=[r"Min large means both large.", r"Complement of a product of tails.", r"Product of CDFs is the max."], k=r"**'Max multiplies CDFs, min multiplies tails.'**")
# ---- GA4: X-Y
f4 = F(sum(1 for a_, b_ in dice() if a_ - b_ == 3), 36)
chk(f4 == F(1, 12))
Q(src='GA', n=4, lesson=FUN, q=r"\(X\) and \(Y\) are independent and each is \(\operatorname{Uniform}\{1,\dots,6\}\). Let \(Z=X-Y\). Find \(f_Z(3)\).",
 o=[I_(tx(F(4, 12))), I_(tx(F(3, 12))), I_(tx(F(5, 12))), I_(tx(F(1, 12)))], a=3,
 c=r"A difference of two independent dice: sum the cells on the contour \(x-y=3\).", th=TH_FUN, h=r"List the pairs \((x,y)\) with \(x-y=3\).",
 s=[(r"\(Z=3\) when \((X,Y)\in\{(4,1),(5,2),(6,3)\}\).", r"The contour \(x-y=3\) inside the \(6\times6\) grid."),
    (r"Each cell has chance \(\tfrac16\cdot\tfrac16=\tfrac1{36}\) by independence.", r"Multiply the margins."),
    (r"\(f_Z(3)=\tfrac3{36}=\tfrac1{12}\).", r"Three cells.")],
 w=r"\(\tfrac1{12}\).", x=[r"That would be 12 cells out of 36.", r"This is \(\tfrac9{36}\): 9 cells, but only 3 are on the contour.", r"That would be 15 cells out of 36.", None],
 tr=r"Starting the contour too early. \(x-y=3\) needs \(x\ge4\) (so that \(y\ge1\)), which leaves exactly three cells.",
 v=[(r"\(f_Z(0)\)", r"The diagonal: 6 cells, \(\tfrac6{36}=\tfrac16\)."), (r"\(f_Z(-3)\)", r"Also 3 cells: \(\tfrac1{12}\) by symmetry."), (r"\(f_Z(5)\)", r"Only \((6,1)\): \(\tfrac1{36}\).")],
 p=dict(t='num', q=r"Same dice. Find \(f_Z(-2)\) (4 decimals).", a=round(float(F(sum(1 for a_, b_ in dice() if a_ - b_ == -2), 36)), 4), tol=0.001, e=r"Pairs \((1,3),(2,4),(3,5),(4,6)\): \(\tfrac4{36}=0.1111\)."),
 r=[r"List the contour.", r"Each cell is \(\tfrac1{36}\).", r"Count the cells."], k=r"**'Contour, count, multiply by one over 36.'**")
# ---- GA5: P(Z=26)>P(Z=25)
pz = lambda n, p_: (n - 1) * p_ ** 2 * (1 - p_) ** (n - 2)
for p_ in (0.01, 0.03, 0.039, 0.05, 0.1, 0.2, 0.3, 0.5):
    assert (pz(26, p_) > pz(25, p_)) == (p_ < 0.04), p_
pn = sp.symbols('p', positive=True)
chk(sp.solve(sp.Eq(25 * (1 - pn), 24), pn) == [sp.Rational(1, 25)])
Q(src='GA', n=5, lesson=GEO, q=r"\(X\) and \(Y\) are independent \(\operatorname{Geometric}(p)\) variables and \(Z=X+Y\). For which values of \(p\) is \(\Pr(Z=26)\gt\Pr(Z=25)\)?",
 o=[r"\(p\gt0.02\)", r"\(p\lt0.04\)", r"\(p\gt0.15\)", r"\(p\lt0.30\)", r"\(p=0.05\)"], a=1,
 c=r"The PMF of a sum of two geometrics, and a ratio test.", th=TH_GEOM + " " + TH_POI, h=r"Divide \(\Pr(Z=26)\) by \(\Pr(Z=25)\) and ask when the ratio is above 1.",
 s=[(r"\(\Pr(Z=n)=(n-1)p^2(1-p)^{n-2}\): there are \(n-1\) splits \((i,n-i)\), each of chance \(p^2(1-p)^{n-2}\).", r"Sum of iid geometrics."),
    (r"\(\Pr(Z=26)\gt\Pr(Z=25)\iff25p^2(1-p)^{24}\gt24p^2(1-p)^{23}\).", r"Plug in \(n=26\) and \(n=25\)."),
    (r"Cancel \(p^2(1-p)^{23}\gt0\): \(25(1-p)\gt24\).", r"Common factor, positive."),
    (r"\(1-p\gt\tfrac{24}{25}\), so \(p\lt\tfrac1{25}=0.04\). Option B.", r"Solve for \(p\).")],
 w=r"Option B: \(p\lt0.04\).", x=[r"For \(p\) between 0.04 and 1 the inequality fails, so 'p greater than 0.02' is not the exact set.", None, r"For \(p\gt0.04\) it fails.", r"For example at \(p=0.1\) the inequality fails, so 'p below 0.30' is not correct.", r"A single value cannot be the full answer: all \(p\lt0.04\) work, and \(p=0.05\) does not."],
 tr=r"Choosing a statement that is true for some \(p\) in the set but is not equal to the set: the answer must be exactly \(p\lt0.04\).",
 v=[(r"\(\Pr(Z=11)\gt\Pr(Z=10)\)", r"\(10(1-p)\gt9\), so \(p\lt0.1\)."), (r"At what \(p\) are \(\Pr(Z=26)\) and \(\Pr(Z=25)\) equal?", r"At \(p=0.04\)."), (r"The smallest value of \(Z\)", r"\(\Pr(Z=2)=p^2\), since only \((1,1)\) works.")],
 p=dict(t='num', q=r"\(X,Y\) are independent \(\operatorname{Geometric}(p)\) and \(Z=X+Y\). \(\Pr(Z=11)\gt\Pr(Z=10)\) holds exactly when \(p\lt c\). Find \(c\) (3 decimals).", a=0.1, tol=0.005, e=r"\(10p^2(1-p)^9\gt9p^2(1-p)^8\iff10(1-p)\gt9\iff p\lt0.1\)."),
 r=[r"\(\Pr(Z=n)=(n-1)p^2(1-p)^{n-2}\).", r"Compare neighbours by a ratio.", r"The answer set must match exactly."], k=r"**'Neighbour ratio: \((n)/(n-1)\) times \((1-p)\).'**")
# ---- GA6: independent tables
tabs6 = {
 'a': {(0, 0): F(1, 100), (1, 0): F(9, 100), (1, 1): F(9, 100), (2, 2): F(81, 100)},
 'b': {(0, 0): F(6, 100), (0, 1): F(18, 100), (0, 2): F(12, 100), (1, 0): F(4, 100), (1, 1): F(12, 100), (1, 2): F(48, 100)},
 'c': {(0, 0): F(1, 12), (0, 1): F(1, 24), (0, 2): F(1, 24), (1, 0): F(1, 6), (1, 1): F(1, 12), (1, 2): F(1, 8), (2, 0): F(1, 4), (2, 1): F(1, 8), (2, 2): F(1, 12)},
 'd': {(0, 0): F(1, 10), (0, 1): F(1, 5), (0, 2): F(1, 5), (1, 0): F(1, 10), (1, 1): F(1, 10), (1, 2): F(3, 10)},
 'e': {(0, 0): F(10, 100), (0, 1): F(15, 100), (1, 0): F(20, 100), (1, 1): F(30, 100), (2, 0): F(10, 100), (2, 1): F(15, 100)}}
# keys are (row X, column Y)
def indep6(d):
    xs = sorted({a for a, b in d}); ys = sorted({b for a, b in d})
    fxx = {x: sum(d.get((x, y), 0) for y in ys) for x in xs}; fyy = {y: sum(d.get((x, y), 0) for x in xs) for y in ys}
    return all(d.get((x, y), 0) == fxx[x] * fyy[y] for x in xs for y in ys), sum(d.values())
for kk, dd in tabs6.items():
    ok, tt = indep6(dd); assert tt == 1, kk; assert ok == (kk == 'e'), kk
def dtab(d, ncol, dp=None):
    # printed layout: Y across the top, X down the side (keys of d are (X, Y))
    cols = list(range(ncol)); rows = sorted({a for a, b in d})
    return I_(tab({(y, x): v for (x, y), v in d.items()}, cols, rows, xn='Y', yn='X', dp=dp))
opts6 = [dtab(tabs6['a'], 3, 2), dtab(tabs6['b'], 3, 2), dtab(tabs6['c'], 3), dtab(tabs6['d'], 3), dtab(tabs6['e'], 2, 2)]
Q(src='GA', n=6, t='msq', lesson=IND, q=r"Each option below gives a joint PMF of \(X\) (down the side) and \(Y\) (across the top). If \(X\) and \(Y\) are independent, which option(s) can be the joint PMF?",
 o=opts6, a=[4],
 c=r"Test each table against 'every cell is row total times column total'.", th=TH_IND, h=r"For each table find one cell and compare it with the product of its margins. One failure kills an option.",
 s=[(r"Option A: \(\Pr(X=0,Y=1)=0\), but \(\Pr(X=0)=0.01\) and \(\Pr(Y=1)=0.09\), and \(0.01\cdot0.09\ne0\). Not independent.", r"A zero cell with positive margins."),
    (r"Option B: \(\Pr(X=0,Y=0)=0.06\), but \(0.36\cdot0.10=0.036\). Not independent.", r"Cell against product of margins."),
    (r"Option C: \(\Pr(X=1,Y=0)=\tfrac16\), but \(\tfrac38\cdot\tfrac12=\tfrac3{16}\). Not independent.", r"Cell against product."),
    (r"Option D: \(\Pr(X=0,Y=1)=\tfrac15\), but \(\tfrac12\cdot\tfrac3{10}=\tfrac3{20}\). Not independent.", r"Cell against product."),
    (r"Option E: the margins are \(f_X=(0.25,0.5,0.25)\) and \(f_Y=(0.4,0.6)\); every cell equals the product (for example \(0.5\cdot0.6=0.30\)). Independent.", r"Check all six cells.")],
 w=r"Only E.", x=[r"Zero cell with non-zero margins.", r"\(0.06\ne0.036\).", r"\(\tfrac16\ne\tfrac3{16}\).", r"\(\tfrac15\ne\tfrac3{20}\).", None],
 tr=r"Looking for 'rows proportional' by eye and missing a cell. Compute one cell against the margins instead.",
 v=[(r"A \(2\times2\) check shortcut", r"Independent exactly when \(f(0,0)f(1,1)=f(0,1)f(1,0)\)."), (r"Option E rows", r"Row \(X=0\): \((0.10,0.15)\), row \(X=1\): \((0.20,0.30)\): every row is a multiple of \((0.4,0.6)\)."), (r"Can an independent table have a zero cell?", r"Yes, but then a whole row or column must be zero.")],
 p=dict(t='num', q=r"A \(2\times2\) table has cells \(f(0,0)=0.12\), \(f(0,1)=0.28\), \(f(1,0)=0.18\) and \(f(1,1)=c\). For which \(c\) are \(X\) and \(Y\) independent (note \(c\) must also make the table add to 1)? (2 decimals)", a=0.42, tol=0.006, e=r"Independence needs \(\tfrac{0.12}{0.28}=\tfrac{0.18}{c}\), so \(c=0.42\); the cells then add to \(0.12+0.28+0.18+0.42=1\)."),
 r=[r"Margins, then one cell.", r"Zero cells are suspicious.", r"All cells must pass for independence."], k=r"**'Row times column, cell by cell.'**")
# ---- GA7: f_{X|Z=1}(1)
num7 = F(2, 10) * F(6, 10); den7 = num7 + F(8, 10) * F(4, 10)
chk(num7 / den7 == F(3, 11))
Q(src='GA', n=7, t='num', lesson=FUN, q=r"\(X\sim\operatorname{Bernoulli}(0.2)\) and \(Y\sim\operatorname{Bernoulli}(0.4)\) are independent and \(Z=X+Y\). Find \(f_{X\mid Z=1}(1)\), correct to two decimal places.",
 a=float(num7 / den7), tol=0.01, ans=r"\(\tfrac{3}{11}\approx0.27\)",
 note=r"The key prints 0.28, but its own working \(\tfrac{0.12}{0.12+0.32}=\tfrac{3}{11}=0.2727\) rounds to 0.27. Treat 0.27 as correct (the tolerance covers both).",
 c=r"Conditioning on the sum: which cells give \(Z=1\)?", th=TH_FUN, h=r"\(Z=1\) means exactly one of the two is 1. Which two cells?",
 s=[(r"\(Z=1\) happens for \((X,Y)=(1,0)\) and \((0,1)\).", r"One success exactly."),
    (r"\(\Pr(X=1,Y=0)=0.2\cdot0.6=0.12\) and \(\Pr(X=0,Y=1)=0.8\cdot0.4=0.32\).", r"Independent, so multiply the margins."),
    (r"\(\Pr(Z=1)=0.12+0.32=0.44\).", r"Add the two cells."),
    (r"\(f_{X\mid Z=1}(1)=\dfrac{\Pr(X=1,Z=1)}{\Pr(Z=1)}=\dfrac{0.12}{0.44}=\tfrac3{11}\approx0.27\).", r"Only the cell \((1,0)\) has \(X=1\).")],
 w=r"\(\tfrac3{11}\approx0.27\).", x=[(r"0.12", r"that is the numerator, not divided by \(\Pr(Z=1)\)"), (r"0.20", r"that is \(\Pr(X=1)\), ignoring the information \(Z=1\)")],
 tr=r"Forgetting that \(X=1\) with \(Z=1\) forces \(Y=0\).",
 v=[(r"\(f_{X\mid Z=1}(0)\)", r"\(\tfrac{0.32}{0.44}=\tfrac8{11}\), and the two add to 1."), (r"\(f_{X\mid Z=2}(1)\)", r"Only \((1,1)\), so 1."), (r"\(\Pr(Z=2)\)", r"\(0.2\cdot0.4=0.08\).")],
 p=dict(t='num', q=r"\(X\sim\operatorname{Bernoulli}(0.5)\) and \(Y\sim\operatorname{Bernoulli}(0.3)\) are independent, \(Z=X+Y\). Find \(f_{X\mid Z=1}(1)\) (4 decimals).", a=round(0.5 * 0.7 / (0.5 * 0.7 + 0.5 * 0.3), 4), tol=0.001, e=r"\(\tfrac{0.5\cdot0.7}{0.5\cdot0.7+0.5\cdot0.3}=\tfrac{0.35}{0.5}=0.7\)."),
 r=[r"List the cells with the given sum.", r"Multiply margins for each.", r"Target cells over all cells."], k=r"**'Sum fixed, list the cells.'**")
# ---- GA8
v8 = 6 * stats.poisson.pmf(0, 3) * stats.poisson.pmf(1, 3) * (1 - stats.poisson.pmf(0, 3) - stats.poisson.pmf(1, 3))
chk(abs(v8 - 18 * math.exp(-6) * (1 - 4 * math.exp(-3))) < 1e-12)
Q(src='GA', n=8, t='num', lesson=IND, q=r"\(X_1,X_2,X_3\) are independent and identically distributed \(\operatorname{Poisson}\) random variables with \(\lambda=3\). Find the probability that exactly one of the \(X_i\) equals 0 and exactly one of the \(X_i\) equals 1. (Enter the value to 4 decimals; the exact form is \(18e^{-6}(1-4e^{-3})\).)",
 a=float(v8), tol=0.001, ans=r"\(18e^{-6}(1-4e^{-3})\approx" + dec(v8, 4) + r"\)",
 note=r"The portal asks for a typed formula. Here the numerical value is asked for, and the working shows the exact form.",
 c=r"Three groups (zero, one, other) and counting arrangements.", th=TH_IND, h=r"Each variable is 0, 1 or neither. What are the three chances?",
 s=[(r"\(\Pr(X=0)=e^{-3}\), \(\Pr(X=1)=3e^{-3}\), \(\Pr(X\notin\{0,1\})=1-4e^{-3}\).", r"Poisson PMF with \(\lambda=3\)."),
    (r"One arrangement, \(X_1=0,X_2=1\), \(X_3\) other: \(e^{-3}\cdot3e^{-3}\cdot(1-4e^{-3})=3e^{-6}(1-4e^{-3})\).", r"Independence: multiply."),
    (r"Which variable is the 0 and which is the 1: \(3\times2=6\) ordered choices.", r"The roles differ, so order matters."),
    (r"Total \(6\cdot3e^{-6}(1-4e^{-3})=18e^{-6}(1-4e^{-3})\approx" + dec(v8, 4) + r"\).", r"Arrangements times one arrangement.")],
 w=r"\(18e^{-6}(1-4e^{-3})\approx" + dec(v8, 4) + r"\).", x=[(dec(v8 / 2, 4), r"used \(\binom32\)-type counting (3 arrangements) instead of 6"), (dec(3 * stats.poisson.pmf(0, 3) * stats.poisson.pmf(1, 3), 4), r"left out the factor \(1-4e^{-3}\) for the third variable and used 3 arrangements")],
 tr=r"Counting 3 arrangements. The 0 and the 1 are different roles: \(3\cdot2=6\).",
 v=[(r"Same with four variables and \(\lambda=3\)", r"\(12\cdot3e^{-6}(1-4e^{-3})^2\)."), (r"Exactly one equals 0 (any others)", r"\(3e^{-3}(1-e^{-3})^2\)."), (r"All three nonzero", r"\((1-e^{-3})^3\).")],
 p=dict(t='num', q=r"Four independent \(\operatorname{Poisson}(1)\) variables. Find the probability that exactly one equals 0 and exactly one equals 1 (4 decimals).", a=round(12 * stats.poisson.pmf(0, 1) * stats.poisson.pmf(1, 1) * (1 - stats.poisson.pmf(0, 1) - stats.poisson.pmf(1, 1)) ** 2, 4), tol=0.001, e=r"\(12\,e^{-1}\cdot e^{-1}(1-2e^{-1})^2=12e^{-2}(1-2e^{-1})^2\approx{A}\)."),
 r=[r"Three groups.", r"One arrangement, multiply.", r"Ordered roles count."], k=r"**'Roles, then arrangements.'**")
# ---- GA9
Z9 = {}
for x, y in itertools.product((0, 1), repeat=2):
    pr = (F(3, 10) if x else F(7, 10)) * (F(1, 2)); z = x + y - x * y; Z9[z] = Z9.get(z, 0) + pr
chk(Z9 == {1: F(13, 20), 0: F(7, 20)})
Q(src='GA', n=9, lesson=FUN, q=r"\(X\sim\operatorname{Bernoulli}(0.3)\) and \(Y\sim\operatorname{Bernoulli}(0.5)\) are independent. Let \(Z=X+Y-XY\). The distribution of \(Z\) is",
 o=[r"\(\operatorname{Bernoulli}(0.35)\)", r"\(\operatorname{Bernoulli}(0.65)\)", r"\(\operatorname{Bernoulli}(0.15)\)", r"\(\operatorname{Bernoulli}(0.85)\)"], a=1,
 c=r"A function that is 0 or 1: list the four cells.", th=TH_FUN, h=r"Evaluate \(X+Y-XY\) at the four pairs. When is it 0?",
 s=[(r"Cells: \((0,0)\to0\), \((0,1)\to1\), \((1,0)\to1\), \((1,1)\to1+1-1=1\).", r"Plug in."),
    (r"So \(Z\in\{0,1\}\), and \(Z=0\) only for \((0,0)\).", r"The range of \(Z\)."),
    (r"\(\Pr(Z=0)=0.7\cdot0.5=0.35\).", r"Independence."),
    (r"\(\Pr(Z=1)=0.65\), so \(Z\sim\operatorname{Bernoulli}(0.65)\).", r"The parameter is \(\Pr(Z=1)\).")],
 w=r"\(\operatorname{Bernoulli}(0.65)\).", x=[r"0.35 is \(\Pr(Z=0)\), not the success probability.", None, r"0.15 is \(\Pr(X=1,Y=1)\).", r"0.85 does not match any computed chance."],
 tr=r"Giving \(\Pr(Z=0)\) as the Bernoulli parameter. The parameter is the chance of 1.",
 v=[(r"Note \(X+Y-XY\)", r"It equals \(1-(1-X)(1-Y)\): 'at least one of the two'."), (r"\(X\sim\operatorname{Bern}(0.2),Y\sim\operatorname{Bern}(0.5)\)", r"\(1-0.8\cdot0.5=0.6\)."), (r"\(\Pr(XY=1)\)", r"\(0.15\).")],
 p=dict(t='num', q=r"\(X\sim\operatorname{Bernoulli}(0.2)\) and \(Y\sim\operatorname{Bernoulli}(0.5)\) are independent. For \(Z=X+Y-XY\), find \(\Pr(Z=1)\) (2 decimals).", a=0.6, tol=0.006, e=r"\(Z=0\) only when both are 0: \(0.8\cdot0.5=0.4\). So \(\Pr(Z=1)=0.6\)."),
 r=[r"List the four cells.", r"Find the range.", r"Bernoulli parameter is \(\Pr(1)\)."], k=r"**'Evaluate at the cells, then read the parameter.'**")
# ---- GA10
r10 = F(1, 10)
pg = sp.symbols('p', positive=True)
gg = lambda k, p_=sp.Rational(3, 5): (1 - p_) ** (k - 1) * p_
chk(sum(gg(i) * gg(11 - i) for i in range(1, 11)) != 0 and gg(2) * gg(9) / sum(gg(i) * gg(11 - i) for i in range(1, 11)) == sp.Rational(1, 10))
Q(src='GA', n=10, t='num', lesson=GEO, q=r"\(X\) and \(Y\) are independent and identically distributed \(\operatorname{Geometric}(0.6)\). Find \(\Pr(X=2\mid X+Y=11)\), correct to one decimal place.",
 a=0.1, tol=0.011, ans=r"\(\tfrac1{10}=0.1\)",
 c=r"Given the sum of iid geometrics, the split is uniform.", th=TH_POI + " " + TH_GEOM, h=r"How many pairs \((i,11-i)\) are there, and do they all have the same chance?",
 s=[(r"\(\Pr(X=2\mid X+Y=11)=\dfrac{\Pr(X=2,Y=9)}{\Pr(X+Y=11)}\).", r"Conditional = joint over the condition."),
    (r"Numerator \(=0.4\cdot0.6\cdot0.4^8\cdot0.6=0.4^9\cdot0.6^2\).", r"Independence and the geometric PMF."),
    (r"Every pair \((i,11-i)\), \(i=1,\dots,10\), has chance \(0.4^{i-1}\cdot0.6\cdot0.4^{10-i}\cdot0.6=0.4^9\cdot0.6^2\): the same. So the denominator is \(10\cdot0.4^9\cdot0.6^2\).", r"The exponents add to 9 for every \(i\)."),
    (r"The ratio is \(\tfrac1{10}=0.1\).", r"Cancel the common factor.")],
 w=r"\(\tfrac1{10}=0.1\).", x=[(r"0.6", r"that is \(p\): the parameter does not appear in the answer"), (r"0.11", r"that would be \(\tfrac19\), counting 9 pairs; there are 10 pairs (\(i=1,\dots,10\)) when the sum is 11")],
 tr=r"Counting \(n\) or \(n-2\) pairs instead of \(n-1\). For sum 11 the first value runs from 1 to 10.",
 v=[(r"\(\Pr(X=5\mid X+Y=21)\)", r"20 pairs: \(\tfrac1{20}=0.05\)."), (r"\(\Pr(X\le3\mid X+Y=11)\)", r"\(\tfrac3{10}\)."), (r"Effect of changing \(p\)", r"None: the answer is \(\tfrac1{n-1}\) for every \(p\).")],
 p=dict(t='num', q=r"\(X,Y\) are i.i.d. \(\operatorname{Geometric}(0.3)\). Find \(\Pr(X=5\mid X+Y=21)\) (4 decimals).", a=0.05, tol=0.001, e=r"Twenty equally likely pairs: \(\tfrac1{20}=0.05\)."),
 r=[r"Joint over the sum.", r"Every pair has equal chance.", r"The answer is one over the number of pairs."], k=r"**'Given the sum, the split is uniform.'**")
# ---- GA11: f = 9/(16*4^(x+y))
f11 = lambda x, y: F(9, 16) / F(4) ** (x + y)
for k in range(0, 9):
    assert sum(f11(x, k - x) for x in range(k + 1)) == (k + 1) * F(9, 16 * 4 ** k), k
    zk = f11(k, k) + 2 * sum(f11(k, i) for i in range(k))
    assert zk == F(9, 16 * 4 ** (2 * k)) + F(3 * (4 ** k - 1), 2 * 4 ** (2 * k)), k
chk(abs(float(sum(f11(x, k - x) for k in range(0, 60) for x in range(k + 1))) - 1) < 1e-12)
Q(src='GA', n='11(i)', lesson=FUN, q=r"The joint PMF of \(X\) and \(Y\) is \(f_{XY}(x,y)=\dfrac{9}{16\cdot4^{x+y}}\) for \(x,y=0,1,2,\dots\). Find the PMF of \(X+Y\).",
 o=[r"\(k\cdot\dfrac{9}{16\cdot4^{k}}\)", r"\((k+1)\cdot\dfrac{9}{16\cdot4^{k}}\)", r"\((k+1)\cdot\dfrac{9}{16\cdot4^{k+1}}\)", r"\(k\cdot\dfrac{9}{16\cdot4^{k+1}}\)"], a=1,
 note=r"In the PDF the multiplier (\(k\) or \(k+1\)) is printed on its own line above each fraction. It is shown here as a factor in front of the fraction.",
 c=r"The sum of the two variables: how many cells lie on the diagonal \(x+y=k\)?", th=TH_FUN, h=r"All the cells with \(x+y=k\) have the same value. How many are there?",
 s=[(r"\(X+Y\) takes the values \(0,1,2,\dots\).", r"Range first."),
    (r"The contour \(x+y=k\) holds the cells \((0,k),(1,k-1),\dots,(k,0)\): that is \(k+1\) cells.", r"Count the diagonal."),
    (r"Each cell is \(\dfrac{9}{16\cdot4^{x+y}}=\dfrac{9}{16\cdot4^k}\), since \(x+y=k\).", r"The formula depends only on \(x+y\)."),
    (r"\(f_{X+Y}(k)=(k+1)\dfrac{9}{16\cdot4^k}\), checked at \(k=0\): \(\tfrac9{16}\).", r"Cells times value.")],
 w=r"Option B (the second option).", x=[r"Off by one: the diagonal has \(k+1\) cells, and at \(k=0\) this would give 0 even though the cell \((0,0)\) is \(\tfrac9{16}\).", None, r"The factor \(4^{k+1}\) wrongly shrinks every cell; at \(k=0\) it gives \(\tfrac9{64}\), not the cell \(\tfrac9{16}\).", r"Off by one and the wrong power of 4."],
 tr=r"Counting \(k\) cells on the diagonal. With values starting at 0, the diagonal \(x+y=k\) has \(k+1\) cells.",
 v=[(r"\(f_{X+Y}(2)\)", r"\(3\cdot\tfrac{9}{16\cdot16}=\tfrac{27}{256}\)."), (r"Does it add to 1?", r"\(\sum(k+1)\tfrac{9}{16}4^{-k}=\tfrac9{16}\cdot\tfrac1{(1-1/4)^2}=1\)."), (r"If the values started at 1", r"Then \(x+y=k\) for \(k\ge2\) has \(k-1\) cells.")],
 p=dict(t='num', q=r"Same joint PMF. Find \(\Pr(X+Y=2)\) (4 decimals).", a=round(float(3 * F(9, 16 * 16)), 4), tol=0.001, e=r"\(3\cdot\tfrac{9}{256}=\tfrac{27}{256}=0.1055\)."),
 r=[r"Count the cells on the diagonal.", r"Value is constant on it.", r"Zero-based ranges give \(k+1\) cells."], k=r"**'Diagonal count is k plus one.'**")
Q(src='GA', n='11(ii)', lesson=FUN, q=r"For the same joint PMF \(f_{XY}(x,y)=\dfrac{9}{16\cdot4^{x+y}}\) (\(x,y=0,1,2,\dots\)), find the PMF of \(Z=\max\{X,Y\}\).",
 o=[r"\(f_Z(k)=\dfrac{3(4^k-1)}{2\cdot4^{2k}}\) for \(k=1,2,\dots\)", r"\(f_Z(k)=\dfrac{3(4^k-1)}{2\cdot4^{2k}}\) for \(k=0,1,\dots\)", r"\(f_Z(k)=\dfrac{9}{16\cdot4^{2k}}+\dfrac{3(4^k-1)}{2\cdot4^{2k}}\) for \(k=0,1,\dots\)", r"\(f_Z(k)=\dfrac{9}{16\cdot4^{2k}}+\dfrac{3(4^k-1)}{2\cdot4^{2k}}\) for \(k=1,2,\dots\)"], a=2,
 c=r"The max of two non-negative integers: corner cell plus two arms, with the right range.", th=TH_FUN, h=r"What is the smallest value of the max? The corner cell is separate from the arms.",
 s=[(r"\(X,Y\ge0\), so \(Z=\max\) takes the values \(0,1,2,\dots\) (the value 0 happens at \((0,0)\)).", r"Range first: it starts at 0."),
    (r"\(f_Z(k)=f_{XY}(k,k)+2\sum_{i=0}^{k-1}f_{XY}(k,i)\).", r"Corner plus two equal arms."),
    (r"Corner: \(\dfrac{9}{16\cdot4^{2k}}\). Arms: \(2\cdot\dfrac{9}{16\cdot4^k}\sum_{i=0}^{k-1}4^{-i}\).", r"Factor out the \(k\) part."),
    (r"\(\sum_{i=0}^{k-1}4^{-i}=\dfrac{1-4^{-k}}{3/4}=\tfrac43(1-4^{-k})\). The arms are \(\tfrac{3}{2}\cdot\dfrac{1-4^{-k}}{4^k}=\dfrac{3(4^k-1)}{2\cdot4^{2k}}\).", r"Finite geometric sum."),
    (r"So \(f_Z(k)=\dfrac{9}{16\cdot4^{2k}}+\dfrac{3(4^k-1)}{2\cdot4^{2k}}\) for \(k=0,1,2,\dots\): option C. At \(k=0\) the arms vanish and \(f_Z(0)=\tfrac9{16}\), the cell \((0,0)\).", r"Check \(k=0\).")],
 w=r"Option C.", x=[r"Leaves out the corner cell, and starts at \(k=1\) although the max can be 0.", r"Leaves out the corner cell: at \(k=0\) it gives 0, but \(\Pr(\max=0)=\tfrac9{16}\).", None, r"Correct formula but the range misses \(k=0\), so the PMF would add to \(1-\tfrac9{16}\)."],
 tr=r"Dropping the corner cell \((k,k)\), or starting the range at 1 when the variables can be 0.",
 v=[(r"\(f_Z(1)\)", r"\(\tfrac9{256}+\tfrac{9}{32}=\tfrac{81}{256}\)."), (r"\(\Pr(\min\{X,Y\}=0)\)", r"\(1-\Pr(X\ge1)\Pr(Y\ge1)=1-\tfrac1{16}=\tfrac{15}{16}\)."), (r"Do the \(f_Z(k)\) add to 1?", r"Yes: \(\tfrac9{16}\sum4^{-2k}+\tfrac32\sum(4^{-k}-4^{-2k})=\tfrac9{16}\cdot\tfrac{16}{15}+\tfrac32(\tfrac43-\tfrac{16}{15})=1\).")],
 p=dict(t='num', q=r"Same joint PMF. Find \(\Pr(\max\{X,Y\}=1)\) (4 decimals).", a=round(float(f11(1, 1) + 2 * f11(1, 0)), 4), tol=0.001, e=r"\(f(1,1)+2f(1,0)=\tfrac9{256}+\tfrac{18}{64}=\tfrac{81}{256}=0.3164\)."),
 r=[r"Range of the max.", r"Corner plus two arms.", r"Check the smallest \(k\)."], k=r"**'Corner plus two arms, start at the smallest value.'**")
chk(f11(1, 1) + 2 * f11(1, 0) == F(81, 256) and sum(f11(k, k) + 2 * sum(f11(k, i) for i in range(k)) for k in range(0, 40)) > 1 - F(1, 10 ** 15))
# ---- GA12: Poisson sum, Y|Z=5 ~ Bin(5, 3/5)
v12 = stats.binom(5, 0.6).pmf(3)
joint = stats.poisson(2).pmf(2) * stats.poisson(3).pmf(3) / stats.poisson(5).pmf(5)
chk(abs(v12 - joint) < 1e-12 and abs(v12 - 0.3456) < 1e-12)
Q(src='GA', n=12, t='num', lesson=FUN, q=r"The numbers of calls \(X\) and \(Y\) received by call centres A and B in an hour are independent \(\operatorname{Poisson}\) variables with means 2 and 3 per hour. \(Z\) is the total number of calls. Find \(f_{Y\mid Z=5}(3)\), correct to two decimal places.",
 a=float(v12), tol=0.01, ans=r"\(\binom53(0.6)^3(0.4)^2=0.3456\approx0.35\)",
 c=r"Given the total of two independent Poisson counts, one count is binomial.", th=TH_POI, h=r"Each of the 5 calls came from B with chance \(\tfrac{3}{2+3}\), independently. What kind of count is that?",
 s=[(r"\(Z=X+Y\sim\operatorname{Poisson}(5)\).", r"Sum of independent Poissons."),
    (r"Given \(Z=5\), each call belongs to B with chance \(\tfrac{\lambda_B}{\lambda_A+\lambda_B}=\tfrac35\), so \(Y\mid Z=5\sim\operatorname{Binomial}(5,\tfrac35)\).", r"Poisson splitting."),
    (r"\(f_{Y\mid Z=5}(3)=\binom53\Big(\tfrac35\Big)^3\Big(\tfrac25\Big)^2=10\cdot\tfrac{27}{125}\cdot\tfrac4{25}=\tfrac{216}{625}=0.3456\).", r"Binomial PMF."),
    (r"Direct check: \(\dfrac{\Pr(X=2)\Pr(Y=3)}{\Pr(Z=5)}\) gives the same number.", r"Joint over the condition."),
    (r"To two decimals, 0.35.", r"The portal range covers this.")],
 w=r"\(0.3456\approx0.35\).", x=[(r"0.23", r"used success probability \(\tfrac25\) (centre A) for the count of B calls: \(\binom53(0.4)^3(0.6)^2=0.2304\)"), (r"0.22", r"that is \(\Pr(Y=3)\) for \(\operatorname{Poisson}(3)\): it ignores the condition \(Z=5\)")],
 tr=r"Using the wrong centre's share as the success probability. The count asked about is \(Y\), so the chance is \(\tfrac{\lambda_Y}{\lambda_X+\lambda_Y}\).",
 v=[(r"\(f_{X\mid Z=5}(2)\)", r"\(\operatorname{Binomial}(5,\tfrac25)\) at 2: \(10\cdot0.16\cdot0.216=0.3456\) (same by symmetry)."), (r"\(\operatorname{E}[Y\mid Z=5]\)", r"\(5\cdot\tfrac35=3\)."), (r"Means 1 and 3, \(Z=4\), \(f_{Y\mid Z=4}(3)\)", r"\(\binom43(0.75)^3(0.25)=0.4219\).")],
 p=dict(t='num', q=r"\(X\sim\operatorname{Poisson}(1)\) and \(Y\sim\operatorname{Poisson}(3)\) are independent, \(Z=X+Y\). Find \(f_{Y\mid Z=4}(3)\) (4 decimals).", a=round(float(stats.binom(4, 0.75).pmf(3)), 4), tol=0.001, e=r"\(Y\mid Z=4\sim\operatorname{Binomial}(4,\tfrac34)\), so \(4\cdot\tfrac{27}{64}\cdot\tfrac14=0.4219\)."),
 r=[r"Sum of Poissons is Poisson.", r"Given the total, share each call.", r"Success chance is the variable's mean over the total mean."], k=r"**'Total fixed, split by mean share.'**")
# ---- GA13: min of dice
f13 = F(sum(1 for a_, b_ in dice() if min(a_, b_) == 2), 36)
chk(f13 == F(1, 4))
Q(src='GA', n=13, t='num', lesson=FUN, q=r"A fair die is rolled twice independently. \(X\) is the first number and \(Y\) the second. Let \(Z=\min(X,Y)\). Find \(\Pr(Z=2)\), correct to two decimal places.",
 a=float(f13), tol=0.006, ans=r"\(\tfrac9{36}=0.25\)",
 c=r"Min of two dice: corner cell plus two arms (the 'L-shape').", th=TH_FUN, h=r"\(\min=2\) means both are at least 2 and at least one equals 2.",
 s=[(r"\(\min(X,Y)=2\) for \((2,2)\), or \(X=2\) with \(Y\gt2\), or \(Y=2\) with \(X\gt2\).", r"Corner plus two arms."),
    (r"Cells: 1 corner, \(Y\in\{3,4,5,6\}\) with \(X=2\): 4 cells, and \(X\in\{3,4,5,6\}\) with \(Y=2\): 4 cells. In total 9.", r"Count."),
    (r"Each cell is \(\tfrac1{36}\), so \(\Pr(Z=2)=\tfrac9{36}=0.25\).", r"Equal cells.")],
 w=r"\(\tfrac9{36}=0.25\).", x=[(r"0.11", r"that is \(\tfrac4{36}\): only one arm was counted, or the arms were forgotten"), (r"0.14", r"that is \(\tfrac5{36}\): one arm plus the corner")],
 tr=r"Counting \(Y\ge2\) (5 cells) for each arm instead of \(Y\gt2\) (4 cells): the corner is counted separately.",
 v=[(r"\(\Pr(Z=1)\)", r"\(\tfrac{11}{36}\)."), (r"\(\Pr(Z=6)\)", r"Only \((6,6)\): \(\tfrac1{36}\)."), (r"Formula for the min of two dice", r"\(\Pr(Z=k)=\tfrac{2(6-k)+1}{36}=\tfrac{13-2k}{36}\).")],
 p=dict(t='num', q=r"Same dice, \(Z=\max(X,Y)\). Find \(\Pr(Z=2)\) (4 decimals).", a=round(float(F(sum(1 for a_, b_ in dice() if max(a_, b_) == 2), 36)), 4), tol=0.001, e=r"Corner \((2,2)\), plus \((2,1)\) and \((1,2)\): \(\tfrac3{36}=0.0833\)."),
 r=[r"Corner plus two arms.", r"The arms use strict inequalities.", r"Equal cells: count them."], k=r"**'L-shape: corner plus two arms.'**")
# ---- GA14: U=|Y-X|, V=X+Y Bernoulli(1/3)
b3 = {0: F(2, 3), 1: F(1, 3)}
UV = {}
for x, y in itertools.product((0, 1), repeat=2):
    key = (abs(y - x), x + y); UV[key] = UV.get(key, 0) + b3[x] * b3[y]
fu = {u: sum(v for (a, b), v in UV.items() if a == u) for u in (0, 1)}; fv = {w_: sum(v for (a, b), v in UV.items() if b == w_) for w_ in (0, 1, 2)}
chk(UV[(0, 0)] == F(4, 9) and fu[0] * fv[0] == F(20, 81) and UV[(0, 0)] != fu[0] * fv[0])
T14 = r"\begin{array}{cc|cc|c} x & y & u=|y-x| & v=x+y & f_{XY}(x,y)\\ \hline 0&0&0&0&\tfrac49\\ 0&1&1&1&\tfrac29\\ 1&0&1&1&\tfrac29\\ 1&1&0&2&\tfrac19 \end{array}"
Q(src='GA', n=14, lesson=FUN, q=r"\(X\) and \(Y\) are independent \(\operatorname{Bernoulli}(\tfrac13)\) variables. Define \(U=|Y-X|\) and \(V=X+Y\). Are \(U\) and \(V\) independent?",
 o=[r"Yes", r"No"], a=1,
 c=r"Two functions of the same pair: tabulate, then test one cell.", th=TH_IND + " " + TH_FUN, h=r"Tabulate \((U,V)\) for the four pairs \((x,y)\), find the margins, and test the cell \((0,0)\).",
 s=[(r"\((0,0)\to(U,V)=(0,0)\); \((0,1),(1,0)\to(1,1)\); \((1,1)\to(0,2)\). The pair probabilities are \(\tfrac49,\tfrac29,\tfrac29,\tfrac19\)." + "", r"Product of the Bernoulli margins."),
    (r"Margins: \(f_U(0)=\tfrac49+\tfrac19=\tfrac59\), \(f_U(1)=\tfrac49\); \(f_V(0)=\tfrac49\), \(f_V(1)=\tfrac49\), \(f_V(2)=\tfrac19\).", r"Add the cells that share a value."),
    (r"Joint cell: \(f_{UV}(0,0)=\Pr(X=0,Y=0)=\tfrac49\).", r"Only the pair \((0,0)\) gives \((0,0)\)."),
    (r"Product of margins: \(f_U(0)f_V(0)=\tfrac59\cdot\tfrac49=\tfrac{20}{81}\), which is not \(\tfrac49=\tfrac{36}{81}\). Not independent: answer No.", r"One failing cell is enough.")],
 w=r"No.", x=[r"The cell \((0,0)\) is \(\tfrac49\) but the product of margins is \(\tfrac{20}{81}\).", None],
 tr=r"Assuming functions of independent variables are independent. That is true only when each function uses its own variable. Here both \(U\) and \(V\) use both \(X\) and \(Y\).",
 v=[(r"Is \(V=X+Y\) independent of \(X\)?", r"No: for example \(\Pr(X=0,V=2)=0\) but both margins are positive."), (r"Is \(X\) independent of \(Y\)?", r"Yes, by the problem statement."), (r"Is \(U=X\) independent of \(V=Y\)?", r"Yes: each uses its own variable.")],
 p=dict(t='mcq', q=r"\(X,Y\) are independent \(\operatorname{Bernoulli}(\tfrac12)\) and \(U=X+Y\), \(V=X-Y\). Are \(U\) and \(V\) independent?", o=[r"Yes", r"No"], a=1, e=r"\(\Pr(U=0,V=1)=0\), because \(U=0\) forces \(X=Y=0\) so \(V=0\). But \(\Pr(U=0)=\tfrac14\) and \(\Pr(V=1)=\tfrac14\) are positive, so a cell fails: [[B]] is correct."),
 r=[r"Tabulate the pair.", r"Margins by adding cells.", r"One failing cell: dependent."], k=r"**'Both functions use both variables, so be suspicious.'**")
GA[-1]['s'][0] = (r"\((x,y)=(0,0)\) gives \((U,V)=(0,0)\); \((0,1)\) and \((1,0)\) give \((1,1)\); \((1,1)\) gives \((0,2)\). Their chances are \(\tfrac49,\tfrac29,\tfrac29,\tfrac19\).", r"Product of the Bernoulli margins.")
# ---- GA15: survey, 5 options
pr15 = [F(1, 2), F(1, 4), F(1, 8), F(1, 16), F(1, 16)]
def brute(n, pred):
    t = F(0)
    for o in itertools.product(range(5), repeat=n):
        if pred(o):
            q_ = F(1)
            for c_ in o: q_ *= pr15[c_]
            t += q_
    return t
n5 = 5
chk(brute(n5, lambda o: o.count(4) == 2) == math.comb(n5, 2) * F(1, 16) ** 2 * F(15, 16) ** (n5 - 2))
chk(brute(n5, lambda o: 3 in o and 4 in o) == 1 - (2 * F(15, 16) ** n5 - F(14, 16) ** n5))
Q(src='GA', n='15(i)', lesson=IND, q=r"A company surveys \(n\) employees, who independently choose Remote, Hybrid, In-office, Flexible or Not Applicable with probabilities \(\tfrac12,\tfrac14,\tfrac18,\tfrac1{16},\tfrac1{16}\). What is the probability that exactly two of the \(n\) employees choose 'Not Applicable'?",
 o=[r"\(\Big(\dfrac{15}{16}\Big)^{2n}\)", r"\(1-\Big(\dfrac{15}{16}\Big)^{2n}\)", r"\(\binom n2\Big(\dfrac1{16}\Big)^2\Big(\dfrac{15}{16}\Big)^{n-2}\)", r"\(\Big(\dfrac1{16}\Big)^2\Big(\dfrac{15}{16}\Big)^{n-2}\)"], a=2,
 c=r"Independent choices make 'number choosing one option' a binomial count.", th=TH_IND, h=r"Only two categories matter: 'Not Applicable' (\(\tfrac1{16}\)) or not (\(\tfrac{15}{16}\)).",
 s=[(r"Each employee is 'Not Applicable' with chance \(\tfrac1{16}\), independently.", r"The other four options are lumped together."),
    (r"The number \(N\) choosing it is \(\operatorname{Binomial}(n,\tfrac1{16})\).", r"\(n\) independent yes/no trials."),
    (r"\(\Pr(N=2)=\binom n2\Big(\tfrac1{16}\Big)^2\Big(\tfrac{15}{16}\Big)^{n-2}\): option C.", r"Choose which 2 employees (\(\binom n2\)), then multiply."),
    (r"Check with \(n=5\) by summing over all \(5^5\) answer patterns: the same value.", r"Brute-force check.")],
 w=r"Option C.", x=[r"Nothing here counts the choices: it is the chance that all employees avoid 'Not Applicable' twice over.", r"Not a probability of exactly two: this is a complement of an unrelated event.", None, r"Misses \(\binom n2\), the number of ways to pick which two employees."],
 tr=r"Forgetting \(\binom n2\). The probability of one specific pair choosing it is not the probability that some pair does.",
 v=[(r"Probability that nobody chooses 'Not Applicable'", r"\(\Big(\tfrac{15}{16}\Big)^n\)."), (r"Exactly one chooses 'Remote'", r"\(n\tfrac12\Big(\tfrac12\Big)^{n-1}=\tfrac{n}{2^n}\)."), (r"At least one chooses 'Not Applicable'", r"\(1-\Big(\tfrac{15}{16}\Big)^n\).")],
 p=dict(t='num', q=r"Same survey with \(n=5\). Find the probability that exactly two employees choose 'Flexible' (5 decimals).", a=round(float(math.comb(5, 2) * F(1, 16) ** 2 * F(15, 16) ** 3), 5), tol=0.0005, e=r"\(\binom52\big(\tfrac1{16}\big)^2\big(\tfrac{15}{16}\big)^3=10\cdot\tfrac{3375}{16^5}\approx{A}\)."),
 r=[r"Lump the other options together.", r"Count: binomial.", r"Choose which employees, times the chance."], k=r"**'Hit or miss, then choose who hits.'**")
Q(src='GA', n='15(ii)', lesson=IND, q=r"In the same survey, what is the probability that both 'Flexible' and 'Not Applicable' appear at least once among the \(n\) responses?",
 o=[r"\(\Big(\dfrac{15}{16}\Big)^n-\Big(\dfrac{14}{16}\Big)^n\)", r"\(2\Big(\dfrac{15}{16}\Big)^n-\Big(\dfrac{14}{16}\Big)^n\)", r"\(1-\Big[2\Big(\dfrac{15}{16}\Big)^n-\Big(\dfrac{14}{16}\Big)^n\Big]\)", r"\(1-\Big[2\Big(\dfrac{15}{16}\Big)^n+\Big(\dfrac{14}{16}\Big)^n\Big]\)"], a=2,
 note=r"The PDF prints the brackets inconsistently; the correct option is the one equal to \(1-\Pr(A\cup B)\) with \(\Pr(A\cup B)=2(\tfrac{15}{16})^n-(\tfrac{14}{16})^n\).",
 c=r"At least one of each: use the complement and inclusion-exclusion.", th=TH_IND, h=r"Let A be 'nobody picks Flexible' and B be 'nobody picks Not Applicable'. We want neither A nor B to happen.",
 s=[(r"\(\Pr(A)=\Big(\tfrac{15}{16}\Big)^n\) and \(\Pr(B)=\Big(\tfrac{15}{16}\Big)^n\).", r"Each employee avoids a given option with chance \(\tfrac{15}{16}\)."),
    (r"\(\Pr(A\cap B)=\Big(\tfrac{14}{16}\Big)^n\): each employee avoids both options with chance \(1-\tfrac2{16}\).", r"Independence across employees."),
    (r"\(\Pr(A\cup B)=2\Big(\tfrac{15}{16}\Big)^n-\Big(\tfrac{14}{16}\Big)^n\).", r"Inclusion-exclusion."),
    (r"The wanted event is the complement of \(A\cup B\): \(1-\Pr(A\cup B)\). Option C.", r"Both appear = not (one of them is missing).")],
 w=r"Option C.", x=[r"This is \(\Pr(A)-\Pr(A\cap B)\): the chance that Flexible is missing but 'Not Applicable' appears. It is not the complement.", r"This is \(\Pr(A\cup B)\) itself, the chance that at least one option is missing.", None, r"The sign of the overlap term is wrong: inclusion-exclusion subtracts \(\Pr(A\cap B)\)."],
 tr=r"Adding the two events without subtracting the overlap, or forgetting the leading 1.",
 v=[(r"With \(n=5\), the numerical value", r"\(1-\big(2\cdot0.7242-0.5129\big)\approx0.0645\), computed exactly in code."), (r"At least one 'Remote'", r"\(1-\Big(\tfrac12\Big)^n\)."), (r"Neither of two options appears", r"\(\Big(\tfrac{14}{16}\Big)^n\).")],
 p=dict(t='num', q=r"Same survey with \(n=5\). Find the probability that both 'Flexible' and 'Not Applicable' appear at least once (4 decimals).", a=round(float(1 - (2 * F(15, 16) ** 5 - F(14, 16) ** 5)), 4), tol=0.001, e=r"\(1-\big[2(\tfrac{15}{16})^5-(\tfrac{14}{16})^5\big]\approx{A}\)."),
 r=[r"Complement the 'both appear' event.", r"Inclusion-exclusion for the union.", r"Independence across employees."], k=r"**'Both appear equals one minus one is missing.'**")
chk(abs(float(1 - (2 * F(15, 16) ** 5 - F(14, 16) ** 5)) - 0.0645) < 1e-3 and abs(float(F(15, 16) ** 5) - 0.7242) < 1e-3 and abs(float(F(14, 16) ** 5) - 0.5129) < 1e-3)
# ---- GA16: geometric statements p = 0.2
pk = 0.2
chk(abs(0.8 ** 2 * 0.2 - 0.128) < 1e-12 and abs(stats.geom(0.2).pmf(3) - 0.128) < 1e-12)
Q(src='GA', n=16, t='msq', lesson=GEO, q=r"A machine fails on any trial with probability 0.2. The number of trials until the first failure is modelled as a geometric random variable. Which of the following statements is/are true?",
 o=[r"The probability that the first failure occurs on the \(n\)th trial, given that no failure occurred in the first \(k\) trials, is the same as the probability that the first failure occurs on the \((n+k)\)th trial.", r"The probability of the first failure occurring on a specific trial is independent of the outcomes of previous trials.", r"The probability that the first failure occurs on the 3rd trial is 0.16.", r"The probability of the first failure occurring on the \(n\)th trial, given that the first \(n-1\) trials were successful, is equal to the failure probability 0.2."], a=[0, 1, 3],
 note=r"The key marks A, B and D. Statement A is loosely worded: memorylessness says that after \(k\) clean trials the remaining wait has the original distribution, \(\Pr(X=n+k\mid X\gt k)=\Pr(X=n)\) (the \((n+k)\)th trial and the \(n\)th trial are swapped relative to the printed text). We follow the key, which reads A as that statement. Statement C is false: \(0.8^2\cdot0.2=0.128\).",
 c=r"Four statements about memorylessness and the geometric PMF.", th=TH_GEOM, h=r"Compute \(\Pr(X=3)\) first. Then ask which statements are the memoryless property in plain words.",
 s=[(r"A: the key reads this as memorylessness, \(\Pr(X=n+k\mid X\gt k)=\Pr(X=n)\): after \(k\) clean trials the process restarts. True as the key intends it.", r"See the note: the letters \(n\) and \(n+k\) are used loosely."),
    (r"B: each trial is independent of earlier ones, so what happens on a trial does not depend on earlier outcomes. True.", r"Independent trials are the origin of memorylessness."),
    (r"C: \(\Pr(X=3)=0.8^2\cdot0.2=0.128\), not 0.16. False.", r"Two failures-free trials, then the failure."),
    (r"D: \(\Pr(X=n\mid X\gt n-1)=\dfrac{0.8^{n-1}\cdot0.2}{0.8^{n-1}}=0.2\). True.", r"Given the first \(n-1\) were clean, trial \(n\) fails with the base chance."),
    (r"So the true statements are A, B and D.", r"Per the key.")],
 w=r"A, B and D.", x=[None, None, r"The correct value is \(0.8^2\cdot0.2=0.128\), not 0.16.", None],
 tr=r"Reading 0.16 as correct: \(0.16=0.2\cdot0.8\) is the chance of the failure on the 2nd trial, not the 3rd.",
 v=[(r"\(\Pr(X=2)\)", r"\(0.8\cdot0.2=0.16\)."), (r"\(\Pr(X\gt3)\)", r"\(0.8^3=0.512\)."), (r"\(\Pr(X=5\mid X\gt2)\)", r"\(\Pr(X=3)=0.128\).")],
 p=dict(t='mcq', q=r"A coin lands heads with probability 0.25. Let \(X\) be the toss number of the first head. Which is true?", o=[r"\(\Pr(X=4)=0.75^3\cdot0.25\)", r"\(\Pr(X=4\mid X\gt2)=0.75^3\cdot0.25\)", r"\(\Pr(X\gt4\mid X\gt2)=0.75^4\)", r"\(\Pr(X=4)=0.75\cdot0.25^3\)"], a=0, e=r"[[A]] is the geometric PMF. For [[B]], memorylessness gives \(\Pr(X=2)=0.75\cdot0.25\). For [[C]] the answer is \(\Pr(X\gt2)=0.75^2\). [[D]] swaps the roles of the two chances."),
 r=[r"PMF: \((1-p)^{k-1}p\).", r"Memoryless: restart after clean trials.", r"Check the number by computing it."], k=r"**'Past failures are forgotten.'**")
# ---- GA17: Z = X + Y
XB = {0: F(1, 4), 1: F(1, 2), 2: F(1, 4)}; YB = {0: F(1, 2), 1: F(1, 2)}
ZD = {}
for x, y in itertools.product(XB, YB): ZD[x + y] = ZD.get(x + y, 0) + XB[x] * YB[y]
chk(ZD == {0: F(1, 8), 1: F(3, 8), 2: F(3, 8), 3: F(1, 8)})
num17 = sum(XB[x] * YB[y] for x in XB for y in YB if x > 0 and 1 < x + y <= 3); den17 = F(3, 4)
chk(num17 == F(1, 2) and num17 / den17 == F(2, 3))
Q(src='GA', n='17(i)', t='msq', lesson=FUN, q=r"\(X\sim\operatorname{Binomial}(2,\tfrac12)\) and \(Y\sim\operatorname{Bernoulli}(\tfrac12)\) are independent, and \(Z=X+Y\). Which of the following is/are true?",
 o=[r"The range of \((Z\mid Y=0)\) is \(\{0,1,2\}\).", r"The mode of \(Z\) is 1 and 2.", r"The range of \((Z\mid Y=0)\) is \(\{0,1,2,3\}\).", r"The mode of \(Z\) is 0 and 3."], a=[0, 1],
 c=r"Build the PMF of \(Z\) from the six cells; then read the mode and a conditional range.", th=TH_FUN, h=r"Write all six \((x,y)\) pairs with their chances and sum by \(x+y\).",
 s=[(r"\(\Pr(X=0,1,2)=\tfrac14,\tfrac12,\tfrac14\) and \(\Pr(Y=0,1)=\tfrac12,\tfrac12\). Each cell is the product.", r"Independence."),
    (r"\(Z=0\): \((0,0)\) gives \(\tfrac18\). \(Z=1\): \((1,0)\) and \((0,1)\) give \(\tfrac14+\tfrac18=\tfrac38\). \(Z=2\): \((2,0)\) and \((1,1)\) give \(\tfrac18+\tfrac14=\tfrac38\). \(Z=3\): \((2,1)\) gives \(\tfrac18\).", r"Sum along each contour."),
    (r"The largest chance is \(\tfrac38\), at \(Z=1\) and \(Z=2\): both are modes. B is true and D is false.", r"The mode is the most likely value."),
    (r"If \(Y=0\) then \(Z=X\in\{0,1,2\}\). A is true and C is false.", r"Fixing \(Y\) removes the value 3.")],
 w=r"A and B.", x=[None, None, r"With \(Y=0\), \(Z=X\le2\): the value 3 needs \(Y=1\).", r"\(Z=0\) and \(Z=3\) each have chance \(\tfrac18\), the smallest, not the largest."],
 tr=r"Mixing up the range of \(Z\) and the range of \((Z\mid Y=0)\). Conditioning removes cells.",
 v=[(r"\(\Pr(Z=3)\)", r"\(\tfrac18\)."), (r"\(\Pr(Z\ge2)\)", r"\(\tfrac38+\tfrac18=\tfrac12\)."), (r"Range of \((Z\mid Y=1)\)", r"\(\{1,2,3\}\).")],
 p=dict(t='num', q=r"Same \(X\), \(Y\), \(Z\). Find \(\Pr(Z=2)\) (4 decimals).", a=float(ZD[2]), tol=0.001, e=r"\(\tfrac18+\tfrac14=\tfrac38=0.375\)."),
 r=[r"Six cells, multiply margins.", r"Sum along each \(x+y\).", r"Conditioning removes cells."], k=r"**'Cells, contours, then read the mode.'**")
Q(src='GA', n='17(ii)', t='num', lesson=FUN, q=r"With the same \(X\), \(Y\) and \(Z=X+Y\), find \(\Pr(1\lt Z\le3\mid X\gt0)\), correct to two decimal places.",
 a=float(F(2, 3)), tol=0.03, ans=r"\(\tfrac23\approx0.67\)",
 c=r"A conditional probability where the event and the condition use different variables.", th=TH_FUN + " " + TH_IND, h=r"The condition is \(X\gt0\). Which cells survive, and which of them have \(Z\) equal to 2 or 3?",
 s=[(r"\(\Pr(X\gt0)=1-\Pr(X=0)=1-\tfrac14=\tfrac34\).", r"The denominator."),
    (r"\(1\lt Z\le3\) means \(Z\in\{2,3\}\). With \(X\gt0\) the cells are \((2,0)\), \((1,1)\) and \((2,1)\).", r"\((0,\cdot)\) cells are excluded by \(X\gt0\)."),
    (r"Their chances are \(\tfrac14\cdot\tfrac12=\tfrac18\), \(\tfrac12\cdot\tfrac12=\tfrac14\) and \(\tfrac18\): total \(\tfrac12\).", r"Product of margins."),
    (r"\(\dfrac{1/2}{3/4}=\tfrac23\approx0.67\).", r"Cells over the condition.")],
 w=r"\(\tfrac23\approx0.67\).", x=[(r"0.50", r"the numerator, not divided by \(\Pr(X\gt0)\)"), (r"0.75", r"that is \(\Pr(X\gt0)\), the denominator")],
 tr=r"Using \(\Pr(1\lt Z\le3)=\tfrac12\) over \(\Pr(\cdot)\) without applying \(X\gt0\) to the numerator. Here it happens that no cell with \(X=0\) has \(Z\ge2\), but check that explicitly.",
 v=[(r"\(\Pr(Z\ge2\mid Y=1)\)", r"\(Z=1+X\ge2\) means \(X\ge1\): \(\tfrac34\)."), (r"\(\Pr(Z=1\mid X\gt0)\)", r"Cell \((1,0)\): \(\tfrac14\), so \(\tfrac{1/4}{3/4}=\tfrac13\)."), (r"Check", r"The conditional probabilities \(\tfrac13\) and \(\tfrac23\) of \(Z=1\) and \(Z\in\{2,3\}\) add to 1.")],
 p=dict(t='num', q=r"Same variables. Find \(\Pr(Z\le1\mid Y=1)\) (4 decimals).", a=float(F(1, 4)), tol=0.001, e=r"Given \(Y=1\), \(Z=X+1\le1\) means \(X=0\): \(\tfrac14=0.25\)."),
 r=[r"Denominator: the condition.", r"Numerator: surviving cells with the event.", r"Cells over condition."], k=r"**'Keep the cells that satisfy both, divide by the condition.'**")
# ---- GA18: A, B, C
cnt = {}
for n in range(100, 1000):
    key = (n // 100, int(n % 3 == 0), n % 10); cnt[key] = cnt.get(key, 0) + 1
chk(cnt[(1, 1, 2)] == 4 and sum(v for (a, b, c), v in cnt.items() if b == 1) == 300)
lhs = F(cnt[(1, 1, 2)], 900); rhs = F(1, 9) * F(1, 3) * F(1, 10)
chk(lhs == F(1, 225) and rhs == F(1, 270) and lhs != rhs)
Q(src='GA', n=18, lesson=IND, q=r"A 3-digit employee access code is chosen uniformly at random from 100 to 999. \(A\) is the hundreds digit, \(B=1\) if the whole number is divisible by 3 (otherwise \(B=0\)), and \(C\) is the units digit. Are \(A\), \(B\) and \(C\) mutually independent?",
 o=[r"Yes", r"No"], a=1,
 note=r"The key's example list '112, 123, 132' mixes up units digits (123 ends in 3). With \(A=1\) and \(C=2\) the codes are \(1t2\), and exactly 4 of the 10 are divisible by 3 (102, 132, 162, 192), which is \(0.4\) and not \(\tfrac13\). The conclusion (not independent) is the same.",
 c=r"Mutual independence needs the product rule for every triple of values: look for one triple that fails.", th=TH_IND, h=r"Pick \(A=1\), \(C=2\), \(B=1\) and count the matching numbers out of 900.",
 s=[(r"There are 900 codes. \(\Pr(A=1)=\tfrac19\), \(\Pr(C=2)=\tfrac1{10}\), and \(\Pr(B=1)=\tfrac{300}{900}=\tfrac13\).", r"300 of the 900 numbers are multiples of 3."),
    (r"Product: \(\tfrac19\cdot\tfrac13\cdot\tfrac1{10}=\tfrac1{270}\).", r"What independence would predict."),
    (r"Numbers of the form \(1t2\) divisible by 3: the digit sum \(3+t\) must be a multiple of 3, so \(t\in\{0,3,6,9\}\): the codes 102, 132, 162, 192. That is 4 codes, \(\tfrac4{900}=\tfrac1{225}\).", r"A number is divisible by 3 when its digit sum is."),
    (r"\(\tfrac1{225}\ne\tfrac1{270}\), so the product rule fails for this triple. Not mutually independent: answer No.", r"One failing triple is enough.")],
 w=r"No.", x=[r"For \(A=1\), \(B=1\), \(C=2\) the exact chance is \(\tfrac1{225}\), not \(\tfrac1{270}\).", None],
 tr=r"Saying 'divisibility is random, so independent'. \(B\) is fully determined by the digits, so it is tied to \(A\) and \(C\) (and the tens digit).",
 v=[(r"Are \(A\) and \(C\) independent?", r"Yes: the hundreds and units digits are uniform and unrelated."), (r"Given \(A\) and \(C\), what is \(\Pr(B=1)\)?", r"\(0.4\) if \(A+C\) is a multiple of 3 (tens digits 0, 3, 6, 9), else \(0.3\), never the overall \(\tfrac13\)."), (r"Would the answer change if \(B\) used only the tens digit?", r"Then \(B\) could be independent of \(A\) and \(C\): it would use a different digit.")],
 p=dict(t='mcq', q=r"A 2-digit number from 10 to 99 is chosen uniformly at random. \(A\) is the tens digit, \(C\) the units digit. Are \(A\) and \(C\) independent?", o=[r"Yes", r"No"], a=0, e=r"All 90 pairs (tens 1 to 9, units 0 to 9) are equally likely, and \(\Pr(A=a,C=c)=\tfrac1{90}=\tfrac19\cdot\tfrac1{10}\) for every pair: [[A]] is correct."),
 r=[r"List the triple to test.", r"Compute the exact chance by counting.", r"A function of the digits depends on all of them."], k=r"**'If it is built from the digits, it depends on the digits.'**")
# ---- GA19: Aman and Deepak
k_ = sp.symbols('k', integer=True, positive=True)
pw = sp.summation(sp.Rational(1, 2) ** k_ * sp.Rational(1, 2) ** k_, (k_, 1, sp.oo))
ptie = sp.summation(sp.Rational(1, 2) ** k_ * sp.Rational(1, 2) ** k_, (k_, 1, sp.oo))   # P(X1=X2=k) = (1/2)^k (1/2)^k
chk(pw == sp.Rational(1, 3) and ptie == sp.Rational(1, 3) and 2 * pw + ptie == 1)
Q(src='GA', n=19, lesson=GEO, q=r"Aman and Deepak each repeatedly and independently toss a fair coin. The first to get a head wins outright. If both get their first head together, it is a tie. Find the probability that Aman wins outright.",
 o=[r"\(\tfrac12\)", r"\(\tfrac13\)", r"\(\tfrac14\)", r"\(\tfrac34\)"], a=1,
 note=r"The official version is a fill-in-the-blank solution (choose an option number for each of A to F). Here it is turned into a multiple-choice question with the same final value. The blanks are: (A) independent, (B) geometric, (C) \(X_1\lt X_2\), (D) \(X_2\gt k\), (E) \(\big(\tfrac12\big)^k\), (F) \(\tfrac13\).",
 c=r"A race between two independent geometric waiting times.", th=TH_GEOM + " " + TH_IND, h=r"Aman wins when his first head comes strictly before Deepak's. Condition on the toss \(k\) where he gets it.",
 s=[(r"\(X_1\) and \(X_2\) are the tosses Aman and Deepak need. They toss separately, so they are **independent**, and each is \(\operatorname{Geometric}(\tfrac12)\) (blanks A and B).", r"Waiting for the first success."),
    (r"Aman wins outright exactly when \(X_1\lt X_2\) (blank C).", r"He needs strictly fewer tosses."),
    (r"Split by Aman's toss \(k\): \(\Pr(\text{Aman wins})=\sum_{k\ge1}\Pr(X_1=k)\Pr(X_2\gt k)\) (blank D), by independence.", r"Deepak must still have no head after \(k\) tosses."),
    (r"\(\Pr(X_1=k)=\big(\tfrac12\big)^{k-1}\tfrac12=\big(\tfrac12\big)^k\) and \(\Pr(X_2\gt k)=\big(\tfrac12\big)^k\) (blank E).", r"Geometric PMF and tail."),
    (r"The sum is \(\sum_{k\ge1}\big(\tfrac14\big)^k=\dfrac{1/4}{1-1/4}=\tfrac13\) (blank F).", r"Geometric series with ratio \(\tfrac14\)."),
    (r"Sanity check: by symmetry Deepak also wins with chance \(\tfrac13\), and the tie \(\Pr(X_1=X_2)=\sum(\tfrac14)^k=\tfrac13\). The three add to 1.", r"Three outcomes: Aman, Deepak, tie.")],
 w=r"\(\tfrac13\).", x=[r"Would mean no chance of a tie, but the tie has chance \(\tfrac13\) here.", None, r"This is the first term \(\Pr(X_1=1,X_2\gt1)=\tfrac14\) only, not the whole series.", r"This is the chance that Aman gets at least one head by the end of round 2; the game is not about that."],
 tr=r"Using \(\Pr(X_2\ge k)\) instead of \(\Pr(X_2\gt k)\). If Deepak also gets his head on toss \(k\), it is a tie, not a win.",
 v=[(r"\(\Pr(\text{tie})\)", r"\(\tfrac13\)."), (r"Aman's coin lands heads w.p. \(\tfrac12\), Deepak's w.p. \(\tfrac13\)", r"\(\sum\tfrac12(\tfrac12)^{k-1}(\tfrac23)^k=\dfrac{p(1-q)}{1-(1-p)(1-q)}=\dfrac{1/3}{1-1/3}=\tfrac12\)."), (r"Three players, all fair coins", r"\(\Pr(\text{the first wins outright})=\sum(\tfrac12)^k(\tfrac12)^{2k}=\dfrac{1/8}{1-1/8}=\tfrac17\).")],
 p=dict(t='num', q=r"Aman's coin lands heads with probability \(\tfrac12\) and Deepak's with probability \(\tfrac13\). Find the probability that Aman wins outright (4 decimals).", a=float(F(1, 2) * F(2, 3) / (1 - F(1, 2) * F(2, 3))), tol=0.001, e=r"\(\dfrac{p(1-q)}{1-(1-p)(1-q)}=\dfrac{\tfrac12\cdot\tfrac23}{1-\tfrac12\cdot\tfrac23}=\dfrac{1/3}{2/3}=\tfrac12=0.5\)."),
 r=[r"Independent geometrics.", r"Aman wins: \(X_1\lt X_2\).", r"Sum over \(k\) of \(\Pr(X_1=k)\Pr(X_2\gt k)\)."], k=r"**'Aman at k, Deepak after k.'**")
chk(F(1, 2) * F(2, 3) / (1 - F(1, 2) * F(2, 3)) == F(1, 2))
chk(sum(F(1, 2) * F(1, 2) ** (k - 1) * F(2, 3) ** k for k in range(1, 300)) - F(1, 2) < F(1, 10 ** 12))

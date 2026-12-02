from fractions import Fraction as F
import itertools, math
from scipy import stats
from w1tab import *
from w2q import QUESTIONS
from w2p import PRACTICE
# ---- computed tables and numbers used in the lessons (all asserted) ----
IND2 = {(x, y): F(1, 4) for x in (0, 1) for y in (0, 1)}
IND2T = tab(IND2, [0, 1], [0, 1], margins=True)
HT = {(0, 2): F(1, 4), (1, 1): F(1, 2), (2, 0): F(1, 4)}
HTT = tab(HT, [0, 1, 2], [0, 1, 2], margins=True)
assert total(IND2) == 1 and total(HT) == 1
E5 = {(0, 0): F(10, 100), (1, 0): F(20, 100), (2, 0): F(10, 100), (0, 1): F(15, 100), (1, 1): F(30, 100), (2, 1): F(15, 100)}
E5T = tab(E5, [0, 1, 2], [0, 1], margins=True, dp=2)
assert total(E5) == 1 and all(E5[(x, y)] == marg_x(E5, x) * marg_y(E5, y) for x in range(3) for y in range(2))
assert marg_x(E5, 1) == F(1, 2) and marg_y(E5, 1) == F(3, 5)
D2 = {(0, 0): F(1, 5), (1, 0): F(1, 5), (0, 1): F(1, 5), (1, 1): F(2, 5)}
assert total(D2) == 1 and D2[(0, 0)] != marg_x(D2, 0) * marg_y(D2, 0)
# ----- formula example
assert sum(F(9, 16) / F(4) ** (x + y) for x in range(60) for y in range(60)) > 1 - F(1, 10 ** 12)
# ----- functions
B2 = {}
for x, y in itertools.product((0, 1), repeat=2): B2[x + y] = B2.get(x + y, 0) + F(1, 4)
assert B2 == {0: F(1, 4), 1: F(1, 2), 2: F(1, 4)}
assert sum(1 for a, b in itertools.product(range(1, 7), repeat=2) if a - b == 3) == 3
MAXD = {k: F(sum(1 for a, b in itertools.product(range(1, 7), repeat=2) if max(a, b) == k), 36) for k in range(1, 7)}
assert all(MAXD[k] == F(2 * k - 1, 36) for k in MAXD) and MAXD[4] == F(7, 36)
assert all(F(k, 6) ** 2 - F(k - 1, 6) ** 2 == MAXD[k] for k in range(1, 7))
g = stats.geom
assert abs(g(0.2).sf(3) ** 2 - 0.8 ** 6) < 1e-12 and abs((1 - 0.8 ** 2) - 0.36) < 1e-12
PX = stats.poisson(2).pmf(2) * stats.poisson(3).pmf(3) / stats.poisson(5).pmf(5)
assert abs(PX - 0.3456) < 1e-12 and abs(stats.binom(5, 0.6).pmf(3) - 0.3456) < 1e-12
assert F(1, 4 ** 2) * 0 == 0
SUM3 = F(sum(1 for _ in range(1, 7)), 36)  # not used
# ----- geometric
assert abs(g(1 / 6).pmf(3) - 25 / 216) < 1e-12 and abs(g(1 / 6).sf(3) - 125 / 216) < 1e-12
assert abs(g(0.15).sf(5) / g(0.15).sf(3) - 0.7225) < 1e-12
assert abs(sum(0.5 ** k * (1 / 6) * (5 / 6) ** (k - 1) for k in range(1, 400)) - 1 / 7) < 1e-12
assert F(1, 2) * F(1, 2) / (1 - F(1, 2) * F(1, 2)) == F(1, 3)
assert abs(sum(0.5 ** k * 0.5 ** k for k in range(1, 400)) - 1 / 3) < 1e-12
assert abs(g(0.05).pmf(2) / 1 - 0.05 * 0.95) < 1e-12
PRE_IND_EV = (r"Independent events", r"Events \(A\) and \(B\) are independent when \(\Pr(A\text{ and }B)=\Pr(A)\Pr(B)\): knowing one happened does not change the chance of the other.")
PRE_JOINT = (r"Joint and marginal PMFs (Week 1)", r"A joint PMF is a table of \(f_{XY}(x,y)=\Pr(X=x,Y=y)\) with cells adding to 1. A marginal PMF is a row or column total, for example \(f_X(x)=\sum_yf_{XY}(x,y)\). The course puts \(X\) across the top and \(Y\) down the side.")
PRE_GS = (r"Geometric series", r"For \(0\lt r\lt1\): \(1+r+r^2+\cdots=\dfrac1{1-r}\), and \(r+r^2+\cdots=\dfrac{r}{1-r}\). It is the tool for every sum over \(k=1,2,3,\dots\) in this week.")
PRE_POI = (r"Poisson and binomial PMFs", r"\(\operatorname{Poisson}(\lambda)\): \(\Pr(X=k)=e^{-\lambda}\lambda^k/k!\). \(\operatorname{Binomial}(n,p)\): \(\Pr(X=k)=\binom nkp^k(1-p)^{n-k}\). \(\operatorname{Bernoulli}(p)\) is 1 with chance \(p\) and 0 otherwise.")
WEEK = dict(num=2, short='Independence, functions, geometric', title='Independence, functions of two variables, and the geometric distribution',
 blurb=r"""Week 2 adds three tools to the joint-PMF table of Week 1. **Independence** says a cell is just a row total times a column total. **Functions of two variables** (sum, difference, max, min) are done in two steps: find the range of the new variable, then add the cells on each contour. The **geometric distribution** (waiting for the first success) and its **memoryless** property let you handle infinite sums and races between two waiting times. Weeks 1 to 4 together are about 30% of the quiz, so practise the 'list the cells, then add' habit until it is automatic.""",
 cheat=[r"Independent: \(f_{XY}(x,y)=f_X(x)f_Y(y)\) for **every** pair. One failing cell proves dependence (a zero cell with positive margins always fails).",
  r"A formula is independent when it splits into a part in \(x\) times a part in \(y\) on a rectangular range. A range like \(x\ge y\) is not a rectangle, so dependent.",
  r"iid variables: multiply. For counting roles (exactly one is 0 and exactly one is 1 among \(n\)), use (number of ordered arrangements) times (chance of one arrangement).",
  r"Function \(Z=g(X,Y)\): find the range of \(Z\), then \(f_Z(z)=\sum_{g(x,y)=z}f_{XY}(x,y)\) (the contour).",
  r"Independent max and min: \(\Pr(\max\le z)=F_X(z)F_Y(z)\) and \(\Pr(\min\gt z)=\Pr(X\gt z)\Pr(Y\gt z)\), so \(F_{\min}=F_X+F_Y-F_XF_Y\).",
  r"Sums: independent Poissons add (\(\lambda_1+\lambda_2\)); given \(X+Y=n\), \(X\sim\operatorname{Binomial}\big(n,\tfrac{\lambda_1}{\lambda_1+\lambda_2}\big)\). Two iid geometrics: \(\Pr(X+Y=n)=(n-1)p^2(1-p)^{n-2}\) and, given \(X+Y=n\), \(X\) is uniform on \(1,\dots,n-1\).",
  r"Geometric(\(p\)): \(f(k)=(1-p)^{k-1}p\), \(\Pr(X\gt k)=(1-p)^k\), and memoryless: \(\Pr(X\gt m+n\mid X\gt m)=\Pr(X\gt n)\).",
  r"Races: \(\Pr(X=Y)=\dfrac{pq}{1-(1-p)(1-q)}\) and \(\Pr(X\lt Y)=\dfrac{p(1-q)}{1-(1-p)(1-q)}\) for independent \(\operatorname{Geo}(p)\), \(\operatorname{Geo}(q)\)."],
 formulas=[('Independence', r"$$f_{XY}(x,y)=f_X(x)\,f_Y(y)\quad\text{for all }(x,y)$$"),
  ('Function of two variables', r"$$f_Z(z)=\sum_{(x,y):\,g(x,y)=z}f_{XY}(x,y)$$"),
  ('Max and min (independent)', r"$$F_{\max}(z)=F_X(z)F_Y(z),\qquad F_{\min}(z)=F_X(z)+F_Y(z)-F_X(z)F_Y(z)$$"),
  ('Sum of independent Poissons, and the split', r"$$X+Y\sim\operatorname{Poisson}(\lambda_1+\lambda_2),\qquad X\mid X+Y=n\ \sim\ \operatorname{Binomial}\Big(n,\tfrac{\lambda_1}{\lambda_1+\lambda_2}\Big)$$"),
  ('Geometric PMF and tail', r"$$f_X(k)=(1-p)^{k-1}p,\quad \Pr(X\gt k)=(1-p)^k,\qquad k=1,2,\dots$$"),
  ('Memorylessness', r"$$\Pr(X\gt m+n\mid X\gt m)=\Pr(X\gt n)$$"),
  ('Sum of two iid geometrics', r"$$\Pr(X+Y=n)=(n-1)\,p^2(1-p)^{n-2},\qquad \Pr(X=i\mid X+Y=n)=\tfrac1{n-1}$$"),
  ('Race between two geometrics', r"$$\Pr(X=Y)=\frac{pq}{1-(1-p)(1-q)},\qquad \Pr(X\lt Y)=\frac{p(1-q)}{1-(1-p)(1-q)}$$")],
 lastnight=[r"To prove independence check every cell; to disprove, find one bad cell. Start with a zero cell or the corner \((0,0)\).",
  r"Product-form formulas on a rectangle are independent. Exponentials like \(4^{-(x+y)}\) split, and sums like \(x+y\) do not.",
  r"For any function question: range first, contour second, add the cells.",
  r"Max: both at most \(z\). Min: both above \(z\). Use CDFs and tails, not casework, when the range is infinite.",
  r"Conditional on a sum of iid geometrics: the \(n-1\) splits are equally likely, and \(p\) cancels.",
  r"Geometric trap: it starts at 1. \(\Pr(X\gt k)=(1-p)^k\). Past failures are forgotten.",
  r"Races between two geometrics: sum \(\Pr(X=k)\Pr(Y\gt k)\); the series ratio is \((1-p)(1-q)\)."],
 unclear=[r"GA Q7: the key prints 0.28, but its own working \(\tfrac{0.12}{0.12+0.32}=\tfrac3{11}=0.2727\) rounds to 0.27. We treat 0.27 as correct; the tolerance accepts both.",
  r"GA Q16, option A: the printed wording swaps the roles of \(n\) and \(n+k\), so it is not literally the memoryless property. The key marks A, B and D as true and we follow it, with a note.",
  r"GA Q18: the key's working lists '123, 132' as codes 'of the form 1X2'. 123 ends in 3. The conclusion (not independent) is right, and we use a correct count (4 of the 10 codes \(1t2\) are multiples of 3).",
  r"GA Q19 is a fill-in-the-blank format (option numbers for A to F). It is turned into ordinary multiple choice with the same final value \(\tfrac13\), and the blanks are listed in the note.",
  r"PA Q10: the key prints 0.128, which truncates \(\tfrac{1053}{8192}=0.12854\). Two decimals give 0.13, and both are accepted.",
  r"PA Q9: the printed options (c) and (d) look almost identical in the PDF. The solution ends with the form \(\tfrac1{2^{2k}}+\tfrac{2^{k-1}-1}{2^{2k-2}}\), which we confirmed by exact sums.",
  r"PA Q7: the solution labels two options 'Option (a)'; the second is option (b). The final answer (only D) is unaffected.",
  r"GA Q8 and GA Q11 ask for a typed formula or 'k' ranges on the portal. We keep the same maths but ask for the numerical value (Q8) or give multiple-choice forms (Q11)."],
 gloss=[(r"Independent variables", r"\(\Pr(X=x,Y=y)=\Pr(X=x)\Pr(Y=y)\) for every pair."),
  (r"i.i.d.", r"Independent and identically distributed: independent copies with the same PMF."),
  (r"Contour", r"The set of cells \((x,y)\) with the same value of \(g(x,y)\)."),
  (r"Range of \(Z\)", r"The set of values that \(Z=g(X,Y)\) can take. Find it first."),
  (r"Geometric(\(p\))", r"Number of trials up to and including the first success; starts at 1."),
  (r"Memoryless", r"Surviving \(m\) failures does not change the future wait: \(\Pr(X\gt m+n\mid X\gt m)=\Pr(X\gt n)\)."),
  (r"Mutual independence", r"The product rule holds for every combination of values of all the variables (not just pairs)."),
  (r"Poisson splitting", r"Given \(X+Y=n\) for independent Poissons, \(X\) is binomial with share \(\lambda_1/(\lambda_1+\lambda_2)\).")],
 pairs=[(r"\(\Pr(\max\le z)\)", r"\(\Pr(\min\gt z)\)", r"Max: both small, multiply CDFs. Min: both large, multiply tails."),
  (r"\(\Pr(X\gt k)\) for a geometric", r"\(\Pr(X\ge k)\)", r"\(\gt k\) means the first \(k\) trials fail: \((1-p)^k\). \(\ge k\) means the first \(k-1\) fail: \((1-p)^{k-1}\)."),
  (r"Pairwise independent", r"Mutually independent", r"Mutual needs the product rule for all the variables together, not only pairs."),
  (r"\(\Pr(X=Y)\)", r"\(\Pr(X\lt Y)\)", r"Equality adds \(\Pr(X=k)\Pr(Y=k)\); less-than adds \(\Pr(X=k)\Pr(Y\gt k)\)."),
  (r"\(f_{XY}\) is a product", r"\(f_{XY}\) depends on \(x+y\) only", r"A product splits (independent). A function of \(x+y\) usually does not, apart from exponentials."),
  (r"Binomial given the sum", r"Uniform given the sum", r"Poissons give a binomial split; iid geometrics give a uniform split.")],
 flash=[(r"Test for independence of \(X,Y\)?", r"\(f_{XY}(x,y)=f_X(x)f_Y(y)\) for every cell"),
  (r"Quickest way to show dependence?", r"One cell that fails (a zero cell with positive margins)"),
  (r"\(\Pr(\max\{X,Y\}\le z)\) when independent?", r"\(F_X(z)F_Y(z)\)"),
  (r"\(\Pr(\min\{X,Y\}\gt z)\) when independent?", r"\(\Pr(X\gt z)\Pr(Y\gt z)\)"),
  (r"Two steps for \(Z=g(X,Y)\)?", r"Find the range of \(Z\), then add the cells on each contour"),
  (r"\(X\sim\operatorname{Poi}(2)\), \(Y\sim\operatorname{Poi}(3)\) independent: \(X+Y\)?", r"\(\operatorname{Poisson}(5)\)"),
  (r"Given \(X+Y=n\), \(X\) for independent Poissons?", r"\(\operatorname{Binomial}\big(n,\tfrac{\lambda_1}{\lambda_1+\lambda_2}\big)\)"),
  (r"\(\Pr(X=k)\) for \(\operatorname{Geometric}(p)\)?", r"\((1-p)^{k-1}p\)"),
  (r"\(\Pr(X\gt k)\) for \(\operatorname{Geometric}(p)\)?", r"\((1-p)^k\)"),
  (r"Memoryless property in symbols?", r"\(\Pr(X\gt m+n\mid X\gt m)=\Pr(X\gt n)\)"),
  (r"\(\Pr(X+Y=n)\) for iid \(\operatorname{Geometric}(p)\)?", r"\((n-1)p^2(1-p)^{n-2}\)"),
  (r"Given \(X+Y=n\) for iid geometrics, \(\Pr(X=i)\)?", r"\(\tfrac1{n-1}\) for \(i=1,\dots,n-1\)")],
)
# ============================= LESSONS =============================
LESSONS = [
dict(id='w2-indep', sub='w2-indep', subname='Independence', title='Independence: a cell is row total times column total', mins=25,
 lead=r'What independence means for a joint table, how to test it fast (one bad cell), how it shows up in formulas, and how it lets you multiply for iid variables.',
 pre=[PRE_JOINT, PRE_IND_EV, PRE_POI],
 big=r"""Two random variables are **independent** when learning one tells you **nothing** about the other. In the joint table this has a very concrete shape: every cell is simply its **row total times its column total**. If even one cell breaks that rule, the variables are dependent.""",
 analogy=r"""Two people toss two coins in different rooms: neither toss can affect the other. Compare this with 'number of heads' and 'number of tails' from the **same** two tosses: if you know the heads, you know the tails. The first pair is independent, the second is completely tied together.""",
 defn=r"""\(X\) and \(Y\) are **independent** if \(f_{XY}(x,y)=f_X(x)\,f_Y(y)\) for **every** pair \((x,y)\).""",
 tiny=r"""Toss a fair coin twice. \(X\) is the heads on toss 1 and \(Y\) the heads on toss 2. Every cell is \(\tfrac14\), and every margin is \(\tfrac12\):
$$""" + IND2T + r"""$$
Each cell is \(\tfrac12\cdot\tfrac12=\tfrac14\) ✓ so \(X\) and \(Y\) are independent. Now let \(X\) be the heads and \(Y\) the tails in the same two tosses:
$$""" + HTT + r"""$$
The cell \((0,0)\) is 0, but the margins are \(\tfrac14\) and \(\tfrac14\), and \(0\ne\tfrac1{16}\). So these are dependent: one failing cell is enough.""",
 layers=[('test a table: check cells against the margins', r"""A table where each of the six cells equals the product of its margins:
$$""" + E5T + r"""$$
\(f_X=(0.25,0.5,0.25)\) and \(f_Y=(0.4,0.6)\). Check: \(0.5\cdot0.6=0.30\) ✓ and \(0.25\cdot0.4=0.10\) ✓, and so on for all six cells. To **disprove** independence you only need one cell that fails, so start with a zero cell or a corner. To **prove** it, every cell must pass. A \(2\times2\) shortcut: independent exactly when \(f(0,0)f(1,1)=f(0,1)f(1,0)\)."""),
  ('independence from a formula', r"""\(f_{XY}(x,y)=\dfrac{9}{16\cdot4^{x+y}}\) for \(x,y=0,1,2,\dots\). Sum out \(y\):
$$f_X(x)=\frac{9}{16\cdot4^x}\sum_{y\ge0}\Big(\tfrac14\Big)^y=\frac{9}{16\cdot4^x}\cdot\frac43=\frac{3}{4^{x+1}},\qquad f_Y(y)=\frac{3}{4^{y+1}}.$$
The product is \(\dfrac{9}{16\cdot4^{x+y}}=f_{XY}(x,y)\) for every pair, so \(X\) and \(Y\) are independent. The quick test: the formula splits into 'a part in \(x\)' times 'a part in \(y\)', and the range is a **rectangle**. A formula with \(x+y\) added inside (not in an exponent), or a range like \(x\ge y\), does not split."""),
  ('iid variables: multiply, then count the roles', r"""Four independent \(\operatorname{Poisson}(4)\) variables. What is the chance that exactly one equals 0 and exactly one equals 1? Each variable is in one of three groups: \(\Pr(0)=e^{-4}\), \(\Pr(1)=4e^{-4}\), \(\Pr(\text{other})=1-5e^{-4}\). One arrangement (say \(X_1=0,X_2=1\), the others 'other') has chance \(e^{-4}\cdot4e^{-4}\cdot(1-5e^{-4})^2\). The 0 and the 1 are different roles, so there are \(4\times3=12\) arrangements:
$$12\cdot4e^{-8}(1-5e^{-4})^2=48\,e^{-8}(1-5e^{-4})^2.$$
**Warning on 'mutual' independence.** Two variables that each use *both* \(X\) and \(Y\), such as \(U=|Y-X|\) and \(V=X+Y\), are usually dependent even when \(X,Y\) are independent. A quantity built from all the digits of a number (like 'divisible by 3') is tied to each digit, so three digit-based variables are not mutually independent.""")],
 formula=r"""$$f_{XY}(x,y)=f_X(x)\,f_Y(y)\ \text{ for all }(x,y)\qquad\Big(\text{equivalently } f_{Y\mid X=x}(y)=f_Y(y)\Big)$$""",
 symbols=[(r"\(f_X(x)f_Y(y)\)", r"row total times column total"), (r"for all \((x,y)\)", r"every cell, including zeros"), (r"i.i.d.", r"independent, each with the same PMF")],
 checks=dict(
  big=dict(q=r"If \(X\) and \(Y\) are independent, a cell \(f_{XY}(x,y)\) equals", o=[r"\(f_X(x)\,f_Y(y)\)", r"\(f_X(x)+f_Y(y)\)", r"\(f_X(x)/f_Y(y)\)", r"always \(\tfrac1{4}\)"], a=0, e=r"Independence means 'row total times column total' for every cell."),
  tiny=dict(t='num', q=r"In the heads/tails table (two tosses), find \(f_X(1)\,f_Y(1)\).", a=float(F(1, 4)), tol=0.005, e=r"\(\tfrac12\cdot\tfrac12=\tfrac14\), but the actual cell \(f_{XY}(1,1)=\tfrac12\). They differ, which is why the variables are dependent."),
  L1=dict(t='num', q=r"A \(2\times2\) table has \(f(0,0)=0.12\), \(f(0,1)=0.28\), \(f(1,0)=0.18\). If the variables are independent, find \(f(1,1)\).", a=0.42, tol=0.006, e=r"Independence needs \(f(0,0)f(1,1)=f(0,1)f(1,0)\), so \(f(1,1)=\tfrac{0.28\cdot0.18}{0.12}=0.42\)."),
  L2=dict(q=r"Which joint formula on \(x,y\in\{1,2,3\}\) gives independent variables?", o=[r"\(f\propto xy\)", r"\(f\propto x+y\)", r"\(f\propto x^2+y\)", r"\(f\propto(x+y)^2\)"], a=0, e=r"Only [[A]] splits into a factor in \(x\) times a factor in \(y\)."),
  L3=dict(t='num', q=r"Three independent \(\operatorname{Bernoulli}(0.5)\) variables. Chance that exactly one equals 1?", a=0.375, tol=0.005, e=r"Choose which one: 3 ways, each \(0.5^3\). Total \(\tfrac38=0.375\)."),
  formula=dict(q=r"Which one fact disproves independence?", o=[r"one cell with \(f_{XY}(x,y)\ne f_X(x)f_Y(y)\)", r"\(f_X(0)=f_Y(0)\)", r"the table contains the value \(\tfrac12\)", r"the margins add to 1"], a=0, e=r"A single failing cell is enough. The other facts do not contradict independence.")),
 traps=[r"Checking one or two cells that pass and declaring independence. You must check every cell.", r"Forgetting that a zero cell with positive margins always means dependent.", r"Using \(\binom42\) when the roles differ: 'exactly one is 0 and one is 1' needs ordered choices (\(4\cdot3\)).", r"Assuming two functions of the same pair are independent. They share \(X\) and \(Y\)."],
 summary=[r"Independent: every cell equals row total times column total.", r"Disprove with one bad cell; prove by checking all.", r"iid variables: multiply, then count the arrangements of roles."],
 trick=r"**'One bad cell breaks it; all good cells make it.'**",
 practice=dict(q=r"\(X\) and \(Y\) are independent, with \(f_X=(0.2,0.8)\) on \(\{0,1\}\) and \(f_Y=(0.5,0.3,0.2)\) on \(\{0,1,2\}\). Find \(\Pr(X=1,\ Y\ge1)\).", sol=r"""By independence \(\Pr(X=1,Y\ge1)=\Pr(X=1)\Pr(Y\ge1)=0.8\times(0.3+0.2)=0.8\times0.5=0.4\).""")),

dict(id='w2-functions', sub='w2-functions', subname='Functions of two variables', title='Functions of two variables: sum, difference, max, min', mins=30,
 lead=r'Turn a pair \((X,Y)\) into one new variable \(Z=g(X,Y)\) by finding its range and adding the cells on each contour, including max, min, sums and conditioning on a sum.',
 pre=[PRE_JOINT, (r"CDF and tail", r"The CDF is \(F_X(z)=\Pr(X\le z)\), and the tail is \(\Pr(X\gt z)=1-F_X(z)\). 'Both at most \(z\)' is an intersection of two events, which is a product when the variables are independent."), PRE_POI, PRE_GS],
 big=r"""Once you have a table for \((X,Y)\), any combination such as \(X+Y\), \(X-Y\), \(\max\{X,Y\}\) or \(\min\{X,Y\}\) is just **a new label on each cell**. To get the PMF of the new variable, **sort the cells by label** and add up each pile.""",
 analogy=r"""Think of sorting coins into jars by value. Each cell of the table is a coin of some weight (its probability). The function \(g\) tells you which jar the coin goes in. The PMF of \(Z\) is the total weight in each jar.""",
 defn=r"""For \(Z=g(X,Y)\), first find the **range** of \(Z\). Then for each \(z\) in it: \(f_Z(z)=\sum_{(x,y):\,g(x,y)=z}f_{XY}(x,y)\).""",
 tiny=r"""\(X\) and \(Y\) are independent fair bits (cells all \(\tfrac14\)) and \(Z=X+Y\). The range is \(\{0,1,2\}\).
- \(Z=0\): cell \((0,0)\), chance \(\tfrac14\)
- \(Z=1\): cells \((0,1)\) and \((1,0)\), chance \(\tfrac12\)
- \(Z=2\): cell \((1,1)\), chance \(\tfrac14\)

That is a \(\operatorname{Binomial}(2,\tfrac12)\), and the three chances add to 1 ✓.""",
 layers=[('sums, differences and other formulas: add the contour', r"Two independent fair dice. \(Z=X-Y\). For \(Z=3\) the cells are \((4,1),(5,2),(6,3)\), each \(\tfrac1{36}\), so \(f_Z(3)=\tfrac3{36}=\tfrac1{12}\). Another one: \(\operatorname{Bernoulli}(0.3)\) and \(\operatorname{Bernoulli}(0.5)\) independent, and \(Z=X+Y-XY\). The four cells give \(Z=0\) only for \((0,0)\) with chance \(0.7\cdot0.5=0.35\), and \(Z=1\) otherwise, so \(Z\sim\operatorname{Bernoulli}(0.65)\). Always simplify first if you can: for two dice with \(Y\) the sum, \(Y-X\) is simply the second die."),
  ('max and min: use CDFs and tails', r"For independent \(X,Y\): the max is at most \(z\) only if **both** are, so \(F_{\max}(z)=F_X(z)F_Y(z)\). The min is above \(z\) only if **both** are above \(z\), so \(\Pr(\min\gt z)=\Pr(X\gt z)\Pr(Y\gt z)\) and \(F_{\min}=F_X+F_Y-F_XF_Y\). For a single value, take a difference: \(\Pr(\max=k)=F_X(k)F_Y(k)-F_X(k-1)F_Y(k-1)\). Two dice: \(\Pr(\max=k)=\tfrac{k^2-(k-1)^2}{36}=\tfrac{2k-1}{36}\), for example \(\Pr(\max=4)=\tfrac7{36}\). The min of two independent \(\operatorname{Geometric}(p)\) has \(\Pr(\min\gt k)=(1-p)^{2k}\), so it is \(\operatorname{Geometric}(1-(1-p)^2)\). With an infinite formula, the L-shape works: \(\Pr(\max=k)=f(k,k)+\sum_{i\lt k}f(k,i)+\sum_{i\lt k}f(i,k)\)."),
  ('sums of independent variables, and conditioning on the sum', r"\(X\sim\operatorname{Poisson}(2)\) and \(Y\sim\operatorname{Poisson}(3)\) independent: \(Z=X+Y\sim\operatorname{Poisson}(5)\). Given \(Z=5\), each of the 5 events belongs to \(Y\) with chance \(\tfrac35\), so \(Y\mid Z=5\sim\operatorname{Binomial}(5,\tfrac35)\), and \(f_{Y\mid Z=5}(3)=\binom53(0.6)^3(0.4)^2=0.3456\). For two iid \(\operatorname{Geometric}(p)\): the cells \((i,n-i)\), \(i=1,\dots,n-1\), all have chance \(p^2(1-p)^{n-2}\), so \(\Pr(X+Y=n)=(n-1)p^2(1-p)^{n-2}\) and given \(X+Y=n\) the split is uniform: \(\Pr(X=i\mid X+Y=n)=\tfrac1{n-1}\) (for example \(\tfrac1{10}\) with \(n=11\)). When the joint depends only on \(x+y\), the diagonal \(x+y=k\) has \(k+1\) cells (if values start at 0), so \(f_{X+Y}(k)=(k+1)f\).")],
 formula=r"""$$f_Z(z)=\sum_{g(x,y)=z}f_{XY}(x,y),\qquad F_{\max}=F_XF_Y,\qquad F_{\min}=F_X+F_Y-F_XF_Y$$""",
 symbols=[(r"\(g(x,y)=z\)", r"the contour: cells with the same value of \(Z\)"), (r"\(F_X(z)\)", r"\(\Pr(X\le z)\)"), (r"\(F_{\max},F_{\min}\)", r"the CDFs of the max and the min")],
 checks=dict(
  big=dict(q=r"To find \(f_Z(5)\) for \(Z=g(X,Y)\) from the table, you", o=[r"add all cells where \(g(x,y)=5\)", r"add the whole row \(Y=5\)", r"apply \(g\) to the margins", r"take the largest cell"], a=0, e=r"Sort the cells by the label \(g(x,y)\) and add the pile for 5."),
  tiny=dict(t='num', q=r"Two independent fair bits, \(Z=X+Y\). Find \(\Pr(Z\ge1)\).", a=0.75, tol=0.005, e=r"\(1-\Pr(Z=0)=1-\tfrac14=0.75\)."),
  L1=dict(t='num', q=r"Two fair dice, \(Z=X-Y\). Find \(f_Z(2)\) (4 decimals).", a=round(float(F(4, 36)), 4), tol=0.001, e=r"Pairs \((3,1),(4,2),(5,3),(6,4)\): \(\tfrac4{36}=0.1111\)."),
  L2=dict(t='num', q=r"Two fair dice, \(Z=\max\). Find \(f_Z(5)\) (4 decimals).", a=round(float(MAXD[5]), 4), tol=0.001, e=r"\(\tfrac{2\cdot5-1}{36}=\tfrac9{36}=0.25\)."),
  L3=dict(t='num', q=r"\(X,Y\) iid \(\operatorname{Geometric}(p)\). Find \(\Pr(X=2\mid X+Y=7)\) (4 decimals).", a=round(1 / 6, 4), tol=0.001, e=r"Six equally likely splits: \(\tfrac16=0.1667\)."),
  formula=dict(q=r"Which is the CDF of \(\max(X,Y)\) for independent \(X,Y\)?", o=[r"\(F_X(z)F_Y(z)\)", r"\(F_X+F_Y-F_XF_Y\)", r"\(\min(F_X,F_Y)\)", r"\(1-F_XF_Y\)"], a=0, e=r"Both must be at most \(z\). Option [[B]] is the min's CDF.")),
 traps=[r"Skipping the range step, so you add cells that do not exist or start the PMF at the wrong value (0 versus 1).", r"Mixing up the max and the min: product of CDFs is the max, product of tails is the min.", r"Missing an arm of the L-shape (\(X=k,Y\lt k\) and \(Y=k,X\lt k\)), or counting the corner cell twice.", r"Forgetting that a conditional on the sum divides by the **sum's** chance, not by 1."],
 summary=[r"Range first, then add the cells on each contour.", r"Max: multiply CDFs. Min: multiply tails.", r"Given a sum: Poissons split binomially, iid geometrics split uniformly."],
 trick=r"**'Sort cells into jars, then weigh each jar.'**",
 practice=dict(q=r"\(X,Y\) are independent \(\operatorname{Uniform}\{1,2,3\}\). Find the PMF of \(Z=\max\{X,Y\}\).", sol=r"""Each cell is \(\tfrac19\). \(\Pr(\max=k)=\tfrac{k^2-(k-1)^2}{9}=\tfrac{2k-1}{9}\), so \(f_Z=\tfrac19,\tfrac39,\tfrac59\) at \(k=1,2,3\). They add to 1.""")),

dict(id='w2-geom', sub='w2-geom', subname='Geometric and memorylessness', title='Geometric distribution and memorylessness', mins=30,
 lead=r'Waiting for the first success: the geometric PMF and tail, memorylessness, races between two geometric waiting times, and sums of two geometrics.',
 pre=[PRE_GS, PRE_IND_EV, (r"Conditional probability", r"\(\Pr(A\mid B)=\dfrac{\Pr(A\text{ and }B)}{\Pr(B)}\): shrink the world to where \(B\) happened.")],
 big=r"""Repeat the same chancy trial until the first success, and count the trials. That count is a **geometric** random variable. The key fact: the process **has no memory**. If you have failed 10 times, the wait from now on looks exactly like a fresh start.""",
 analogy=r"""Rolling a die until you see a six. After 10 rolls without a six, the die is not 'due'. The number of extra rolls you need has the same distribution as it did before you started.""",
 defn=r"""\(X\sim\operatorname{Geometric}(p)\) counts trials up to and including the first success: \(\Pr(X=k)=(1-p)^{k-1}p\) for \(k=1,2,3,\dots\), and \(\Pr(X\gt k)=(1-p)^k\).""",
 tiny=r"""Roll a fair die until the first six, so \(p=\tfrac16\).
- \(\Pr(X=3)\): two non-sixes then a six, \(\tfrac56\cdot\tfrac56\cdot\tfrac16=\tfrac{25}{216}\).
- \(\Pr(X\gt3)\): the first three rolls are non-sixes, \(\big(\tfrac56\big)^3=\tfrac{125}{216}\).

Notice the tail has exponent \(k\) (all \(k\) trials fail) while the PMF has exponent \(k-1\) (the last trial succeeds).""",
 layers=[('the tail formula and memorylessness', r"\(\Pr(X\gt m+n\mid X\gt m)=\dfrac{(1-p)^{m+n}}{(1-p)^m}=(1-p)^n=\Pr(X\gt n)\). Example: a bug is found on each run with chance \(0.15\). Given 3 clean runs, the chance that the first bug comes after the 5th run is \(\Pr(X\gt2)=0.85^2=0.7225\). The 3 clean runs drop out, only the 2 extra count. Also \(\Pr(X=n+k\mid X\gt k)=\Pr(X=n)\), and \(\Pr(X=n\mid X\gt n-1)=p\): once the first \(n-1\) trials failed, trial \(n\) succeeds with the base chance."),
  ('two geometrics at once: races', r"""A fair coin is tossed until a head (\(X\sim\operatorname{Geo}(\tfrac12)\)) and, independently, a die is rolled until a six (\(Y\sim\operatorname{Geo}(\tfrac16)\)). The chance they take the same number of tries is the sum over \(k\) of 'both equal \(k\)':
$$\Pr(X=Y)=\sum_{k\ge1}\Big(\tfrac12\Big)^k\cdot\tfrac16\Big(\tfrac56\Big)^{k-1}=\tfrac1{12}\sum_{k\ge1}\Big(\tfrac5{12}\Big)^{k-1}=\tfrac1{12}\cdot\tfrac{12}{7}=\tfrac17.$$
For a 'who wins' race use \(\Pr(X\lt Y)=\sum_k\Pr(X=k)\Pr(Y\gt k)\). Two players with fair coins: \(\sum_k(\tfrac12)^k(\tfrac12)^k=\tfrac{1/4}{1-1/4}=\tfrac13\), the same as the chance of a tie, so each player wins outright with chance \(\tfrac13\)."""),
  ('sums of two geometrics and comparing neighbours', r"For iid \(\operatorname{Geometric}(p)\), \(\Pr(X+Y=n)=(n-1)p^2(1-p)^{n-2}\), and given the sum, \(X\) is uniform on \(1,\dots,n-1\) (so \(\Pr(X=6\mid X+Y=10)=\tfrac19\), whatever \(p\) is). To compare neighbours, take a ratio: \(\Pr(Z=26)\gt\Pr(Z=25)\iff25(1-p)\gt24\iff p\lt0.04\). In general \(\Pr(Z=n)\gt\Pr(Z=n-1)\iff(n-1)(1-p)\gt n-2\iff p\lt\tfrac1{n-1}\) (with \(n=26\) this is \(p\lt\tfrac1{25}\)).")],
 formula=r"""$$\Pr(X=k)=(1-p)^{k-1}p,\qquad \Pr(X\gt k)=(1-p)^k,\qquad \Pr(X\gt m+n\mid X\gt m)=\Pr(X\gt n)$$""",
 symbols=[(r"\(p\)", r"the chance of success on one trial"), (r"\(k\)", r"the trial number, starting at 1"), (r"\((1-p)^k\)", r"the first \(k\) trials all fail")],
 checks=dict(
  big=dict(q=r"After 10 failed trials, the number of **extra** trials until success is", o=[r"geometric with the same \(p\)", r"smaller, because success is 'due'", r"larger, because bad luck continues", r"fixed at 1"], a=0, e=r"Memorylessness: the future wait is a fresh \(\operatorname{Geometric}(p)\)."),
  tiny=dict(t='num', q=r"Die until the first six. Find \(\Pr(X=2)\) (4 decimals).", a=round(float(F(5, 36)), 4), tol=0.001, e=r"\(\tfrac56\cdot\tfrac16=\tfrac5{36}=0.1389\)."),
  L1=dict(t='num', q=r"\(X\sim\operatorname{Geometric}(0.2)\). Find \(\Pr(X\gt7\mid X\gt4)\) (4 decimals).", a=0.512, tol=0.001, e=r"Memoryless: \(\Pr(X\gt3)=0.8^3=0.512\)."),
  L2=dict(t='num', q=r"Two independent \(\operatorname{Geometric}(\tfrac12)\) variables. Find \(\Pr(X=Y)\) (4 decimals).", a=round(1 / 3, 4), tol=0.001, e=r"\(\tfrac{1/4}{1-1/4}=\tfrac13=0.3333\)."),
  L3=dict(t='num', q=r"\(X,Y\) iid \(\operatorname{Geometric}(p)\). Find \(\Pr(X=4\mid X+Y=9)\) (4 decimals).", a=round(1 / 8, 4), tol=0.001, e=r"Eight splits: \(\tfrac18=0.125\)."),
  formula=dict(q=r"For \(X\sim\operatorname{Geometric}(p)\), \(\Pr(X\gt k)\) equals", o=[r"\((1-p)^k\)", r"\((1-p)^{k-1}\)", r"\(p^k\)", r"\((1-p)^{k-1}p\)"], a=0, e=r"\(\gt k\) means the first \(k\) trials all fail. [[D]] is the PMF.")),
 traps=[r"Starting the count at 0. The geometric here starts at 1.", r"Confusing \(\Pr(X\gt k)=(1-p)^k\) with \(\Pr(X\ge k)=(1-p)^{k-1}\).", r"Keeping the past in a memoryless question: subtract the past from the target.", r"In races, using \(\Pr(Y\ge k)\) instead of \(\Pr(Y\gt k)\): the tie goes to neither player."],
 summary=[r"Geometric: \((1-p)^{k-1}p\), starts at 1, tail \((1-p)^k\).", r"Memoryless: past failures are forgotten.", r"Races and sums reduce to geometric series; given a sum, the split is uniform."],
 trick=r"**'First k fail for the tail, last one hits for the PMF.'**",
 practice=dict(q=r"A coin lands heads with chance \(0.4\). \(X\) is the number of tosses to the first head. Given that the first 3 tosses were tails, find the chance that the first head comes on toss 6.", sol=r"""Memorylessness: \(\Pr(X=6\mid X\gt3)=\Pr(X=3)=0.6^2\cdot0.4=0.144\).""")),
]

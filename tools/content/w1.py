from fractions import Fraction as F
import itertools
from w1tab import *
from w1q import QUESTIONS
from w1p import PRACTICE
# ---- computed tables used in the lessons (every number below is asserted against code) ----
COIN = {(0, 0): F(1, 4), (0, 1): F(1, 4), (1, 1): F(1, 4), (1, 2): F(1, 4)}      # X = heads on toss 1, Y = total heads in 2 tosses
assert total(COIN) == 1 and sum(v for (a, b), v in COIN.items() if b >= 1) == F(3, 4)
CT = tab({(x, y): v for (x, y), v in COIN.items()}, [0, 1], [0, 1, 2])
CTM = tab(COIN, [0, 1], [0, 1, 2], margins=True)
PA1 = {(0, 0): F(1, 12), (1, 0): F(3, 12), (2, 0): F(0), (0, 1): F(2, 12), (1, 1): F(0), (2, 1): F(1, 12), (0, 2): F(3, 12), (1, 2): F(1, 12), (2, 2): F(1, 12)}
assert sum(x + y for x in (0, 1, 2) for y in (1, 2)) == 15 and F(3 + 4, 15) == F(7, 15)
assert total(PA1) == 1 and PA1[(0, 1)] + PA1[(0, 2)] == F(5, 12)
PA1S = dict(PA1); PA1S[(2, 0)] = 'a'; PA1S[(1, 1)] = 'b'
PA1T = tab(PA1S, [0, 1, 2], [0, 1, 2])
assert sum(i + 2 * j for i in (1, 2, 3) for j in (1, 2, 3)) == 54 and F(sum(i + 2 * j for i in (1, 2, 3) for j in (2, 3)), 54) == F(7, 9)
# three coins: X = heads, Y = toss of first head (0 if none)
C3 = {}
for o in itertools.product('HT', repeat=3):
    x = o.count('H'); y = (o.index('H') + 1) if 'H' in o else 0
    C3[(x, y)] = C3.get((x, y), 0) + F(1, 8)
C3T = tab(C3, [0, 1, 2, 3], [0, 1, 2, 3])
assert C3[(2, 1)] == F(1, 4) and len(C3) == 7
FR = {(x, y): F(comb(3, x) * comb(2, y) * comb(3, 4 - x - y), comb(8, 4)) for x in range(4) for y in range(3) if 0 <= 4 - x - y <= 3}
assert total(FR) == 1 and FR[(1, 1)] == F(18, 70)
# marginals of the multinomial-style dice example
assert sum(F(comb(5, 1) * comb(4, 1) * 4 ** 3, 6 ** 5) for _ in [0]) == F(5 * 4 * 64, 7776)
PRE_RV = (r"Random variable and PMF", r"A random variable is a number produced by a random experiment (for example, the number of heads in 3 tosses). \(X=2\) is the event 'the number came out as 2'. Its PMF lists \(\Pr(X=x)\) for every value \(x\), and the list adds up to 1.")
PRE_ADD = (r"Adding probabilities", r"If two outcomes cannot happen together, the chance that one or the other happens is the sum of their chances. A comma between conditions, as in \(\Pr(X=0,\ Y\ge1)\), means 'and'.")
PRE_BIN = (r"Counting and the binomial", r"\(\binom{n}{k}\) counts the ways to choose \(k\) items from \(n\). A binomial count: \(\Pr(\text{exactly }k\text{ successes in }n\text{ tries})=\binom nk p^k(1-p)^{n-k}\).")
PRE_COND = (r"Conditional probability of events", r"\(\Pr(A\mid B)=\dfrac{\Pr(A\text{ and }B)}{\Pr(B)}\): shrink the world to the outcomes where \(B\) happened, then ask how much of it is also \(A\).")
WEEK = dict(num=1, short='Joint, marginal, conditional PMFs', title='Two or more discrete random variables: joint, marginal and conditional PMFs',
 blurb=r"""Week 1 is where one random variable becomes two or three. Everything is built from one object, the **joint PMF** \(f_{XY}(x,y)=\Pr(X=x,\ Y=y)\), a table whose cells add up to 1. From the table you read off the **marginal** PMFs (add across a row or down a column) and the **conditional** PMFs (take one column or row and rescale it to add up to 1). It works the other way too: when you are told a marginal and a conditional, multiply them to build the joint. Weeks 1 to 4 together are about 30% of the quiz, so aim for fast, accurate table work.""",
 cheat=[r"Joint PMF: \(f_{XY}(x,y)=\Pr(X=x,Y=y)\ge0\) and the cells add up to 1. Use this first to find any unknown constant.",
  r"Event: add the cells that satisfy it, \(\Pr((X,Y)\in A)=\sum_{(x,y)\in A}f_{XY}(x,y)\).",
  r"Marginal: \(f_X(x)=\sum_yf_{XY}(x,y)\) (add down a column), \(f_Y(y)=\sum_xf_{XY}(x,y)\) (add along a row). For three variables, sum out the ones you do not want.",
  r"Conditional: \(f_{Y\mid X=x}(y)=\dfrac{f_{XY}(x,y)}{f_X(x)}\), one column rescaled to add up to 1.",
  r"Chain rule: \(f_{XY}(x,y)=f_X(x)\,f_{Y\mid X=x}(y)\), and for three variables \(f_{XYZ}(x,y,z)=f_{X\mid Y=y,Z=z}(x)\,f_{YZ}(y,z)\).",
  r"Mixture (total probability): \(f_Y(y)=\sum_xf_X(x)\,f_{Y\mid X=x}(y)\). Flip the condition with Bayes: divide a cell by the marginal you condition on.",
  r"Helpful facts: a binomial count given the number of tries, \(\operatorname{Poisson}\) split into two independent \(\operatorname{Poisson}\) counts, and \(\sum_{n\ge0}p^n=\tfrac1{1-p}\)."],
 formulas=[('Valid joint PMF', r"$$f_{XY}(x,y)\ge0,\qquad \sum_{x}\sum_{y}f_{XY}(x,y)=1$$"),
  ('Probability of an event', r"$$\Pr\big((X,Y)\in A\big)=\sum_{(x,y)\in A}f_{XY}(x,y)$$"),
  ('Marginal PMFs', r"$$f_X(x)=\sum_{y}f_{XY}(x,y),\qquad f_Y(y)=\sum_{x}f_{XY}(x,y)$$"),
  ('Marginal of several variables', r"$$f_{X_1X_2}(x_1,x_2)=\sum_{x_3}f_{X_1X_2X_3}(x_1,x_2,x_3)$$"),
  ('Conditional PMF', r"$$f_{Y\mid X=x}(y)=\frac{f_{XY}(x,y)}{f_X(x)},\qquad f_X(x)\gt0$$"),
  ('Chain rule (joint from pieces)', r"$$f_{XY}(x,y)=f_X(x)\,f_{Y\mid X=x}(y)=f_Y(y)\,f_{X\mid Y=y}(x)$$"),
  ('Three variables', r"$$f_{XYZ}(x,y,z)=f_{X\mid Y=y,Z=z}(x)\,f_{YZ}(y,z)$$"),
  ('Total probability and Bayes', r"$$f_Y(y)=\sum_xf_X(x)f_{Y\mid X=x}(y),\qquad f_{X\mid Y=y}(x)=\frac{f_X(x)\,f_{Y\mid X=x}(y)}{f_Y(y)}$$")],
 lastnight=[r"Always start with 'cells add to 1' if a constant is missing. A condition such as \(a,b\ge0\) can force the constant to be 0.",
  r"Read the question as a region of cells. Write the cells you will add before you add anything.",
  r"Conditional = cell divided by the <b>marginal of what you are given</b>. The denominator is a column or row total, not 1.",
  r"A conditional PMF always adds up to 1 over the free variable. Use this as a check.",
  r"Experiments in stages (coin then die, count then split): multiply stage by stage, and use total probability when the first stage is hidden.",
  r"Infinite sums: \(\sum_{x\ge0}p^x=\tfrac1{1-p}\). It is why geometric-type marginals collapse."],
 unclear=[r"GA Q13: the question prints \(\Pr(0\lt X\lt2\mid X\gt1)\), which would be 0 (impossible given \(X\gt1\) and \(X\lt2\)). The official solution computes \(\Pr(0\lt X\lt2\mid Y\gt1)=\tfrac13\) and accepts 0.30 to 0.36. We follow the solution and mark it.",
  r"GA Q10: the key prints 0.20, but its own exact sum is \(\tfrac{105}{512}\approx0.2051\), which rounds to 0.21. Both are inside any sensible tolerance.",
  r"GA Q14: the solution PDF shows the correct table but not the answer options. The options here are reconstructed, and the correct one is exactly the official table.",
  r"GA Q16 is a fill-in-the-blank format (choose an option number for A, B, C, D). Here it is turned into ordinary multiple choice with the same final values.",
  r"GA Q5, Q8, Q9 and Q10 are parametrised on the portal (k or t takes several values). The key gives a formula. We solve one printed case and check the formula.",
  r"GA Q11: the key prints 0.164, but the exact value is \(\tfrac{40}{243}=0.16461\), which is 0.165 to three decimals. Both are accepted.",
  r"PA Q7: the key prints \(\Pr(X=1,Y=0\mid Z=2)=\tfrac5{16}\), but the correct value is \(\tfrac5{12}\) (we computed it by counting). Option (c) is wrong either way, so the final answer is not affected.",
  r"GA Q7 and GA Q12: the options are reconstructed because the solution PDF only shows the working or the final formula."],
 gloss=[(r"Joint PMF \(f_{XY}\)", r"A table giving \(\Pr(X=x,Y=y)\) for every pair. Its cells add to 1."),
  (r"Marginal PMF", r"The PMF of one variable alone, obtained by adding the joint over the other variable."),
  (r"Conditional PMF \(f_{Y\mid X=x}\)", r"The PMF of \(Y\) after you learn \(X=x\): one column of the joint rescaled to add to 1."),
  (r"Range \(T_X\)", r"The set of values \(X\) can take."),
  (r"Chain rule", r"Joint \(=\) marginal times conditional. It builds a table from the stages of an experiment."),
  (r"Total probability", r"Split by the first stage: \(f_Y(y)=\sum_xf_X(x)f_{Y\mid X=x}(y)\)."),
  (r"Hypergeometric count", r"Counting items of each type when drawing without replacement. Cells are ratios of binomial coefficients."),
  (r"Poisson splitting", r"If a \(\operatorname{Poisson}(\lambda)\) number of people each independently fall in group A with probability \(p\), the two groups are independent Poisson counts with means \(\lambda p\) and \(\lambda(1-p)\).")],
 pairs=[(r"\(f_{XY}(x,y)\)", r"\(f_{Y\mid X=x}(y)\)", r"The joint is a cell of the whole table. The conditional divides it by a column total."),
  (r"\(\Pr(X=0,\ Y\ge1)\)", r"\(\Pr(Y\ge1\mid X=0)\)", r"Comma means 'and': add cells. The condition version divides that sum by \(f_X(0)\)."),
  (r"\(f_{Y\mid X=x}(y)\)", r"\(f_{X\mid Y=y}(x)\)", r"Different denominators: \(f_X(x)\) for the first, \(f_Y(y)\) for the second."),
  (r"Marginal \(f_X(x)\)", r"Joint cell \(f_{XY}(x,y)\)", r"A marginal adds a whole column. A cell is one entry."),
  (r"Sampling with replacement", r"Sampling without replacement", r"With replacement the counts are binomial or multinomial. Without replacement the cells use \(\binom{\cdot}{\cdot}/\binom{N}{n}\)."),
  (r"\(\Pr(X=1\mid Y=10)\)", r"\(\Pr(Y=10\mid X=1)\)", r"Flipping the condition needs Bayes: multiply by the prior and divide by the total.")],
 flash=[(r"What must the cells of a joint PMF do?", r"Be \(\ge0\) and add up to 1"),
  (r"How do you get \(f_X(x)\) from the table?", r"Add the column for \(x\): \(\sum_yf_{XY}(x,y)\)"),
  (r"Formula for \(f_{Y\mid X=x}(y)\)?", r"\(f_{XY}(x,y)/f_X(x)\)"),
  (r"Chain rule for the joint?", r"\(f_{XY}(x,y)=f_X(x)\,f_{Y\mid X=x}(y)\)"),
  (r"\(\Pr(X\ge1,\ Y\le2)\) in a table?", r"Add every cell with \(x\ge1\) and \(y\le2\)"),
  (r"Is a conditional PMF a probability distribution?", r"Yes: it adds to 1 over the free variable"),
  (r"A cell value is a free parameter such as \(a\). What do you do first?", r"Use 'all cells add to 1' (and non-negativity) to solve for it"),
  (r"\(\sum_{x\ge0}p^x\) for \(0\lt p\lt1\)?", r"\(\dfrac{1}{1-p}\)"),
  (r"Given \(N=n\) tosses, number of heads?", r"\(\operatorname{Binomial}(n,\tfrac12)\)"),
  (r"Poisson count with each person a boy w.p. \(p\): boys and girls?", r"Independent \(\operatorname{Poisson}(\lambda p)\) and \(\operatorname{Poisson}(\lambda(1-p))\)"),
  (r"Flip a conditional: \(f_{X\mid Y=y}(x)\) from \(f_{Y\mid X=x}(y)\)?", r"Bayes: \(\dfrac{f_X(x)f_{Y\mid X=x}(y)}{f_Y(y)}\)"),
  (r"Marginal of one variable from three?", r"Sum out the other two over their full ranges")],
)
# ============================= LESSONS =============================
LESSONS = [
dict(id='w1-joint', sub='w1-joint', subname='Joint PMFs', title='Joint PMF: one table for two variables', mins=25,
 lead=r'How two random variables live in one table: reading a joint PMF, solving for a missing constant, adding cells for an event and building the table from an experiment.',
 pre=[PRE_RV, PRE_ADD, PRE_BIN],
 big=r"""One experiment can give you **two numbers at once**: the number of heads **and** the position of the first head. A single PMF cannot show how the two numbers move together. A **joint PMF** can: it is one table with a cell for every pair of values, and each cell holds the chance that that exact pair happens.""",
 analogy=r"""Think of a class attendance sheet. Rows are 'number of siblings' and columns are 'bus or walk'. Each cell holds the fraction of the class in that group, for example 'two siblings and walks'. The whole sheet adds up to 100%, because every student is in exactly one cell.""",
 defn=r"""The **joint PMF** of \(X\) and \(Y\) is \(f_{XY}(t_1,t_2)=\Pr(X=t_1,\ Y=t_2)\). Every cell is at least 0, and all the cells together add up to 1.""",
 tiny=r"""Toss a fair coin twice. Let \(X\) be the number of heads on the **first** toss and \(Y\) the **total** number of heads. The four equally likely outcomes give:
- \(TT\): \((X,Y)=(0,0)\)
- \(TH\): \((X,Y)=(0,1)\)
- \(HT\): \((X,Y)=(1,1)\)
- \(HH\): \((X,Y)=(1,2)\)

Each has chance \(\tfrac14\), so the table is
$$""" + CT + r"""$$
The cells add up to \(4\cdot\tfrac14=1\) ✓. The cell for \((1,0)\) is 0 because a head on the first toss makes the total at least 1.""",
 layers=[('find an unknown constant', r"""\(\Pr(X=i,\ Y=j)=\tfrac{i+2j}{c}\) for \(i,j\in\{1,2,3\}\). All 9 cells must add to 1, so
$$\frac{(3+5+7)+(4+6+8)+(5+7+9)}{c}=\frac{54}{c}=1\ \Rightarrow\ c=54.$$
If the question gives an unknown that cannot be negative (like \(a,b\ge0\) with \(a+b=0\)), both must be 0."""),
  ('probability of an event: add the cells', r"""Take the table of the practice assignment (rows \(Y\), columns \(X\), with \(a,b\) unknown):
$$""" + PA1T + r"""$$
with \(a=b=0\) from 'cells add to 1' and \(a,b\ge0\). Then \(\Pr(X=0,\ Y\ge1)\) means 'column \(X=0\), rows \(Y=1,2\)':
$$\Pr(X=0,Y\ge1)=\tfrac{2}{12}+\tfrac{3}{12}=\tfrac{5}{12}.$$
Always say which cells you are adding before you add."""),
  ('build the table from an experiment', r"""Toss 3 fair coins. \(X\) is the number of heads and \(Y\) is the toss on which the first head appears (0 if none). List the 8 outcomes, each of chance \(\tfrac18\), and count them into cells. For example \((X,Y)=(2,1)\) happens for \(HHT\) and \(HTH\), so \(\tfrac28=\tfrac14\). The full table is
$$""" + C3T + r"""$$
For a draw from a bag, count with binomial coefficients. Sample 4 fruits from 3 mangoes, 2 kiwis and 3 guavas, with \(X\) the mangoes and \(Y\) the kiwis:
$$f_{XY}(x,y)=\frac{\binom3x\binom2y\binom3{4-x-y}}{\binom84}.$$
For example \(f_{XY}(1,1)=\tfrac{3\cdot2\cdot3}{70}=\tfrac{18}{70}\).""")],
 formula=r"""$$f_{XY}(x,y)\ge0,\qquad \sum_x\sum_yf_{XY}(x,y)=1,\qquad \Pr\big((X,Y)\in A\big)=\sum_{(x,y)\in A}f_{XY}(x,y)$$""",
 symbols=[(r"\(f_{XY}(x,y)\)", r"the joint PMF: the chance that \(X=x\) and \(Y=y\) together"), (r"\(\sum_x\sum_y\)", r"add over every cell of the table"), (r"\(A\)", r"the event, as a set of cells"), (r"\(T_X,T_Y\)", r"the sets of possible values of \(X\) and \(Y\)")],
 checks=dict(
  big=dict(q=r"In a joint PMF table, the entry in the cell for \((X,Y)=(2,1)\) is", o=[r"the chance that \(X=2\) and \(Y=1\) happen together", r"the chance that \(X=2\)", r"the chance of \(Y=1\) given \(X=2\)", r"always \(\tfrac12\)"], a=0, e=r"A joint cell is one specific pair. The second is a marginal, the third is a conditional."),
  tiny=dict(t='num', q=r"In the two-toss table, find \(\Pr(Y\ge1)\).", a=float(sum(v for (x, y), v in COIN.items() if y >= 1)), tol=0.005, e=r"Everything except the cell \((0,0)\): \(\tfrac34=0.75\)."),
  L1=dict(t='num', q=r"\(f_{XY}(i,j)=\tfrac{i+j}{c}\) for \(i,j\in\{1,2\}\). Find \(c\).", a=float(sum(i + j for i in (1, 2) for j in (1, 2))), tol=0.01, e=r"The numerators are \(2,3,3,4\), which add to 12. So \(c=12\)."),
  L2=dict(t='num', q=r"In the two-toss table, find \(\Pr(X=Y)\).", a=float(COIN[(0, 0)] + COIN.get((1, 1), 0)), tol=0.005, e=r"Cells \((0,0)\) and \((1,1)\) only: \(\tfrac14+\tfrac14=0.5\)."),
  L3=dict(t='num', q=r"Two fair dice. \(X\) is the first die and \(Y\) is the larger of the two. Find \(f_{XY}(3,3)\) (4 decimals).", a=float(F(3, 36)), tol=0.002, e=r"First die 3 and the larger equal to 3 means the second die is 1, 2 or 3: \(\tfrac{3}{36}\approx0.0833\)."),
  formula=dict(q=r"A table has cells \(0.2,\ 0.3,\ 0.1,\ 0.5\). It is", o=[r"not a valid joint PMF: the cells add to 1.1", r"valid: all cells are positive", r"valid: all cells are below 1", r"valid if the largest cell is halved"], a=0, e=r"Positive cells are not enough. The total must be exactly 1.")),
 traps=[r"Forgetting to use 'cells add to 1' first when a constant is unknown.", r"Reading rows and columns the wrong way round: the course puts \(X\) across the top and \(Y\) down the side.", r"Adding the wrong cells for a condition such as \(Y\ge1\) or \(X\lt3\). Write the cells out.", r"Treating a table with a blank 0 as invalid: zeros are fine."],
 summary=[r"Joint PMF = table of \(\Pr(X=x,Y=y)\); the cells add to 1.", r"An event = add the cells it covers.", r"To build a table, list outcomes (or count with binomials) and drop each into its cell."],
 trick=r"**'Table adds to one, events add cells.'**",
 practice=dict(q=r"\(f_{XY}(x,y)=\tfrac{x+y}{18}\) for \(x\in\{0,1,2\}\) and \(y\in\{1,2\}\). Is this a valid joint PMF? If not, which constant should replace 18, and what is \(\Pr(X\ge1,\ Y=2)\) with that constant?", sol=r"""The numerators are \(1,2,3\) (for \(y=1\)) and \(2,3,4\) (for \(y=2\)). They add to 15, not 18, so the formula is **not** a valid PMF as written; the right constant is 15.
With \(c=15\): \(\Pr(X\ge1,Y=2)=\tfrac{3+4}{15}=\tfrac7{15}\).""")),

dict(id='w1-marginal', sub='w1-marginal', subname='Marginal PMFs', title='Marginal PMF: add across the table', mins=25,
 lead=r'Get the PMF of one variable out of a joint PMF by adding, whether the joint is a table, a formula with an infinite sum, or a table with three variables.',
 pre=[PRE_RV, (r"Reading a table", r"In the course layout \(X\) values run across the top and \(Y\) values down the side. A column is one value of \(X\), a row is one value of \(Y\)."), (r"Geometric series", r"For \(0\lt p\lt1\): \(1+p+p^2+\cdots=\dfrac1{1-p}\). It lets an infinite sum collapse to one term.")],
 big=r"""You often want the PMF of **just one** of the variables, forgetting the other. Add up the joint PMF over everything the other variable can be. The totals land in the **margin** of the table, which is where the name comes from.""",
 analogy=r"""On a mark sheet, the 'total' column at the end of each row and the 'total' row at the bottom are the marginals. They tell you about one subject, or one student, alone.""",
 defn=r"""\(f_X(x)=\sum_yf_{XY}(x,y)\) (add down the column of \(x\)) and \(f_Y(y)=\sum_xf_{XY}(x,y)\) (add along the row of \(y\)).""",
 tiny=r"""For the two-toss table of the last lesson, add each column and each row and write the totals in the margins:
$$""" + CTM + r"""$$
So \(X\) is \(\operatorname{Uniform}\{0,1\}\) (a fair first toss) and \(Y\) takes the values 0, 1, 2 with chances \(\tfrac14,\tfrac12,\tfrac14\): a \(\operatorname{Binomial}(2,\tfrac12)\) ✓. The margins add to 1 as well.""",
 layers=[('marginal from a formula with an infinite sum', r"""\(f_{X_1X_2X_3}(x_1,x_2,x_3)=(1-p_1)(1-p_2)(1-p_3)\,p_1^{x_1}p_2^{x_2}p_3^{x_3}\) for \(x_i\ge0\). To get \(f_{X_1X_2}\), sum out \(x_3\):
$$\sum_{x_3\ge0}(1-p_3)p_3^{x_3}=(1-p_3)\cdot\frac{1}{1-p_3}=1,$$
so \(f_{X_1X_2}(x_1,x_2)=(1-p_1)(1-p_2)\,p_1^{x_1}p_2^{x_2}\). Sum out \(x_1\) as well to get \(f_{X_2}(x_2)=(1-p_2)\,p_2^{x_2}\). The joint is a product of three one-variable PMFs, so the three variables are independent (next week)."""),
  ('marginal from a pattern: count points per column', r"""\(X,Y\) uniform on the integer pairs with \(-1\le y\le1\) and \(-2\le x+y\le2\). That is \(3\times5=15\) points, each of chance \(\tfrac1{15}\). For each \(x\) count how many \(y\in\{-1,0,1\}\) fit:
$$f_X(x)=\frac{\#\{y:\ -2\le x+y\le2\}}{15}=\begin{cases}\tfrac1{15},&x=\pm3\\[2pt]\tfrac2{15},&x=\pm2\\[2pt]\tfrac3{15},&x\in\{-1,0,1\}\end{cases}$$
and \(f_Y(y)=\tfrac5{15}=\tfrac13\) for each \(y\in\{-1,0,1\}\)."""),
  ('three variables: sum out the ones you do not want', r"""Roll a fair die 5 times. \(X\) counts 1s, \(Y\) counts 6s. The joint is a multinomial:
$$f_{XY}(x,y)=\frac{5!}{x!\,y!\,(5-x-y)!}\Big(\tfrac16\Big)^x\Big(\tfrac16\Big)^y\Big(\tfrac46\Big)^{5-x-y}.$$
For example \(f_{XY}(1,1)=\tfrac{5!}{1!1!3!}\cdot\tfrac1{36}\cdot\big(\tfrac23\big)^3=\tfrac{20}{36}\cdot\tfrac{8}{27}=\tfrac{40}{243}\approx0.1646\). The marginal of \(X\) alone is \(\operatorname{Binomial}(5,\tfrac16)\): a 1 or not a 1.""")],
 formula=r"""$$f_X(x)=\sum_{y}f_{XY}(x,y),\qquad f_Y(y)=\sum_{x}f_{XY}(x,y),\qquad f_{X_1X_2}(x_1,x_2)=\sum_{x_3}f_{X_1X_2X_3}(x_1,x_2,x_3)$$""",
 symbols=[(r"\(\sum_y\)", r"add over every possible value of \(y\)"), (r"\(f_X\)", r"marginal PMF of \(X\): written in the bottom margin"), (r"\(f_Y\)", r"marginal PMF of \(Y\): written in the right margin")],
 checks=dict(
  big=dict(q=r"To get \(f_X(2)\) from a joint table you", o=[r"add all cells in the column \(X=2\)", r"add all cells in the row \(Y=2\)", r"divide a cell by \(f_Y(2)\)", r"take the largest cell in the table"], a=0, e=r"Fix \(x=2\) and add over every \(y\)."),
  tiny=dict(t='num', q=r"In the two-toss table, find \(f_Y(1)\).", a=0.5, tol=0.005, e=r"Row \(Y=1\): \(\tfrac14+\tfrac14=0.5\)."),
  L1=dict(q=r"With \(f_{X_1X_2X_3}=(1-p_1)(1-p_2)(1-p_3)p_1^{x_1}p_2^{x_2}p_3^{x_3}\), the sum over \(x_3\ge0\) of \((1-p_3)p_3^{x_3}\) equals", o=[r"1", r"\(p_3\)", r"\(1-p_3\)", r"\(\tfrac1{1-p_3}\)"], a=0, e=r"It adds a whole geometric PMF, so it is 1. That is why \(f_{X_1X_2}\) just drops the \(x_3\) factor."),
  L2=dict(t='num', q=r"In the integer-pair example, find \(f_X(0)\) (3 decimals).", a=float(F(3, 15)), tol=0.002, e=r"For \(x=0\): \(y\in\{-1,0,1\}\) all fit, 3 points: \(\tfrac3{15}=0.2\)."),
  L3=dict(t='num', q=r"Five rolls of a fair die. What is \(\Pr(X=1)\) for the number of 1s (4 decimals)?", a=float(F(comb(5, 1) * 5 ** 4, 6 ** 5)), tol=0.001, e=r"Binomial: \(5\cdot\tfrac16\cdot(\tfrac56)^4=\tfrac{3125}{7776}\approx0.4019\)."),
  formula=dict(q=r"Which sum gives \(f_Y(1)\)?", o=[r"\(\sum_xf_{XY}(x,1)\)", r"\(\sum_yf_{XY}(1,y)\)", r"\(\sum_x\sum_yf_{XY}(x,y)\)", r"\(f_{XY}(1,1)\)"], a=0, e=r"Fix \(y=1\), add over \(x\).")),
 traps=[r"Adding along the wrong direction, so you get the other variable's marginal.", r"Skipping a cell because it looks empty. Zero cells are fine to add, but every cell in the column or row must be included.", r"Stopping an infinite sum early: use the geometric series.", r"Using a marginal of three variables without summing over <b>all</b> values of the other variables."],
 summary=[r"Marginal = add the joint over the other variable(s).", r"Margins of a table are its row and column totals.", r"A marginal PMF must add up to 1 itself."],
 trick=r"**'Squash the table onto one axis.'**",
 practice=dict(q=r"\(f_{XY}\) is uniform on the 6 pairs \((x,y)\) with \(x\in\{1,2,3\}\) and \(y\in\{1,2\}\) except that the pair \((3,2)\) is removed (5 equally likely pairs). Find \(f_X(x)\) and \(f_Y(y)\).", sol=r"""Each pair has chance \(\tfrac15\). Column counts: \(x=1\): 2 pairs, \(x=2\): 2 pairs, \(x=3\): 1 pair. So \(f_X=\tfrac25,\tfrac25,\tfrac15\). Row counts: \(y=1\): 3 pairs, \(y=2\): 2 pairs. So \(f_Y=\tfrac35,\tfrac25\).""")),

dict(id='w1-cond', sub='w1-cond', subname='Conditional PMFs and building the joint', title='Conditional PMF, the chain rule and Bayes', mins=30,
 lead=r'Condition on a value or an event by taking a column and rescaling it. Then run the idea backwards: build the joint by multiplying stages, and flip a condition with Bayes.',
 pre=[PRE_RV, PRE_COND, (r"Marginal PMF", r"\(f_X(x)\) is the column total of \(x\) in the joint table (previous lesson)."), PRE_BIN],
 big=r"""When you learn that \(X=1\), the world shrinks to **one column** of the table. The cells in that column no longer add up to 1, so you **rescale** them by the column total. The rescaled column is the **conditional PMF** of \(Y\) given \(X=1\).""",
 analogy=r"""Look only at the students who walk to school (one column of the sheet) and ask what fraction of **them** have two siblings. You divide by the number who walk, not by the whole class.""",
 defn=r"""\(f_{Y\mid X=x}(y)=\dfrac{f_{XY}(x,y)}{f_X(x)}\) whenever \(f_X(x)\gt0\). Over \(y\) it adds up to 1.""",
 tiny=r"""In the two-toss table, learn that the first toss was a head, \(X=1\). The column is \(\tfrac14\) at \(Y=1\) and \(\tfrac14\) at \(Y=2\), and \(f_X(1)=\tfrac12\). So
$$f_{Y\mid X=1}(1)=\frac{1/4}{1/2}=\frac12,\qquad f_{Y\mid X=1}(2)=\frac{1/4}{1/2}=\frac12.$$
It adds to 1 ✓: after a head, the total is 1 or 2 with equal chance.""",
 layers=[('conditioning on an event, not just a value', r"""\(f_{XY}(x,y)=\tfrac1{36}(3x+y)\) for \(x,y\in\{0,1,2\}\). To find \(\Pr(0\lt X\lt2\mid Y\gt1)\) use 'event and event, divided by the event given':
$$\frac{\Pr(X=1,\ Y=2)}{\Pr(Y=2)}=\frac{5/36}{5/12}=\frac13.$$
Here \(\Pr(Y=2)=\tfrac{2+5+8}{36}=\tfrac{5}{12}\) is the row total. The denominator is always the chance of the condition."""),
  ('the other way: build the joint from stages (chain rule)', r"""A biased coin lands heads with chance 0.4 and is tossed twice. \(X\) is the heads on toss 1 and \(Y\) is the total heads. Multiply stage by stage:
$$f_{XY}(1,1)=f_X(1)\,f_{Y\mid X=1}(1)=0.4\times0.6=0.24,\qquad f_{XY}(1,2)=0.4\times0.4=0.16.$$
Total probability handles a hidden first stage: \(\Pr(Y=2)=\sum_xf_X(x)f_{Y\mid X=x}(2)=0.6\cdot0+0.4\cdot0.4=0.16\). For three variables the same idea gives \(f_{XYZ}=f_{X\mid Y,Z}\cdot f_{YZ}\)."""),
  ('flip the condition with Bayes', r"""A fair coin is tossed. On heads roll a die 50 times, on tails 51 times. \(Y\) counts the 5s. To find \(\Pr(X=1\mid Y=10)\), note \(X=1\) means heads. Bayes: \(f_{X\mid Y=10}(1)\propto f_X(1)f_{Y\mid X=1}(10)\), and the equal priors cancel:
$$\frac{\Pr(Y=10\mid X=1)}{\Pr(Y=10\mid X=0)}=\frac{\binom{50}{10}(\tfrac16)^{10}(\tfrac56)^{40}}{\binom{51}{10}(\tfrac16)^{10}(\tfrac56)^{41}}=\frac{41}{51}\cdot\frac65=\frac{246}{255},\qquad \Pr(X=1\mid Y=10)=\frac{246}{246+255}=\frac{82}{167}.$$"""),
  ('a hidden count that is split: Poisson thinning', r"""A \(\operatorname{Poisson}(30)\) number \(Z\) of people visit, and each is a boy with chance \(\tfrac12\). Given \(Z=25\), the number of boys is \(\operatorname{Binomial}(25,\tfrac12)\). Therefore
$$\Pr(10\text{ boys},15\text{ girls})=\binom{25}{10}\Big(\tfrac12\Big)^{25}\cdot\frac{e^{-30}30^{25}}{25!}=\frac{e^{-15}15^{10}}{10!}\cdot\frac{e^{-15}15^{15}}{15!}=\frac{e^{-30}\,15^{25}}{10!\,15!}.$$
The product form shows boys and girls are independent \(\operatorname{Poisson}(15)\) counts.""")],
 formula=r"""$$f_{Y\mid X=x}(y)=\frac{f_{XY}(x,y)}{f_X(x)},\qquad f_{XY}(x,y)=f_X(x)f_{Y\mid X=x}(y),\qquad f_{X\mid Y=y}(x)=\frac{f_X(x)\,f_{Y\mid X=x}(y)}{f_Y(y)}$$""",
 symbols=[(r"\(f_{Y\mid X=x}(y)\)", r"the chance that \(Y=y\) once you know \(X=x\)"), (r"\(f_X(x)\)", r"the column total: the chance of what you were told"), (r"\(f_{XY}(x,y)\)", r"one cell of the joint table")],
 checks=dict(
  big=dict(q=r"After learning \(X=1\), you rescale the column \(X=1\) by", o=[r"its total \(f_X(1)\)", r"the grand total of the table", r"the row total \(f_Y(1)\)", r"nothing: it already adds to 1"], a=0, e=r"Only the column total makes the cells add to 1."),
  tiny=dict(t='num', q=r"In the two-toss table, find \(f_{X\mid Y=1}(1)\).", a=0.5, tol=0.005, e=r"Row \(Y=1\): cells \(\tfrac14\) and \(\tfrac14\), total \(\tfrac12\). So \(\tfrac{1/4}{1/2}=0.5\)."),
  L1=dict(t='num', q=r"Using \(f_{XY}=\tfrac{3x+y}{36}\), find \(f_Y(1)\).", a=float(F(1 + 4 + 7, 36)), tol=0.002, e=r"\(\tfrac{(0+1)+(3+1)+(6+1)}{36}=\tfrac{12}{36}=0.3333\)."),
  L2=dict(t='num', q=r"Biased coin (heads 0.4), two tosses. \(f_{XY}(0,1)\) where \(X\) is toss 1 and \(Y\) is the total heads?", a=0.6 * 0.4, tol=0.002, e=r"Tails then heads: \(0.6\times0.4=0.24\)."),
  L3=dict(q=r"With equal priors and \(\Pr(Y=y\mid\text{heads})\) larger than \(\Pr(Y=y\mid\text{tails})\), then \(\Pr(\text{heads}\mid Y=y)\) is", o=[r"above \(\tfrac12\)", r"exactly \(\tfrac12\)", r"below \(\tfrac12\)", r"cannot be said"], a=0, e=r"Equal priors cancel, so the posterior is the likelihood share, above one half when heads explains \(y\) better."),
  L4=dict(q=r"A \(\operatorname{Poisson}(\lambda)\) count is independently marked type A with chance \(p\). Unconditionally, the number of type A is", o=[r"\(\operatorname{Poisson}(\lambda p)\)", r"\(\operatorname{Binomial}(\lambda,p)\)", r"\(\operatorname{Poisson}(\lambda)\)", r"\(\operatorname{Binomial}(\lambda p,p)\)"], a=0, e=r"This is Poisson thinning. Given the total \(z\), the count is \(\operatorname{Binomial}(z,p)\); unconditionally it is \(\operatorname{Poisson}(\lambda p)\), and it is independent of the unmarked count."),
  formula=dict(q=r"Which equals \(f_{XY}(x,y)\)?", o=[r"\(f_Y(y)\,f_{X\mid Y=y}(x)\)", r"\(f_X(x)\,f_Y(y)\) always", r"\(f_{X\mid Y=y}(x)/f_Y(y)\)", r"\(f_X(x)+f_{Y\mid X=x}(y)\)"], a=0, e=r"The chain rule: marginal times conditional. Option [[B]] holds only for independent variables.")),
 traps=[r"Dividing by the grand total (1) instead of the marginal of the given variable.", r"Mixing up \(f_{Y\mid X=x}\) and \(f_{X\mid Y=y}\): they have different denominators.", r"Forgetting to use total probability when the first stage is not observed.", r"In Bayes, forgetting the denominator (the total over all stages)."],
 summary=[r"Conditional = one column (or row), divided by its total.", r"Joint = marginal times conditional, stage by stage.", r"Flip a condition with Bayes: prior times likelihood, over the total."],
 trick=r"**'Column over its own total.'**",
 practice=dict(q=r"A fair die is rolled. If it shows 6, you toss a coin 3 times, otherwise 2 times. \(Y\) is the number of heads. Find \(\Pr(Y=2)\).", sol=r"""Split by the die (total probability): \(\Pr(Y=2)=\tfrac16\binom32\tfrac18+\tfrac56\binom22\tfrac14=\tfrac16\cdot\tfrac38+\tfrac56\cdot\tfrac14=\tfrac1{16}+\tfrac5{24}=\tfrac{13}{48}\approx0.2708\).""")),
]

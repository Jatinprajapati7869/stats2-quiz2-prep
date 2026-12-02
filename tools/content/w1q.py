from fractions import Fraction as F
import itertools, math
import sympy as sp
from w1tab import *
from w1q_th import *
QUESTIONS = []
def Q(**k): QUESTIONS.append(k)
def T(d, xs, ys, **kw): return '\n\n$$' + tab(d, xs, ys, **kw) + '$$'
def chk(c, msg=''): assert c, msg
# ---------------- Practice assignment, week 1 ----------------
PA1 = {(0, 0): F(1, 12), (1, 0): F(3, 12), (2, 0): 'a', (0, 1): F(2, 12), (1, 1): 'b', (2, 1): F(1, 12), (0, 2): F(3, 12), (1, 2): F(1, 12), (2, 2): F(1, 12)}
PN = dict(PA1); PN[(2, 0)] = F(0); PN[(1, 1)] = F(0)
chk(total(PN) == 1)
PA1Q = r"Let \(X\) and \(Y\) have the joint distribution below, where \(a\) and \(b\) are two unknown values." + T(PA1, [0, 1, 2], [0, 1, 2])
Q(src='PA', n='1(i)', lesson='w1-joint', q=PA1Q + "\n\n" + r"Find \(\Pr(Y=1)\).", o=[I_(tx(F(4, 12))), I_(tx(F(3, 12))), I_(tx(F(5, 12))), I_(tx(F(1, 12)))], a=1,
 c=r"Use 'cells add to 1' to settle \(a,b\), then add a row.", th=TH_JOINT + " " + TH_MARG, h=r"The nine cells must add to 1. What does that say about \(a+b\)?",
 s=[(r"The known cells add to \(\tfrac{1+3+2+1+3+1+1}{12}=\tfrac{12}{12}\), so \(a+b=0\).", r"All cells add to 1."),
    (r"\(a,b\ge0\) and \(a+b=0\), so \(a=b=0\).", r"A probability cannot be negative."),
    (r"\(\Pr(Y=1)=\tfrac2{12}+b+\tfrac1{12}=\tfrac3{12}\).", r"Add the row \(Y=1\).")],
 w=r"\(\tfrac{3}{12}\): the row \(Y=1\) holds \(\tfrac2{12},\,0,\,\tfrac1{12}\).",
 x=[r"Would need \(b=\tfrac1{12}\), but \(b=0\).", None, r"That is the answer to part (iii), \(\Pr(X=0,Y\ge1)\).", r"Only one cell of the row (the \(X=2\) cell)."],
 tr=r"Leaving \(b\) in the answer, or guessing it. The constraint \(a+b=0\) with non-negativity pins it down.",
 v=[(r"\(\Pr(X=1)\)", r"Column \(X=1\): \(\tfrac3{12}+0+\tfrac1{12}=\tfrac{4}{12}=\tfrac13\)."), (r"\(\Pr(Y\ge1)\)", r"Rows \(Y=1,2\): \(\tfrac3{12}+\tfrac5{12}=\tfrac8{12}=\tfrac23\)."), (r"Suppose the known cells added to \(\tfrac{11}{12}\) instead", r"Then \(a+b=\tfrac1{12}\) and \(\Pr(Y=1)\) would depend on how it splits between \(a\) and \(b\): not enough information.")],
 p=dict(t='num', q=r"\(f_{XY}(x,y)\propto xy\) for \(x,y\in\{1,2\}\). Find \(\Pr(Y=2)\) (4 decimals).", a=round(float(F(2 + 4, 9)), 4), tol=0.001, e=r"Cells \(1,2,2,4\) add to 9, so the cells are \(\tfrac19,\tfrac29,\tfrac29,\tfrac49\). Row \(Y=2\): \(\tfrac{2+4}{9}=0.6667\)."),
 r=[r"Cells add to 1.", r"Non-negative unknowns can be forced to 0.", r"A row total is a marginal."], k=r"**'Add to one, then add a row.'**")
Q(src='PA', n='1(ii)', lesson='w1-cond', q=PA1Q + "\n\n" + r"Find \(\Pr(Y=1\mid X=2)\).", o=[I_(tx(F(1, 12))), I_(tx(F(1, 4))), I_(tx(F(1, 3))), I_(tx(F(1, 2)))], a=3,
 c=r"A conditional probability from one column of the table.", th=TH_COND, h=r"Which column do you keep? What is its total?",
 s=[(r"As before \(a=b=0\).", r"From part (i)."), (r"Column \(X=2\): \(a,\ \tfrac1{12},\ \tfrac1{12}\), which is \(0,\tfrac1{12},\tfrac1{12}\). So \(f_X(2)=\tfrac2{12}\).", r"Marginal of the given variable."), (r"\(\Pr(Y=1\mid X=2)=\dfrac{1/12}{2/12}=\tfrac12\).", r"Cell over column total.")],
 w=r"\(\tfrac12\).", x=[r"This is the cell itself, not divided by the column total.", r"\(\tfrac14=\tfrac3{12}\) is the value of an unrelated cell, not a ratio.", r"This divides by \(\tfrac3{12}\), the row total of \(Y=1\), instead of the column total of \(X=2\).", None],
 tr=r"Dividing by 1 instead of the column total \(f_X(2)\).",
 v=[(r"\(\Pr(Y=2\mid X=2)\)", r"\(\tfrac{1/12}{2/12}=\tfrac12\). Together with \(\Pr(Y=1\mid X=2)\) it adds to 1 (and \(\Pr(Y=0\mid X=2)=0\))."), (r"\(\Pr(X=0\mid Y=1)\)", r"Row \(Y=1\): total \(\tfrac3{12}\). So \(\tfrac{2/12}{3/12}=\tfrac23\)."), (r"\(\Pr(X=2\mid Y=0)\)", r"Row \(Y=0\): total \(\tfrac4{12}\). The cell is \(a=0\), so 0.")],
 p=dict(t='num', q=r"Using the same table, find \(\Pr(X=1\mid Y=2)\) (4 decimals).", a=round(float(F(1, 12) / F(5, 12)), 4), tol=0.001, e=r"Row \(Y=2\): \(\tfrac3{12},\tfrac1{12},\tfrac1{12}\), total \(\tfrac5{12}\). So \(\tfrac{1/12}{5/12}=0.2\)."),
 r=[r"Pick the column of the given value.", r"Divide the cell by that column's total.", r"The conditional adds to 1."], k=r"**'Column over its own total.'**")
Q(src='PA', n='1(iii)', lesson='w1-joint', q=PA1Q + "\n\n" + r"Find \(\Pr(X=0,\ Y\ge1)\).", o=[I_(tx(F(4, 12))), I_(tx(F(3, 12))), I_(tx(F(5, 12))), I_(tx(F(1, 12)))], a=2,
 c=r"Add the cells of an event.", th=TH_JOINT, h=r"Which cells have \(x=0\) and \(y\ge1\)?",
 s=[(r"The event is column \(X=0\), rows \(Y=1\) and \(Y=2\).", r"A comma means 'and'."), (r"\(\tfrac2{12}+\tfrac3{12}=\tfrac5{12}\).", r"Add the two cells.")],
 w=r"\(\tfrac{5}{12}\).", x=[r"\(\tfrac4{12}\) is the row total of \(Y=0\), which is not in the event.", r"This is \(\Pr(Y=1)\), part (i).", None, r"A single cell, but the event covers two cells."],
 tr=r"Counting the \(Y=0\) cell: \(Y\ge1\) excludes 0.",
 v=[(r"\(\Pr(X=0,\ Y\le1)\)", r"\(\tfrac1{12}+\tfrac2{12}=\tfrac3{12}\)."), (r"\(\Pr(X\ge1,\ Y\ge1)\)", r"\(0+\tfrac1{12}+\tfrac1{12}+\tfrac1{12}=\tfrac3{12}\)."), (r"\(\Pr(X=0\text{ or }Y=0)\)", r"Column \(X=0\) is \(\tfrac6{12}\); row \(Y=0\) is \(\tfrac4{12}\); the shared cell is \(\tfrac1{12}\). So \(\tfrac{6+4-1}{12}=\tfrac9{12}\).")],
 p=dict(t='num', q=r"Same table. Find \(\Pr(X\ge1,\ Y\le1)\) (4 decimals).", a=round(float(F(3 + 0 + 0 + 1, 12)), 4), tol=0.001, e=r"Cells \((1,0)=\tfrac3{12}\), \((2,0)=0\), \((1,1)=0\), \((2,1)=\tfrac1{12}\): \(\tfrac4{12}=0.3333\)."),
 r=[r"Write the cells first.", r"Comma = and.", r"Add."], k=r"**'Name the cells, then add.'**")
chk(PN[(0, 1)] + PN[(0, 2)] == F(5, 12) and PN[(0, 1)] + PN[(1, 1)] + PN[(2, 1)] == F(3, 12))
# ---- Q2: Y = number of 2s in X throws
chk(F(math.comb(2, 2), 36) == F(1, 36) and F(math.comb(4, 2) * 25, 6 ** 4) == F(25, 216) and F(math.comb(6, 5) * 5, 6 ** 6) == F(5, 6 ** 5))
Q(src='PA', n=2, t='msq', lesson='w1-cond', q=r"Let \(X\sim\operatorname{Uniform}(\{1,2,3,4,5,6\})\) and let \(Y\) be the number of times a 2 occurs in \(X\) throws of a fair die. Choose the **incorrect** option(s).",
 o=[r"\(\Pr(Y=2\mid X=2)=\tfrac16\)", r"\(\Pr(Y=2\mid X=4)=\tfrac{5^2}{6^3}\)", r"\(\Pr(Y=5\mid X=6)=\tfrac{5}{6^5}\)", r"\(\Pr(Y=6\mid X=5)=\tfrac{5}{6^6}\)"], a=[0, 3],
 c=r"A conditional PMF when the number of throws is given: binomial.", th=TH_CHAIN, h=r"Given \(X=n\), \(Y\) is \(\operatorname{Binomial}(n,\tfrac16)\). Which options match the binomial formula?",
 s=[(r"Given \(X=n\): \(Y\sim\operatorname{Binomial}(n,\tfrac16)\).", r"Each throw shows a 2 with chance \(\tfrac16\)."), (r"A: \(\binom22(\tfrac16)^2=\tfrac1{36}\), not \(\tfrac16\). Incorrect.", r"Both throws must show a 2."),
    (r"B: \(\binom42\tfrac{1}{36}\cdot\tfrac{25}{36}=\tfrac{150}{1296}=\tfrac{25}{216}=\tfrac{5^2}{6^3}\). Correct. C: \(\binom65\tfrac1{6^5}\cdot\tfrac56=\tfrac{5}{6^5}\). Correct.", r"Plug into the binomial formula."),
    (r"D: five throws cannot show six 2s, so the chance is 0, not \(\tfrac5{6^6}\). Incorrect.", r"\(Y\le X\) always.")],
 w=r"A and D are incorrect.", x=[None, r"This statement is true, so it is not one of the incorrect options.", r"This statement is true, so it is not one of the incorrect options.", None],
 tr=r"The question asks for the **incorrect** options. Solving for the correct ones and ticking them is a classic slip.",
 v=[(r"\(\Pr(Y=0\mid X=3)\)", r"\((\tfrac56)^3=\tfrac{125}{216}\)."), (r"\(\Pr(Y=1)\) with \(X\) uniform", r"Total probability: average the binomial values over \(n=1,\dots,6\)."), (r"\(\Pr(X=4\mid Y=2)\)", r"Bayes: \(\tfrac{\frac16\cdot\binom42\frac{25}{1296}}{\Pr(Y=2)}\). Need the total over all \(n\).")],
 p=dict(t='mcq', q=r"With the same set-up, \(\Pr(Y=3\mid X=3)\) is", o=[r"\(\tfrac1{216}\)", r"\(\tfrac16\)", r"\(\tfrac{1}{36}\)", r"\(\tfrac12\)"], a=0, e=r"All three throws must show a 2: \((\tfrac16)^3=\tfrac1{216}\)."),
 r=[r"Given the count, binomial.", r"\(\Pr(Y\gt X)=0\).", r"Read 'incorrect' carefully."], k=r"**'Count given, binomial; more successes than tries, zero.'**")
# ---- Q3: (i+2j)/c
chk(sum(i + 2 * j for i in (1, 2, 3) for j in (1, 2, 3)) == 54 and F(sum(i + 2 * j for i in (1, 2, 3) for j in (2, 3)), 54) == F(7, 9))
Q(src='PA', n=3, lesson='w1-joint', q=r"Let \(X\) and \(Y\) each have range \(\{1,2,3\}\) with joint PMF \(\Pr(X=i,Y=j)=\tfrac{i+2j}{c}\), where \(c\) is unknown. Find \(\Pr(1\le X\le3,\ 1\lt Y\le3)\).",
 o=[I_(tx(F(5, 9))), I_(tx(F(7, 9))), I_(tx(F(2, 9))), I_(tx(F(4, 9)))], a=1, c=r"Find \(c\) from normalisation, then add six cells.", th=TH_JOINT, h=r"First add all nine numerators. They equal \(c\).",
 s=[(r"The nine numerators are \(3,5,7,4,6,8,5,7,9\). They add to 54, so \(c=54\).", r"The cells must add to 1."), (r"The event is all \(X\) and \(Y\in\{2,3\}\): numerators \(5,7,6,8,7,9\), which add to 42.", r"\(1\lt Y\le3\) means \(Y=2\) or 3."), (r"\(\tfrac{42}{54}=\tfrac79\).", r"Divide by \(c\).")],
 w=r"\(\tfrac79\).", x=[r"\(\tfrac59=\tfrac{30}{54}\): one cell short of the six cells needed.", None, r"\(\tfrac29=\tfrac{12}{54}\) is the single row \(Y=1\).", r"\(\tfrac49=\tfrac{24}{54}\) is a miscount of the six cells."],
 tr=r"Using \(Y\ge1\) (all nine cells, probability 1) or forgetting to include every \(X\).",
 v=[(r"\(\Pr(Y=1)\)", r"\(\tfrac{3+4+5}{54}=\tfrac{12}{54}=\tfrac29\)."), (r"\(\Pr(X=Y)\)", r"\(\tfrac{3+6+9}{54}=\tfrac13\)."), (r"\(\Pr(X+Y\le3)\)", r"Cells \((1,1)\) (3), \((1,2)\) (5), \((2,1)\) (4): \(\tfrac{12}{54}=\tfrac29\).")],
 p=dict(t='num', q=r"Same PMF. Find \(\Pr(X=2)\) (4 decimals).", a=round(float(F(4 + 6 + 8, 54)), 4), tol=0.001, e=r"Column \(X=2\): \(\tfrac{4+6+8}{54}=\tfrac13\approx0.3333\)."),
 r=[r"Sum numerators to get \(c\).", r"List the cells in the event.", r"Divide by \(c\)."], k=r"**'Numerators add to the constant.'**")
# ---- Q4 table
T4 = {(1, 1): 'k', (2, 1): 'k', (3, 1): '2k', (1, 2): '2k', (2, 2): '0', (3, 2): '4k', (1, 3): '3k', (2, 3): 'k', (3, 3): '6k'}
T4Q = r"The joint PMF of \(X\) and \(Y\) is given in the table, and \(Z=X^2Y\)." + T(T4, [1, 2, 3], [1, 2, 3])
kk = F(1, 20); T4n = {(1, 1): kk, (2, 1): kk, (3, 1): 2 * kk, (1, 2): 2 * kk, (2, 2): F(0), (3, 2): 4 * kk, (1, 3): 3 * kk, (2, 3): kk, (3, 3): 6 * kk}
chk(total(T4n) == 1)
rngZ = sorted({x * x * 2 for x in (1, 2, 3) if T4n[(x, 2)] > 0}); chk(rngZ == [2, 18])
chk(T4n[(3, 2)] / (T4n[(1, 2)] + T4n[(3, 2)]) == F(2, 3))
Q(src='PA', n='4(i)', lesson='w1-joint', q=T4Q + "\n\n" + r"Find the range of \(Z\mid Y=2\).", o=[r"\(\{1,4,9\}\)", r"\(\{4,8,18\}\)", r"\(\{1,9\}\)", r"\(\{2,18\}\)", r"\(\{2,8,18\}\)"], a=3,
 c=r"The range of a function of a conditional: only cells with positive probability count.", th=TH_JOINT, h=r"With \(Y=2\) fixed, list the \(x\) values whose cell is not 0.",
 s=[(r"All cells add to \(20k\), so \(k=\tfrac1{20}\).", r"Normalisation (not needed for the range, but good to know)."), (r"Row \(Y=2\): \(X=1\) has \(2k\), \(X=2\) has \(0\), \(X=3\) has \(4k\).", r"Read the row."), (r"Drop \(X=2\): impossible. \(Z=x^2\cdot2\) gives \(1\cdot2=2\) and \(9\cdot2=18\).", r"The range only has values that can happen.")],
 w=r"\(\{2,18\}\).", x=[r"These are values of \(X^2\) alone; the factor \(Y=2\) is missing.", r"\(8\) comes from the zero cell \((2,2)\) and \(4\) is not \(x^2\cdot2\) for any \(x\).", r"Also forgets the factor \(Y=2\).", None, r"Includes 8 from the impossible cell \((2,2)\)."],
 tr=r"Including a value that comes from a cell with probability 0.",
 v=[(r"Range of \(Z\mid Y=3\)", r"All three \(x\) are possible: \(\{3,12,27\}\)."), (r"Range of \(Z\mid Y=1\)", r"All three cells are positive, so \(x^2\cdot1\) gives \(\{1,4,9\}\)."), (r"Range of \(Z\) overall", r"Every cell except \((2,2)\) is possible, so \(Z\in\{1,2,3,4,9,12,18,27\}\). The value 8 would come only from \((2,2)\), which has probability 0.")],
 p=dict(t='mcq', q=r"In the same table, the range of \(X\mid Y=2\) is", o=[r"\(\{1,3\}\)", r"\(\{1,2,3\}\)", r"\(\{2\}\)", r"\(\{2,4\}\)"], a=0, e=r"The cell \((2,2)\) is 0, so \(x=2\) is not possible when \(y=2\)."),
 r=[r"Fix the condition.", r"Drop zero cells.", r"Apply the function."], k=r"**'Zero cell, not in the range.'**")
Q(src='PA', n='4(ii)', lesson='w1-cond', q=T4Q + "\n\n" + r"Find \(\Pr(Z=18\mid Y=2)\).", o=[I_(tx(F(1, 3))), I_(tx(F(2, 3))), I_(tx(F(3, 4))), I_(tx(F(1, 4)))], a=1,
 c=r"A conditional probability within a row, after a transformation.", th=TH_COND, h=r"\(Z=18\) with \(Y=2\) forces \(X=3\).",
 s=[(r"\(Z=18\) and \(Y=2\) means \(x^2\cdot2=18\), so \(X=3\).", r"Invert the function."), (r"\(\Pr(Z=18,Y=2)=\Pr(X=3,Y=2)=4k\) and \(\Pr(Y=2)=2k+0+4k=6k\).", r"Row total is the denominator."), (r"\(\tfrac{4k}{6k}=\tfrac23\).", r"\(k\) cancels, so you never need \(k=\tfrac1{20}\).")],
 w=r"\(\tfrac23\).", x=[r"This is \(\tfrac{2k}{6k}\), the chance of \(Z=2\).", None, r"No cell ratio gives \(\tfrac34\).", r"No cell ratio gives \(\tfrac14\)."],
 tr=r"Dividing by the grand total or forgetting that the zero cell is still part of the row.",
 v=[(r"\(\Pr(Z=2\mid Y=2)\)", r"\(\tfrac{2k}{6k}=\tfrac13\)."), (r"\(\Pr(Z=18\mid Y=3)\)", r"Row \(Y=3\): \(Z=27\) for \(x=3\) so \(Z=18\) is impossible: 0."), (r"\(\Pr(X=3\mid Z=18)\)", r"\(Z=18\) can come from \((3,2)\) only (and \(x^2y=18\) has no other solution here): 1.")],
 p=dict(t='num', q=r"Same table. Find \(\Pr(X=3\mid Y=3)\) (4 decimals).", a=round(float(F(6, 10)), 4), tol=0.001, e=r"Row \(Y=3\): \(3k,k,6k\), total \(10k\). So \(\tfrac{6k}{10k}=0.6\)."),
 r=[r"Translate the event on \(Z\) into cells.", r"Divide by the row total.", r"\(k\) cancels."], k=r"**'Row total in the denominator.'**")
# ---- Q5 fruit sack
FR = {(x, y): (F(math.comb(3, x) * math.comb(2, y) * math.comb(3, 4 - x - y), math.comb(8, 4)) if 0 <= 4 - x - y <= 3 else F(0)) for x in range(4) for y in range(3)}
chk(total(FR) == 1)
def mk(rows):  # rows given as Y=0,1,2 lists of numerators over 70 for X=0..3
    return {(x, y): F(rows[y][x], 70) for y in range(3) for x in range(4)}
OPT5 = [mk([[0, 3, 9, 3], [2, 18, 2, 18], [3, 9, 3, 0]]), mk([[0, 3, 9, 3], [2, 18, 18, 2], [3, 9, 3, 0]]), mk([[0, 3, 9, 3], [2, 18, 18, 2], [9, 3, 3, 0]]), mk([[0, 3, 3, 9], [2, 18, 18, 2], [3, 9, 3, 0]])]
chk([i for i, o in enumerate(OPT5) if o == FR] == [1])
Q(src='PA', n=5, lesson='w1-joint', q=r"From a sack of fruit with 3 mangoes, 2 kiwis and 3 guavas, a random sample of 4 pieces is selected. \(X\) is the number of mangoes and \(Y\) is the number of kiwis in the sample. Find the joint probability distribution of \(X\) and \(Y\) (rows \(Y\), columns \(X\)).",
 o=[I_(tab(o, [0, 1, 2, 3], [0, 1, 2])) for o in OPT5], a=1, c=r"Joint PMF from counting a draw without replacement.", th=TH_JOINT,
 h=r"Use \(f_{XY}(x,y)=\binom3x\binom2y\binom3{4-x-y}\big/\binom84\) and test one or two cells.",
 s=[(r"There are \(\binom84=70\) equally likely samples.", r"Count of all ways to pick 4 fruits."), (r"\(f_{XY}(0,1)=\tfrac{\binom30\binom21\binom33}{70}=\tfrac2{70}\) and \(f_{XY}(1,1)=\tfrac{3\cdot2\cdot3}{70}=\tfrac{18}{70}\).", r"One way to pick each type, multiplied."), (r"\(f_{XY}(2,1)=\tfrac{3\cdot2\cdot3}{70}=\tfrac{18}{70}\) and \(f_{XY}(3,1)=\tfrac{1\cdot2\cdot1}{70}=\tfrac2{70}\).", r"The row \(Y=1\) is \(\tfrac2{70},\tfrac{18}{70},\tfrac{18}{70},\tfrac2{70}\)."), (r"\(f_{XY}(0,0)=0\) because the 4 pieces cannot all be guavas (only 3). Check rows \(Y=0\) and \(Y=2\) the same way and the table adds to 1.", r"Zero cells appear when a count is impossible.")],
 w=r"Option B: every cell matches \(\binom3x\binom2y\binom3{4-x-y}/70\).", x=[r"Row \(Y=1\) is \(\tfrac2{70},\tfrac{18}{70},\tfrac{2}{70},\tfrac{18}{70}\), which is not symmetric. The true cells \((2,1)\) and \((3,1)\) are \(\tfrac{18}{70}\) and \(\tfrac2{70}\).", None, r"Row \(Y=2\) starts with \(\tfrac9{70}\), but \(f_{XY}(0,2)=\tfrac3{70}\).", r"Row \(Y=0\) ends \(\tfrac3{70},\tfrac9{70}\) but \(f_{XY}(2,0)=\tfrac9{70}\) and \(f_{XY}(3,0)=\tfrac3{70}\)."],
 tr=r"Choosing by eye. One wrong cell makes the whole table wrong, so check cells that differ between options.",
 v=[(r"\(\Pr(X=1)\)", r"Column \(X=1\): \(\tfrac{3+18+9}{70}=\tfrac{30}{70}=\tfrac37\)."), (r"\(\Pr(Y=2)\)", r"Row \(Y=2\): \(\tfrac{3+9+3+0}{70}=\tfrac{15}{70}=\tfrac3{14}\)."), (r"Draw 3 pieces instead of 4", r"Use \(\binom83=56\) as the denominator and \(\binom3x\binom2y\binom3{3-x-y}\) in the numerator.")],
 p=dict(t='num', q=r"In the same sack, find \(f_{XY}(2,2)\) as a decimal (4 decimals).", a=round(float(FR[(2, 2)]), 4), tol=0.001, e=r"\(\tfrac{\binom32\binom22\binom30}{70}=\tfrac{3}{70}\approx0.0429\)."),
 r=[r"Count the sample space.", r"Count favourable choices type by type.", r"Compare cells that differ between options."], k=r"**'Choose each type, multiply, divide by total.'**")
# ---- Q6
chk(F(math.comb(50, 10), math.comb(51, 10)) * F(6, 5) == F(246, 255) and F(246, 246 + 255) == F(82, 167))
Q(src='PA', n=6, lesson='w1-cond', q=r"You flip a fair coin. If it lands heads, you roll a fair six-sided die 50 times. If it lands tails, you roll the die 51 times. Let \(X=1\) if the coin lands heads and \(X=0\) if tails. Let \(Y\) be the total number of 5s. Find \(\Pr(X=1\mid Y=10)\).",
 o=[I_(tx(F(85, 157))), I_(tx(F(82, 167))), I_(tx(F(72, 157))), I_(tx(F(85, 167)))], a=1, c=r"Bayes: flip the condition, with equal priors.", th=TH_CHAIN,
 h=r"Equal priors cancel. You need the ratio \(\Pr(Y=10\mid X=1)\) to \(\Pr(Y=10\mid X=0)\).",
 s=[(r"Given \(X=1\): \(Y\sim\operatorname{Binomial}(50,\tfrac16)\). Given \(X=0\): \(Y\sim\operatorname{Binomial}(51,\tfrac16)\).", r"Each roll shows a 5 with chance \(\tfrac16\)."), (r"Bayes with \(\Pr(X=1)=\Pr(X=0)=\tfrac12\): \(\dfrac{\Pr(X=1\mid Y=10)}{\Pr(X=0\mid Y=10)}=\dfrac{\Pr(Y=10\mid X=1)}{\Pr(Y=10\mid X=0)}\).", r"Priors cancel."), (r"The ratio is \(\dfrac{\binom{50}{10}}{\binom{51}{10}}\cdot\dfrac{6}{5}=\dfrac{41}{51}\cdot\dfrac65=\dfrac{246}{255}\).", r"One extra non-5 roll in the tails case gives an extra factor \(\tfrac56\)."), (r"The two posteriors add to 1: \(\tfrac{246}{246+255}=\tfrac{246}{501}=\tfrac{82}{167}\).", r"Normalise.")],
 w=r"\(\tfrac{82}{167}\).", x=[r"Not equal to \(\tfrac{246}{501}=\tfrac{82}{167}\) (cross-multiply to check).", None, r"Not equal to \(\tfrac{246}{501}=\tfrac{82}{167}\) (cross-multiply to check).", r"This is \(\Pr(X=0\mid Y=10)=1-\tfrac{82}{167}\), the other posterior."],
 tr=r"Answering \(\Pr(Y=10\mid X=1)\) instead of the flipped condition. The posterior is the likelihood share, not the likelihood.",
 v=[(r"Coin biased: heads has chance 0.9", r"The priors no longer cancel: multiply the likelihood ratio by \(\tfrac{0.9}{0.1}=9\)."), (r"\(\Pr(X=0\mid Y=10)\)", r"\(1-\tfrac{82}{167}=\tfrac{85}{167}\)."), (r"Tails means 52 rolls", r"The ratio becomes \(\tfrac{\binom{50}{10}}{\binom{52}{10}}\cdot\tfrac{36}{25}\), because two extra rolls each contribute a factor \(\tfrac56\).")],
 p=dict(t='num', q=r"Same set-up but you look at \(Y=0\) instead. Find \(\Pr(X=1\mid Y=0)\) (4 decimals).", a=round(float(F(1, 1) / (F(1, 1) + F(5, 6))), 4), tol=0.001, e=r"Ratio \(\tfrac{(5/6)^{50}}{(5/6)^{51}}=\tfrac65\), so the posterior is \(\tfrac{6/5}{6/5+1}=\tfrac{6}{11}\approx0.5455\)."),
 r=[r"Write the two binomial likelihoods.", r"Take their ratio (priors cancel).", r"Normalise to get the posterior."], k=r"**'Prior times likelihood, then normalise.'**")
chk(F(6, 5) / (F(6, 5) + 1) == F(6, 11) and round(float(F(6, 11)), 4) == 0.5455)
# ---- Q7 balls: 5 red, 4 blue, 3 yellow, 6 green, draw 3
def mv(r, b, g, y=0):
    return F(math.comb(5, r) * math.comb(4, b) * math.comb(6, g) * math.comb(3, y), math.comb(18, 3))
a7, b7, d7 = mv(1, 0, 2, 0), mv(1, 1, 1), mv(0, 0, 3)
chk(a7 == F(25, 272) and b7 == F(5, 34) and d7 == F(5, 204))
c7 = mv(1, 0, 2, 0) / (F(math.comb(6, 2) * math.comb(12, 1), math.comb(18, 3)))
chk(c7 == F(5, 12) and c7 != F(1, 4))
Q(src='PA', n=7, t='msq', lesson='w1-joint', q=r"Three balls are selected at random from a box with five red, four blue, three yellow and six green balls. \(X,Y,Z\) are the numbers of red, blue and green balls chosen. Choose the correct option(s).",
 o=[r"\(\Pr(X=1,Y=0,Z=2)=\tfrac{25}{272}\)", r"\(\Pr(X=1,Y=1,Z=1)=\tfrac{5}{34}\)", r"\(\Pr(X=1,Y=0\mid Z=2)=\tfrac14\)", r"\(\Pr(X=0,Y=0,Z=3)=\tfrac{5}{204}\)"], a=[0, 1, 3],
 note=r"The official solution prints \(\Pr(X=1,Y=0\mid Z=2)=\tfrac5{16}\). Counting directly gives \(\tfrac5{12}\) (the third ball must come from the 12 non-green balls). Either way \(\tfrac14\) is wrong, so option C is incorrect and the answer is unchanged.",
 c=r"A joint PMF of three counts when drawing without replacement, plus one conditional.", th=TH_JOINT + " " + TH_COND,
 h=r"There are \(\binom{18}{3}=816\) equally likely draws. Count favourable draws for each option.",
 s=[(r"Total draws: \(\binom{18}3=816\).", r"All equally likely."), (r"A: one red and two green (no blue, the yellow count is then 0): \(\tfrac{5\cdot\binom62}{816}=\tfrac{75}{816}=\tfrac{25}{272}\). Correct.", r"Multiply choices for each colour."), (r"B: \(\tfrac{5\cdot4\cdot6}{816}=\tfrac{120}{816}=\tfrac5{34}\). Correct.", r"One of each of three colours."), (r"D: all three green: \(\tfrac{\binom63}{816}=\tfrac{20}{816}=\tfrac5{204}\). Correct.", r"Choose 3 of the 6 greens."), (r"C: \(\Pr(Z=2)=\tfrac{\binom62\cdot12}{816}=\tfrac{180}{816}\), so \(\Pr(X=1,Y=0\mid Z=2)=\tfrac{75}{180}=\tfrac5{12}\), not \(\tfrac14\).", r"Divide the joint by the marginal.")],
 w=r"A, B and D.", x=[None, None, r"The true value is \(\tfrac5{12}\), which is not \(\tfrac14\).", None],
 tr=r"In conditional counting, the 'given' colour fixes some balls and the rest come from the other colours only.",
 v=[(r"\(\Pr(X=2,Z=1)\)", r"\(\tfrac{\binom52\cdot6}{816}=\tfrac{60}{816}=\tfrac5{68}\)."), (r"\(\Pr(Z=0)\)", r"All three from the 12 non-green balls: \(\tfrac{\binom{12}3}{816}=\tfrac{220}{816}\)."), (r"Replace with replacement (draw 3 times and put back)", r"The counts become multinomial: \(\tfrac{3!}{1!0!2!}(\tfrac5{18})(\tfrac6{18})^2\) for the same event.")],
 p=dict(t='num', q=r"Same box. Find \(\Pr(X=2,Y=1)\) (4 decimals).", a=round(float(mv(2, 1, 0)), 4), tol=0.001, e=r"\(\tfrac{\binom52\cdot4}{816}=\tfrac{40}{816}\approx0.0490\)."),
 r=[r"Total draws first.", r"Multiply choices for each type.", r"Conditional = joint over marginal."], k=r"**'Choose each colour, multiply, over \(\binom{18}{3}\).'**")
chk(F(math.comb(5, 2) * 6, 816) == F(5, 68) and F(math.comb(12, 3), 816) == F(220, 816) and mv(2, 1, 0) == F(40, 816))
# ---- Q8 three lines: geometric-type joint
p1, p2, p3 = sp.symbols('p1 p2 p3', positive=True)
x1, x2, x3 = sp.symbols('x1 x2 x3', integer=True, nonnegative=True)
f3 = (1 - p1) * (1 - p2) * (1 - p3) * p1 ** x1 * p2 ** x2 * p3 ** x3
f12 = sp.simplify(sp.summation(f3, (x3, 0, sp.oo)).subs({}))
chk(sp.simplify(sp.summation(f3.subs({p3: sp.Rational(1, 3)}), (x3, 0, sp.oo)) - (1 - p1) * (1 - p2) * p1 ** x1 * p2 ** x2) == 0)
Q8 = r"A computer system receives messages over three lines. \(X_i\) is the number of messages on line \(i\) in one hour, and the joint PMF is \(f_{X_1X_2X_3}(x_1,x_2,x_3)=(1-p_1)(1-p_2)(1-p_3)\,p_1^{x_1}p_2^{x_2}p_3^{x_3}\) for \(x_1,x_2,x_3\ge0\) and \(0\lt p_i\lt1\)."
TH8 = TH_MARG
Q(src='PA', n='8(i)', lesson='w1-marginal', q=Q8 + "\n\n" + r"Find \(f_{X_1X_2}(x_1,x_2)\).", o=[r"\((1-p_1)(1-p_2)\)", r"\((1-p_1)(1-p_2)(1-p_3)\,p_1^{x_1}p_2^{x_2}\)", r"\((1-p_1)(1-p_2)\,p_1^{x_1}p_2^{x_2}\)", r"\(p_1^{x_1}p_2^{x_2}\)"], a=2,
 c=r"Marginal of two variables out of three: sum out the third.", th=TH8, h=r"Sum over \(x_3\ge0\). What is \(\sum_{x_3}p_3^{x_3}\)?",
 s=[(r"\(f_{X_1X_2}(x_1,x_2)=\sum_{x_3\ge0}f_{X_1X_2X_3}\).", r"Marginal: sum out the variable you do not want."), (r"The \(x_3\) part is \((1-p_3)\sum_{x_3\ge0}p_3^{x_3}=(1-p_3)\cdot\tfrac1{1-p_3}=1\).", r"Geometric series."), (r"What remains is \((1-p_1)(1-p_2)\,p_1^{x_1}p_2^{x_2}\).", r"The \(x_3\) factor disappears.")],
 w=r"Option C.", x=[r"Drops the powers of \(p_1,p_2\).", r"Forgets to sum, keeping the \((1-p_3)\) factor.", None, r"Drops the normalising factors \((1-p_1)(1-p_2)\)."],
 tr=r"Keeping a factor of \(1-p_3\) after summing. The geometric sum cancels it.",
 v=[(r"\(f_{X_3}(x_3)\)", r"Sum out \(x_1\) and \(x_2\): \((1-p_3)p_3^{x_3}\)."), (r"\(f_{X_1X_3}(2,5)\)", r"\((1-p_1)(1-p_3)p_1^2p_3^5\), as in part (iii)."), (r"Check: does \(f_{X_1X_2}\) add to 1?", r"\(\sum_{x_1}(1-p_1)p_1^{x_1}\cdot\sum_{x_2}(1-p_2)p_2^{x_2}=1\cdot1\).")],
 p=dict(t='mcq', q=r"With the same joint, \(f_{X_1}(x_1)=\)", o=[r"\((1-p_1)p_1^{x_1}\)", r"\(p_1^{x_1}\)", r"\((1-p_1)(1-p_2)p_1^{x_1}\)", r"\(1-p_1\)"], a=0, e=r"Sum out both \(x_2\) and \(x_3\): each geometric series cancels its normaliser."),
 r=[r"Marginal = sum out.", r"\(\sum p^x=\tfrac1{1-p}\).", r"The joint is a product of geometric PMFs."], k=r"**'Sum out, geometric cancels.'**")
Q(src='PA', n='8(ii)', lesson='w1-marginal', q=Q8 + "\n\n" + r"Find \(f_{X_2}(x_2)\).", o=[r"\(1-p_1\)", r"\((1-p_1)(1-p_2)\,p_2^{x_2}\)", r"\((1-p_1)\,p_1^{x_1}\)", r"\((1-p_2)\,p_2^{x_2}\)"], a=3,
 c=r"One-variable marginal: sum out two variables.", th=TH8, h=r"Start from \(f_{X_1X_2}\) and sum out \(x_1\).",
 s=[(r"From (i), \(f_{X_1X_2}(x_1,x_2)=(1-p_1)(1-p_2)p_1^{x_1}p_2^{x_2}\).", r"Previous marginal."), (r"Sum over \(x_1\ge0\): \((1-p_1)\sum_{x_1}p_1^{x_1}=1\).", r"Geometric series again."), (r"What is left is \((1-p_2)\,p_2^{x_2}\).", r"The marginal of \(X_2\) is a geometric-type PMF.")],
 w=r"Option D.", x=[r"Does not depend on \(x_2\): cannot be a PMF of \(X_2\).", r"Keeps the \((1-p_1)\) factor that should have cancelled.", r"This is a function of \(x_1\), not \(x_2\).", None],
 tr=r"A marginal of \(X_2\) must be a function of \(x_2\) only.",
 v=[(r"\(\Pr(X_2=0)\)", r"\(1-p_2\)."), (r"\(\Pr(X_2\ge1)\)", r"\(p_2\): it is \(\sum_{x\ge1}(1-p_2)p_2^x=p_2\)."), (r"Are \(X_1,X_2\) independent?", r"Yes: \(f_{X_1X_2}=f_{X_1}f_{X_2}\) (next week).")],
 p=dict(t='num', q=r"With \(p_2=0.3\), find \(f_{X_2}(2)\) (4 decimals).", a=round(0.7 * 0.3 ** 2, 4), tol=0.0005, e=r"\((1-0.3)\cdot0.3^2=0.063\)."),
 r=[r"Sum out \(x_1\).", r"Geometric series cancels the factor.", r"The answer depends only on \(x_2\)."], k=r"**'Each variable keeps its own factor.'**")
Q(src='PA', n='8(iii)', lesson='w1-marginal', q=Q8 + "\n\n" + r"Find \(\Pr(X_1=2,\ X_3=5)\).", o=[r"\(p_1^2p_3^5\)", r"\((1-p_1)(1-p_3)\,p_1^2p_3^5\)", r"\((1-p_1)(1-p_2)\,p_1^2p_2^5\)", r"\((1-p_1)(1-p_3)\)"], a=1,
 c=r"Marginal of a non-adjacent pair, then evaluate.", th=TH8, h=r"Sum out the variable you do not need, \(x_2\).",
 s=[(r"\(f_{X_1X_3}(x_1,x_3)=\sum_{x_2\ge0}f_{X_1X_2X_3}\).", r"Sum out the middle variable."), (r"The \(x_2\) part is \((1-p_2)\sum_{x_2}p_2^{x_2}=1\), so \(f_{X_1X_3}=(1-p_1)(1-p_3)p_1^{x_1}p_3^{x_3}\).", r"Same geometric cancellation."), (r"Evaluate at \(x_1=2,x_3=5\): \((1-p_1)(1-p_3)\,p_1^2p_3^5\).", r"Plug in.")],
 w=r"Option B.", x=[r"Missing the normalising factors.", None, r"Uses \(p_2\) and \(x_2=5\): wrong variables.", r"Missing the powers."],
 tr=r"Plugging the values into the wrong pair of variables (\(X_1,X_2\) instead of \(X_1,X_3\)).",
 v=[(r"\(\Pr(X_2=1,X_3=0)\)", r"\((1-p_2)(1-p_3)p_2\)."), (r"\(\Pr(X_1=X_2=X_3=0)\)", r"\((1-p_1)(1-p_2)(1-p_3)\)."), (r"\(\Pr(X_1=2)\)", r"\((1-p_1)p_1^2\).")],
 p=dict(t='num', q=r"With \(p_1=0.5,\ p_3=0.2\), find \(\Pr(X_1=1,\ X_3=2)\) (4 decimals).", a=round(0.5 * 0.8 * 0.5 * 0.2 ** 2, 4), tol=0.0005, e=r"\((0.5)(0.8)(0.5)(0.04)=0.008\)."),
 r=[r"Pick the pair you need.", r"Sum out the other variable.", r"Substitute."], k=r"**'Drop the factor of the missing variable.'**")
# ---- Q9 biased coin tossed twice
yv = {2: F(2, 5) ** 2, 1: 2 * F(2, 5) * F(3, 5), 0: F(3, 5) ** 2}
chk(yv[2] == F(4, 25) and F(2, 5) * F(3, 5) == F(6, 25))
TH9 = TH_CHAIN
Q9 = r"A coin is tossed twice. \(X\) is the number of heads on the first toss and \(Y\) is the total number of heads in the two tosses. The coin is biased and a head has a 40% chance."
Q(src='PA', n='9(i)', t='num', lesson='w1-cond', q=Q9 + "\n\n" + r"Find \(\Pr(Y=2)\) (2 decimals).", a=0.16, tol=0.006, ans=r"\(0.16\)",
 c=r"Total probability over a first toss that you do not condition on.", th=TH9, h=r"Split by the first toss, \(X=0\) or \(X=1\).",
 s=[(r"\(\Pr(Y=2)=\Pr(Y=2\mid X=0)\Pr(X=0)+\Pr(Y=2\mid X=1)\Pr(X=1)\).", r"Total probability."), (r"If the first toss is tails, two heads are impossible: \(0\cdot0.6\). If it is heads, the second must also be heads: \(0.4\cdot0.4\).", r"Condition on each case."), (r"\(0+0.16=0.16\).", r"Add.")],
 w=r"\(0.16\).", x=[(r"0.4", r"that is \(\Pr(X=1)\) alone"), (r"0.48", r"that is \(\Pr(Y=1)=2\cdot0.4\cdot0.6\)")],
 tr=r"Using \(0.4+0.4\) (adding) instead of multiplying the two tosses.",
 v=[(r"\(\Pr(Y=0)\)", r"\(0.6^2=0.36\)."), (r"\(\Pr(Y=1)\)", r"\(2(0.4)(0.6)=0.48\). The three add to 1."), (r"Head chance 0.5", r"\(\Pr(Y=2)=0.25\).")],
 p=dict(t='num', q=r"Head chance 0.3, two tosses. Find \(\Pr(Y=1)\) (2 decimals).", a=round(2 * 0.3 * 0.7, 2), tol=0.006, e=r"\(2\cdot0.3\cdot0.7=0.42\)."),
 r=[r"Split by the first toss.", r"Multiply along each branch.", r"Add the branches."], k=r"**'Branch, multiply, add.'**")
Q(src='PA', n='9(ii)', t='num', lesson='w1-marginal', q=Q9 + "\n\n" + r"Find \(\Pr(X=1)\) (2 decimals).", a=0.4, tol=0.006, ans=r"\(0.40\)",
 c=r"The marginal of the first toss.", th=TH_MARG, h=r"What is the chance that one toss is a head?",
 s=[(r"\(X\) is just the first toss: 1 for a head.", r"The marginal of \(X\) does not care about \(Y\)."), (r"\(\Pr(X=1)=0.40\).", r"Given in the problem.")],
 w=r"\(0.40\).", x=[(r"0.16", r"that is \(\Pr(Y=2)\)"), (r"0.6", r"that is \(\Pr(X=0)\)")],
 tr=r"Overthinking: \(X\) is simply the first toss.",
 v=[(r"\(\Pr(X=0)\)", r"\(0.60\)."), (r"\(f_X\) as a table", r"\(f_X(0)=0.6\), \(f_X(1)=0.4\)."), (r"Check via the joint", r"\(f_{XY}(1,1)+f_{XY}(1,2)=0.24+0.16=0.40\).")],
 p=dict(t='num', q=r"Head chance 0.7. Find \(\Pr(X=0)\) (2 decimals).", a=0.3, tol=0.006, e=r"Tails on the first toss: \(0.3\)."),
 r=[r"A marginal ignores the other variable.", r"Read it from the problem.", r"Check via the joint."], k=r"**'Marginal: forget the other variable.'**")
Q(src='PA', n='9(iii)', t='num', lesson='w1-cond', q=Q9 + "\n\n" + r"Find \(\Pr(X=1,\ Y=1)\) (2 decimals).", a=0.24, tol=0.006, ans=r"\(0.24\)",
 c=r"The chain rule: joint = marginal times conditional.", th=TH9, h=r"If the first toss is a head, what must the second toss be for the total to be 1?",
 s=[(r"\(\Pr(X=1,Y=1)=\Pr(Y=1\mid X=1)\Pr(X=1)\).", r"Chain rule."), (r"Given a head first, \(Y=1\) means the second toss is tails: \(0.6\). And \(\Pr(X=1)=0.4\).", r"Condition on the first toss."), (r"\(0.6\times0.4=0.24\).", r"Multiply.")],
 w=r"\(0.24\).", x=[(r"0.16", r"that is heads then heads"), (r"0.48", r"that is \(\Pr(Y=1)\), both orders")],
 tr=r"Giving \(\Pr(Y=1)=0.48\): the joint with \(X=1\) only counts one order (head then tail).",
 v=[(r"\(\Pr(X=0,Y=1)\)", r"Tail then head: \(0.6\times0.4=0.24\)."), (r"\(\Pr(X=1,Y=2)\)", r"\(0.4\times0.4=0.16\)."), (r"\(\Pr(Y=1\mid X=1)\)", r"\(0.6\).")],
 p=dict(t='num', q=r"Head chance 0.3. Find \(\Pr(X=0,\ Y=1)\) (3 decimals).", a=round(0.7 * 0.3, 3), tol=0.002, e=r"Tails then heads: \(0.7\times0.3=0.21\)."),
 r=[r"Joint = marginal \(\times\) conditional.", r"Condition on the first toss.", r"One order only."], k=r"**'First toss, then second toss: multiply.'**")
# ---- Q10 three variables
chk(F(1, 8) / (F(1, 5) * (1 - F(1, 6))) == F(3, 4))
Q(src='PA', n=10, t='num', lesson='w1-cond', q=r"Let \(X_1,X_2,X_3\sim f_{X_1X_2X_3}\) with each \(X_i\in\{-1,1\}\). If \(f_{X_1X_2X_3}(-1,-1,1)=\tfrac18\), \(f_{X_2}(1)=\tfrac16\) and \(f_{X_3\mid X_2=-1}(1)=\tfrac15\), find \(f_{X_1\mid X_2=-1,X_3=1}(-1)\) (2 decimals).", a=0.75, tol=0.006, ans=r"\(0.75\)",
 c=r"Conditional PMF for three variables: joint over the marginal of the givens, built with the chain rule.", th=TH_COND + " " + TH_CHAIN, h=r"The denominator is \(f_{X_2X_3}(-1,1)\). Write it as marginal times conditional.",
 s=[(r"\(f_{X_1\mid X_2=-1,X_3=1}(-1)=\dfrac{f_{X_1X_2X_3}(-1,-1,1)}{f_{X_2X_3}(-1,1)}\).", r"Joint over the marginal of what is given."), (r"Chain rule: \(f_{X_2X_3}(-1,1)=f_{X_3\mid X_2=-1}(1)\,f_{X_2}(-1)\).", r"Marginal times conditional."), (r"\(X_2\) takes only \(-1,1\), so \(f_{X_2}(-1)=1-\tfrac16=\tfrac56\). Then \(f_{X_2X_3}(-1,1)=\tfrac15\cdot\tfrac56=\tfrac16\).", r"The two marginal values add to 1."), (r"\(\dfrac{1/8}{1/6}=\tfrac68=0.75\).", r"Divide.")],
 w=r"\(0.75\).", x=[(r"0.125", r"that is the numerator \(\tfrac18\) with no division"), (r"3.75", r"uses \(f_{X_2}(1)=\tfrac16\) as if it were \(f_{X_2}(-1)\): the ratio exceeds 1, which no probability can")],
 tr=r"Using \(f_{X_2}(1)\) when the condition is \(X_2=-1\). Take the complement.",
 v=[(r"\(f_{X_1\mid X_2=-1,X_3=1}(1)\)", r"\(1-0.75=0.25\), since the conditional adds to 1 over \(x_1\in\{-1,1\}\)."), (r"If \(f_{X_3\mid X_2=-1}(1)=\tfrac12\)", r"Denominator \(\tfrac12\cdot\tfrac56=\tfrac5{12}\), answer \(\tfrac{1/8}{5/12}=0.3\)."), (r"Find \(f_{X_2X_3}(-1,1)\)", r"\(\tfrac16\approx0.1667\).")],
 p=dict(t='num', q=r"Same set-up with \(f_{X_1X_2X_3}(-1,-1,1)=\tfrac1{10}\). Find \(f_{X_1\mid X_2=-1,X_3=1}(-1)\) (2 decimals).", a=round(float(F(1, 10) / F(1, 6)), 2), tol=0.006, e=r"Denominator still \(\tfrac16\): \(\tfrac{1/10}{1/6}=0.6\)."),
 r=[r"Joint over the marginal of the givens.", r"Build the marginal with the chain rule.", r"Use the complement for the other value."], k=r"**'Chain rule for the denominator.'**")
chk(F(1, 8) / (F(1, 5) * F(5, 6)) == F(3, 4) and F(1, 10) / F(1, 6) == F(3, 5) and F(1, 8) / (F(1, 2) * F(5, 6)) == F(3, 10))
# ---- Q11 Poisson split
import sympy as sp
lam, mm = sp.Integer(30), sp.Integer(25)
lhs = sp.binomial(25, 10) * sp.Rational(1, 2) ** 25 * sp.exp(-30) * 30 ** 25 / sp.factorial(25)
rhs = sp.exp(-30) * 15 ** 25 / (sp.factorial(15) * sp.factorial(10))
chk(sp.simplify(lhs - rhs) == 0)
Q(src='PA', n=11, lesson='w1-cond', q=r"The number of people who visit a yoga academy each day is a \(\operatorname{Poisson}\) random variable with mean 30. Each visitor is independently a girl with probability 0.5 or a boy with probability 0.5. Find the joint probability that exactly 10 boys and 15 girls visit on a given day.",
 o=[r"\(\dfrac{e^{-30}30^{25}}{15!\,10!}\)", r"\(\dfrac{e^{-15}30^{25}}{15!\,10!}\)", r"\(\dfrac{e^{-8}15^{25}}{15!\,10!}\)", r"\(\dfrac{e^{-30}15^{25}}{15!\,10!}\)"], a=3,
 c=r"Hidden total plus a binomial split: Poisson thinning.", th=TH_CHAIN, h=r"Condition on the total \(Z=25\). Given \(Z\), boys are binomial.",
 s=[(r"Let \(X\) be boys, \(Y\) girls and \(Z=X+Y\). The event is \(X=10\) and \(Y=15\), which forces \(Z=25\).", r"The total is determined by the pair."), (r"\(\Pr(X=10,Y=15)=\Pr(X=10,Y=15\mid Z=25)\Pr(Z=25)\).", r"Chain rule."), (r"Given \(Z=25\): boys are \(\operatorname{Binomial}(25,\tfrac12)\), so the first factor is \(\binom{25}{10}(\tfrac12)^{25}\). And \(\Pr(Z=25)=\tfrac{e^{-30}30^{25}}{25!}\).", r"Binomial split of the total."), (r"Multiply: \(\dfrac{25!}{10!15!}\cdot\dfrac{1}{2^{25}}\cdot\dfrac{e^{-30}30^{25}}{25!}=\dfrac{e^{-30}\,15^{25}}{10!\,15!}\), because \(30^{25}/2^{25}=15^{25}\).", r"Cancel \(25!\).")],
 w=r"Option D.", x=[r"Forgets the \(2^{-25}\) from the split: \(30^{25}\) should be \(15^{25}\).", r"Wrong exponent of \(e\): the total mean is 30, so \(e^{-30}\).", r"Wrong exponent of \(e\): it must be \(e^{-30}\), not \(e^{-8}\).", None],
 tr=r"Forgetting the binomial split factor, so the answer keeps 30 instead of 15.",
 v=[(r"Boys with chance 0.3 and girls 0.7", r"Boys are \(\operatorname{Poisson}(9)\), girls \(\operatorname{Poisson}(21)\), independent."), (r"\(\Pr(10\text{ boys})\) alone", r"\(\operatorname{Poisson}(15)\): \(\tfrac{e^{-15}15^{10}}{10!}\)."), (r"Total mean 20, fair split, 5 and 7", r"\(\tfrac{e^{-10}10^5}{5!}\cdot\tfrac{e^{-10}10^7}{7!}\).")],
 p=dict(t='mcq', q=r"With the same set-up, \(\Pr(\text{no boys visit})\) equals", o=[r"\(e^{-15}\)", r"\(e^{-30}\)", r"\(\tfrac12\)", r"\(\tfrac{e^{-15}}{2}\)"], a=0, e=r"Boys form a \(\operatorname{Poisson}(15)\) count, so \(\Pr(0)=e^{-15}\frac{15^0}{0!}=e^{-15}\)."),
 r=[r"Condition on the total.", r"Binomial split.", r"Poisson thinning: independent Poisson counts."], k=r"**'Poisson split gives two independent Poissons.'**")

from w1ga import GA
QUESTIONS += GA

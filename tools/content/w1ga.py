from fractions import Fraction as F
import itertools, math
from w1tab import *
from w1q_th import *
GA = []
def Q(**k): GA.append(k)
def T(d, xs, ys, **kw): return '\n\n$$' + tab(d, xs, ys, **kw) + '$$'
def chk(c, msg=''): assert c, msg
# ---- GA1: three coins
def coins3():
    for o in itertools.product('HT', repeat=3):
        yield o, o.count('H'), ((o.index('H') + 1) if 'H' in o else -1)
g1 = sum(F(1, 8) for o, x, y in coins3() if x < 3 and y <= 1); chk(g1 == F(1, 2))
Q(src='GA', n=1, t='num', lesson='w1-joint', q=r"Three fair coins are tossed. If the first head occurs on the first toss, you score 1 point; on toss 2 or toss 3 you score 2 or 3 points. If no heads appear, you lose 1 point (score \(-1\)). \(X\) is the number of heads and \(Y\) is the points scored. What is the probability that fewer than three heads occur and you score 1 or less? (2 decimals)", a=float(g1), tol=0.006, ans=r"\(0.50\)",
 c=r"Build the joint table from outcomes, then add the cells of an event.", th=TH_JOINT, h=r"List all 8 outcomes with their \(X\) and \(Y\). Mark those with \(X\lt3\) and \(Y\le1\).",
 s=[(r"List the outcomes as \((X,Y)\): \(HHH(3,1)\), \(HHT(2,1)\), \(HTH(2,1)\), \(THH(2,2)\), \(HTT(1,1)\), \(THT(1,2)\), \(TTH(1,3)\), \(TTT(0,-1)\).", r"Each outcome has chance \(\tfrac18\)."), (r"The event \(X\lt3,\ Y\le1\) holds for \(HHT,\ HTH,\ HTT,\ TTT\).", r"\(HHH\) fails \(X\lt3\); \(THH,THT,TTH\) fail \(Y\le1\)."), (r"\(\tfrac48=\tfrac12\).", r"Count favourable outcomes.")],
 w=r"\(0.50\).", x=[(r"0.375", r"forgot the all-tails outcome, which scores \(-1\le1\)"), (r"0.625", r"included \(HHH\), which has \(X=3\)")],
 tr=r"Forgetting that \(Y=-1\) (no heads) also satisfies \(Y\le1\).",
 v=[(r"\(\Pr(X\ge2,\ Y\ge2)\)", r"Only \(THH\): \(\tfrac18\)."), (r"\(\Pr(Y=1)\)", r"First toss heads: \(\tfrac48=\tfrac12\)."), (r"\(\Pr(X=1\mid Y=2)\)", r"\(Y=2\) is \(THH,THT\); only \(THT\) has \(X=1\): \(\tfrac12\).")],
 p=dict(t='num', q=r"Same experiment. Find \(\Pr(X\ge1,\ Y\ge2)\) (3 decimals).", a=round(float(sum(F(1, 8) for o, x, y in coins3() if x >= 1 and y >= 2)), 3), tol=0.002, e=r"\(THH,THT,TTH\) all have \(X\ge1\) and \(Y\ge2\): \(\tfrac38=0.375\)."),
 r=[r"List outcomes with both values.", r"Tick those meeting the event.", r"Count and divide by 8."], k=r"**'List, tick, count.'**")
chk(sum(F(1, 8) for o, x, y in coins3() if x >= 1 and y >= 2) == F(3, 8) and sum(F(1, 8) for o, x, y in coins3() if y == 1) == F(1, 2))
# ---- GA2: contracts
cc = {}
for a_, b_ in itertools.product('ABC', repeat=2):
    x = (a_, b_).count('A'); y = (a_, b_).count('B'); cc[(x, y)] = cc.get((x, y), 0) + F(1, 9)
g2 = cc[(2, 0)] / sum(v for (x, y), v in cc.items() if y == 0); chk(g2 == F(1, 4))
Q(src='GA', n=2, t='num', lesson='w1-cond', q=r"Contracts for two construction jobs are each assigned uniformly at random to one of three firms \(A,B,C\). \(X\) is the number of contracts assigned to firm \(A\) and \(Y\) the number assigned to firm \(B\). Find \(f_{X\mid Y=0}(2)\) (2 decimals).", a=float(g2), tol=0.006, ans=r"\(0.25\)",
 c=r"A conditional PMF from a small experiment.", th=TH_COND, h=r"Which assignments have \(Y=0\)? Among those, which have \(X=2\)?",
 s=[(r"There are \(3\cdot3=9\) equally likely assignments (job 1, job 2).", r"Each job picks a firm independently."), (r"\(Y=0\) means neither job goes to \(B\): \(\{A,C\}^2\) has 4 assignments, so \(f_Y(0)=\tfrac49\).", r"The denominator is the chance of the condition."), (r"\(X=2,\ Y=0\) means both go to \(A\): 1 assignment, \(\tfrac19\).", r"The numerator is the joint cell."), (r"\(f_{X\mid Y=0}(2)=\tfrac{1/9}{4/9}=\tfrac14\).", r"Cell over marginal.")],
 w=r"\(0.25\).", x=[(r"0.11", r"that is the joint cell \(\tfrac19\), not divided by \(f_Y(0)\)"), (r"0.44", r"that is \(f_Y(0)=\tfrac49\), the denominator")],
 tr=r"Forgetting the assignment where both jobs go to \(A\) is just one of four, not one of nine.",
 v=[(r"\(f_{X\mid Y=0}(1)\)", r"\(\tfrac{2/9}{4/9}=\tfrac12\). With \(f_{X\mid Y=0}(0)=\tfrac14\) the three add to 1."), (r"\(f_{Y\mid X=2}(0)\)", r"If \(X=2\) both jobs are at \(A\), so \(Y=0\) for sure: 1."), (r"Three jobs instead of two", r"Now \(3^3=27\) assignments. \(f_{X\mid Y=0}(3)=\tfrac{1/27}{8/27}=\tfrac18\).")],
 p=dict(t='num', q=r"Same set-up. Find \(f_{Y\mid X=1}(1)\) (4 decimals).", a=round(float(cc[(1, 1)] / sum(v for (x, y), v in cc.items() if x == 1)), 4), tol=0.001, e=r"\(X=1\): the other job goes to \(B\) or \(C\). Pairs with exactly one \(A\): 4 of 9. Of these, 2 have the other at \(B\): \(\tfrac{2/9}{4/9}=0.5\)."),
 r=[r"Count equally likely assignments.", r"Marginal of the condition in the denominator.", r"Joint cell in the numerator."], k=r"**'Joint over marginal.'**")
chk(cc[(1, 1)] == F(2, 9) and sum(v for (x, y), v in cc.items() if x == 1) == F(4, 9) and cc[(1, 0)] / F(4, 9) == F(1, 2))
# ---- GA3 table
T3 = {(0, 1): F(1, 4), (1, 1): F(1, 8), (0, 2): F(1, 4), (1, 2): 'k', (0, 3): F(0), (1, 3): F(1, 8)}
k3 = 1 - (F(1, 4) + F(1, 8) + F(1, 4) + F(1, 8)); chk(k3 == F(1, 4))
T3n = dict(T3); T3n[(1, 2)] = k3
g3 = T3n[(1, 2)] / (T3n[(1, 1)] + T3n[(1, 2)] + T3n[(1, 3)]); chk(g3 == F(1, 2))
Q(src='GA', n=3, t='num', lesson='w1-cond', q=r"The joint distribution of \(X\) and \(Y\) is in the table. Find \(f_{Y\mid X=1}(2)\)." + T(T3, [0, 1], [1, 2, 3]), a=float(g3), tol=0.006, ans=r"\(\tfrac12\)",
 c=r"Find a missing cell, then take one column and rescale.", th=TH_JOINT + " " + TH_COND, h=r"Cells add to 1 gives \(k\). Then use column \(X=1\).",
 s=[(r"The known cells add to \(\tfrac14+\tfrac18+\tfrac14+0+\tfrac18=\tfrac34\), so \(k=\tfrac14\).", r"All cells add to 1."), (r"Column \(X=1\): \(\tfrac18,\ \tfrac14,\ \tfrac18\), total \(f_X(1)=\tfrac12\).", r"Marginal of the given variable."), (r"\(f_{Y\mid X=1}(2)=\tfrac{1/4}{1/2}=\tfrac12\).", r"Cell over column total.")],
 w=r"\(\tfrac12\).", x=[(r"0.25", r"that is the cell \(k\), not divided by the column total"), (r"0.5 is correct; 0.125", r"is another cell, \(\tfrac18\)")],
 tr=r"Dividing by 1, or using the wrong column total.",
 v=[(r"\(f_{Y\mid X=1}(1)\)", r"\(\tfrac{1/8}{1/2}=\tfrac14\)."), (r"\(f_{Y\mid X=0}(3)\)", r"Column \(X=0\): \(\tfrac14,\tfrac14,0\), total \(\tfrac12\). The cell is 0, so 0."), (r"\(f_{X\mid Y=2}(1)\)", r"Row \(Y=2\): \(\tfrac14,\tfrac14\), total \(\tfrac12\): \(\tfrac12\).")],
 p=dict(t='num', q=r"Same table. Find \(f_{X\mid Y=1}(0)\) (4 decimals).", a=round(float(F(1, 4) / (F(1, 4) + F(1, 8))), 4), tol=0.001, e=r"Row \(Y=1\): \(\tfrac14,\tfrac18\), total \(\tfrac38\). \(\tfrac{1/4}{3/8}=\tfrac23\approx0.6667\)."),
 r=[r"Find the missing cell first.", r"Pick the column.", r"Divide by its total."], k=r"**'Missing cell, column, divide.'**")
GA[-1]['x'] = [(r"0.25", r"that is the cell \(k\), not divided by the column total"), (r"0.125", r"that is another cell, \(\tfrac18\)")]
# ---- GA4 fast food
T4 = {(1, 1): F(40, 100), (2, 1): F(20, 100), (1, 2): F(10, 100), (2, 2): F(25, 100), (1, 3): F(0), (2, 3): F(5, 100)}
chk(total(T4) == 1)
g4 = T4[(2, 3)] / (T4[(1, 3)] + T4[(2, 3)]); chk(g4 == 1)
Q(src='GA', n=4, t='num', lesson='w1-cond', q=r"Customers buy sandwiches (\(X\)) and drinks (\(Y\)). Their joint distribution is given. Find the probability that a customer buys two sandwiches given that he bought three drinks." + T(T4, [1, 2], [1, 2, 3], dp=2), a=1.0, tol=0.006, ans=r"\(1\)",
 c=r"A conditional probability within a row.", th=TH_COND, h=r"Which row is the condition? What are its cells?",
 s=[(r"The condition \(Y=3\) is the row with cells \(f_{XY}(1,3)=0\) and \(f_{XY}(2,3)=0.05\).", r"Given variable fixes the row."), (r"\(f_Y(3)=0+0.05=0.05\).", r"Row total."), (r"\(f_{X\mid Y=3}(2)=\tfrac{0.05}{0.05}=1\).", r"The only possible value of \(X\) in this row.")],
 w=r"\(1\).", x=[(r"0.05", r"that is the joint cell"), (r"0.2", r"that is the cell \(f_{XY}(2,1)\)")],
 tr=r"Reporting the joint cell 0.05. A conditional PMF is rescaled so its row adds to 1, and here only one cell is nonzero.",
 v=[(r"\(f_{X\mid Y=1}(1)\)", r"Row \(Y=1\): \(0.4,0.2\), total 0.6, so \(\tfrac{0.4}{0.6}=\tfrac23\)."), (r"\(f_{Y\mid X=2}(3)\)", r"Column \(X=2\): \(0.2,0.25,0.05\), total 0.5: \(0.1\)."), (r"\(\Pr(Y=3)\)", r"0.05.")],
 p=dict(t='num', q=r"Same table. Find \(f_{Y\mid X=1}(2)\) (4 decimals).", a=round(float(F(10, 100) / F(50, 100)), 4), tol=0.001, e=r"Column \(X=1\): \(0.4,0.1,0\), total 0.5. \(\tfrac{0.1}{0.5}=0.2\)."),
 r=[r"Row of the given value.", r"Divide by the row total.", r"One nonzero cell means probability 1."], k=r"**'Row over row total.'**")
chk(F(2, 10) + F(25, 100) + F(5, 100) == F(1, 2) and F(5, 100) / F(1, 2) == F(1, 10) and F(10, 100) / F(5, 10) == F(1, 5) and F(4, 10) / F(6, 10) == F(2, 3))
# ---- GA5 two bags
def pY1(k, t):
    A = F(math.comb(k, 1) * math.comb(15 - k, 1), math.comb(15, 2))
    B = F(math.comb(t, 1) * math.comb(20 - t, 2), math.comb(20, 3))
    return F(12, 52) * A + F(40, 52) * B
for k_ in (4, 5, 6):
    for t_ in (6, 7, 8): chk(pY1(k_, t_) == F(k_ * (15 - k_), 455) + F(t_ * (20 - t_) * (19 - t_), 2964))
g5 = pY1(4, 6)
Q(src='GA', n=5, t='num', lesson='w1-cond', q=r"Akshat draws a card from a well-shuffled pack of 52. If it is a face card (12 of them), he draws two balls at random from bag A with \(k\) red, \(k+1\) black and \(14-2k\) green balls. Otherwise he draws three balls from bag B with \(t\) red, \(t+2\) black and \(18-2t\) green balls. \(X=0\) for a face card and 1 otherwise, and \(Y\) is the number of red balls drawn. Take \(k=4,\ t=6\) and find \(f_Y(1)\) (2 decimals).", a=float(g5), tol=0.006, ans=r"\(" + dec(g5) + r"\)",
 note=r"On the portal \(k\) takes the values 4, 5, 6 and \(t\) takes 6, 7, 8. The answer key gives the general formula \(\tfrac{k(15-k)}{455}+\tfrac{t(20-t)(19-t)}{2964}\); here it is checked for all nine combinations and solved for \(k=4,t=6\).",
 c=r"Total probability: mix two conditional PMFs by their prior weights.", th=TH_CHAIN, h=r"Split by \(X\): \(f_Y(1)=f_{Y\mid X=0}(1)f_X(0)+f_{Y\mid X=1}(1)f_X(1)\).",
 s=[(r"\(f_X(0)=\tfrac{12}{52}\), \(f_X(1)=\tfrac{40}{52}\).", r"12 face cards out of 52."), (r"Bag A has \(4+5+6=15\) balls, draw 2. \(f_{Y\mid X=0}(1)=\tfrac{\binom41\binom{11}{1}}{\binom{15}{2}}=\tfrac{44}{105}\).", r"One red, one non-red."), (r"Bag B has \(6+8+6=20\) balls, draw 3. \(f_{Y\mid X=1}(1)=\tfrac{\binom61\binom{14}{2}}{\binom{20}{3}}=\tfrac{546}{1140}=\tfrac{91}{190}\).", r"One red, two non-red."), (r"\(f_Y(1)=\tfrac{12}{52}\cdot\tfrac{44}{105}+\tfrac{40}{52}\cdot\tfrac{91}{190}\approx" + dec(g5) + r"\).", r"Weighted sum of the two bags.")],
 w=r"About \(" + dec(g5, 2) + r"\).", x=[(dec(pY1(4, 6) * 0 + F(44, 105)), r"that is bag A alone, not weighted"), (dec(F(91, 190)), r"that is bag B alone, not weighted")],
 tr=r"Averaging the two bag values with equal weights \(\tfrac12\) instead of \(\tfrac{12}{52}\) and \(\tfrac{40}{52}\).",
 v=[(r"\(k=5,\ t=7\)", r"\(\tfrac{5\cdot10}{455}+\tfrac{7\cdot13\cdot12}{2964}\)."), (r"\(f_{X\mid Y=1}(0)\)", r"Bayes: \(\tfrac{12}{52}\cdot\tfrac{44}{105}\Big/f_Y(1)\)."), (r"\(f_Y(0)\)", r"Same weighted sum with the zero-red probabilities.")],
 p=dict(t='num', q=r"Same set-up with \(k=6,\ t=8\). Find \(f_Y(1)\) (3 decimals).", a=round(float(pY1(6, 8)), 3), tol=0.002, e=r"\(\tfrac{6\cdot9}{455}+\tfrac{8\cdot12\cdot11}{2964}\approx" + dec(pY1(6, 8), 3) + r"\)."),
 r=[r"Split by the first stage.", r"Weight each conditional by its prior.", r"Add."], k=r"**'Weighted average of the two bags.'**")
GA[-1]['x'] = [(dec(F(44, 105)), r"that is bag A alone, not weighted"), (dec(F(91, 190)), r"that is bag B alone, not weighted")]
chk(F(math.comb(4, 1) * math.comb(11, 1), math.comb(15, 2)) == F(44, 105) and F(math.comb(6, 1) * math.comb(14, 2), math.comb(20, 3)) == F(91, 190))
# ---- GA6 always correct
Q(src='GA', n=6, t='msq', lesson='w1-cond', q=r"Which of the following options is/are **always** correct?",
 o=[r"\(f_{XYZ}(x,y,z)=f_{X\mid Y=y,Z=z}(x)\,f_{YZ}(y,z)\)", r"\(f_{XYZ}(x,y,z)=f_{X\mid Y=y,Z=z}(x)\,f_X(x)\)", r"\(f_X(x)=\sum_{y\in R_Y}f_{XY}(x,y)\), where \(R_Y\) is the range of \(Y\)", r"\(f_{XY}(x,y)=f_X(x)\,f_Y(y)\)"], a=[0, 2],
 c=r"The basic identities: chain rule, marginal, and what independence adds.", th=TH_CHAIN + " " + TH_MARG, h=r"Test each against the definitions of conditional and marginal.",
 s=[(r"By definition \(f_{X\mid Y=y,Z=z}(x)=\dfrac{f_{XYZ}(x,y,z)}{f_{YZ}(y,z)}\). Rearranging gives A.", r"Conditional = joint over the marginal of the givens."), (r"B multiplies by \(f_X(x)\), the wrong marginal: the factor must be \(f_{YZ}(y,z)\). False.", r"The givens' marginal appears."), (r"C is the definition of a marginal. True.", r"Sum out \(y\) over its whole range."), (r"D holds only when \(X\) and \(Y\) are independent. Not always.", r"Independence is an extra assumption.")],
 w=r"A and C.", x=[None, r"The factor should be \(f_{YZ}(y,z)\), not \(f_X(x)\).", None, r"True only for independent \(X,Y\) (next week)."],
 tr=r"Option D looks like a basic rule but needs independence.",
 v=[(r"\(f_{XY}=f_{Y\mid X=x}(y)\,f_X(x)\)", r"Always true (chain rule)."), (r"\(f_{XYZ}=f_X f_Y f_Z\)", r"Only for mutually independent variables."), (r"\(f_Y(y)=\sum_xf_{XY}(x,y)\)", r"Always true (marginal).")],
 p=dict(t='mcq', q=r"Which holds for any joint PMF?", o=[r"\(f_{XY}(x,y)=f_Y(y)\,f_{X\mid Y=y}(x)\)", r"\(f_{XY}(x,y)=f_X(x)+f_Y(y)\)", r"\(f_{X\mid Y=y}(x)=f_{XY}(x,y)\,f_Y(y)\)", r"\(f_X(x)=f_{X\mid Y=y}(x)\) for all \(y\)"], a=0, e=r"The chain rule holds always. [[D]] is independence; the others are wrong."),
 r=[r"Conditional = joint over the givens' marginal.", r"Marginal = sum over the other variable.", r"Product of marginals needs independence."], k=r"**'Chain rule always, product rule only if independent.'**")
# ---- GA7
a7, b7 = F(1, 42), 2
f7 = lambda x, y: a7 * (b7 * x + y)
chk(sum(f7(x, y) for x in range(3) for y in range(4)) == 1 and sum(f7(x, y) for x in (1, 2) for y in range(3)) == F(4, 7) and f7(2, 1) == F(5, 42))
Q(src='GA', n=7, lesson='w1-joint', q=r"\(X\) and \(Y\) have joint PMF \(f_{XY}(x,y)=a(bx+y)\) for integers \(0\le x\le2\), \(0\le y\le3\), and \(\Pr(X\ge1,\ Y\le2)=\tfrac47\). Which is \(f_{XY}(x,y)\)?",
 o=[r"\(\tfrac1{42}(2x+y)\)", r"\(\tfrac1{36}(x+y)\)", r"\(\tfrac1{42}(x+2y)\)", r"\(\tfrac1{21}(2x+y)\)"], a=0,
 note=r"The official question asks for the formula for \(f_{XY}(x,y)\) as a typed answer. Here the formula is offered as one of four options (reconstructed). The solution later evaluates \(f_{XY}(2,1)=\tfrac5{42}\).",
 c=r"Two unknowns, two equations: normalisation and a given probability.", th=TH_JOINT, h=r"Add all twelve cells, then add the six cells with \(x\ge1\) and \(y\le2\).",
 s=[(r"All twelve cells add to 1: \(\sum_{x=0}^2\sum_{y=0}^3a(bx+y)=a(18+12b)=1\).", r"The \(y\) parts add to \(3\cdot6=18\) and the \(bx\) parts add to \(4\cdot3b=12b\)."), (r"The six cells with \(x\in\{1,2\}\), \(y\in\{0,1,2\}\) add to \(a(9b+6)=\tfrac47\).", r"Cells: \(x=1\) gives \(b,b+1,b+2\); \(x=2\) gives \(2b,2b+1,2b+2\)."), (r"Dividing equation 2 by equation 1: \(\dfrac{9b+6}{12b+18}=\tfrac47\Rightarrow63b+42=48b+72\Rightarrow b=2\).", r"Eliminate \(a\)."), (r"Then \(a=\tfrac1{18+24}=\tfrac1{42}\), so \(f_{XY}=\tfrac1{42}(2x+y)\).", r"Back-substitute.")],
 w=r"Option A.", x=[None, r"Its cells add to \(\tfrac{30}{36}\), not 1.", r"Its cells add to \(\tfrac{48}{42}\), not 1.", r"Its cells add to 2, not 1."],
 tr=r"Using the unnormalised cells in the second equation without dividing by the total.",
 v=[(r"Find \(f_{XY}(2,1)\)", r"\(\tfrac{4+1}{42}=\tfrac5{42}\)."), (r"Find \(\Pr(X=0)\)", r"\(\tfrac{0+1+2+3}{42}=\tfrac17\)."), (r"If \(\Pr(X\ge1,Y\le2)\) were \(\tfrac12\)", r"Then \(\tfrac{9b+6}{12b+18}=\tfrac12\Rightarrow18b+12=12b+18\Rightarrow b=1\).")],
 p=dict(t='num', q=r"Same PMF. Find \(\Pr(Y=3)\) (4 decimals).", a=round(float(sum(f7(x, 3) for x in range(3))), 4), tol=0.001, e=r"\(\tfrac{(0+3)+(2+3)+(4+3)}{42}=\tfrac{15}{42}\approx0.3571\)."),
 r=[r"Normalise: one equation.", r"Use the given probability: a second equation.", r"Solve the pair."], k=r"**'Two facts, two unknowns.'**")
chk(sum(F(math.comb(5, n), 32) * F(math.comb(n, 3 - n), 2 ** n) for n in (2, 3)) == F(25, 128))
chk(sum(f7(0, y) for y in range(4)) == F(1, 7) and sum(f7(x, 3) for x in range(3)) == F(15, 42))
# ---- GA8
def g8(k):
    n = num = 0
    for o in itertools.product('HT', repeat=k):
        if o.count('H') == 2:
            n += 1
            y = o.index('T') if 'T' in o else k
            if y == 0: num += 1
    return F(num, n)
for k_ in range(4, 9): chk(g8(k_) == F(k_ - 2, k_))
Q(src='GA', n=8, lesson='w1-cond', q=r"A fair coin is tossed 4 times. \(X\) is the total number of heads and \(Y\) is the number of heads before the first tail (if there is no tail, \(Y=4\)). What is \(f_{Y\mid X=2}(0)\)?",
 o=[r"\(\tfrac5{16}\)", r"\(\tfrac18\)", r"\(\tfrac9{16}\)", r"\(\tfrac12\)"], a=3, note=r"On the portal the number of tosses \(k\) varies (4 to 8) and the key's formula is \(\tfrac{k-2}{k}\). Here it is checked by listing all sequences for \(k=4,\dots,8\).",
 c=r"A conditional PMF by counting equally likely sequences.", th=TH_COND, h=r"There are \(\binom42=6\) sequences with exactly two heads. In how many does the first toss land tails?",
 s=[(r"Sequences of 4 tosses with exactly 2 heads: \(HHTT, HTHT, HTTH, THHT, THTH, TTHH\). That is 6, each equally likely.", r"\(f_X(2)=\tfrac{6}{16}\), and every sequence has the same chance."), (r"\(Y=0\) means the first toss is a tail: \(THHT, THTH, TTHH\). That is 3.", r"Zero heads before the first tail."), (r"\(f_{Y\mid X=2}(0)=\tfrac36=\tfrac12\).", r"Favourable over the conditioned sequences.")],
 w=r"Option D, \(\tfrac12=\tfrac{k-2}{k}\) with \(k=4\).", x=[r"A different fraction; the count over 6 sequences is 3.", r"That would need 0.75 of 6 sequences.", r"Cannot be: \(Y=0\) needs a first tail.", None],
 tr=r"Dividing by \(2^4\) or by 16 instead of by the 6 sequences with two heads.",
 v=[(r"\(f_{Y\mid X=2}(1)\)", r"First toss \(H\), second \(T\): \(HTHT,HTTH\): \(\tfrac26=\tfrac13\)."), (r"\(f_{Y\mid X=2}(2)\)", r"\(HHTT\): \(\tfrac16\). The three add to 1."), (r"\(k=6\)", r"\(\tfrac{k-2}{k}=\tfrac46=\tfrac23\).")],
 p=dict(t='num', q=r"Tossing 5 times, find \(f_{Y\mid X=2}(0)\) (4 decimals).", a=round(float(g8(5)), 4), tol=0.001, e=r"\(\tfrac{k-2}{k}=\tfrac35=0.6\)."),
 r=[r"Condition = a list of sequences.", r"Count the favourable ones.", r"Divide: favourable over list."], k=r"**'List the conditioned world, count inside it.'**")
# ---- GA9
def g9(k):
    A, B, C = k, k - 1, k - 2; n = A + B + C
    return F(A * B, math.comb(n, 2))
for k_ in range(3, 9): chk(g9(k_) == F(2 * k_, 9 * k_ - 12))
Q(src='GA', n=9, t='num', lesson='w1-joint', q=r"From a group of \(k\) members of party \(A\), \(k-1\) of party \(B\) and \(k-2\) of party \(C\), a committee of two is chosen uniformly at random. \(X\) is the number of \(A\) members and \(Y\) the number of \(B\) members on the committee. Take \(k=3\) and find \(f_{XY}(1,1)\).", a=float(g9(3)), tol=0.006, ans=r"\(0.4\)",
 note=r"On the portal \(k\) takes the values 3 to 8. The key's formula is \(\tfrac{2k}{9k-12}\); we verified it for all of them and solve \(k=3\), which is the case the solution works out.",
 c=r"A joint PMF cell by counting a committee.", th=TH_JOINT, h=r"With \(k=3\): 3 from \(A\), 2 from \(B\), 1 from \(C\). How many committees have one \(A\) and one \(B\)?",
 s=[(r"The group has \(3+2+1=6\) people, so \(\binom62=15\) equally likely committees.", r"Count all outcomes."), (r"One \(A\) and one \(B\): \(\binom31\binom21=6\) committees.", r"Choose one of each type."), (r"\(f_{XY}(1,1)=\tfrac6{15}=0.4\).", r"Favourable over total.")],
 w=r"\(0.4\).", x=[(r"0.2", r"that is \(\tfrac{3}{15}\), counting only half the pairs"), (r"0.6", r"that is \(1-0.4\)")],
 tr=r"Counting ordered pairs in the numerator (12) but unordered in the denominator (15).",
 v=[(r"\(k=4\)", r"\(\tfrac{2\cdot4}{36-12}=\tfrac8{24}=\tfrac13\)."), (r"\(f_{XY}(2,0)\) with \(k=3\)", r"\(\tfrac{\binom32}{15}=\tfrac3{15}=0.2\)."), (r"\(f_{XY}(0,2)\) with \(k=3\)", r"\(\tfrac{\binom22}{15}=\tfrac1{15}\).")],
 p=dict(t='num', q=r"With \(k=5\), find \(f_{XY}(1,1)\) (4 decimals).", a=round(float(g9(5)), 4), tol=0.001, e=r"\(\tfrac{2\cdot5}{45-12}=\tfrac{10}{33}\approx0.3030\)."),
 r=[r"Total committees \(\binom n2\).", r"Favourable: choose one of each type.", r"Divide."], k=r"**'One from each group: multiply the sizes.'**")
chk(g9(3) == F(2, 5) and g9(4) == F(1, 3) and F(math.comb(3, 2), 15) == F(1, 5) and g9(5) == F(10, 33))
# ---- GA10 coin k tosses then N more
def g10(k):
    return sum(F(math.comb(k, n), 2 ** k) * F(math.comb(n, 4 - n), 2 ** n) for n in range(2, 5))
for k_ in range(4, 9):
    chk(g10(k_) == F(1, 2 ** (k_ + 2)) * (F(k_ * (k_ - 1), 2) + F(k_ * (k_ - 1) * (k_ - 2), 4) + F(k_ * (k_ - 1) * (k_ - 2) * (k_ - 3), 96)))
chk(g10(5) == F(105, 512))
Q(src='GA', n=10, t='num', lesson='w1-cond', q=r"A fair coin is tossed 5 times and the number of heads, \(N\), is counted. The coin is then tossed \(N\) more times. Find the probability that heads appear a total of four times in the whole process (2 decimals).", a=float(g10(5)), tol=0.006, ans=r"\(\tfrac{105}{512}\approx0.21\)",
 note=r"The answer key prints 0.20, but its own working \(\tfrac1{2^7}[10+15+1.25]=\tfrac{26.25}{128}\) equals \(\tfrac{105}{512}=0.2051\), which rounds to 0.21. The portal accepts a range, so both are fine. The key's solution also mentions five tosses while the parameter list says \(k=4\) to 8.",
 c=r"A two-stage experiment: total probability over the first stage.", th=TH_CHAIN, h=r"Four heads in total needs \(N\) first-stage heads plus \(4-N\) second-stage heads. Which \(N\) are possible?",
 s=[(r"Let \(X\) be heads in the second stage. Given \(N=n\), \(X\sim\operatorname{Binomial}(n,\tfrac12)\). Total heads are \(N+X\).", r"Second stage is conditional on the first."), (r"\(N+X=4\) with \(X\le N\) means \((N,X)=(2,2),\ (3,1),\ (4,0)\). \(N=5\) would need \(X=-1\) and \(N\le1\) cannot reach 4.", r"List the pairs."), (r"\(f_N(n)=\binom5n/32\). So \(\Pr=\tfrac{10}{32}\cdot\tfrac14+\tfrac{10}{32}\cdot\tfrac38+\tfrac5{32}\cdot\tfrac1{16}=\tfrac{105}{512}\).", r"Chain rule for each pair, then add."), (r"\(\tfrac{105}{512}\approx0.2051\), which is 0.21 to two decimals.", r"Convert.")],
 w=r"\(\tfrac{105}{512}\approx0.21\).", x=[(r"0.20", r"the key's printed value; the exact value is \(0.2051\)"), (r"0.31", r"that is \(\tfrac{10}{32}\), the chance \(N=2\) alone")],
 tr=r"Forgetting one of the three ways to reach four heads, or using the wrong binomial for the second stage.",
 v=[(r"Total of 3 heads", r"Pairs \((N,X)\) are \((2,1)\) and \((3,0)\): \(\tfrac{10}{32}\cdot\tfrac12+\tfrac{10}{32}\cdot\tfrac18=\tfrac{25}{128}\)."), (r"\(k=4\) first tosses", r"The same sum with \(\binom4n/16\) in place of \(\binom5n/32\)."), (r"Total of 0 heads", r"\(N=0\) only: \(\tfrac1{32}\).")],
 p=dict(t='num', q=r"Toss a fair coin 3 times to get \(N\), then toss \(N\) more times. Find the probability of exactly 2 heads in total (4 decimals).", a=round(float(sum(F(math.comb(3, n), 8) * F(math.comb(n, 2 - n), 2 ** n) for n in range(1, 3))), 4), tol=0.001, e=r"Pairs \((N,X)=(1,1),(2,0)\): \(\tfrac38\cdot\tfrac12+\tfrac38\cdot\tfrac14=\tfrac9{32}=0.2812\)."),
 r=[r"Condition on the first stage.", r"List the ways to reach the total.", r"Add the branches."], k=r"**'Branch on the first stage, add the branches.'**")
chk(sum(x + y for x in range(3) for y in range(4)) == 30 and sum(x + 2 * y for x in range(3) for y in range(4)) == 48)
# ---- GA11 dice multinomial
g11 = F(math.comb(5, 1) * math.comb(4, 1) * 4 ** 3, 6 ** 5); chk(g11 == F(40, 243) and round(float(g11), 3) == 0.165 and round(float(g11), 4) == 0.1646)
Q(src='GA', n=11, t='num', lesson='w1-marginal', q=r"A fair six-sided die is rolled five times independently. \(X\) is the number of 1s and \(Y\) the number of 6s. Find \(\Pr(X=1,Y=1)\) (3 decimals).", a=float(g11), tol=0.002, ans=r"\(\tfrac{40}{243}\approx0.165\)",
 note=r"The key prints 0.164, which truncates \(0.16461\). Rounded to 3 decimals the value is 0.165. The portal's accepted range covers both.",
 c=r"A joint PMF cell of three outcome types (multinomial counting).", th=TH_JOINT, h=r"Pick which roll is the 1, which roll is the 6, and what the other three rolls can be.",
 s=[(r"Each roll is a 1 w.p. \(\tfrac16\), a 6 w.p. \(\tfrac16\), or 'other' (2 to 5) w.p. \(\tfrac46=\tfrac23\).", r"Three types of outcome."), (r"Choose which roll is the 1 (5 ways) and which of the remaining four is the 6 (4 ways): \(5\cdot4=20\) arrangements.", r"Each arrangement has the same chance."), (r"One arrangement: \(\tfrac16\cdot\tfrac16\cdot(\tfrac23)^3=\tfrac{1}{36}\cdot\tfrac8{27}\).", r"Independent rolls multiply."), (r"\(\Pr=20\cdot\tfrac{8}{36\cdot27}=\tfrac{160}{972}=\tfrac{40}{243}\approx0.1646\), which is 0.165 to three decimals.", r"Arrangements times the chance of one.")],
 w=r"\(\tfrac{40}{243}\approx0.165\).", x=[(r"0.0823", r"counted only 10 arrangements (unordered), but the 1 and the 6 are different, so order matters: 20"), (r"0.0412", r"forgot the arrangements entirely: that is a single sequence")],
 tr=r"Using \(\binom51\binom41\) correctly but leaving out the factor \((\tfrac23)^3\) for the other three rolls.",
 v=[(r"\(\Pr(X=2,Y=0)\)", r"\(\tfrac{5!}{2!0!3!}(\tfrac16)^2(\tfrac56)^3=10\cdot\tfrac{125}{7776}\)."), (r"\(\Pr(X=0)\)", r"\((\tfrac56)^5\approx0.4019\)."), (r"Sum over \(Y\) for \(X=1\)", r"The marginal of \(X\) is \(\operatorname{Binomial}(5,\tfrac16)\): \(5\cdot\tfrac16(\tfrac56)^4\approx0.4019\).")],
 p=dict(t='num', q=r"Rolling a fair die 4 times, find \(\Pr(X=1,Y=1)\) for 1s and 6s (4 decimals).", a=round(float(F(4 * 3 * 16, 6 ** 4)), 4), tol=0.001, e=r"\(4\cdot3\cdot\tfrac1{36}\cdot(\tfrac23)^2=\tfrac{12}{36}\cdot\tfrac49=\tfrac{4}{27}\approx0.1481\)."),
 r=[r"Three types: 1, 6, other.", r"Count arrangements (ordered choices).", r"Multiply by the chance of one arrangement."], k=r"**'Arrange the special rolls, fill the rest.'**")
chk(F(4 * 3 * 4 ** 2, 6 ** 4) == F(4, 27) and abs(GA[-1]['p']['a'] - 0.1481) < 1e-4 and F(10 * 125, 7776) == F(1250, 7776))
# ---- GA12 uniform on integer region
pts = [(x, y) for y in (-1, 0, 1) for x in range(-6, 7) if -2 <= x + y <= 2]; chk(len(pts) == 15)
fx = {x: F(sum(1 for p in pts if p[0] == x), 15) for x in range(-3, 4)}; chk(fx == {-3: F(1, 15), -2: F(2, 15), -1: F(3, 15), 0: F(3, 15), 1: F(3, 15), 2: F(2, 15), 3: F(1, 15)})
GRID12 = {(x, y): F(1, 15) for (x, y) in pts}
def mk12(d): return r"\(\begin{array}{c|ccccccc}x&" + '&'.join(str(x) for x in range(-3, 4)) + r"\\\hline f_X(x)&" + '&'.join(tx(d[x]) for x in range(-3, 4)) + r"\end{array}\)"
o12 = [fx, {x: F(1, 7) for x in range(-3, 4)}, {-3: F(0), -2: F(1, 5), -1: F(1, 5), 0: F(1, 5), 1: F(1, 5), 2: F(1, 5), 3: F(0)}, {-3: F(3, 15), -2: F(2, 15), -1: F(1, 15), 0: F(3, 15), 1: F(1, 15), 2: F(2, 15), 3: F(3, 15)}]
Q(src='GA', n='12(i)', lesson='w1-marginal', q=r"\(X\) and \(Y\) are uniformly distributed over the integer pairs \((x,y)\) with \(-1\le y\le1\) and \(-2\le x+y\le2\). Find the marginal PMF of \(X\) (values listed for \(x=-3,\dots,3\)).", o=[mk12(d) for d in o12], a=0,
 note=r"The official solution prints the table and the PMF but not the options. The options here are reconstructed, and the correct one is the official PMF.",
 c=r"A marginal PMF of a uniform distribution over a pattern of integer points: count points per column.", th=TH_MARG, h=r"List the points for \(y=-1,0,1\) and count how many land on each \(x\).",
 s=[(r"For \(y=-1\): \(x\in\{-1,0,1,2,3\}\). For \(y=0\): \(x\in\{-2,\dots,2\}\). For \(y=1\): \(x\in\{-3,\dots,1\}\).", r"Solve \(-2\le x+y\le2\) for \(x\)."), (r"That is \(5+5+5=15\) points, each \(\tfrac1{15}\).", r"Uniform."), (r"Count points per \(x\): \(x=\pm3\): 1, \(x=\pm2\): 2, \(x=-1,0,1\): 3.", r"The column totals of the table."), (r"Divide by 15: \(\tfrac1{15},\tfrac2{15},\tfrac3{15},\tfrac3{15},\tfrac3{15},\tfrac2{15},\tfrac1{15}\). They add to 1 ✓.", r"Marginal.")],
 w=r"Option A.", x=[None, r"Uniform on 7 values is wrong: columns have different numbers of points.", r"Gives 0 to \(x=\pm3\), but those values occur.", r"Puts the most mass at the ends, but the middle values \(-1,0,1\) have the most points."],
 tr=r"Assuming the marginal of a uniform pair is uniform. It is uniform only if every column has the same number of points.",
 v=[(r"Marginal of \(Y\)", r"Each row has 5 points: \(f_Y(y)=\tfrac5{15}=\tfrac13\) for \(y=-1,0,1\) (part ii)."), (r"\(\Pr(X\ge2)\)", r"\(\tfrac2{15}+\tfrac1{15}=\tfrac15\)."), (r"Change to \(-1\le x+y\le1\)", r"Each row has 3 points, 9 points in total, and \(f_X\) changes accordingly.")],
 p=dict(t='num', q=r"Same distribution. Find \(\Pr(X=0)\) (4 decimals).", a=round(float(fx[0]), 4), tol=0.001, e=r"Three points have \(x=0\): \(\tfrac3{15}=0.2\)."),
 r=[r"List the points row by row.", r"Count per column.", r"Divide by the total."], k=r"**'Count points per column.'**")
chk(all(abs(sum(d.values()) - 1) == 0 for d in o12[:2]) and sum(o12[3].values()) == 1 and sum(o12[2].values()) == 1)
Q(src='GA', n='12(ii)', lesson='w1-marginal', q=r"For the same \(X,Y\) (uniform on integer pairs with \(-1\le y\le1\), \(-2\le x+y\le2\)), find the marginal PMF of \(Y\).", o=[r"\(\tfrac13\) for \(y=-1,0,1\)", r"\(\tfrac15\) for \(y=-1,0,1\)", r"\(\tfrac1{15}\) for \(y=-1,0,1\)", r"\(\tfrac{y+2}{6}\) for \(y=-1,0,1\)"], a=0,
 note=r"Options reconstructed (the official solution prints only \(f_Y(y)=\tfrac13\) for \(y=-1,0,1\)).",
 c=r"A marginal where every row has the same number of points.", th=TH_MARG, h=r"How many integer points are in each row \(y=-1,0,1\)?",
 s=[(r"Every row has 5 points: \(x\) runs over 5 consecutive integers for each \(y\).", r"From part (i)."), (r"\(f_Y(y)=\tfrac5{15}=\tfrac13\).", r"Row total.")],
 w=r"Option A.", x=[None, r"That would need 3 points per row; there are 5.", r"That is a single cell.", r"Does not add to 1 and is not constant."],
 tr=r"Expecting a non-uniform marginal because the \(X\) marginal is non-uniform.",
 v=[(r"\(\Pr(Y=0)\)", r"\(\tfrac13\)."), (r"\(\Pr(Y\ge0)\)", r"\(\tfrac23\)."), (r"Is \(Y\) uniform?", r"Yes: \(\operatorname{Uniform}\{-1,0,1\}\).")],
 p=dict(t='num', q=r"Same distribution. Find \(\Pr(Y\le0)\) (4 decimals).", a=round(2 / 3, 4), tol=0.001, e=r"\(\tfrac13+\tfrac13=0.6667\)."),
 r=[r"Row totals give the marginal of \(Y\).", r"Equal row counts give a uniform marginal.", r"Check that it adds to 1."], k=r"**'Same count per row, uniform marginal.'**")
# ---- GA13
f13 = lambda x, y: F(3 * x + y, 36)
chk(sum(f13(x, y) for x in range(3) for y in range(3)) == 1)
g13 = f13(1, 2) / sum(f13(x, 2) for x in range(3)); chk(g13 == F(1, 3) and sum(f13(x, 2) for x in range(3)) == F(5, 12))
Q(src='GA', n=13, t='num', lesson='w1-cond', q=r"The joint PMF of two discrete random variables is \(f_{XY}(x,y)=\tfrac1{36}(3x+y)\) for \(x,y\in\{0,1,2\}\), and 0 otherwise. What is the value of \(\Pr(0\lt X\lt2\mid Y\gt1)\)? (2 decimals)", a=float(g13), tol=0.03, ans=r"\(0.33\) (accepted range 0.30 to 0.36)",
 note=r"The question as printed says \(\Pr(0\lt X\lt2\mid X\gt1)\), which would be 0 because no value of \(X\) is both below 2 and above 1. The official solution computes \(\Pr(0\lt X\lt2\mid Y\gt1)\), so that is what is asked here.",
 c=r"A conditional probability of an event given an event.", th=TH_COND, h=r"\(Y\gt1\) means \(Y=2\) only. \(0\lt X\lt2\) means \(X=1\) only.",
 s=[(r"\(0\lt X\lt2\) is \(X=1\), and \(Y\gt1\) is \(Y=2\) (the values are integers in \(\{0,1,2\}\)).", r"Translate to values."), (r"\(\Pr(X=1,Y=2)=f_{XY}(1,2)=\tfrac{3+2}{36}=\tfrac5{36}\).", r"A single joint cell."), (r"\(\Pr(Y=2)=\tfrac{(0+2)+(3+2)+(6+2)}{36}=\tfrac{15}{36}=\tfrac5{12}\).", r"Row total."), (r"\(\dfrac{5/36}{15/36}=\tfrac13\approx0.33\).", r"Cell over row total.")],
 w=r"\(\tfrac13\approx0.33\).", x=[(r"0.14", r"that is the joint cell \(\tfrac5{36}\), not divided by the condition"), (r"0.42", r"that is \(\tfrac5{12}\), the denominator")],
 tr=r"Reading the printed condition literally (an impossible event) instead of the intended one.",
 v=[(r"\(\Pr(X=2\mid Y=2)\)", r"\(\tfrac{8/36}{15/36}=\tfrac8{15}\)."), (r"\(\Pr(X\ge1\mid Y\ge1)\)", r"Need rows \(Y=1,2\): compute both totals first."), (r"\(\Pr(Y=2\mid X=1)\)", r"Column \(X=1\): \(\tfrac3{36},\tfrac4{36},\tfrac5{36}\), total \(\tfrac{12}{36}\): \(\tfrac5{12}\).")],
 p=dict(t='num', q=r"Same PMF. Find \(\Pr(X=2\mid Y\ge1)\) (4 decimals).", a=round(float(sum(f13(2, y) for y in (1, 2)) / sum(f13(x, y) for x in range(3) for y in (1, 2))), 4), tol=0.001, e=r"Numerator \(\tfrac{7+8}{36}=\tfrac{15}{36}\). Denominator: rows \(Y=1,2\) hold \(\tfrac{(1+4+7)+(2+5+8)}{36}=\tfrac{27}{36}\). So \(\tfrac{15}{27}=0.5556\)."),
 r=[r"Translate the conditions to values.", r"Joint cell over condition total.", r"Check which condition the question really means."], k=r"**'Cell over the condition.'**")
chk(f13(2, 2) / sum(f13(x, 2) for x in range(3)) == F(8, 15) and sum(f13(x, 1) + f13(x, 2) for x in range(3)) == F(27, 36) and sum(f13(2, y) for y in (1, 2)) == F(15, 36))
# ---- GA14
C3 = {}
for o, x, y in coins3():
    y = 0 if 'H' not in o else (o.index('H') + 1)
    C3[(x, y)] = C3.get((x, y), 0) + F(1, 8)
wrong_a = dict(C3); wrong_a[(2, 1)], wrong_a[(2, 2)] = F(1, 8), F(1, 4)
wrong_b = dict(C3); wrong_b[(0, 0)] = F(0); wrong_b[(0, 3)] = F(1, 8)
wrong_c = {(x, {1: 1, 2: 3, 3: 2, 0: 0}[y] if y else 0): v for (x, y), v in C3.items()}
for d in (wrong_a, wrong_b, wrong_c): chk(d != C3 and total(d) == 1)
Q(src='GA', n=14, lesson='w1-joint', q=r"A fair coin is tossed three times. \(X\) is the number of heads, and \(Y=0\) if there are no heads, \(Y=1,2,3\) if the first head appears on toss 1, 2, 3. Choose the correct joint PMF of \(X\) and \(Y\) (rows \(Y\), columns \(X\)).", o=[I_(tab(d, [0, 1, 2, 3], [0, 1, 2, 3])) for d in (wrong_a, C3, wrong_b, wrong_c)], a=1,
 note=r"The official solution PDF shows the correct table but not the answer options. The three wrong options here are reconstructed typical mistakes.",
 c=r"Build a joint table from the 8 outcomes.", th=TH_JOINT, h=r"List the 8 outcomes with \((X,Y)\). Which cell gets two outcomes?",
 s=[(r"\(TTT\) gives \((0,0)\) and \(HHH\) gives \((3,1)\).", r"No heads means \(Y=0\)."), (r"\(HTT\): \((1,1)\); \(THT\): \((1,2)\); \(TTH\): \((1,3)\).", r"One head, first head at position 1, 2 or 3."), (r"\(HHT\) and \(HTH\) both give \((2,1)\): \(\tfrac28=\tfrac14\). \(THH\) gives \((2,2)\): \(\tfrac18\).", r"Two heads: first head on toss 1 (two ways) or toss 2 (one way)."), (r"Every other cell is 0. The cells add to \(\tfrac18\cdot6+\tfrac14=1\).", r"Check normalisation.")],
 w=r"Option B.", x=[r"Puts \(\tfrac18\) at \((2,1)\) and \(\tfrac14\) at \((2,2)\): the two-way cell is at \(Y=1\), since \(HHT\) and \(HTH\) both start with a head.", None, r"Moves the all-tails outcome to \((0,3)\), but no heads means \(Y=0\).", r"Swaps the labels for first head on toss 2 and toss 3."],
 tr=r"Misplacing the cell that collects two outcomes. Count outcomes per cell before writing the table.",
 v=[(r"\(\Pr(X=2)\)", r"Column \(X=2\): \(\tfrac14+\tfrac18=\tfrac38\)."), (r"\(\Pr(Y=1)\)", r"Row \(Y=1\): \(\tfrac18+\tfrac14+\tfrac18=\tfrac12\)."), (r"\(f_{X\mid Y=1}(2)\)", r"\(\tfrac{1/4}{1/2}=\tfrac12\).")],
 p=dict(t='num', q=r"Same experiment. Find \(f_{Y\mid X=1}(2)\) (4 decimals).", a=round(float(C3[(1, 2)] / sum(v for (x, y), v in C3.items() if x == 1)), 4), tol=0.001, e=r"Column \(X=1\) has three cells of \(\tfrac18\), total \(\tfrac38\): \(\tfrac13\approx0.3333\)."),
 r=[r"List outcomes with both values.", r"Count outcomes per cell.", r"Check cells add to 1."], k=r"**'Outcomes per cell, then divide by 8.'**")
# ---- GA15 candies
cd = {}; cx = {}
for o in itertools.product((1, 2, 3), repeat=3):
    x1 = o.count(1); n = len(set(o)); x2 = o.count(2)
    cd[(n, x1)] = cd.get((n, x1), 0) + F(1, 27); cx[(x2, x1)] = cx.get((x2, x1), 0) + F(1, 27)
def rows(m): return {(c, r): F(v, 27) for r, row in enumerate(m) for c, v in enumerate(row)}
def mk15(rows_):  # rows_: X1 = 0..3 ; columns N = 1..3
    return {(n, x1): F(v, 27) for x1, row in enumerate(rows_) for n, v in zip((1, 2, 3), row)}
A15 = mk15([[2, 6, 0], [0, 2, 6], [0, 6, 0], [1, 0, 4]]); B15 = mk15([[2, 6, 0], [0, 6, 6], [0, 6, 0], [1, 0, 0]])
C15 = mk15([[2, 5, 0], [0, 6, 5], [0, 8, 0], [1, 0, 0]]); D15 = mk15([[2, 6, 0], [0, 6, 5], [0, 7, 0], [1, 0, 0]])
chk({k: v for k, v in cd.items()} == {k: v for k, v in B15.items() if v})
def T15(d): return I_(tab(d, [1, 2, 3], [0, 1, 2, 3], xn='N', yn='X_1'))
Q(src='GA', n='15(i)', lesson='w1-joint', q=r"A teacher puts three candies into three boxes, each candy independently and uniformly likely to go into any box. \(X_i\) is the number of candies in Box \(i\), and \(N\) is the number of boxes that contain at least one candy. Obtain the joint distribution of \((X_1,N)\) (rows \(X_1\), columns \(N\)).", o=[T15(d) for d in (A15, B15, C15, D15)], a=1,
 c=r"A joint table of a count and a derived quantity, from \(3^3=27\) equally likely placements.", th=TH_JOINT, h=r"Count placements for a few cells, for example \((X_1,N)=(0,1),(0,2),(1,3)\). A wrong option usually differs in one cell.",
 s=[(r"There are \(3^3=27\) equally likely placements.", r"Each candy has 3 choices."), (r"\((0,1)\): all three candies in Box 2 or all in Box 3, so 2 placements: \(\tfrac2{27}\). \((0,2)\): Box 1 empty and both other boxes used: \(2^3-2=6\) placements: \(\tfrac6{27}\). \((0,3)\) is impossible.", r"Box 1 empty means each candy chooses between two boxes."), (r"\((1,2)\): one candy in Box 1 (3 choices of which), the other two in the same other box (2 choices): \(6\). \((1,3)\): the three candies go to three different boxes: \(3!=6\).", r"Place the candy in Box 1 first."), (r"\((2,2)\): two candies in Box 1 (3 ways to pick them) and the third in either other box (2 ways): 6. \((3,1)\): all in Box 1: 1. The other cells are 0, and the 27 placements are all accounted for.", r"Check that the cells add to 1.")],
 w=r"Option B.", x=[r"Cells \((1,2)\) and \((3,3)\) are wrong: \((1,2)\) is \(\tfrac6{27}\), and \((3,3)=0\) because three candies in Box 1 occupy one box.", None, r"Cells \((0,2)\), \((1,3)\), \((2,2)\) are wrong; they should be \(\tfrac6{27},\tfrac6{27},\tfrac6{27}\).", r"Cells \((1,3)\) and \((2,2)\) are wrong: both should be \(\tfrac6{27}\)."],
 tr=r"All four tables add to 1, so normalisation will not rule any out. Compare the cells that differ between options and count placements for exactly those cells.",
 v=[(r"\(\Pr(N=3)\)", r"Column \(N=3\): \(0+\tfrac6{27}+0+0=\tfrac6{27}=\tfrac29\)."), (r"\(\Pr(X_1=0)\)", r"Row \(X_1=0\): \(\tfrac{2+6}{27}=\tfrac8{27}\)."), (r"\(f_{N\mid X_1=1}(3)\)", r"\(\tfrac{6/27}{12/27}=\tfrac12\).")],
 p=dict(t='num', q=r"Same experiment. Find \(\Pr(N=1)\) (4 decimals).", a=round(float(F(3, 27)), 4), tol=0.001, e=r"All three candies in the same box: 3 placements, \(\tfrac3{27}=\tfrac19\approx0.1111\)."),
 r=[r"27 equally likely placements.", r"Count placements per cell.", r"Compare cells that differ between options."], k=r"**'Count the cells that differ.'**")
chk(all(sum(d.values()) == 1 for d in (A15, B15, C15, D15)) and len({tuple(sorted(d.items())) for d in (A15, B15, C15, D15)}) == 4)
def mk152(rows_):  # rows: X1 = 0..3, columns X2 = 0..3
    return {(x2, x1): F(v, 27) for x1, row in enumerate(rows_) for x2, v in enumerate(row)}
OA = mk152([[1, 3, 3, 1], [3, 6, 3, 0], [3, 3, 0, 0], [1, 0, 0, 0]])
MB = [[1, 3, 3, 1], [3, 0, 3, 6], [3, 3, 0, 0], [1, 0, 0, 0]]  # option (b) as printed: rows X2, columns X1
OB = mk152([[MB[b][a] for b in range(4)] for a in range(4)])  # redrawn with X1 down the side
OC = mk152([[1, 3, 3, 0], [3, 6, 3, 1], [3, 3, 0, 0], [1, 0, 0, 0]])
chk({k: v for k, v in OA.items() if v} == cx and sum(OA.values()) == 1 and OB != OA and OC != OA)
Q(src='GA', n='15(ii)', lesson='w1-joint', q=r"Same experiment (three candies, three boxes). Obtain the joint distribution of \((X_1,X_2)\), the numbers of candies in Box 1 and Box 2 (rows \(X_1\), columns \(X_2\)).",
 o=[I_(tab(OA, [0, 1, 2, 3], [0, 1, 2, 3], xn='X_2', yn='X_1')), I_(tab(OB, [0, 1, 2, 3], [0, 1, 2, 3], xn='X_2', yn='X_1')), I_(tab(OC, [0, 1, 2, 3], [0, 1, 2, 3], xn='X_2', yn='X_1')), r"Insufficient information"], a=0,
 note=r"In the original option (b) the table is labelled with \(X_1\) across the top and \(X_2\) down the side. To compare options fairly all three tables are drawn here with \(X_1\) down the side.",
 c=r"A joint PMF of two counts (a multinomial table).", th=TH_JOINT, h=r"Count placements: \(X_1=a\) and \(X_2=b\) needs \(a+b\le3\), and the rest go to Box 3. The number of placements is \(\tfrac{3!}{a!\,b!\,(3-a-b)!}\).",
 s=[(r"\((0,0)\): all in Box 3: 1. \((0,1)\): 3. \((0,2)\): 3. \((0,3)\): 1.", r"Multinomial counts \(\tfrac{3!}{a!b!c!}\)."), (r"\((1,0)\): 3. \((1,1)\): 6. \((1,2)\): 3. \((1,3)\): 0, since \(1+3\gt3\).", r"Cells with \(a+b\gt3\) are impossible."), (r"\((2,0)\): 3. \((2,1)\): 3. \((3,0)\): 1. All others 0.", r"Same counts."), (r"Divide by 27. The cells add to \(\tfrac{27}{27}=1\), matching option A.", r"Check normalisation.")],
 w=r"Option A: a full multinomial table, every cell \(\tfrac{3!}{a!b!(3-a-b)!}/27\).", x=[None, r"Option B has a 0 at \((1,1)\), but one candy in each of Boxes 1 and 2 and one in Box 3 has \(6\) placements. It also has \(\tfrac6{27}\) at \((3,1)\), which would need four candies.", r"Option C puts \(\tfrac1{27}\) at \((1,3)\), which would need four candies, and 0 at \((0,3)\), which should be \(\tfrac1{27}\).", r"The setup (uniform, independent candies) fully determines the table."],
 tr=r"Marking impossible cells such as \((1,3)\) as positive: the two boxes together cannot hold more than 3.",
 v=[(r"\(\Pr(X_1=X_2)\)", r"\(\tfrac{1+6}{27}=\tfrac7{27}\)."), (r"\(f_{X_1}(1)\)", r"Row \(X_1=1\): \(\tfrac{3+6+3}{27}=\tfrac{12}{27}\), which is \(\operatorname{Binomial}(3,\tfrac13)\)."), (r"\(f_{X_2\mid X_1=1}(1)\)", r"\(\tfrac{6/27}{12/27}=\tfrac12\).")],
 p=dict(t='num', q=r"Same experiment. Find \(\Pr(X_1=1,\ X_2=1)\) (4 decimals).", a=round(float(F(6, 27)), 4), tol=0.001, e=r"\(\tfrac{3!}{1!1!1!}=6\) placements out of 27: \(0.2222\)."),
 r=[r"Multinomial count for each cell.", r"Impossible cells are 0.", r"Cells add to 1."], k=r"**'Cell = 3! over the factorials, over 27.'**")
# ---- GA16
k16 = 12; f16 = lambda x, y: F(3 * x + y, k16)
chk(sum(f16(x, y) for x in (0, 1) for y in (1, 2)) == 1 and f16(1, 2) / sum(f16(x, 2) for x in (0, 1)) == F(5, 7) and f16(1, 2) == F(5, 12))
Q(src='GA', n='16(I)', lesson='w1-joint', q=r"The joint PMF of two discrete random variables is \(f_{XY}(x,y)=\tfrac{3x+y}{k}\) for \(x\in\{0,1\}\) and \(y\in\{1,2\}\), and 0 otherwise. Find \(k\).", o=[r"\(k=8\)", r"\(k=10\)", r"\(k=12\)", r"\(k=14\)"], a=2,
 note=r"The official version is fill-in-the-blank: choose an option number for each of A, B, C, D in the working \(\sum_{x,y}f_{XY}(x,y)=1\), then \(f_{XY}(0,1)+f_{XY}(0,2)+\cdots\). The correct options for blanks A, B, C, D are 4, 1, 9 and 8, which stand for \(f_{XY}(x,y)\), \(f_{XY}(0,2)\), \(\tfrac4k\) and 12. Here the same working is asked as a multiple choice for \(k\).",
 c=r"Normalisation with an unknown constant.", th=TH_JOINT, h=r"Write the four cells and add them.",
 s=[(r"The four cells: \(f_{XY}(0,1)=\tfrac1k\), \(f_{XY}(0,2)=\tfrac2k\), \(f_{XY}(1,1)=\tfrac4k\), \(f_{XY}(1,2)=\tfrac5k\).", r"Plug \((x,y)\) into \(\tfrac{3x+y}{k}\)."), (r"They add to \(\tfrac{1+2+4+5}{k}=\tfrac{12}{k}\).", r"Add the cells."), (r"Set \(\tfrac{12}k=1\), so \(k=12\).", r"Total probability is 1.")],
 w=r"\(k=12\).", x=[r"Cells would add to \(\tfrac{12}8\gt1\).", r"Cells would add to \(\tfrac{12}{10}\gt1\).", None, r"Cells would add to \(\tfrac{12}{14}\lt1\)."],
 tr=r"Adding only some cells, or mixing up which cell gets which numerator.",
 v=[(r"\(y\in\{0,1,2\}\) instead", r"Numerators \(0,1,2,3,4,5\) add to 15: \(k=15\)."), (r"\(\tfrac{2x+y}{k}\) on the same cells", r"\(1+2+3+4=10\), so \(k=10\)."), (r"\(\Pr(X=1)\)", r"\(\tfrac{4+5}{12}=\tfrac34\).")],
 p=dict(t='num', q=r"\(f_{XY}=\tfrac{x+y}{k}\) for \(x,y\in\{0,1,2\}\). Find \(k\).", a=float(sum(x + y for x in range(3) for y in range(3))), tol=0.01, e=r"The numerators add to \(0+1+2+1+2+3+2+3+4=18\), so \(k=18\)."),
 r=[r"Write every cell.", r"Add them.", r"Set the sum to 1."], k=r"**'Write the cells, add, set to one.'**")
chk(sum(x + y for x in (0, 1) for y in (0, 1, 2)) == 9 and sum(2 * x + y for x in (0, 1) for y in (1, 2)) == 10 and sum(x + y for x in range(3) for y in range(3)) == 18 and sum(3 * x + y for x in (0, 1) for y in (0, 1, 2)) == 0 + 1 + 2 + 3 + 4 + 5)
GA[-1]['v'][0] = (r"\(y\in\{0,1,2\}\) instead", r"Numerators \(0,1,2,3,4,5\) add to 15: \(k=15\).")
Q(src='GA', n='16(II)', t='num', lesson='w1-cond', q=r"With \(f_{XY}(x,y)=\tfrac{3x+y}{12}\) for \(x\in\{0,1\}\), \(y\in\{1,2\}\), find \(f_{X\mid Y=2}(1)\) (3 decimals).", a=float(F(5, 7)), tol=0.002, ans=r"\(\tfrac57\approx0.714\)",
 note=r"The official version is fill-in-the-blank. The correct options for blanks A, B, C, D are 3, 2, 5 and 6, which stand for \(f_{XY}(x,y)\), \(f_Y(y)\), \(\tfrac7{12}\) and \(\tfrac57\).",
 c=r"A conditional PMF: cell over the marginal of the given variable.", th=TH_COND, h=r"Row \(Y=2\) has two cells. Find them and their total.",
 s=[(r"\(f_{XY}(1,2)=\tfrac{3+2}{12}=\tfrac5{12}\) (blank A is the joint).", r"The numerator of a conditional is the joint cell."), (r"\(f_Y(2)=f_{XY}(0,2)+f_{XY}(1,2)=\tfrac2{12}+\tfrac5{12}=\tfrac7{12}\) (blank B is \(f_Y(y)\), blank C is \(\tfrac7{12}\)).", r"The denominator is the marginal of the given variable."), (r"\(f_{X\mid Y=2}(1)=\tfrac{5/12}{7/12}=\tfrac57\) (blank D).", r"Cell over row total.")],
 w=r"\(\tfrac57\approx0.714\).", x=[(r"0.417", r"that is the joint cell \(\tfrac5{12}\), not divided by \(f_Y(2)\)"), (r"0.286", r"that is \(f_{X\mid Y=2}(0)=\tfrac27\), the other value")],
 tr=r"Dividing by \(f_X\) instead of \(f_Y\) (the given variable's marginal).",
 v=[(r"\(f_{X\mid Y=2}(0)\)", r"\(\tfrac{2/12}{7/12}=\tfrac27\); with \(\tfrac57\) it adds to 1."), (r"\(f_{Y\mid X=1}(2)\)", r"Column \(X=1\): \(\tfrac4{12},\tfrac5{12}\), total \(\tfrac9{12}\): \(\tfrac59\)."), (r"\(f_{X\mid Y=1}(1)\)", r"Row \(Y=1\): \(\tfrac1{12},\tfrac4{12}\): \(\tfrac45\).")],
 p=dict(t='num', q=r"Same PMF. Find \(f_{Y\mid X=1}(2)\) (4 decimals).", a=round(float(F(5, 9)), 4), tol=0.001, e=r"\(\tfrac{5/12}{9/12}=\tfrac59\approx0.5556\)."),
 r=[r"Joint cell on top.", r"Marginal of the given variable at the bottom.", r"Check that the conditional adds to 1."], k=r"**'Joint on top, given's marginal underneath.'**")
chk(f16(0, 2) / sum(f16(x, 2) for x in (0, 1)) == F(2, 7) and f16(1, 2) / sum(f16(1, y) for y in (1, 2)) == F(5, 9))

from w3q import QUESTIONS
from w3p import PRACTICE
WEEK = dict(num=3, short='Expectation and variance', title='Expectation, variance, covariance, correlation and Chebyshev',
 blurb=r"""Week 3 turns a whole distribution into a few **numbers**. The **expected value** \(\mathbb{E}[X]\) is the average. The **variance** \(\operatorname{Var}(X)\) says how far values stray from it. **Covariance** and **correlation** say whether two variables move together. **Markov** and **Chebyshev** use only the mean and variance to put a guaranteed bound on rare events. Together with Week 4 this is about 30% of the quiz, so aim for fast, error-free routines: linearity, \(\mathbb{E}X^2-(\mathbb{E}X)^2\), and the bilinear rule for covariance.""",
 cheat=[r"\(\mathbb{E}[g(X)]=\sum g(t)p_X(t)\). Linearity: \(\mathbb{E}[aX+bY+c]=a\mathbb{E}X+b\mathbb{E}Y+c\) (always, no independence needed)",
  r"\(\operatorname{Var}(X)=\mathbb{E}X^2-(\mathbb{E}X)^2\) and \(\operatorname{Var}(aX+b)=a^2\operatorname{Var}X\)",
  r"Independent \(\Rightarrow\) \(\mathbb{E}[XY]=\mathbb{E}X\,\mathbb{E}Y\), \(\operatorname{Cov}=0\), and \(\operatorname{Var}(X+Y)=\operatorname{Var}X+\operatorname{Var}Y\)",
  r"\(\operatorname{Cov}(X,Y)=\mathbb{E}XY-\mathbb{E}X\,\mathbb{E}Y\), bilinear; \(\rho=\tfrac{\operatorname{Cov}}{\sigma_X\sigma_Y}\in[-1,1]\)",
  r"Means: Bernoulli \(p\), Binomial \(np\), Geometric \(\tfrac1p\), Poisson \(\lambda\), Uniform\(\{a..b\}\) \(\tfrac{a+b}2\). Variances: \(p(1-p)\), \(np(1-p)\), \(\tfrac{1-p}{p^2}\), \(\lambda\), \(\tfrac{(b-a+1)^2-1}{12}\)",
  r"Markov (\(X\ge0\)): \(\Pr(X\ge c)\le\tfrac{\mathbb{E}X}{c}\). Chebyshev: \(\Pr(\lvert X-\mu\rvert\ge c)\le\tfrac{\sigma^2}{c^2}\), inside: \(\ge1-\tfrac{\sigma^2}{c^2}\)"],
 formulas=[('Expected value of a function', r"$$\mathbb{E}[g(X)]=\sum_{t}g(t)\,p_X(t),\qquad \mathbb{E}[g(X,Y)]=\sum_{x,y}g(x,y)\,p_{XY}(x,y)$$"),
  ('Linearity', r"$$\mathbb{E}[aX+bY+c]=a\,\mathbb{E}[X]+b\,\mathbb{E}[Y]+c$$"),
  ('Variance', r"$$\operatorname{Var}(X)=\mathbb{E}[X^2]-\big(\mathbb{E}[X]\big)^2,\qquad \operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)$$"),
  ('Variance of a sum', r"$$\operatorname{Var}(X+Y)=\operatorname{Var}(X)+\operatorname{Var}(Y)+2\operatorname{Cov}(X,Y)$$"),
  ('Covariance and correlation', r"$$\operatorname{Cov}(X,Y)=\mathbb{E}[XY]-\mathbb{E}[X]\mathbb{E}[Y],\qquad \rho(X,Y)=\frac{\operatorname{Cov}(X,Y)}{\sqrt{\operatorname{Var}(X)\operatorname{Var}(Y)}}$$"),
  ('Variance of a product (independent)', r"$$\operatorname{Var}(XY)=\mathbb{E}[X^2]\,\mathbb{E}[Y^2]-\mathbb{E}[X]^2\,\mathbb{E}[Y]^2$$"),
  ('Markov', r"$$\Pr(X\ge c)\le\frac{\mathbb{E}[X]}{c}\quad(X\ge0,\ c\gt0)$$"),
  ('Chebyshev', r"$$\Pr(\lvert X-\mu\rvert\ge c)\le\frac{\sigma^2}{c^2},\qquad \Pr(\lvert X-\mu\rvert\lt c)\ge1-\frac{\sigma^2}{c^2}$$")],
 lastnight=[r"Linearity needs **no** independence. Use indicators to count (committees, coins, draws without replacement).",
  r"Variance: always \(\mathbb{E}X^2-(\mathbb{E}X)^2\). Coefficients get **squared**; independent variances add.",
  r"\(\operatorname{Var}(XY)\ne\operatorname{Var}X\operatorname{Var}Y\). Use second moments: \(\mathbb{E}X^2=\operatorname{Var}+\text{mean}^2\).",
  r"Fixed total (\(X+Y=\text{const}\)) means \(\rho=-1\). \(Y=aX+b\) means \(\rho=\pm1\).",
  r"Independent \(\Rightarrow\) uncorrelated, **not** the reverse.",
  r"Markov: non-negative variable, bound \(=\tfrac{\text{mean}}{\text{bar}}\). Chebyshev: centre the event at \(\mu\), bound \(=\tfrac{\sigma^2}{c^2}\), an **upper** bound for the outside and a **lower** bound for the inside."],
 unclear=[r"PA Q8: the official key prints \(1.47\) for \(\operatorname{SD}(XY)\). The exact value is \(\sqrt{630}/17=1.4765\), which rounds to \(1.48\). Both fall inside a normal accepted range.",
  r"GA Q16(i): the official solution prints \(\mathbb{E}[Z^2]=\tfrac{763}{36}\). The correct value is \(\tfrac{791}{36}\). The final answer \(1.97\) is still right (\(\tfrac{2555}{1296}\)).",
  r"GA Q13: the question says 'expected gain', but the key \(6\) is the expected prize value. The ticket price is not given, so there is nothing to subtract.",
  r"GA Q18: option D (\(\Pr(X\ge64)\le0.16\) by Markov) needs \(X\ge0\), which the question does not state. The official answer (A, B, D) treats \(X\) as non-negative.",
  r"GA Q19 is a fill-in-the-blank with numbered options (the key is options 5, 8, 11, 7, 9, 3 for blanks A to F). It is shown here as one numeric question, with the blanks listed in the note.",
  r"PA Q1: the options printed in the text extract are garbled. They were read from the PDF page: option C, \(\big(\tfrac14\big)^{10}\), is the key.",
  r"GA Q11 refers to 'Table 4.1.A', a leftover label. The table is the one printed in the question."],
 gloss=[(r"Expected value \(\mathbb{E}[X]\)", r"The probability-weighted average of the values of \(X\): the long-run average."),
  (r"Linearity of expectation", r"\(\mathbb{E}[aX+bY]=a\mathbb{E}X+b\mathbb{E}Y\). It holds for any \(X,Y\)."),
  (r"Indicator variable", r"A variable that is 1 if an event happens and 0 otherwise. Its mean is the event's probability."),
  (r"Variance \(\operatorname{Var}(X)\)", r"The average squared distance from the mean: \(\mathbb{E}X^2-(\mathbb{E}X)^2\)."),
  (r"Standard deviation", r"The square root of the variance, in the same units as \(X\)."),
  (r"Covariance", r"\(\mathbb{E}XY-\mathbb{E}X\mathbb{E}Y\): positive if the two tend to move together, negative if they move oppositely."),
  (r"Correlation coefficient \(\rho\)", r"Covariance divided by both standard deviations. It lies in \([-1,1]\) and has no units."),
  (r"Markov's inequality", r"For \(X\ge0\): \(\Pr(X\ge c)\le\mathbb{E}X/c\)."),
  (r"Chebyshev's inequality", r"For any \(X\): \(\Pr(\lvert X-\mu\rvert\ge c)\le\sigma^2/c^2\)."),
  (r"Standardised variable", r"\(Z=\tfrac{X-\mu}{\sigma}\), with mean 0 and variance 1.")],
 pairs=[(r"\(\mathbb{E}[X^2]\)", r"\(\big(\mathbb{E}[X]\big)^2\)", r"They differ by the variance: \(\mathbb{E}X^2=\operatorname{Var}X+(\mathbb{E}X)^2\)."),
  (r"\(\operatorname{Var}(aX)=a\operatorname{Var}X\)", r"\(\operatorname{Var}(aX)=a^2\operatorname{Var}X\)", r"Variance is in squared units, so the factor is squared."),
  (r"Uncorrelated", r"Independent", r"Independent implies uncorrelated. Uncorrelated does **not** imply independent (\(Y=X^2\), \(X\) symmetric)."),
  (r"\(\operatorname{Var}(X+Y)\)", r"\(\operatorname{Var}(X-Y)\)", r"Independent: both equal \(\operatorname{Var}X+\operatorname{Var}Y\). The minus is squared away."),
  (r"Markov", r"Chebyshev", r"Markov: non-negative variable, mean only. Chebyshev: any variable, uses the variance, centred interval."),
  (r"\(\Pr(\lvert X-\mu\rvert\ge c)\le\tfrac{\sigma^2}{c^2}\)", r"\(\Pr(\lvert X-\mu\rvert\lt c)\ge1-\tfrac{\sigma^2}{c^2}\)", r"Outside: at most. Inside: at least. They are complements."),
  (r"Covariance", r"Correlation", r"Covariance has units and any size. Correlation is unitless and lies in \([-1,1]\).")],
 flash=[(r"What is \(\mathbb{E}[g(X)]\) for a discrete \(X\)?", r"\(\sum_tg(t)p_X(t)\)"),
  (r"Does linearity of expectation need independence?", r"No. It always holds."),
  (r"\(\operatorname{Var}(X)\) formula?", r"\(\mathbb{E}[X^2]-(\mathbb{E}[X])^2\)"),
  (r"\(\operatorname{Var}(aX+b)\)?", r"\(a^2\operatorname{Var}(X)\)"),
  (r"\(\operatorname{Var}(X+Y)\) for independent \(X,Y\)?", r"\(\operatorname{Var}X+\operatorname{Var}Y\)"),
  (r"\(\operatorname{Cov}(X,Y)\) formula?", r"\(\mathbb{E}[XY]-\mathbb{E}[X]\mathbb{E}[Y]\)"),
  (r"If \(X,Y\) are independent, \(\operatorname{Cov}(X,Y)=\)?", r"\(0\)"),
  (r"Range of the correlation coefficient?", r"\([-1,1]\)"),
  (r"\(X\sim\operatorname{Geometric}(p)\): mean and variance?", r"\(\tfrac1p\) and \(\tfrac{1-p}{p^2}\)"),
  (r"\(X\sim\operatorname{Binomial}(n,p)\): mean and variance?", r"\(np\) and \(np(1-p)\)"),
  (r"Markov's inequality?", r"\(X\ge0\): \(\Pr(X\ge c)\le\tfrac{\mathbb{E}X}{c}\)"),
  (r"Chebyshev's inequality?", r"\(\Pr(\lvert X-\mu\rvert\ge c)\le\tfrac{\sigma^2}{c^2}\)"),
  (r"Two draws from 5 red and 5 white balls: \(\rho\) between red count and white count?", r"\(-1\), because the total is fixed"),
  (r"\(\operatorname{Var}(XY)\) for independent \(X,Y\)?", r"\(\mathbb{E}X^2\,\mathbb{E}Y^2-(\mathbb{E}X)^2(\mathbb{E}Y)^2\)")],
)
PRE_PMF = (r"Probability mass function (pmf)", r"A table that lists each value \(t\) of \(X\) and its probability \(p_X(t)\). The probabilities add up to 1. A fair die has \(p_X(t)=\tfrac16\) for \(t=1,\dots,6\).")
PRE_SUM = (r"Sigma notation", r"\(\sum_{t=1}^{3}t^2\) means \(1^2+2^2+3^2=14\). It is just a short way to write a long sum.")
PRE_IND = (r"Independence", r"Two variables are independent if learning one tells you nothing about the other. Then \(\Pr(X=x,Y=y)=\Pr(X=x)\Pr(Y=y)\).")
LESSONS = [
dict(id='w3-expect', sub='w3-expect', subname='Expected value and linearity', title='Expected value and linearity', mins=30,
 lead=r'The average of a random variable, the average of a function of it, and the one rule (linearity) that makes sums easy.',
 pre=[PRE_PMF, PRE_SUM, (r"Weighted average", r"If marks are 60 (weight 1) and 90 (weight 3), the weighted average is \(\tfrac{60\cdot1+90\cdot3}{4}=82.5\), not 75. Heavier weights pull the average towards them.")],
 big=r"""A random variable has many possible values. We often want **one number** that represents it: where is it centred? The expected value \(\mathbb{E}[X]\) is that number. If you repeated the experiment thousands of times and averaged the results, you would land very close to \(\mathbb{E}[X]\).

The most useful fact in the whole week is **linearity**: the expected value of a sum is the sum of the expected values, with no conditions at all.""",
 analogy=r"""Think of a seesaw. Put a weight at each possible value, as heavy as its probability. The expected value is the point where the seesaw balances. A casino sets its odds so that the balance point of your winnings is slightly below zero.""",
 defn=r"""The expected value of a discrete random variable is \(\mathbb{E}[X]=\sum_t t\,p_X(t)\): each value times its probability, added up.""",
 tiny=r"""A fair die. \(\mathbb{E}[X]=1\cdot\tfrac16+2\cdot\tfrac16+\dots+6\cdot\tfrac16=\tfrac{21}6=3.5\). Notice that 3.5 is not a possible roll. The expected value need not be a value the variable can take.

A bet: win Rs. 3 with probability \(\tfrac16\), lose Rs. 1 with probability \(\tfrac56\). \(\mathbb{E}=3\cdot\tfrac16-1\cdot\tfrac56=-\tfrac13\). On average you lose a third of a rupee per bet.""",
 layers=[('the expected value of a function', r"""To get \(\mathbb{E}[g(X)]\), apply \(g\) to each value, then weight. **Do not** compute \(g(\mathbb{E}X)\).

For the die, \(\mathbb{E}[X^2]=\tfrac{1+4+9+16+25+36}{6}=\tfrac{91}6\approx15.17\), which is not \((3.5)^2=12.25\).

For two variables: \(\mathbb{E}[g(X,Y)]=\sum_{x,y}g(x,y)\,p_{XY}(x,y)\). Example: with \(p_{XY}=\tfrac{x+y}{9}\) on \(x\in\{0,1,2\}\), \(y\in\{0,1\}\), the mean of \(Z=XY+Y^2\) is \(\tfrac{14}{9}\) (Week 3 PA Q4)."""),
  ('linearity and indicators', r"""**Linearity:** \(\mathbb{E}[aX+bY+c]=a\mathbb{E}X+b\mathbb{E}Y+c\). It works even if \(X\) and \(Y\) depend on each other.

**Indicator trick.** To count something, write it as a sum of 0/1 variables and add their probabilities. Example: ten balls numbered 1 to 10, remove 6 without replacement, \(X=\) sum. Each ball removed has mean \(5.5\), so \(\mathbb{E}X=6\cdot5.5=33\), with no need to understand the dependence.

Another: two coins with head probabilities 0.4 and 0.6. \(\mathbb{E}[\text{heads}]=0.4+0.6=1\)."""),
  ('standard means and random sums', r"""Memorise these means: Bernoulli\((p)\): \(p\). Binomial\((n,p)\): \(np\). Geometric\((p)\): \(\tfrac1p\). Poisson\((\lambda)\): \(\lambda\). Uniform\(\{a,\dots,b\}\): \(\tfrac{a+b}2\).

**Random sum.** If the number of customers \(N\) has mean 60 and each spends on average Rs. 37, the expected total is \(60\cdot37=2220\). In general, \(\mathbb{E}[\text{total}]=\mathbb{E}[N]\cdot\text{mean of one}\).

**Thinning.** If \(X\sim\operatorname{Poisson}(21)\) and each item is kept independently with probability \(\tfrac23\), the kept count has mean \(14\).""")],
 formula=r"""$$\mathbb{E}[g(X)]=\sum_{t}g(t)\,p_X(t),\qquad \mathbb{E}[aX+bY+c]=a\,\mathbb{E}[X]+b\,\mathbb{E}[Y]+c$$""",
 symbols=[(r"\(\mathbb{E}[\cdot]\)", r"expected value (average)"), (r"\(t\)", r"a possible value of \(X\)"), (r"\(p_X(t)\)", r"the probability that \(X=t\)"), (r"\(g\)", r"any function, such as \(g(t)=t^2\)"), (r"\(a,b,c\)", r"constants")],
 checks=dict(
  big=dict(q=r"The expected value of a fair die roll is 3.5. Which statement is correct?", o=[r"It is the long-run average, even though 3.5 can never be rolled", r"It is the most likely roll", r"It is the middle roll that must appear", r"It is 3 because we round"], a=0, e=r"The expected value is the average of many repetitions, not a possible outcome."),
  tiny=dict(t='num', q=r"Win Rs. 5 with probability \(0.2\), otherwise win 0. Find the expected winnings.", a=1, e=r"\(5\cdot0.2=1\)."),
  L1=dict(t='num', q=r"\(X\) is 0, 1, 2 with probabilities \(0.5,0.3,0.2\). Find \(\mathbb{E}[X^2]\).", a=0.3 + 0.8, tol=0.01, e=r"\(0\cdot0.5+1\cdot0.3+4\cdot0.2=1.1\). (Note \((\mathbb{E}X)^2=0.49\) is different.)"),
  L2=dict(t='num', q=r"Three independent coins land heads with probabilities \(0.2,0.5,0.9\). Expected number of heads?", a=1.6, e=r"Add the probabilities: \(0.2+0.5+0.9=1.6\)."),
  L3=dict(q=r"\(N\sim\operatorname{Poisson}(10)\) emails arrive per hour; each is spam with probability \(0.3\). Expected spam per hour?", o=[r"\(3\)", r"\(7\)", r"\(10\)", r"\(0.3\)"], a=0, e=r"Thinning: \(0.3\cdot10=3\). Option [[B]] is the non-spam count."),
  formula=dict(t='msq', q=r"Select all that hold for every pair of random variables \(X,Y\).", o=[r"\(\mathbb{E}[X+Y]=\mathbb{E}X+\mathbb{E}Y\)", r"\(\mathbb{E}[XY]=\mathbb{E}X\,\mathbb{E}Y\)", r"\(\mathbb{E}[2X+1]=2\mathbb{E}X+1\)", r"\(\mathbb{E}[X^2]=(\mathbb{E}X)^2\)"], a=[0, 2], e=r"Linearity always holds. The product rule needs independence. The square rule is false: the gap is \(\operatorname{Var}X\).")),
 traps=[r"Computing \(g(\mathbb{E}X)\) instead of \(\mathbb{E}[g(X)]\). For example \(\mathbb{E}[X^2]\ne(\mathbb{E}X)^2\).", r"Thinking \(\mathbb{E}[XY]=\mathbb{E}X\,\mathbb{E}Y\) always. That needs independence. Linearity of a sum does not.", r"Reading the wrong event: 'not detected' versus 'detected', 'tail' versus 'head'.", r"Averaging without weights: the plain average of 30, 40, 50 is 40, but the weighted mean spend can be 37."],
 summary=[r"\(\mathbb{E}[X]=\sum t\,p_X(t)\): the balance point.", r"Linearity always holds. Count with indicators.", r"Function: weight \(g(t)\), not \(g(\mathbb{E}X)\)."],
 trick=r"**'Value times chance, add them up. Sums just add.'**",
 practice=dict(q=r"A box has 4 red and 6 blue balls. Draw 3 without replacement. Find the expected number of red balls drawn, and the expected number of blue.", sol=r"""Each draw is red with probability \(\tfrac4{10}\) (by symmetry, even without replacement). So \(\mathbb{E}[\text{red}]=3\cdot\tfrac4{10}=1.2\) and \(\mathbb{E}[\text{blue}]=3-1.2=1.8\).""")),

dict(id='w3-var', sub='w3-var', subname='Variance, covariance and correlation', title='Variance, covariance and correlation', mins=35,
 lead=r'How spread out a variable is, how two variables move together, and the exact rules for combining them.',
 pre=[(r"Expected value", r"The probability-weighted average: \(\mathbb{E}X=\sum t\,p_X(t)\). Linearity: \(\mathbb{E}[aX+b]=a\mathbb{E}X+b\)."), PRE_IND, (r"Squaring removes signs", r"Distances above and below the mean would cancel if added. Squaring makes them all positive, so they can be averaged.")],
 big=r"""Two exams can both average 60 yet feel completely different: in one everyone scores 55 to 65, in the other half score 20 and half score 100. The mean cannot tell them apart. **Variance** measures the spread.

With **two** variables, **covariance** measures whether they rise and fall together. **Correlation** is covariance rescaled to a number between \(-1\) and \(1\) so that sizes and units do not matter.""",
 analogy=r"""Two friends walk dogs on leashes. The leash length is the variance of each dog's position around its owner. Covariance asks whether two dogs tend to pull the same way (positive), opposite ways (negative) or independently (zero). Correlation \(\pm1\) means they are tied together by a rigid rod.""",
 defn=r"""\(\operatorname{Var}(X)=\mathbb{E}\big[(X-\mathbb{E}X)^2\big]=\mathbb{E}[X^2]-(\mathbb{E}X)^2\) and \(\operatorname{Cov}(X,Y)=\mathbb{E}[XY]-\mathbb{E}X\,\mathbb{E}Y\).""",
 tiny=r"""A die: \(\mathbb{E}X=3.5\), \(\mathbb{E}X^2=\tfrac{91}6\), so \(\operatorname{Var}=\tfrac{91}{6}-\tfrac{49}{4}=\tfrac{35}{12}\approx2.92\).

A coin: \(X=1\) if heads. \(Y=1-X\) (tails). Then \(\mathbb{E}[XY]=0\) (never both), \(\mathbb{E}X=\mathbb{E}Y=\tfrac12\), so \(\operatorname{Cov}=0-\tfrac14=-\tfrac14\): heads and tails oppose each other.""",
 layers=[('variance rules', r"""\(\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)\): the shift \(b\) does nothing, and the scale \(a\) is **squared**.

For independent variables, \(\operatorname{Var}(X+Y)=\operatorname{Var}X+\operatorname{Var}Y\), and \(\operatorname{Var}(X-Y)\) is the **same**.

Standard variances: Binomial \(np(1-p)\), Geometric \(\tfrac{1-p}{p^2}\), Poisson \(\lambda\). Example: Geometric\((\tfrac12)\) has variance 2 and Geometric\((\tfrac14)\) has variance 12, so \(\operatorname{Var}(X+2Y)=2+4\cdot12=50\)."""),
  ('covariance and correlation', r"""Bilinear rule: \(\operatorname{Cov}(aX+b,\,cY+d)=ac\operatorname{Cov}(X,Y)\), \(\operatorname{Cov}(X,X)=\operatorname{Var}X\), and \(\operatorname{Cov}(X,Y+Z)=\operatorname{Cov}(X,Y)+\operatorname{Cov}(X,Z)\).

\(\operatorname{Var}(X+Y)=\operatorname{Var}X+\operatorname{Var}Y+2\operatorname{Cov}(X,Y)\).

Correlation \(\rho=\tfrac{\operatorname{Cov}}{\sigma_X\sigma_Y}\). Two quick cases: \(Y=aX+b\) gives \(\rho=\operatorname{sign}(a)\); and if \(X+Y\) is constant (two draws, red count and white count) then \(\rho=-1\)."""),
  ('independence, zero covariance and products', r"""Independent \(\Rightarrow\) \(\mathbb{E}[XY]=\mathbb{E}X\mathbb{E}Y\) \(\Rightarrow\) \(\operatorname{Cov}=0\). The converse is **false**: \(X\) uniform on \(\{-1,0,1\}\) and \(Y=X^2\) have \(\operatorname{Cov}=0\) but \(Y\) is a function of \(X\).

Quick test of independence from a table: check that every cell equals (row total)(column total).

**Variance of a product** of independent variables: \(\operatorname{Var}(XY)=\mathbb{E}X^2\,\mathbb{E}Y^2-(\mathbb{E}X)^2(\mathbb{E}Y)^2\). With means 10 and 20 and variances 2 and 4: \(102\cdot404-200^2=1208\).""")],
 formula=r"""$$\operatorname{Var}(X)=\mathbb{E}[X^2]-(\mathbb{E}X)^2,\qquad \operatorname{Cov}(X,Y)=\mathbb{E}[XY]-\mathbb{E}X\,\mathbb{E}Y,\qquad \rho=\frac{\operatorname{Cov}(X,Y)}{\sqrt{\operatorname{Var}(X)\operatorname{Var}(Y)}}$$""",
 symbols=[(r"\(\operatorname{Var}(X)\)", r"variance: average squared distance from the mean"), (r"\(\operatorname{Cov}(X,Y)\)", r"covariance: do \(X\) and \(Y\) move together?"), (r"\(\rho\)", r"correlation coefficient, always in \([-1,1]\)"), (r"\(\sqrt{\operatorname{Var}X\operatorname{Var}Y}\)", r"product of the two standard deviations: it removes the units")],
 checks=dict(
  big=dict(q=r"Two classes both average 60. In class A everyone scores 55 to 65. In class B half score 20, half score 100. Which has the larger variance?", o=[r"Class B", r"Class A", r"They are equal because the means are equal", r"Cannot be compared"], a=0, e=r"Variance measures spread, and B is much more spread out."),
  tiny=dict(t='num', q=r"\(X\) is 0 or 1 with probability \(\tfrac12\) each. Find \(\operatorname{Var}(X)\).", a=0.25, e=r"\(\mathbb{E}X^2=\tfrac12\), \((\mathbb{E}X)^2=\tfrac14\), so \(\tfrac14\)."),
  L1=dict(t='num', q=r"\(\operatorname{Var}(X)=5\). Find \(\operatorname{Var}(3-2X)\).", a=20, e=r"The shift is irrelevant and \((-2)^2=4\): \(4\cdot5=20\)."),
  L2=dict(q=r"\(Y=5-2X\). The correlation of \(X\) and \(Y\) is", o=[r"\(-1\)", r"\(-2\)", r"\(1\)", r"\(0\)"], a=0, e=r"A decreasing straight line gives \(\rho=-1\). The size of the slope does not matter."),
  L3=dict(t='num', q=r"\(X,Y\) independent, \(\mathbb{E}X=2,\operatorname{Var}X=1\), \(\mathbb{E}Y=3,\operatorname{Var}Y=2\). Find \(\operatorname{Var}(XY)\).", a=(1 + 4) * (2 + 9) - 36, e=r"\((1+4)(2+9)-6^2=55-36=19\)."),
  formula=dict(t='msq', q=r"Select all true statements.", o=[r"If \(X,Y\) are independent then \(\operatorname{Cov}(X,Y)=0\)", r"If \(\operatorname{Cov}(X,Y)=0\) then \(X,Y\) are independent", r"\(\operatorname{Var}(2X)=4\operatorname{Var}(X)\)", r"\(-1\le\rho\le1\)"], a=[0, 2, 3], e=r"Zero covariance does not imply independence (\(Y=X^2\) with symmetric \(X\)).")),
 traps=[r"Writing \(\operatorname{Var}(aX)=a\operatorname{Var}X\). The factor is \(a^2\).", r"Using \(\operatorname{Var}(XY)=\operatorname{Var}X\operatorname{Var}Y\). Use second moments.", r"Concluding independence from zero covariance.", r"Forgetting that \(\operatorname{Var}(X-Y)=\operatorname{Var}X+\operatorname{Var}Y\) (plus \(-2\operatorname{Cov}\)) for dependent pairs."],
 summary=[r"\(\operatorname{Var}=\mathbb{E}X^2-(\mathbb{E}X)^2\); coefficients are squared.", r"\(\operatorname{Cov}=\mathbb{E}XY-\mathbb{E}X\mathbb{E}Y\); bilinear; independent gives 0.", r"\(\rho\in[-1,1]\); a linear relation gives \(\pm1\)."],
 trick=r"**'Mean of squares minus square of mean.'** For covariance: 'mean of product minus product of means.'",
 practice=dict(q=r"\(X\) and \(Y\) have \(\operatorname{Var}X=4\), \(\operatorname{Var}Y=9\), \(\operatorname{Cov}(X,Y)=3\). Find \(\operatorname{Var}(2X-Y)\) and \(\rho(X,Y)\).", sol=r"""\(\operatorname{Var}(2X-Y)=4\cdot4+9-2\cdot2\cdot3=16+9-12=13\). \(\rho=\tfrac{3}{2\cdot3}=\tfrac12\).""")),

dict(id='w3-cheb', sub='w3-cheb', subname='Markov and Chebyshev inequalities', title='Markov and Chebyshev: bounds from just the mean and variance', mins=25,
 lead=r'How to guarantee that a rare event is rare, even when you do not know the distribution.',
 pre=[(r"Tail probability", r"\(\Pr(X\ge c)\) is the chance that \(X\) is at least \(c\): the 'far end' of the distribution."), (r"Absolute value as distance", r"\(\lvert X-\mu\rvert\) is how far \(X\) is from \(\mu\). \(\lvert X-60\rvert\ge40\) means \(X\ge100\) or \(X\le20\)."), (r"Mean and variance", r"\(\mu=\mathbb{E}X\) and \(\sigma^2=\operatorname{Var}X\). These are all you need here.")],
 big=r"""Sometimes you know only the mean and the variance, not the whole distribution. Can you still say something safe about rare events? Yes: Markov and Chebyshev give **guaranteed upper limits** on tail probabilities. They are not exact. They hold for **every** distribution with those numbers, so they are loose.""",
 analogy=r"""If the average income in a town is Rs. 30000, then at most 10% of the people can earn Rs. 300000 or more. If more did, the average would be higher than 30000. That is Markov. Chebyshev adds the spread: if almost everyone lives close to the average, very few can be far away.""",
 defn=r"""Markov: for \(X\ge0\), \(\Pr(X\ge c)\le\tfrac{\mathbb{E}X}{c}\). Chebyshev: for any \(X\), \(\Pr(\lvert X-\mu\rvert\ge c)\le\tfrac{\sigma^2}{c^2}\).""",
 tiny=r"""Average salary Rs. 60000, SD Rs. 20000. How likely is a salary at or above 100000, or at or below 20000? Both are 40000 from the mean, \(c=40000=2\sigma\). Chebyshev: at most \(\tfrac{\sigma^2}{c^2}=\tfrac{1}{4}\).""",
 layers=[('Markov', r"""\(\Pr(X\ge c)\le\tfrac{\mathbb{E}X}{c}\), valid **only if \(X\ge0\)**.

Example: bookings with mean 10. \(\Pr(X\gt30)=\Pr(X\ge31)\le\tfrac{10}{31}\) for integer \(X\). Markov uses nothing but the mean, so it is very weak."""),
  ('Chebyshev', r"""For any \(X\), centre the event at the mean: \(\Pr(\lvert X-\mu\rvert\ge c)\le\tfrac{\sigma^2}{c^2}\). The complement gives \(\Pr(\lvert X-\mu\rvert\lt c)\ge1-\tfrac{\sigma^2}{c^2}\).

Ten fair coins: \(\mu=5\), \(\sigma^2=2.5\). \(\Pr(\lvert X-5\rvert\ge2)\le\tfrac{2.5}{4}=0.625\). The exact probability is 0.344, so the bound is true but loose.

With \(c=k\sigma\): the bound is \(\tfrac1{k^2}\). For \(k=2\): 25% outside, so at least 75% inside."""),
  ('using it backwards', r"""To guarantee a target probability, solve for the width. Mean 25, variance 16, at least 90% inside: \(1-\tfrac{16}{k^2}\ge0.9\Rightarrow k^2\ge160\Rightarrow k\ge4\sqrt{10}\approx12.65\).

Interval \((6,14)\) around mean 10 with \(\sigma^2=2\): \(c=4\), so \(\Pr(6\lt X\lt14)\ge1-\tfrac2{16}=\tfrac78\).""")],
 formula=r"""$$\Pr(X\ge c)\le\frac{\mathbb{E}[X]}{c}\ (X\ge0),\qquad \Pr(\lvert X-\mu\rvert\ge c)\le\frac{\sigma^2}{c^2}$$""",
 symbols=[(r"\(c\)", r"the bar or distance you are asking about"), (r"\(\mu\)", r"the mean of \(X\)"), (r"\(\sigma^2\)", r"the variance of \(X\)"), (r"\(\lvert X-\mu\rvert\ge c\)", r"\(X\) is at least \(c\) away from the mean, on either side")],
 checks=dict(
  big=dict(q=r"Markov and Chebyshev give", o=[r"guaranteed bounds that hold for every distribution with those numbers", r"exact probabilities", r"approximate probabilities that are usually very close", r"lower bounds on tail probabilities"], a=0, e=r"They are universal but loose upper bounds on tails."),
  tiny=dict(t='num', q=r"\(\mu=100\), \(\sigma=10\). Chebyshev bound on \(\Pr(\lvert X-100\rvert\ge30)\)?", a=1 / 9, tol=0.002, e=r"\(c=30=3\sigma\), so \(\tfrac19\approx0.111\)."),
  L1=dict(t='num', q=r"\(X\ge0\) with mean 3. Markov bound on \(\Pr(X\ge12)\)?", a=0.25, e=r"\(\tfrac{3}{12}=0.25\)."),
  L2=dict(t='num', q=r"\(\mu=50\), \(\sigma^2=25\). Chebyshev lower bound on \(\Pr(40\lt X\lt60)\)?", a=0.75, e=r"\(c=10\): \(1-\tfrac{25}{100}=0.75\)."),
  L3=dict(t='num', q=r"\(\sigma^2=4\). Smallest \(k\) so that Chebyshev guarantees \(\Pr(\lvert X-\mu\rvert\lt k)\ge0.84\)?", a=5, tol=0.02, e=r"\(1-\tfrac4{k^2}\ge0.84\Rightarrow k^2\ge25\Rightarrow k=5\)."),
  formula=dict(q=r"Chebyshev bounds \(\Pr(\lvert X-\mu\rvert\ge c)\) from", o=[r"above", r"below", r"both sides", r"it gives the exact value"], a=0, e=r"It is an upper bound for the tail, which is a lower bound for the inside.")),
 traps=[r"Using Markov on a variable that can be negative (for example a standardised \(Z\)).", r"Saying 'at least' for a tail. Tails get 'at most'; the inside gets 'at least'.", r"Forgetting to centre the event at \(\mu\) and to read \(c\) correctly (distance, not the bar).", r"Treating the bound as the real probability."],
 summary=[r"Markov: non-negative, bound \(\tfrac{\text{mean}}{\text{bar}}\).", r"Chebyshev: bound \(\tfrac{\sigma^2}{c^2}\) outside, \(1-\tfrac{\sigma^2}{c^2}\) inside.", r"Bounds are guaranteed but loose."],
 trick=r"**'Mean over the bar; variance over distance squared.'**",
 practice=dict(q=r"Scores have mean 70 and standard deviation 5. Use Chebyshev to bound the probability that a score is below 55 or above 85.", sol=r"""Both cut-offs are 15 away, \(c=15=3\sigma\). So \(\Pr\le\tfrac{25}{225}=\tfrac19\approx0.111\).""")),
]

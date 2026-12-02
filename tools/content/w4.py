from w4q import QUESTIONS
from w4p import PRACTICE
import math
import scipy.stats as st
import sympy as sp
_x = sp.symbols('x', positive=True)
# numbers used in lessons, checked here
assert abs(st.norm.cdf(1) - 0.8413) < 1e-4 and abs(st.norm.cdf(2) - 0.9772) < 1e-4
assert abs(2 * st.norm.cdf(1) - 1 - 0.6827) < 1e-4
assert abs(100 + 15 * st.norm.ppf(0.95) - 124.67) < 0.01
assert abs(math.exp(-1.5) - 0.2231) < 1e-4 and abs(4 * math.log(2) - 2.7726) < 1e-3
assert abs(math.exp(-2) - 0.1353) < 1e-4 and abs(math.exp(-1) - 0.3679) < 1e-4
assert abs(math.sqrt(0.8) - 0.8944) < 1e-4 and abs(1 / math.sqrt(2) - 0.7071) < 1e-4
assert sp.integrate(_x, (_x, 0, 1)) == sp.Rational(1, 2) and sp.integrate(2 - _x, (_x, 1, 2)) == sp.Rational(1, 2)
assert abs((1 - 0.25) / (1 - 0.0625) - 0.8) < 1e-12
WEEK = dict(num=4, short='CDF, PDF, uniform, exponential, normal', title='Continuous distributions: CDF, density, uniform, exponential and normal',
 blurb=r"""Week 4 moves from counting outcomes to **measuring** them. A continuous variable has no probability at a single point. Instead its **density** \(f_X\) gives probability as an **area**, and its **CDF** \(F_X(x)=\Pr(X\le x)\) gives the area so far. You then meet three families: the **uniform** (flat), the **exponential** (waiting times, memoryless) and the **normal** (the bell curve, handled by standardising). With Week 3 this is about 30% of the quiz. The skills are mechanical: integrate a density, read a CDF piece by piece, and convert to \(z\)-scores.""",
 cheat=[r"Density: \(f\ge0\), \(\int f=1\). \(\Pr(a\le X\le b)=\int_a^bf=F(b)-F(a)\). \(\Pr(X=x)=0\). \(f=F'\)",
  r"CDF: non-decreasing, 0 on the far left, 1 on the far right. A jump of size \(h\) at \(x_0\) means \(\Pr(X=x_0)=h\)",
  r"Percentile \(p\) of level \(q\): solve \(F(p)=q\). Median: \(q=\tfrac12\)",
  r"Uniform\([a,b]\): density \(\tfrac1{b-a}\), \(\Pr=\tfrac{\text{length}}{b-a}\), mean \(\tfrac{a+b}2\), variance \(\tfrac{(b-a)^2}{12}\)",
  r"Exp\((\lambda)\): density \(\lambda e^{-\lambda x}\), \(\Pr(X\gt x)=e^{-\lambda x}\), mean \(\tfrac1\lambda\), variance \(\tfrac1{\lambda^2}\), memoryless: \(\Pr(X\gt s+t\mid X\gt s)=e^{-\lambda t}\)",
  r"Normal\((\mu,\sigma^2)\): \(Z=\tfrac{X-\mu}\sigma\), \(\Pr(X\le x)=\Phi\big(\tfrac{x-\mu}\sigma\big)\), \(\Phi(-z)=1-\Phi(z)\). Percentile: \(\mu+\sigma z_q\). \(aX+b\sim\operatorname{Normal}(a\mu+b,a^2\sigma^2)\)"],
 formulas=[('Density and CDF', r"$$F_X(x)=\int_{-\infty}^xf_X(t)\,dt,\qquad f_X(x)=F_X'(x),\qquad \Pr(a\lt X\le b)=F_X(b)-F_X(a)$$"),
  ('Uniform', r"$$f(x)=\frac1{b-a}\ (a\le x\le b),\quad F(x)=\frac{x-a}{b-a},\quad \mathbb{E}X=\frac{a+b}2,\quad \operatorname{Var}X=\frac{(b-a)^2}{12}$$"),
  ('Exponential', r"$$f(x)=\lambda e^{-\lambda x},\quad F(x)=1-e^{-\lambda x},\quad \mathbb{E}X=\frac1\lambda,\quad \operatorname{Var}X=\frac1{\lambda^2}$$"),
  ('Memoryless property', r"$$\Pr(X\gt s+t\mid X\gt s)=\Pr(X\gt t)=e^{-\lambda t}$$"),
  ('Standardising', r"$$Z=\frac{X-\mu}{\sigma}\sim\operatorname{Normal}(0,1),\qquad \Pr(X\le x)=\Phi\!\left(\frac{x-\mu}{\sigma}\right)$$"),
  ('Normal percentile', r"$$\Pr(X\le p)=q\iff p=\mu+\sigma\,\Phi^{-1}(q)$$")],
 lastnight=[r"Always check \(\int f=1\) first if a constant is unknown. Then every other answer follows.",
  r"For a piecewise density or CDF, pick the **piece that contains** \(x\). Check that the pieces join without a jump (unless a jump is intended).",
  r"Percentile: set \(F(p)=q\) and solve. Do not measure along the \(x\)-axis.",
  r"Exponential: the second number is a **rate** \(\lambda\), the mean is \(\tfrac1\lambda\). 'Mean 8' means \(\lambda=\tfrac18\). Tail \(=e^{-\lambda x}\).",
  r"Uniform conditional: the new range is the old range cut at the condition, then length over length.",
  r"Normal\((\mu,\sigma^2)\): the second number is the **variance**. Take its square root before standardising. Use \(\Phi(-z)=1-\Phi(z)\) for negative \(z\)."],
 unclear=[r"PA Q5: option D prints \(\tfrac x2\) on \([1,2]\), but the official solution derives \(\tfrac12\) (and \(\tfrac x2\) would not integrate to 1). The key (A, D) matches \(\tfrac12\).",
  r"PA Q11: the official solution rounds \(\Pr(X\lt2.5)\) to \(0.80\) and gets \(0.384\). The exact value is \(\tfrac{19}{24}\), giving \(0.3917\approx0.39\). Both fall in a normal accepted range.",
  r"PA Q4 and Q7: the printed keys are truncated or reworded (0.485 for 0.4858, and 'more than' mixed with 'less than' in the words). The formulas are right.",
  r"GA Q3 options C and D are both \(e^{-7}\) as printed. Neither is correct, so there is no ambiguity in the key.",
  r"GA Q17: the official solution says 'tide delay' and '8 seconds'. It means a delay in ms, so the cut-off is 8 ms.",
  r"GA Q19 is a fill-in-the-blank with numbered options (the key is options 4, 10, 1, 8, 9, 11 for blanks A to F). It is shown here as one numeric question with the blanks listed in the note.",
  r"The graded sheet introduces one CDF with 'questions (8), (9), (10)', but they are numbered Q10 to Q12 in the sheet."],
 gloss=[(r"Probability density function (PDF)", r"A function \(f_X\ge0\) whose area under the curve over an interval is the probability of that interval. Total area is 1."),
  (r"Cumulative distribution function (CDF)", r"\(F_X(x)=\Pr(X\le x)\): the area to the left of \(x\)."),
  (r"Continuous random variable", r"One whose CDF has no jumps. Every single point has probability 0."),
  (r"Percentile", r"The value \(p\) with \(F(p)=q\): a fraction \(q\) of the probability lies at or below it."),
  (r"Uniform distribution", r"Every point of \([a,b]\) is equally likely: a flat density."),
  (r"Exponential distribution", r"The waiting time until a random event, with rate \(\lambda\) and mean \(\tfrac1\lambda\)."),
  (r"Memoryless", r"The time already waited does not change the remaining wait: \(\Pr(X\gt s+t\mid X\gt s)=\Pr(X\gt t)\)."),
  (r"Normal distribution", r"The bell curve with mean \(\mu\) and variance \(\sigma^2\)."),
  (r"Standard normal \(Z\)", r"The normal with mean 0 and variance 1. Its CDF is \(\Phi\)."),
  (r"\(z\)-score", r"\(\tfrac{x-\mu}{\sigma}\): how many standard deviations \(x\) is from the mean.")],
 pairs=[(r"\(f_X(x)\)", r"\(\Pr(X=x)\)", r"For a continuous variable the density can exceed 1, but \(\Pr(X=x)=0\). Probability is area."),
  (r"PDF", r"CDF", r"The CDF is the running area of the PDF. The PDF is the slope of the CDF."),
  (r"Rate \(\lambda\)", r"Mean \(\tfrac1\lambda\)", r"Exponential: 'mean 5' means \(\lambda=0.2\), not 5."),
  (r"\(\Pr(X\gt x)=e^{-\lambda x}\)", r"\(\Pr(X\le x)=e^{-\lambda x}\)", r"The exponential tail is \(e^{-\lambda x}\). The CDF is one minus that."),
  (r"Normal\((\mu,\sigma^2)\)", r"Normal\((\mu,\sigma)\)", r"The second parameter is the variance. Square-root it before standardising."),
  (r"\(\Phi(z)\)", r"\(1-\Phi(z)\)", r"Left tail versus right tail. \(\Phi(-z)=1-\Phi(z)\).")],
 flash=[(r"\(\Pr(a\lt X\le b)\) in terms of the CDF?", r"\(F(b)-F(a)\)"),
  (r"How do you get the density from the CDF?", r"Differentiate: \(f=F'\)"),
  (r"A jump of size \(h\) in the CDF at \(x_0\) means?", r"\(\Pr(X=x_0)=h\)"),
  (r"Percentile of level \(q\)?", r"Solve \(F(p)=q\)"),
  (r"\(\Pr(X=x)\) for a continuous variable?", r"\(0\)"),
  (r"Uniform\([a,b]\) mean and variance?", r"\(\tfrac{a+b}2\) and \(\tfrac{(b-a)^2}{12}\)"),
  (r"Exponential\((\lambda)\) mean and variance?", r"\(\tfrac1\lambda\) and \(\tfrac1{\lambda^2}\)"),
  (r"Exponential tail \(\Pr(X\gt x)\)?", r"\(e^{-\lambda x}\)"),
  (r"Memoryless property?", r"\(\Pr(X\gt s+t\mid X\gt s)=e^{-\lambda t}\)"),
  (r"Standardising a normal?", r"\(z=\tfrac{x-\mu}\sigma\), then \(\Phi(z)\)"),
  (r"\(\Phi(-1.5)\) in terms of \(\Phi(1.5)\)?", r"\(1-\Phi(1.5)\)"),
  (r"Distribution of \(aX+b\) for \(X\sim\operatorname{Normal}(\mu,\sigma^2)\)?", r"\(\operatorname{Normal}(a\mu+b,\,a^2\sigma^2)\)")],
)
PRE_INT = (r"Integrals as area", r"\(\int_a^bf(x)\,dx\) is the area under \(f\) between \(a\) and \(b\). For example \(\int_0^1 2x\,dx=1\), the area of a triangle with base 1 and height 2.")
PRE_COND = (r"Conditional probability", r"\(\Pr(A\mid B)=\tfrac{\Pr(A\cap B)}{\Pr(B)}\): shrink the world to \(B\), then ask how much of it is \(A\).")
LESSONS = [
dict(id='w4-cdf', sub='w4-cdf', subname='Density and CDF', title='Density and CDF: probability as area', mins=35,
 lead=r'How to turn a density into a CDF and back, read piecewise definitions, spot jumps, and find percentiles.', widget='dist',
 pre=[PRE_INT, (r"Piecewise function", r"A function with different formulas on different intervals, such as \(f(x)=x\) on \([0,1]\) and \(2-x\) on \([1,2]\). You always use the piece that contains your \(x\)."), (r"Derivative as slope", r"\(\tfrac{d}{dx}x^2=2x\). Differentiating undoes integrating.")],
 big=r"""For a discrete variable you list probabilities. For a continuous one, such as a waiting time, any single exact value has probability **zero**. Instead you describe how the probability is **spread out**: a curve \(f_X\), the density. The probability of an interval is the **area** under it.

The CDF \(F_X(x)=\Pr(X\le x)\) is the **running total** of that area. It carries the same information as the density, and it makes interval probabilities a simple subtraction.""",
 analogy=r"""Picture a stretch of road with sand poured along it. The height of the pile at a point is the density, and the total sand is 1. The CDF at \(x\) is the amount of sand that lies to the left of \(x\). Ask how much sand is between two marks and you subtract the two running totals.""",
 defn=r"""A density \(f_X\) satisfies \(f_X\ge0\) and \(\int_{-\infty}^\infty f_X=1\). The CDF is \(F_X(x)=\int_{-\infty}^xf_X(t)\,dt\), so \(f_X=F_X'\) and \(\Pr(a\lt X\le b)=F_X(b)-F_X(a)\).""",
 tiny=r"""\(f(x)=2x\) on \([0,1]\), 0 elsewhere. Check: \(\int_0^12x\,dx=1\) ✓.

CDF: \(F(x)=\int_0^x2t\,dt=x^2\) on \([0,1]\). Then \(\Pr(0.5\lt X\lt1)=F(1)-F(0.5)=1-0.25=0.75\).""",
 layers=[('from density to CDF, piece by piece', r"""A constant \(k\) in a density comes from \(\int f=1\). For \(f(x)=\tfrac x2\) on \([0,2]\): the area is \(1\) ✓, and \(F(x)=\tfrac{x^2}4\), so \(\Pr(1\lt X\lt2)=1-\tfrac14=\tfrac34\).

For a piecewise density, integrate piece by piece and **carry the total so far**. The triangle \(f=x\) on \([0,1]\), \(f=2-x\) on \([1,2]\) has area \(\tfrac12+\tfrac12=1\). Its CDF is \(\tfrac{x^2}2\) on \([0,1]\) and \(1-\tfrac{(2-x)^2}2\) on \([1,2]\). At \(x=1.5\): \(F=1-\tfrac{0.25}{2}=0.875\)."""),
  ('from CDF to density, and jumps', r"""Differentiate each piece: \(F(x)=x^3\) on \([0,1]\) gives \(f(x)=3x^2\).

If \(F\) **jumps** at a point, there is a point mass. Take \(F(x)=0\) for \(x\lt0\), \(0.5+0.1x\) on \([0,5]\), and 1 after. At 0 it jumps from 0 to 0.5, so \(\Pr(X=0)=0.5\). On \((0,5]\) it rises smoothly with density 0.1. Then \(\Pr(1\lt X\le3)=0.8-0.6=0.2\).

To find an unknown constant in a CDF, use the piece that contains the given point, and use continuity where pieces join."""),
  ('percentiles and conditioning', r"""The \(q\)-th percentile \(p\) solves \(F(p)=q\). For \(F=x^2\) on \([0,1]\): median \(x^2=\tfrac12\), \(x=\tfrac1{\sqrt2}\approx0.7071\). The 80th percentile is \(\sqrt{0.8}\approx0.8944\).

**Conditioning:** shrink to the condition, then divide. With \(F=x^2\): \(\Pr(X\gt0.5\mid X\gt0.25)=\tfrac{1-0.25}{1-0.0625}=0.8\).""")],
 formula=r"""$$F_X(x)=\int_{-\infty}^xf_X(t)\,dt,\qquad f_X=F_X',\qquad \Pr(a\lt X\le b)=F_X(b)-F_X(a)$$""",
 symbols=[(r"\(f_X\)", r"the density: probability per unit length"), (r"\(F_X(x)\)", r"\(\Pr(X\le x)\): the area to the left of \(x\)"), (r"\(\int f=1\)", r"the total area is 1"), (r"\(F(p)=q\)", r"\(p\) is the \(q\)-th percentile")],
 checks=dict(
  big=dict(q=r"For a continuous random variable, \(\Pr(X=3)\) is", o=[r"\(0\)", r"\(f_X(3)\)", r"\(F_X(3)\)", r"\(1\)"], a=0, e=r"Probability is area, and a single point has no width."),
  tiny=dict(t='num', q=r"\(f(x)=3x^2\) on \([0,1]\). Find \(\Pr(X\lt0.5)\).", a=0.125, e=r"\(F(x)=x^3\), so \(F(0.5)=0.125\)."),
  L1=dict(t='num', q=r"\(f(x)=kx^2\) on \([0,3]\). Find \(k\) (4 decimals).", a=1 / 9, tol=0.0005, e=r"\(\int_0^3x^2dx=9\), so \(k=\tfrac19\approx0.1111\)."),
  L2=dict(t='num', q=r"\(F(x)=0\) (\(x\lt0\)), \(0.5+0.1x\) on \([0,5]\), 1 after. Find \(\Pr(X=0)\).", a=0.5, e=r"The jump at 0 is 0.5."),
  L3=dict(t='num', q=r"\(F(x)=x^2\) on \([0,1]\). Find the 80th percentile (3 decimals).", a=math.sqrt(0.8), tol=0.002, e=r"\(x^2=0.8\), \(x=0.894\)."),
  formula=dict(q=r"\(\Pr(a\lt X\le b)\) equals", o=[r"\(F(b)-F(a)\)", r"\(F(a)-F(b)\)", r"\(f(b)-f(a)\)", r"\(F(b)+F(a)\)"], a=0, e=r"Area up to \(b\) minus area up to \(a\).")),
 traps=[r"Forgetting to check \(\int f=1\) before using the density.", r"Using the wrong piece of a piecewise CDF. Pick the piece by where \(x\) lies.", r"Reading the percentile off the \(x\)-axis instead of solving \(F(p)=q\).", r"Thinking \(f_X(x)\) is a probability (it can exceed 1)."],
 summary=[r"Density: non-negative, area 1. CDF: running area, \(f=F'\).", r"Interval probability is \(F(b)-F(a)\). Jumps are point masses.", r"Percentile: solve \(F(p)=q\). Conditional: shrink, then divide."],
 trick=r"**'Area under the curve, running total, subtract.'**",
 practice=dict(q=r"\(f(x)=\tfrac{x}{8}\) on \([0,4]\). Find \(\Pr(1\lt X\lt3)\) and the median.", sol=r"""\(F(x)=\tfrac{x^2}{16}\). \(\Pr=\tfrac{9-1}{16}=\tfrac12\). Median: \(\tfrac{m^2}{16}=\tfrac12\), \(m=\sqrt8\approx2.828\).""")),

dict(id='w4-unexp', sub='w4-unexp', subname='Uniform and exponential', title='Uniform and exponential distributions', mins=30,
 lead=r'The flat distribution and the waiting-time distribution, including the memoryless property.',
 pre=[PRE_INT, PRE_COND, (r"Exponential function", r"\(e^{-x}\) starts at 1 and decays towards 0. \(e^{-1}\approx0.3679\) and \(e^{-2}\approx0.1353\).")],
 big=r"""Two simple models cover most exam questions. If a value is equally likely anywhere in an interval, it is **uniform**. If you wait for a random event that has no memory of the past (a call, a failure), the waiting time is **exponential**.

Both have short formulas, and both can be solved with one picture: a flat rectangle, or a decaying curve.""",
 analogy=r"""Uniform: a spinner that is equally likely to stop anywhere along a ruler from 5 to 15. The chance it stops below 8 is the fraction of the ruler below 8. Exponential: a light bulb that does not age. Having burned for 100 hours tells you nothing about how much longer it will last.""",
 defn=r"""Uniform\([a,b]\): \(f=\tfrac1{b-a}\) on \([a,b]\). Exponential\((\lambda)\): \(f=\lambda e^{-\lambda x}\) for \(x\ge0\), \(\Pr(X\gt x)=e^{-\lambda x}\), mean \(\tfrac1\lambda\).""",
 tiny=r"""\(X\sim\operatorname{Uniform}[0,10]\). \(\Pr(X\gt7)=\tfrac{10-7}{10}=0.3\).

A call waits on average 4 hours, so \(\lambda=\tfrac14\). \(\Pr(X\gt6)=e^{-6/4}=e^{-1.5}\approx0.2231\).""",
 layers=[('uniform', r"""Probability is **length over width**: \(\Pr(c\lt X\lt d)=\tfrac{d-c}{b-a}\), as long as \([c,d]\) lies inside \([a,b]\). The mean is the midpoint \(\tfrac{a+b}2\) and the variance is \(\tfrac{(b-a)^2}{12}\).

**Conditional:** given \(X\gt c\), the variable is uniform on \([c,b]\). With \(X\sim\operatorname{Uniform}[5,15]\): \(\Pr(X\lt12\mid X\gt8)=\tfrac{12-8}{15-8}=\tfrac47\approx0.571\)."""),
  ('exponential and its rate', r"""Always find \(\lambda\) first. If the **mean** is 4, \(\lambda=\tfrac14\). If the **rate** is 4, the mean is \(\tfrac14\).

\(\Pr(X\gt x)=e^{-\lambda x}\) and \(\Pr(X\le x)=1-e^{-\lambda x}\). Interval: \(\Pr(a\lt X\lt b)=e^{-\lambda a}-e^{-\lambda b}\). The median solves \(e^{-\lambda m}=\tfrac12\): \(m=\tfrac{\ln2}\lambda\). With mean 4: \(m=4\ln2\approx2.77\)."""),
  ('memoryless', r"""\(\Pr(X\gt s+t\mid X\gt s)=\tfrac{e^{-\lambda(s+t)}}{e^{-\lambda s}}=e^{-\lambda t}\). The part already waited cancels.

With \(\lambda=0.2\): \(\Pr(X\gt9\mid X\gt4)=e^{-0.2\cdot5}=e^{-1}\approx0.3679\). Independent components multiply: two with \(\lambda=0.1\) both last past 10 hours with probability \(e^{-1}\cdot e^{-1}=e^{-2}\approx0.1353\).""")],
 formula=r"""$$\text{Uniform: }\Pr=\frac{\text{length}}{b-a};\qquad \text{Exponential: }\Pr(X\gt x)=e^{-\lambda x},\ \ \mathbb{E}X=\frac1\lambda$$""",
 symbols=[(r"\(a,b\)", r"the ends of the uniform interval"), (r"\(\lambda\)", r"the exponential **rate** (events per unit time)"), (r"\(\tfrac1\lambda\)", r"the mean waiting time"), (r"\(e^{-\lambda x}\)", r"the chance of waiting longer than \(x\)")],
 checks=dict(
  big=dict(q=r"Which variable has no memory of the time already waited?", o=[r"Exponential", r"Uniform", r"Normal", r"All of them"], a=0, e=r"Only the exponential is memoryless."),
  tiny=dict(t='num', q=r"\(X\sim\operatorname{Uniform}[0,10]\). Find \(\Pr(X\gt7)\).", a=0.3, e=r"Length 3 out of 10."),
  L1=dict(t='num', q=r"\(X\sim\operatorname{Uniform}[2,6]\). Find \(\Pr(3\lt X\lt5)\).", a=0.5, e=r"\(\tfrac{2}{4}\)."),
  L2=dict(t='num', q=r"Exponential with mean 5. Find \(\Pr(X\gt10)\) (4 decimals).", a=math.exp(-2), tol=0.0005, e=r"\(\lambda=0.2\), \(e^{-2}\approx0.1353\)."),
  L3=dict(t='num', q=r"\(\lambda=0.2\). Find \(\Pr(X\gt9\mid X\gt4)\) (4 decimals).", a=math.exp(-1), tol=0.0005, e=r"Memoryless: \(e^{-0.2\cdot5}=e^{-1}\approx0.3679\)."),
  formula=dict(q=r"An exponential has mean 8. Then \(\lambda\) is", o=[r"\(\tfrac18\)", r"\(8\)", r"\(\tfrac1{64}\)", r"\(64\)"], a=0, e=r"The mean is \(\tfrac1\lambda\).")),
 traps=[r"Using the mean as the rate (writing \(e^{-4x}\) for mean 4).", r"Writing \(\Pr(X\gt x)=1-e^{-\lambda x}\). That is the CDF.", r"Uniform conditional: using the old width instead of the new range.", r"Forgetting that the memoryless trick applies only to the exponential."],
 summary=[r"Uniform: length over width, mean is the midpoint.", r"Exponential: \(\lambda=\tfrac1{\text{mean}}\), tail \(e^{-\lambda x}\).", r"Memoryless: \(\Pr(X\gt s+t\mid X\gt s)=e^{-\lambda t}\)."],
 trick=r"**'Uniform is a stick; exponential has no memory.'**",
 practice=dict(q=r"An exponential waiting time has mean 8 minutes. Find \(\Pr(X\gt12\mid X\gt4)\) and the median.", sol=r"""\(\lambda=\tfrac18\). Memoryless: \(e^{-8/8}=e^{-1}\approx0.3679\). Median: \(8\ln2\approx5.545\).""")),

dict(id='w4-normal', sub='w4-normal', subname='The normal distribution', title='The normal distribution and standardising', mins=35,
 lead=r'How to turn any normal question into a standard normal one, and use the table in both directions.', widget='dist',
 pre=[(r"Mean and standard deviation", r"The mean is the centre. The standard deviation \(\sigma\) is the typical distance from it. The variance is \(\sigma^2\)."), (r"Symmetry", r"A symmetric curve has equal area on both sides of its centre, so \(\Pr(Z\lt-1)=\Pr(Z\gt1)\)."), (r"Reading a table", r"A table lists \(\Phi(z)=\Pr(Z\le z)\) for positive \(z\). For example \(\Phi(1)=0.8413\) and \(\Phi(2)=0.9772\).")],
 big=r"""The normal distribution is the bell curve. It has no simple integral, so we never integrate it by hand. Instead, every normal is a **stretched and shifted copy** of one standard curve \(Z\), whose probabilities are in a table.

So every normal question has the same routine: convert to \(z\), look up \(\Phi\), and convert back if you are finding a cut-off.""",
 analogy=r"""Exam marks in different subjects have different averages and spreads. To compare them, you ask 'how many standard deviations above average?'. That is a \(z\)-score. Once everything is in \(z\) units, one table works for all of them.""",
 defn=r"""If \(X\sim\operatorname{Normal}(\mu,\sigma^2)\), then \(Z=\tfrac{X-\mu}{\sigma}\sim\operatorname{Normal}(0,1)\) and \(\Pr(X\le x)=\Phi\big(\tfrac{x-\mu}{\sigma}\big)\).""",
 tiny=r"""\(X\sim\operatorname{Normal}(60,100)\). Then \(\sigma=10\). \(\Pr(X\lt80)=\Phi\big(\tfrac{80-60}{10}\big)=\Phi(2)\approx0.9772\).

Check on the standard normal: \(\Pr(Z\lt1)=\Phi(1)\approx0.8413\).""",
 layers=[('intervals and tails', r"""**Right tail:** \(\Pr(X\gt x)=1-\Phi(z)\). **Interval:** \(\Pr(a\lt X\lt b)=\Phi(z_b)-\Phi(z_a)\). **Negative** \(z\): \(\Phi(-z)=1-\Phi(z)\).

With \(\mu=60\), \(\sigma=10\): \(\Pr(50\lt X\lt70)=\Phi(1)-\Phi(-1)=2\Phi(1)-1\approx0.6827\). About 68% of the probability lies within one standard deviation."""),
  ('cut-offs and percentiles', r"""Reverse the routine. For a probability \(q\), find \(z_q=\Phi^{-1}(q)\) from the table, then \(x=\mu+\sigma z_q\).

\(X\sim\operatorname{Normal}(100,225)\), so \(\sigma=15\). The 95th percentile: \(z=1.645\), \(x=100+15\cdot1.645\approx124.67\).

Two known probabilities give two equations for \(\mu\) and \(\sigma\): \(\Pr(X\lt40)=0.1587\) and \(\Pr(X\lt60)=0.8413\) mean \(z=-1\) and \(z=1\), so \(\mu=50\) and \(\sigma=10\)."""),
  ('linear changes and sums', r"""If \(X\sim\operatorname{Normal}(\mu,\sigma^2)\), then \(aX+b\sim\operatorname{Normal}(a\mu+b,\,a^2\sigma^2)\). The standard deviation is multiplied by \(\lvert a\rvert\).

Independent normals add: \(\operatorname{Normal}(5,4)+\operatorname{Normal}(3,5)\) is \(\operatorname{Normal}(8,9)\). Means add and **variances** add. Then \(\Pr(\text{sum}\lt11)=\Phi\big(\tfrac{11-8}{3}\big)=\Phi(1)\approx0.8413\).""")],
 formula=r"""$$\Pr(X\le x)=\Phi\!\left(\frac{x-\mu}{\sigma}\right),\qquad \Phi(-z)=1-\Phi(z),\qquad x_q=\mu+\sigma\,\Phi^{-1}(q)$$""",
 symbols=[(r"\(\mu\)", r"the mean (centre)"), (r"\(\sigma^2\)", r"the variance; \(\sigma\) is the standard deviation"), (r"\(z\)", r"the number of standard deviations from the mean"), (r"\(\Phi\)", r"the CDF of the standard normal")],
 checks=dict(
  big=dict(q=r"To find \(\Pr(X\le x)\) for a normal \(X\), you first", o=[r"compute \(z=\tfrac{x-\mu}{\sigma}\)", r"integrate the density by hand", r"compute \(\tfrac{x}{\mu}\)", r"compute \(x-\sigma\)"], a=0, e=r"Standardise, then use \(\Phi\)."),
  tiny=dict(t='num', q=r"\(Z\sim\operatorname{Normal}(0,1)\). Find \(\Pr(Z\lt1)\) (4 decimals).", a=st.norm.cdf(1), tol=0.0005, e=r"\(\Phi(1)\approx0.8413\)."),
  L1=dict(t='num', q=r"\(X\sim\operatorname{Normal}(60,100)\). Find \(\Pr(X\lt80)\) (4 decimals).", a=st.norm.cdf(2), tol=0.0005, e=r"\(\Phi(2)\approx0.9772\)."),
  L2=dict(t='num', q=r"\(X\sim\operatorname{Normal}(60,100)\). Find \(\Pr(50\lt X\lt70)\) (4 decimals).", a=2 * st.norm.cdf(1) - 1, tol=0.0005, e=r"\(2\Phi(1)-1\approx0.6827\)."),
  L3=dict(t='num', q=r"\(X\sim\operatorname{Normal}(100,225)\). Find the 95th percentile (2 decimals).", a=100 + 15 * st.norm.ppf(0.95), tol=0.03, e=r"\(100+15\cdot1.645\approx124.67\)."),
  formula=dict(q=r"For \(X\sim\operatorname{Normal}(10,\,16)\), the standard deviation is", o=[r"\(4\)", r"\(16\)", r"\(256\)", r"\(\sqrt{10}\)"], a=0, e=r"The second number is the variance, so \(\sigma=\sqrt{16}=4\).")),
 traps=[r"Using the variance as the standard deviation (dividing by 16 instead of 4).", r"Forgetting \(\Phi(-z)=1-\Phi(z)\) when the table has only positive \(z\).", r"Reporting \(\Phi(z)\) when the question asks for the **right** tail.", r"Adding standard deviations instead of variances for a sum of independent normals."],
 summary=[r"Standardise: \(z=\tfrac{x-\mu}\sigma\), then \(\Phi(z)\).", r"Tails and intervals use \(1-\Phi\), differences of \(\Phi\), and symmetry.", r"Cut-offs: \(x=\mu+\sigma z_q\). Linear change: \(aX+b\sim\operatorname{Normal}(a\mu+b,a^2\sigma^2)\)."],
 trick=r"**'Subtract the mean, divide by the SD (not the variance), then look up.'**",
 practice=dict(q=r"\(X\sim\operatorname{Normal}(70,100)\). Find \(\Pr(X\gt85)\) and the 90th percentile.", sol=r"""\(\sigma=10\), \(z=1.5\): \(1-\Phi(1.5)=1-0.9332=0.0668\). 90th percentile: \(70+10\cdot1.2816=82.82\).""")),
]

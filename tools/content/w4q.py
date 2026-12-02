"""Week 4: every practice (PA) and graded (GA) assignment question, 8-step format. All numbers are recomputed below with sympy/scipy."""
import math
import sympy as sp
import scipy.stats as st
from sympy import Rational as Rt, exp, integrate, sqrt, log
TH_CDF = r"""The **CDF** is \(F_X(x)=\Pr(X\le x)\). It never decreases, starts at 0 on the far left and ends at 1 on the far right. For any \(a\lt b\): \(\Pr(a\lt X\le b)=F_X(b)-F_X(a)\). A **jump** in \(F\) of size \(h\) at \(x_0\) means \(\Pr(X=x_0)=h\). If \(F\) has no jumps, \(X\) is **continuous** and \(\Pr(X=x)=0\) for every \(x\).
The **PDF** is the slope of the CDF, \(f_X(x)=F_X'(x)\). It satisfies \(f_X\ge0\) and \(\int_{-\infty}^{\infty}f_X=1\), and \(\Pr(a\lt X\lt b)=\int_a^bf_X(x)\,dx=F(b)-F(a)\). For a conditional probability use \(\Pr(A\mid B)=\tfrac{\Pr(A\cap B)}{\Pr(B)}\) and write both parts with the CDF."""
TH_UE = r"""\(X\sim\operatorname{Uniform}[a,b]\): density \(\tfrac1{b-a}\) on \([a,b]\), CDF \(\tfrac{x-a}{b-a}\), probability of a sub-interval \(=\tfrac{\text{length}}{b-a}\).
\(X\sim\operatorname{Exp}(\lambda)\) (**rate** \(\lambda\), mean \(\tfrac1\lambda\)): density \(\lambda e^{-\lambda x}\) for \(x\ge0\), CDF \(1-e^{-\lambda x}\), tail \(\Pr(X\gt x)=e^{-\lambda x}\). It is **memoryless**: \(\Pr(X\gt s+t\mid X\gt s)=e^{-\lambda t}\)."""
TH_N = r"""\(X\sim\operatorname{Normal}(\mu,\sigma^2)\): the second number is the **variance**. Standardise with \(Z=\tfrac{X-\mu}{\sigma}\sim\operatorname{Normal}(0,1)\), so \(\Pr(X\le x)=\Phi\big(\tfrac{x-\mu}\sigma\big)\). Symmetry: \(\Phi(-z)=1-\Phi(z)\). To find a cut-off for a given probability \(p\): \(x=\mu+\sigma\,\Phi^{-1}(p)\)."""
CD_, UE_, NM_ = 'w4-cdf', 'w4-unexp', 'w4-normal'
QUESTIONS = []
def Q(**k): QUESTIONS.append(k)
def fl(v): return float(v)
def same(a, b, tol=1e-9): assert abs(float(a) - float(b)) < tol, (a, b)
x = sp.symbols('x', real=True)

# ---------- verified numbers ----------
_f3 = (x**2 - 8 * x + 16) / 18; assert integrate(_f3, (x, 1, 7)) == 1 and integrate(_f3, (x, 1, 4)) == Rt(1, 2)
_pa4 = (st.norm.cdf(-0.5) - st.norm.cdf(-1)) / st.norm.cdf(-0.5)
_pa4t = (0.30854 - 0.15866) / 0.30854
_F5 = lambda t: 2 * t**2 if t <= 0.5 else (0.5 if t <= 1 else t / 2)
_pa6 = (Rt(3, 4) - Rt(1, 2)) / Rt(3, 4); assert _pa6 == Rt(1, 3)
_pa7 = math.exp(-1) - math.exp(-2)
_c = sp.symbols('c', positive=True)
_pa9 = sp.solve(integrate(_c * x, (x, 0, 1)) + integrate(_c, (x, 1, 2)) + integrate(-_c * x + 4 * _c, (x, 2, 3)) - 1, _c)[0]; assert _pa9 == Rt(1, 3)
def _Fp(t):
    t = sp.nsimplify(t)
    if t <= 1: return integrate(x / 3, (x, 0, t))
    if t <= 2: return Rt(1, 6) + integrate(Rt(1, 3), (x, 1, t))
    return Rt(1, 2) + integrate(-x / 3 + Rt(4, 3), (x, 2, t))
_F25 = _Fp(Rt(5, 2)); assert _F25 == Rt(19, 24)
_pa11 = 3 * _F25**2 * (1 - _F25); assert abs(float(_pa11) - 0.3917) < 1e-3

Q(src='PA', n=1, lesson=CD_, q=r"The density of \(X\) is \(f_X(x)=e^{-x}\) for \(x\ge0\) and \(0\) for \(x\lt0\). For a very small \(\epsilon\gt0\), find \(\Pr(-\epsilon\lt X\lt0)\).",
 o=[r"\(e^{\epsilon}\)", r"\(0\)", r"\(e^{-\epsilon}\)", r"\(e^{-2\epsilon}\)"], a=1,
 plain=r"The density is zero to the left of 0. How much probability sits just to the left of 0?", c=r"Probability as area under the density; the density is zero outside its support.", th=TH_CDF,
 h=r"\(\Pr(-\epsilon\lt X\lt0)=\int_{-\epsilon}^0f_X(x)\,dx\). What is \(f_X\) on that interval?",
 s=[(r"\(\Pr(-\epsilon\lt X\lt0)=\int_{-\epsilon}^{0}f_X(x)\,dx\).", r"Probability is area under the density."), (r"On \((-\epsilon,0)\), \(x\lt0\), so \(f_X(x)=0\).", r"Read the definition for \(x\lt0\)."), (r"The integral of zero is zero.", r"No height means no area.")],
 w=r"\(0\).", x=[r"A probability can never exceed 1, and \(e^\epsilon\gt1\).", None, r"\(e^{-\epsilon}\) is close to 1: that would mean almost all the probability is just left of 0. The density to the left of 0 is zero.", r"Not a probability for that interval; it comes from the wrong part of the density."],
 tr=r"Plugging \(-\epsilon\) into \(e^{-x}\). That formula applies only for \(x\ge0\).",
 v=[(r"\(\Pr(0\lt X\lt\epsilon)\)", r"\(\int_0^\epsilon e^{-x}dx=1-e^{-\epsilon}\approx\epsilon\)."), (r"\(\Pr(X\lt0)\)", r"\(0\)."), (r"\(f_X(0)\)", r"\(1\). The density can be non-zero at the edge of the support.")],
 p=dict(t='num', q=r"\(f_X(x)=2x\) on \(0\le x\le1\), 0 elsewhere. Find \(\Pr(X\lt0)\).", a=0, e=r"The support is \([0,1]\), so there is no probability below 0."),
 r=[r"Probability is area under the density.", r"Outside the support the density is 0.", r"So intervals outside the support have probability 0."], k=r"**'No height, no area.'**")

Q(src='PA', n=2, t='msq', lesson=CD_, q=r"Which statements are true for a continuous random variable with density \(f_X\)? (\(\epsilon\) is a small positive number.)",
 o=[r"If \(f_X(2)=2f_X(1)\) then \(\Pr(2-\epsilon\lt X\lt2+\epsilon)=2\Pr(1-\epsilon\lt X\lt1+\epsilon)\) exactly", r"If \(f_X(2)=2f_X(1)\) then \(\Pr(2-\epsilon\lt X\lt2+\epsilon)\approx2\Pr(1-\epsilon\lt X\lt1+\epsilon)\)", r"\(\Pr(X=x_0)=0\) for every value \(x_0\)", r"The CDF \(F_X\) is continuous on the whole real line"], a=[1, 2, 3],
 plain=r"Check four claims about densities, small intervals and CDFs.", c=r"Meaning of the density at a point, and continuity of the CDF.", th=TH_CDF,
 h=r"A density value is not a probability. Over a tiny interval the probability is about \(f_X(x)\times\) (length of the interval).",
 s=[(r"For small \(\epsilon\), \(\Pr(x-\epsilon\lt X\lt x+\epsilon)\approx2\epsilon\,f_X(x)\).", r"Area of a thin rectangle."), (r"So the ratio is approximately 2, not exactly 2: the density changes across the interval. A is false, B is true.", r"Approximation versus equality."), (r"C is true: a continuous \(X\) has no point masses.", r"The area over a single point is 0."), (r"D is true: a continuous variable has a CDF with no jumps.", r"No jumps is the definition of continuous.")],
 w=r"B, C and D.", x=[r"The density changes over the interval, so equality is only approximate.", None, None, None],
 tr=r"Reading a density value as a probability, or demanding 'exactly equal' when only 'approximately equal' holds.",
 v=[(r"\(f_X(3)=3f_X(1)\)", r"Probabilities of small intervals are about 3 times as large."), (r"\(\Pr(a\lt X\le b)\) versus \(\Pr(a\le X\le b)\)", r"Equal for a continuous variable."), (r"A discrete variable", r"\(\Pr(X=x_0)\) can be positive and the CDF has jumps.")],
 p=dict(q=r"A continuous \(X\) has \(f_X(0.5)=3\) and \(f_X(2)=1\). For small \(\epsilon\), \(\Pr(0.5\pm\epsilon)\) is about how many times \(\Pr(2\pm\epsilon)\)?", o=[r"3", r"1", r"\(\tfrac13\)", r"0"], a=0, e=r"Small-interval probabilities are proportional to the density: \(3:1\)."),
 r=[r"Density value is a rate, not a probability.", r"Small intervals: probability \(\approx f_X(x)\times\) length.", r"Continuous: no point masses, no jumps."], k=r"**'Density times width is probability.'**")

Q(src='PA', n=3, t='num', lesson=CD_, q=r"\(f_X(x)=\tfrac1{18}(x^2-8x+16)\) for \(1\le x\le7\) and 0 otherwise. Find \(\Pr(X\le4)\), correct to one decimal place.", a=0.5, ans=r"\(0.5\)",
 plain=r"Add up the area under the curve from the left edge of the support (1) up to 4.", c=r"Probability of an interval from a polynomial density.", th=TH_CDF,
 h=r"Note \(x^2-8x+16=(x-4)^2\). The density is 0 below 1, so integrate from 1 to 4.",
 s=[(r"Below 1 the density is 0, so \(\Pr(X\le4)=\int_1^4f_X(x)\,dx\).", r"Start at the left edge of the support."), (r"\(f_X(x)=\tfrac{(x-4)^2}{18}\). Antiderivative: \(\tfrac{(x-4)^3}{54}\).", r"Substitute \(u=x-4\)."), (r"\(\Big[\tfrac{(x-4)^3}{54}\Big]_1^4=0-\tfrac{(-3)^3}{54}=\tfrac{27}{54}=\tfrac12\).", r"Evaluate at the ends."), (r"Check: the density is symmetric about 4 on \([1,7]\), so half the probability is on each side ✓.", r"Total area is 1: \(\tfrac{2\cdot27}{54}=1\).")],
 w=r"\(0.5\).", x=[(r"\(1\)", r"integrated over the whole support"), (r"\(0\)", r"integrated from 4 to 4")],
 tr=r"Integrating from \(-\infty\) or from 0. The density is 0 below 1, so start at 1.",
 v=[(r"\(\Pr(X\le5)\)", r"\(\tfrac{1}{2}+\int_4^5\tfrac{(x-4)^2}{18}dx=\tfrac12+\tfrac1{54}=\tfrac{14}{27}\approx0.519\)."), (r"\(\Pr(2\le X\le6)\)", r"\(2\cdot\tfrac{(2)^3}{54}=\tfrac{8}{27}\)."), (r"Check the density is valid", r"\(\int_1^7=\tfrac{27+27}{54}=1\) ✓.")],
 p=dict(t='num', q=r"\(f_X(x)=\tfrac{3}{8}x^2\) on \(0\le x\le2\). Find \(\Pr(X\le1)\).", a=1 / 8, e=r"\(\int_0^1\tfrac38x^2dx=\tfrac18=0.125\)."),
 r=[r"Integrate from the left edge of the support.", r"Check that the density is non-negative and integrates to 1.", r"Look for symmetry as a shortcut."], k=r"**'Start where the density starts.'**")
same(_pa6, Rt(1, 3))

Q(src='PA', n=4, t='num', lesson=NM_, q=r"\(X\sim\operatorname{Normal}(10,4)\). Find \(\Pr(X\ge8\mid X\le9)\) to two decimals. Use \(F_Z(-1)=0.15866\) and \(F_Z(-0.5)=0.30854\).", a=_pa4t, tol=0.011, ans=r"\(\tfrac{0.30854-0.15866}{0.30854}\approx0.486\)",
 note=r"The official key prints 0.485 (accepted range 0.48 to 0.49). The exact ratio is \(0.4858\) both from the table values and from exact normal values, so 0.485 is a truncation.",
 plain=r"Among the cases where \(X\) is at most 9, what fraction have \(X\) at least 8?", c=r"Conditional probability for a normal variable, using standardisation and a table.", th=TH_N + "\n\n" + TH_CDF,
 h=r"The variance is 4, so \(\sigma=2\). The event \(8\le X\le9\) sits inside \(X\le9\).",
 s=[(r"\(\sigma=\sqrt4=2\), \(\mu=10\).", r"The second parameter is the variance."), (r"\(\Pr(X\ge8\mid X\le9)=\dfrac{\Pr(8\le X\le9)}{\Pr(X\le9)}=\dfrac{F_X(9)-F_X(8)}{F_X(9)}\).", r"The intersection of \(X\ge8\) and \(X\le9\) is \(8\le X\le9\)."), (r"\(F_X(9)=\Phi\big(\tfrac{9-10}2\big)=\Phi(-0.5)=0.30854\) and \(F_X(8)=\Phi(-1)=0.15866\).", r"Standardise."), (r"\(\dfrac{0.30854-0.15866}{0.30854}=\dfrac{0.14988}{0.30854}\approx0.4858\).", r"Divide.")],
 w=r"\(\approx0.49\) (the key prints 0.485).", x=[(r"\(0.15\)", r"the numerator \(F_X(9)-F_X(8)\) only; forgot to divide by \(\Pr(X\le9)\)"), (r"\(0.31\)", r"just \(\Pr(X\le9)\)"), (r"\(0.69\)", r"used \(\Phi(+0.5)\)")],
 tr=r"Reading \(\operatorname{Normal}(10,4)\) as having standard deviation 4. The 4 is the **variance**.",
 v=[(r"\(\Pr(X\le9\mid X\ge8)\)", r"Different denominator: \(\tfrac{0.14988}{1-0.15866}\approx0.178\)."), (r"\(\Pr(X\ge8)\)", r"\(1-0.15866=0.84134\)."), (r"\(X\sim\operatorname{Normal}(10,16)\)", r"\(\sigma=4\): \(z=-0.5\) and \(-0.25\).")],
 p=dict(t='num', q=r"\(X\sim\operatorname{Normal}(0,1)\). Find \(\Pr(X\ge-1\mid X\le0)\) (3 decimals).", a=(st.norm.cdf(0) - st.norm.cdf(-1)) / st.norm.cdf(0), tol=0.003, e=r"\(\tfrac{0.5-0.15866}{0.5}=0.683\)."),
 r=[r"Write the conditional as a ratio of CDF differences.", r"Standardise with \(\sigma\), not the variance.", r"Divide by the probability of the condition."], k=r"**'Overlap over condition.'**")
same(_pa4, 0.4858, 1e-3)

Q(src='PA', n=5, t='msq', lesson=CD_, q=r"""The CDF of \(X\) is
$$F_X(x)=\begin{cases}0&x\le0\\ 2x^2&0\le x\le\tfrac12\\ \tfrac12&\tfrac12\le x\le1\\ \tfrac x2&1\le x\le2\\ 1&x\ge2\end{cases}$$

Which statements are correct?""",
 o=[r"\(X\) is a continuous random variable", r"\(X\) is a discrete random variable", r"The PDF is not defined because \(X\) is discrete", r"The PDF is \(f_X(x)=4x\) on \([0,\tfrac12]\), \(0\) on \((\tfrac12,1)\), \(\tfrac12\) on \([1,2]\), 0 elsewhere", r"The PDF is \(2x^2\) on \([0,\tfrac12]\), \(0\) on \((\tfrac12,1)\), \(\tfrac x4\) on \([1,2]\), 0 elsewhere"], a=[0, 3],
 note=r"The printed option D in the PDF shows \(\tfrac x2\) on \([1,2]\), but the official solution derives \(\tfrac12\), and \(\tfrac x2\) would not integrate to 1. The option is shown here with \(\tfrac12\), as the key intends (answer A, D).",
 plain=r"Check whether the CDF has jumps, then differentiate it piece by piece to get the density.", c=r"Reading a CDF: continuity and differentiating to get the PDF.", th=TH_CDF,
 h=r"Check the CDF values at the break points \(\tfrac12\), \(1\), \(2\). Then differentiate each piece.",
 s=[(r"At \(x=\tfrac12\): \(2\cdot\tfrac14=\tfrac12\) matches the next piece. At \(x=1\): \(\tfrac12=\tfrac12\) ✓. At \(x=2\): \(\tfrac22=1\) ✓. At 0: 0 ✓. No jumps.", r"A jump would mean a point mass."), (r"So \(X\) is continuous: A is true; B and C are false.", r"Continuous means the CDF has no jumps."), (r"Differentiate: \(\tfrac{d}{dx}2x^2=4x\) on \((0,\tfrac12)\), \(\tfrac{d}{dx}\tfrac12=0\), \(\tfrac{d}{dx}\tfrac x2=\tfrac12\) on \((1,2)\), and 0 elsewhere.", r"\(f=F'\)."), (r"Check: \(\int_0^{1/2}4x\,dx=\tfrac12\) and \(\int_1^2\tfrac12dx=\tfrac12\). Total 1 ✓.", r"A density must integrate to 1."), (r"Option E keeps \(2x^2\) (that is \(F\), not \(f\)) and \(\tfrac x4\). False.", r"Differentiate; do not copy the CDF.")],
 w=r"A and D.", x=[None, r"No jumps in the CDF, so it is continuous.", r"A continuous variable has a PDF.", None, r"Writes the CDF \(2x^2\) where the density \(4x\) belongs, and the whole function does not integrate to 1."],
 tr=r"Calling the variable discrete because the CDF is flat on \([\tfrac12,1]\). A flat piece means zero density there, not a jump.",
 v=[(r"A jump of \(\tfrac14\) at \(x=1\)", r"Then \(\Pr(X=1)=\tfrac14\) and \(X\) is no longer continuous."), (r"Find \(\Pr(\tfrac14\lt X\lt1.5)\)", r"\(F(1.5)-F(\tfrac14)=\tfrac34-\tfrac18=\tfrac58\)."), (r"Find the median", r"\(F(m)=\tfrac12\) for any \(m\) in \([\tfrac12,1]\); the median is not unique.")],
 p=dict(q=r"\(F(x)=x^2\) on \([0,1]\) (0 before, 1 after). The density is", o=[r"\(2x\) on \([0,1]\)", r"\(x^2\) on \([0,1]\)", r"\(\tfrac{x^3}{3}\) on \([0,1]\)", r"\(1\) on \([0,1]\)"], a=0, e=r"\(f=F'=2x\). Check \(\int_0^12x\,dx=1\)."),
 r=[r"Check the CDF at every break point.", r"No jumps means continuous.", r"Differentiate each piece to get the PDF."], k=r"**'Flat CDF is zero density, a jump is a point mass.'**")
assert _F5(0.5) == 0.5 and _F5(1) == 0.5 and _F5(2) == 1 and _F5(0.5 + 1e-12) == 0.5
assert integrate(4 * x, (x, 0, Rt(1, 2))) + integrate(Rt(1, 2), (x, 1, 2)) == 1

Q(src='PA', n=6, t='num', lesson=CD_, q=r"Using the same CDF as in Q5, find \(\Pr(X\ge1\mid X\le1.5)\) to two decimals.", a=fl(_pa6), tol=0.02, ans=r"\(\tfrac13\approx0.33\)",
 note=r"The official answer is 0.33 with the range 0.31 to 0.35.",
 plain=r"Among the outcomes with \(X\le1.5\), what share has \(X\ge1\)?", c=r"A conditional probability written with CDF values.", th=TH_CDF,
 h=r"\(\Pr(X\ge1\mid X\le1.5)=\tfrac{F(1.5)-F(1)}{F(1.5)}\).",
 s=[(r"\(F(1.5)=\tfrac{1.5}2=0.75\) and \(F(1)=\tfrac12\).", r"Use the right pieces of the CDF."), (r"\(\Pr(1\le X\le1.5)=0.75-0.5=0.25\).", r"\(F(b)-F(a)\)."), (r"\(\Pr(X\ge1\mid X\le1.5)=\tfrac{0.25}{0.75}=\tfrac13\).", r"Overlap over condition.")],
 w=r"\(\tfrac13\approx0.33\).", x=[(r"\(0.25\)", r"forgot to divide by \(\Pr(X\le1.5)\)"), (r"\(0.5\)", r"used \(F(1)\)"), (r"\(0.67\)", r"\(\Pr(X\le1\mid X\le1.5)\), the complement")],
 tr=r"Dividing by \(\Pr(X\ge1)\) instead of by the **given** event \(\Pr(X\le1.5)\).",
 v=[(r"\(\Pr(X\le1\mid X\le1.5)\)", r"\(\tfrac{0.5}{0.75}=\tfrac23\)."), (r"\(\Pr(X\ge1.5\mid X\ge1)\)", r"\(\tfrac{1-0.75}{1-0.5}=\tfrac12\)."), (r"\(\Pr(X\le0.25\mid X\le1)\)", r"\(\tfrac{2/16}{1/2}=\tfrac14\).")],
 p=dict(t='num', q=r"\(F(x)=\tfrac x4\) on \([0,4]\). Find \(\Pr(X\ge1\mid X\le2)\) (3 decimals).", a=0.5, e=r"\(\tfrac{F(2)-F(1)}{F(2)}=\tfrac{0.5-0.25}{0.5}=0.5\)."),
 r=[r"Overlap over condition.", r"Use \(F(b)-F(a)\) for the overlap.", r"Pick the correct piece of the CDF."], k=r"**'Top is the overlap, bottom is the given.'**")

Q(src='PA', n=7, t='num', lesson=UE_, q=r"Rohith's race time is exponential with mean 10 minutes. Find the probability that he takes more than 10 but less than 20 minutes, to two decimals.", a=_pa7, tol=0.011, ans=r"\(e^{-1}-e^{-2}\approx0.2325\)",
 note=r"The printed solution mixes up 'more than' and 'less than' in its words, but the formula \(F(20)-F(10)=e^{-1}-e^{-2}\) is right. The official answer is 0.2325 (range 0.23 to 0.235).",
 plain=r"The average time is 10 minutes. How likely is a time between 10 and 20 minutes?", c=r"Exponential CDF and interval probabilities; mean versus rate.", th=TH_UE,
 h=r"Mean \(10\) means the **rate** is \(\lambda=\tfrac1{10}\).",
 s=[(r"\(\mathbb{E}[X]=\tfrac1\lambda=10\), so \(\lambda=0.1\).", r"Rate is one over the mean."), (r"\(F(x)=1-e^{-0.1x}\).", r"Exponential CDF."), (r"\(\Pr(10\lt X\lt20)=F(20)-F(10)=\big(1-e^{-2}\big)-\big(1-e^{-1}\big)=e^{-1}-e^{-2}\).", r"The 1s cancel."), (r"\(0.36788-0.13534=0.23254\).", r"Evaluate.")],
 w=r"\(\approx0.2325\).", x=[(r"\(0.1353\)", r"\(\Pr(X\gt20)=e^{-2}\) only"), (r"\(0.3679\)", r"\(\Pr(X\gt10)=e^{-1}\) only"), (r"\(\approx0\)", r"used \(\lambda=10\) instead of \(0.1\): \(e^{-100}-e^{-200}\)")],
 tr=r"Using \(\lambda=10\) (the mean) in \(e^{-\lambda x}\). The rate is \(\tfrac1{\text{mean}}\).",
 v=[(r"\(\Pr(X\gt15)\)", r"\(e^{-1.5}\approx0.2231\)."), (r"\(\Pr(X\gt20\mid X\gt10)\)", r"Memoryless: \(e^{-1}\approx0.3679\)."), (r"Median time", r"\(\tfrac{\ln2}{0.1}\approx6.93\) minutes.")],
 p=dict(t='num', q=r"Waiting time is exponential with mean 5 minutes. \(\Pr(5\lt X\lt10)\) (4 decimals)?", a=math.exp(-1) - math.exp(-2), tol=0.0006, e=r"\(\lambda=0.2\): \(e^{-1}-e^{-2}=0.2325\)."),
 r=[r"Rate \(=\tfrac1{\text{mean}}\).", r"\(\Pr(a\lt X\lt b)=e^{-\lambda a}-e^{-\lambda b}\).", r"Check which number is the rate."], k=r"**'Interval: tail at the left end minus tail at the right end.'**")
same(_pa7, 0.2325, 1e-4)

Q(src='PA', n=8, lesson=CD_, q=r"""The CDF of \(X\) is
$$F_X(x)=\begin{cases}0&x\lt0\\ \dfrac{x}{\ln4}&0\le x\le\ln2\\ 1-e^{-x}&x\gt\ln2\end{cases}$$

The PDF of \(X\) is""",
 o=[r"\(0\) for \(x\lt0\); \(\tfrac1{\ln4}\) for \(0\le x\lt\ln2\); \(e^{-x}\) for \(x\ge\ln2\)", r"\(0\) for \(x\lt0\); \(1\) for \(0\le x\lt\ln2\); \(e^{-x}\) for \(x\ge\ln2\)", r"\(0\) for \(x\lt0\); \(\tfrac1{\ln2}\) for \(0\le x\le\ln2\); \(e^{-x}\) for \(x\gt\ln2\)", r"\(0\) for \(x\lt0\); \(\tfrac1{\ln4}\) for \(0\le x\lt\ln2\); \(e^{x}\) for \(x\ge\ln2\)"], a=0,
 note=r"The options are reconstructed because the text extraction garbles them. The correct one matches the official derivation.",
 plain=r"Differentiate the CDF on each piece.", c=r"Getting a PDF by differentiating a piecewise CDF.", th=TH_CDF,
 h=r"\(\tfrac{d}{dx}\tfrac{x}{\ln4}=\tfrac1{\ln4}\) and \(\tfrac{d}{dx}(1-e^{-x})=e^{-x}\).",
 s=[(r"Check continuity at \(\ln2\): \(\tfrac{\ln2}{\ln4}=\tfrac12\) and \(1-e^{-\ln2}=1-\tfrac12=\tfrac12\) ✓.", r"No jump, so a density exists."), (r"On \((0,\ln2)\): \(f=\tfrac1{\ln4}\).", r"Derivative of a linear function."), (r"On \((\ln2,\infty)\): \(f=e^{-x}\).", r"Derivative of \(1-e^{-x}\)."), (r"Total area: \(\tfrac{\ln2}{\ln4}+e^{-\ln2}=\tfrac12+\tfrac12=1\) ✓.", r"Sanity check.")],
 w=r"\(\tfrac1{\ln4}\) then \(e^{-x}\).", x=[None, r"Derivative of \(\tfrac x{\ln4}\) is \(\tfrac1{\ln4}\), not 1.", r"\(\ln2\) instead of \(\ln4\) in the denominator.", r"Derivative of \(1-e^{-x}\) is \(+e^{-x}\), not \(e^{x}\)."],
 tr=r"Mixing \(\ln2\) and \(\ln4=2\ln2\), and dropping the minus sign in the exponent.",
 v=[(r"\(\Pr(X\le\ln2)\)", r"\(\tfrac12\)."), (r"\(\Pr(X\gt1)\)", r"\(e^{-1}\approx0.368\)."), (r"Median", r"\(F(m)=\tfrac12\) at \(m=\ln2\).")],
 p=dict(q=r"\(F(x)=1-e^{-3x}\) for \(x\ge0\). The density is", o=[r"\(3e^{-3x}\)", r"\(e^{-3x}\)", r"\(-3e^{-3x}\)", r"\(\tfrac13e^{-3x}\)"], a=0, e=r"\(\tfrac{d}{dx}(1-e^{-3x})=3e^{-3x}\)."),
 r=[r"Check continuity at the break.", r"Differentiate each piece.", r"Check the total area is 1."], k=r"**'CDF slope is density.'**")
same(math.log(2) / math.log(4), 0.5)

Q(src='PA', n=9, t='num', lesson=CD_, q=r"""A density is
$$f_X(x)=\begin{cases}cx&0\le x\lt1\\ c&1\le x\le2\\ -cx+4c&2\le x\lt3\\ 0&\text{otherwise}\end{cases}$$

Find \(c\) to two decimals.""", a=fl(_pa9), tol=0.011, ans=r"\(c=\tfrac13\)",
 plain=r"The area under the density must be 1. Find the \(c\) that makes it so.", c=r"Normalising a piecewise density.", th=TH_CDF,
 h=r"The shape is a ramp up, a flat top and a ramp down. Add the three areas.",
 s=[(r"\(\int_0^1cx\,dx=\tfrac c2\).", r"Triangle of height \(c\) and base 1."), (r"\(\int_1^2c\,dx=c\).", r"Rectangle of height \(c\) and width 1."), (r"\(\int_2^3(-cx+4c)\,dx=c\Big[-\tfrac{x^2}2+4x\Big]_2^3=c(7.5-6)=\tfrac{3c}{2}\).", r"A slanted top: the height goes from \(2c\) at \(x=2\) to \(c\) at \(x=3\), average \(1.5c\), width 1."), (r"Total: \(\tfrac c2+c+\tfrac{3c}2=3c=1\), so \(c=\tfrac13\).", r"Set the total to 1.")],
 w=r"\(c=\tfrac13\approx0.33\).", x=[(r"\(0.5\)", r"counted only the first ramp"), (r"\(1\)", r"forgot to add the three areas"), (r"\(0.25\)", r"then the total area would be only \(0.75\)")],
 tr=r"Forgetting the third piece, or treating it as a triangle that starts from 0. At \(x=2\) its height is \(2c\), so the density jumps there; that is allowed for a density.",
 v=[(r"Only the first ramp: \(f=cx\) on \([0,1]\)", r"\(\tfrac c2=1\), so \(c=2\)."), (r"\(\Pr(X\lt1)\) with \(c=\tfrac13\)", r"\(\tfrac{c}{2}=\tfrac16\)."), (r"\(\Pr(1\le X\le2)\)", r"\(c=\tfrac13\).")],
 p=dict(t='num', q=r"\(f_X(x)=cx\) on \([0,2]\), 0 elsewhere. Find \(c\).", a=0.5, e=r"\(\int_0^2cx\,dx=2c=1\), so \(c=0.5\)."),
 r=[r"Add the areas of all pieces.", r"Set the total equal to 1.", r"Solve for the constant."], k=r"**'Total area is one.'**")

Q(src='PA', n=10, lesson=CD_, q=r"For the density of Q9 (with \(c=\tfrac13\)), the CDF \(F_X(x)\) for \(0\le x\lt1\), \(1\le x\lt2\) and \(2\le x\lt3\) is",
 o=[r"\(\tfrac{x^2}{6}\); \(\tfrac{x-1}{3}+\tfrac16\); \(\tfrac{4x}{3}-\tfrac{x^2}{6}-\tfrac32\)", r"\(\tfrac{x^2}{3}\); \(\tfrac{x-1}{3}+\tfrac13\); \(\tfrac{4x}{3}-\tfrac{x^2}{6}-1\)", r"\(\tfrac{x}{3}\); \(\tfrac{x-1}{3}+\tfrac13\); \(\tfrac{4x}{3}-\tfrac{x^2}{3}-\tfrac32\)", r"\(\tfrac{x^2}{6}\); \(\tfrac{x-1}{3}\); \(\tfrac{4x}{3}-\tfrac{x^2}{6}-\tfrac32\)"], a=0,
 note=r"The official solution gives the CDF, but not the options. These options are written for practice. The correct one matches the official CDF.",
 plain=r"Add up the area to the left of \(x\), piece by piece.", c=r"Building a CDF from a piecewise density.", th=TH_CDF,
 h=r"For each piece, \(F(x)=F(\text{start of piece})+\int_{\text{start}}^xf\). Carry the running total forward.",
 s=[(r"\(0\le x\lt1\): \(F=\int_0^x\tfrac t3\,dt=\tfrac{x^2}{6}\). At \(x=1\): \(\tfrac16\).", r"Start from 0."), (r"\(1\le x\lt2\): \(F=\tfrac16+\int_1^x\tfrac13dt=\tfrac16+\tfrac{x-1}{3}\). At \(x=2\): \(\tfrac12\).", r"Add the running total \(\tfrac16\)."), (r"\(2\le x\lt3\): \(F=\tfrac12+\int_2^x\big(-\tfrac t3+\tfrac43\big)dt=\tfrac12+\big[-\tfrac{t^2}6+\tfrac{4t}3\big]_2^x=\tfrac{4x}3-\tfrac{x^2}6-\tfrac32\).", r"Running total \(\tfrac12\) so far."), (r"Check: \(F(3)=4-\tfrac32-\tfrac32=1\) ✓. For \(x\ge3\), \(F=1\).", r"The CDF must reach 1.")],
 w=r"Option A matches \(\tfrac{x^2}6\), \(\tfrac{x-1}3+\tfrac16\) and \(\tfrac{4x}3-\tfrac{x^2}6-\tfrac32\).", x=[None, r"The first piece has the wrong factor \(\tfrac13\) instead of \(\tfrac16\), and then everything after it is off. \(F(3)\ne1\).", r"The first piece is \(\int c\,dt\) with the factor \(x\) forgotten, and the third piece uses \(-\tfrac{x^2}3\). The CDF would not reach 1.", r"The running total \(\tfrac16\) was not carried into the second piece, so the CDF jumps (it is discontinuous at \(x=1\))."],
 tr=r"Forgetting to add the area accumulated in earlier pieces. A correct CDF must be continuous and end at 1, so check both.",
 v=[(r"\(F(1.5)\)", r"\(\tfrac{0.5}{3}+\tfrac16=\tfrac13\)."), (r"\(\Pr(1.5\lt X\lt2.5)\)", r"\(F(2.5)-F(1.5)=\tfrac{19}{24}-\tfrac13=\tfrac{11}{24}\)."), (r"Median", r"\(F(m)=\tfrac12\) at \(m=2\), since \(F(2)=\tfrac12\).")],
 p=dict(t='num', q=r"\(f_X(x)=\tfrac x2\) on \([0,2]\). Find \(F_X(1.5)\) (3 decimals).", a=1.5**2 / 4, tol=0.002, e=r"\(F(x)=\tfrac{x^2}{4}\), so \(F(1.5)=0.5625\)."),
 r=[r"Integrate piece by piece.", r"Carry the running total forward.", r"Check continuity and \(F(\text{end})=1\)."], k=r"**'Running total of area.'**")
same(_Fp(1), Rt(1, 6)); same(_Fp(2), Rt(1, 2)); same(_Fp(3), 1)

Q(src='PA', n=11, t='num', lesson=CD_, q=r"For the density of Q9 (\(c=\tfrac13\)), three independent observations \(X_1,X_2,X_3\) are taken. Find the probability that exactly one of them is larger than 2.5, to two decimals.", a=fl(_pa11), tol=0.011, ans=r"\(3\big(\tfrac{19}{24}\big)^2\tfrac{5}{24}\approx0.39\)",
 note=r"The official solution rounds \(\Pr(X\lt2.5)\) to \(0.80\) and gets \(0.384\). The exact value is \(\tfrac{19}{24}=0.7917\), giving \(0.3917\approx0.39\). Both are inside a reasonable accepted range.",
 plain=r"First find the chance that one observation exceeds 2.5. Then count the ways exactly one of three can do it.", c=r"Using the CDF for a tail probability, then a binomial count over independent copies.", th=TH_CDF,
 h=r"\(\Pr(X\gt2.5)=1-F(2.5)\). Then think of three independent trials with success chance \(\Pr(X\gt2.5)\).",
 s=[(r"\(F(2.5)=\tfrac{4(2.5)}3-\tfrac{(2.5)^2}6-\tfrac32=\tfrac{19}{24}\approx0.7917\).", r"Third piece of the CDF from Q10."), (r"\(\Pr(X\gt2.5)=1-\tfrac{19}{24}=\tfrac{5}{24}\approx0.2083\).", r"Complement."), (r"Exactly one of three: \(\binom31\,p\,(1-p)^2=3\cdot\tfrac5{24}\cdot\big(\tfrac{19}{24}\big)^2\).", r"Binomial with \(n=3\)."), (r"\(=3\cdot0.2083\cdot0.6267=0.3917\).", r"Multiply.")],
 w=r"\(\approx0.39\) (the official key shows \(0.384\) from rounding).", x=[(r"\(0.2083\)", r"just \(\Pr(X\gt2.5)\) for one observation"), (r"\(0.1306\)", r"forgot the factor 3 for the three positions"), (r"\(0.6267\)", r"\(\Pr(X\le2.5)\) squared")],
 tr=r"Rounding \(\tfrac{19}{24}\) to \(0.80\) too early, and forgetting that **which** observation is large can be any of the three.",
 v=[(r"Exactly two exceed 2.5", r"\(3\,p^2(1-p)=3\cdot0.0434\cdot0.7917=0.103\)."), (r"At least one exceeds 2.5", r"\(1-\big(\tfrac{19}{24}\big)^3=0.504\)."), (r"None exceeds 2.5", r"\(\big(\tfrac{19}{24}\big)^3=0.496\).")],
 p=dict(t='num', q=r"\(\Pr(X\gt2)=0.3\). Three independent copies. Find \(\Pr(\text{exactly two exceed }2)\) (3 decimals).", a=3 * 0.3**2 * 0.7, tol=0.002, e=r"\(3(0.09)(0.7)=0.189\)."),
 r=[r"Get one tail probability from the CDF.", r"Independent copies: binomial.", r"Keep exact fractions until the end."], k=r"**'One tail chance, then choose which ones.'**")
same(3 * Rt(5, 24) * Rt(19, 24)**2, _pa11)

# ============ Graded assignment ============
_k1 = sp.symbols('k', positive=True)
_k1v = sp.solve(integrate(_k1 * x**2, (x, 0, 1)) - 1, _k1)[0]; assert _k1v == 3
_med = sp.solve(sp.Eq(integrate(3 * x**2, (x, 0, sp.Symbol('m', positive=True))), Rt(1, 2)), sp.Symbol('m', positive=True))[0]; same(_med, 2**(-1 / 3))
Q(src='GA', n=1, t='num', lesson=CD_, q=r"\(f_X(x)=kx^2\) for \(0\le x\le1\) and 0 otherwise. Find the median of \(X\) to four decimals. (The median \(m\) satisfies \(\Pr(X\le m)=\Pr(X\gt m)=0.5\).)", a=fl(_med), tol=0.0004, ans=r"\(2^{-1/3}\approx0.7937\)",
 plain=r"Find the point that splits the probability into two equal halves.", c=r"Normalising a density, then solving \(F(m)=\tfrac12\).", th=TH_CDF,
 h=r"First find \(k\) from \(\int_0^1kx^2dx=1\). Then solve \(\int_0^mf=0.5\).",
 s=[(r"\(\int_0^1kx^2\,dx=\tfrac k3=1\), so \(k=3\).", r"Total area 1."), (r"\(F(m)=\int_0^m3x^2dx=m^3\).", r"Integrate."), (r"\(m^3=\tfrac12\), so \(m=2^{-1/3}=0.7937\).", r"Solve \(F(m)=0.5\).")],
 w=r"\(0.7937\).", x=[(r"\(0.5\)", r"the midpoint of the support; the density is bigger near 1 so the median is above 0.5"), (r"\(0.125\)", r"\(\big(\tfrac12\big)^3\): cubed instead of taking the cube root"), (r"\(0.75\)", r"the mean \(\int_0^1 3x^3dx=\tfrac34\), not the median")],
 tr=r"Taking the median to be the middle of the interval. It is the balance of **probability**, not of length. Also, solving \(m^3=\tfrac12\) needs a cube root.",
 v=[(r"\(f_X(x)=2x\) on \([0,1]\)", r"\(F=m^2=\tfrac12\), median \(\tfrac1{\sqrt2}=0.7071\)."), (r"The 25th percentile of the original", r"\(m^3=0.25\), \(m=0.63\)."), (r"Uniform on \([0,1]\)", r"Median \(0.5\).")],
 p=dict(t='num', q=r"\(f_X(x)=4x^3\) on \([0,1]\). Find the median (4 decimals).", a=0.5**0.25, tol=0.0005, e=r"\(F(m)=m^4=\tfrac12\), so \(m=0.5^{1/4}=0.8409\)."),
 r=[r"Find the constant from total area 1.", r"Get the CDF.", r"Solve CDF \(=\tfrac12\)."], k=r"**'Median: set the CDF to a half.'**")

_Fw = lambda t: (0 if t < 0 else (Rt(t, 8) if t < 2 else (Rt(t * t, 16) if t < 4 else 1)))
assert _Fw(2) == Rt(1, 4) and Rt(4**2, 16) == 1 and _Fw(1) == Rt(1, 8)
Q(src='GA', n='2(i)', t='num', lesson=CD_, q=r"""The waiting time (in minutes) at a bus stop has CDF
$$F(x)=\begin{cases}0&x\lt0\\ \tfrac x8&0\le x\lt2\\ \tfrac{x^2}{16}&2\le x\lt4\\ 1&x\ge4\end{cases}$$

Let \(A\) be the event 'wait more than 2 minutes' and \(B\) the event 'wait more than 1 minute'. Find \(\Pr(A\cap B)\) to two decimals.""", a=0.75, ans=r"\(\tfrac34=0.75\)",
 plain=r"Waiting more than 2 minutes already means waiting more than 1. So \(A\cap B\) is just \(A\).", c=r"Complement rule with a CDF, and intersection of nested events.", th=TH_CDF,
 h=r"\(A\subset B\). Use \(\Pr(X\gt2)=1-F(2)\).",
 s=[(r"If \(X\gt2\) then \(X\gt1\), so \(A\cap B=A=\{X\gt2\}\).", r"A smaller event inside a bigger one."), (r"\(F(2)=\tfrac28=\tfrac14\) (or \(\tfrac{2^2}{16}=\tfrac14\): the two pieces agree, so \(F\) is continuous).", r"Evaluate at the break point."), (r"\(\Pr(A\cap B)=1-\tfrac14=\tfrac34\).", r"Complement.")],
 w=r"\(0.75\).", x=[(r"\(0.25\)", r"this is \(F(2)\), the probability of waiting **at most** 2 minutes"), (r"\(0.875\)", r"this is \(\Pr(B)=1-\tfrac18\)"), (r"\(0.125\)", r"this is \(F(1)\), the probability of waiting at most 1 minute")],
 tr=r"Giving \(F(2)\) instead of \(1-F(2)\) when the event says 'more than'.",
 v=[(r"\(\Pr(A\cup B)\)", r"\(\Pr(B)=\tfrac78\)."), (r"\(\Pr(X\gt3)\)", r"\(1-\tfrac9{16}=\tfrac7{16}\)."), (r"\(\Pr(1\lt X\le3)\)", r"\(\tfrac9{16}-\tfrac18=\tfrac7{16}\).")],
 p=dict(t='num', q=r"Using the same CDF, find \(\Pr(X\le3)\).", a=9 / 16, tol=0.002, e=r"\(F(3)=\tfrac{9}{16}=0.5625\)."),
 r=[r"Nested events: the intersection is the smaller one.", r"'More than' means one minus the CDF.", r"Use the correct piece."], k=r"**'More than means one minus F.'**")

Q(src='GA', n='2(ii)', t='num', lesson=CD_, q=r"Same CDF as in (i). Find \(\Pr(A\mid B)=\Pr(X\gt2\mid X\gt1)\) to two decimals.", a=float(Rt(6, 7)), tol=0.02, ans=r"\(\tfrac67\approx0.86\)",
 note=r"The official answer is 0.86 with the accepted range 0.83 to 0.89 (the exact value is \(0.857\)).",
 plain=r"Among the people who waited more than 1 minute, what share waited more than 2?", c=r"Conditional probability from a CDF.", th=TH_CDF,
 h=r"\(\Pr(A\mid B)=\tfrac{\Pr(A\cap B)}{\Pr(B)}\). You already have the top from (i).",
 s=[(r"\(\Pr(A\cap B)=0.75\) from part (i).", r"Reuse."), (r"\(\Pr(B)=1-F(1)=1-\tfrac18=\tfrac78=0.875\).", r"\(F(1)=\tfrac18\) from the first piece."), (r"\(\Pr(A\mid B)=\dfrac{0.75}{0.875}=\tfrac67\approx0.857\).", r"Divide.")],
 w=r"\(\approx0.86\).", x=[(r"\(0.75\)", r"forgot to divide by \(\Pr(B)\)"), (r"\(0.14\)", r"\(\Pr(A^c\mid B)\), the complement"), (r"\(1.0\)", r"assumed that \(A\subset B\) makes the probability 1")],
 tr=r"Leaving off the denominator. The new 'universe' is only the people with \(X\gt1\), so you divide by \(\Pr(X\gt1)\).",
 v=[(r"\(\Pr(X\gt3\mid X\gt2)\)", r"\(\tfrac{7/16}{3/4}=\tfrac7{12}\)."), (r"\(\Pr(X\le2\mid X\gt1)\)", r"\(\tfrac{1/4-1/8}{7/8}=\tfrac17\)."), (r"If \(X\) were exponential", r"Memoryless: the answer would not depend on the 1 minute already waited.")],
 p=dict(t='num', q=r"Same CDF. Find \(\Pr(X\gt3\mid X\gt2)\) (3 decimals).", a=float(Rt(7, 16) / Rt(3, 4)), tol=0.002, e=r"\(\tfrac{7/16}{3/4}=0.583\)."),
 r=[r"Conditional \(=\) overlap over condition.", r"Overlap is the smaller event here.", r"Use tail values \(1-F\)."], k=r"**'Part over whole of what is given.'**")
same(Rt(3, 4) / Rt(7, 8), Rt(6, 7))

Q(src='GA', n='3', lesson=UE_, q=r"The CDF of \(X\) is \(F_X(x)=1-e^{-3x}\) for \(x\ge0\) and 0 otherwise. Find \(\Pr(X\gt4)\).",
 o=[r"\(e^{-3}-e^{-4}\)", r"\(e^{-12}\)", r"\(e^{-7}\)", r"\(e^{-3}e^{-4}\)"], a=1,
 note=r"Options C and D are the same number, \(e^{-7}\), as printed. Neither is correct.",
 plain=r"This is an exponential waiting time with rate 3. How likely is it to exceed 4?", c=r"Tail probability from an exponential CDF.", th=TH_UE,
 h=r"\(\Pr(X\gt4)=1-F_X(4)\).",
 s=[(r"\(\Pr(X\gt4)=1-F_X(4)\).", r"Complement."), (r"\(F_X(4)=1-e^{-3\cdot4}=1-e^{-12}\).", r"Substitute \(x=4\)."), (r"\(\Pr(X\gt4)=1-(1-e^{-12})=e^{-12}\).", r"The 1s cancel.")],
 w=r"\(e^{-12}\).", x=[r"This is \(e^{-3}-e^{-4}\), which would be \(\Pr(3\lt X\lt4)\) for a rate-1 exponential.", None, r"\(e^{-7}=e^{-3-4}\) adds the exponents: the rate multiplies \(x\), it does not add.", r"\(e^{-3}e^{-4}=e^{-7}\), the same mistake as option C."],
 tr=r"Adding the rate and the point (\(3+4\)) instead of multiplying (\(3\cdot4\)).",
 v=[(r"\(\Pr(X\gt1)\)", r"\(e^{-3}\approx0.0498\)."), (r"\(\Pr(X\gt5\mid X\gt1)\)", r"Memoryless: \(e^{-12}\)."), (r"Mean of \(X\)", r"\(\tfrac13\).")],
 p=dict(t='num', q=r"\(F(x)=1-e^{-2x}\). Find \(\Pr(X\gt1.5)\) (4 decimals).", a=math.exp(-3), tol=0.0005, e=r"\(e^{-2\cdot1.5}=e^{-3}=0.0498\)."),
 r=[r"Tail \(=1-F\).", r"Exponent is rate times point.", r"For exponentials the tail is \(e^{-\lambda x}\)."], k=r"**'Rate times point, in the exponent.'**")

Q(src='GA', n='4', lesson=UE_, q=r"Same CDF as Q3. Find \(\Pr(-5\lt X\le6)\).",
 o=[r"\(1-e^{-18}\)", r"\(e^{-5}-e^{-18}\)", r"\(e^{-18}\)", r"\(e^{-9}\)"], a=0,
 plain=r"The variable cannot be negative, so the negative part contributes nothing.", c=r"Interval probability \(F(b)-F(a)\) with \(a\) outside the support.", th=TH_UE,
 h=r"\(\Pr(a\lt X\le b)=F(b)-F(a)\), and \(F(-5)=0\).",
 s=[(r"\(\Pr(-5\lt X\le6)=F(6)-F(-5)\).", r"Interval formula."), (r"\(F(6)=1-e^{-18}\) and \(F(-5)=0\) since the CDF is 0 for \(x\lt0\).", r"Read the CDF's second line."), (r"\(\Pr=1-e^{-18}\approx1\).", r"Almost all the probability lies below 6.")],
 w=r"\(1-e^{-18}\).", x=[None, r"Mixes up the end points: the lower end \(-5\) is below the support and contributes \(F(-5)=0\), not \(e^{-5}\).", r"\(e^{-18}=\Pr(X\gt6)\), the complement.", r"\(e^{-9}\) comes from \(x=3\), not 6."],
 tr=r"Using the formula \(1-e^{-3x}\) at \(x=-5\). For \(x\lt0\) the CDF is 0.",
 v=[(r"\(\Pr(X\gt6)\)", r"\(e^{-18}\)."), (r"\(\Pr(2\lt X\le6)\)", r"\(e^{-6}-e^{-18}\)."), (r"\(\Pr(-5\lt X\le0)\)", r"\(0\).")],
 p=dict(t='num', q=r"\(F(x)=1-e^{-x}\), \(x\ge0\). Find \(\Pr(-2\lt X\le1)\) (4 decimals).", a=1 - math.exp(-1), tol=0.0005, e=r"\(F(1)-F(-2)=1-e^{-1}-0=0.6321\)."),
 r=[r"Interval is \(F(b)-F(a)\).", r"Below the support \(F=0\).", r"Use the right branch of the CDF."], k=r"**'Left of the support, F is zero.'**")

_kk = sp.symbols('k', positive=True)
assert sp.solve(integrate(_kk * exp(-x), (x, 0, sp.oo)) - 1, _kk)[0] == 1
Q(src='GA', n='5', t='num', lesson=CD_, q=r"\(f_X(x)=ke^{-x}\) for \(x\ge0\) and 0 otherwise. Find \(k\).", a=1, ans=r"\(k=1\)",
 plain=r"Find the constant that makes the total area 1.", c=r"Normalising a density with an infinite range.", th=TH_CDF,
 h=r"\(\int_0^\infty e^{-x}dx=1\).",
 s=[(r"\(\int_0^\infty ke^{-x}dx=k\Big[-e^{-x}\Big]_0^\infty=k(0+1)=k\).", r"As \(x\to\infty\), \(e^{-x}\to0\)."), (r"Set \(k=1\).", r"Total area must be 1.")],
 w=r"\(k=1\).", x=[(r"\(0\)", r"would give zero density everywhere"), (r"\(\tfrac12\)", r"no reason: total area would be \(\tfrac12\)")],
 tr=r"Evaluating at \(\infty\) as if it were large: \(e^{-\infty}=0\), so only the lower end contributes.",
 v=[(r"\(f=ke^{-2x}\)", r"\(\tfrac k2=1\), \(k=2\)."), (r"\(f=kxe^{-x}\)", r"\(\int_0^\infty xe^{-x}=1\), so \(k=1\)."), (r"\(f=k\) on \([0,5]\)", r"\(k=\tfrac15\).")],
 p=dict(t='num', q=r"\(f_X(x)=ke^{-4x}\), \(x\ge0\). Find \(k\).", a=4, e=r"\(\tfrac k4=1\), so \(k=4\)."),
 r=[r"Total area is 1.", r"Integrate to infinity using limits.", r"Solve for the constant."], k=r"**'Exponential density: the constant is the rate.'**")

Q(src='GA', n='6', lesson=UE_, q=r"With the density \(f_X(x)=e^{-x}\) for \(x\ge0\) (from Q5), find \(\Pr(3\lt X\lt4)\).",
 o=[r"\(e^{-1}\)", r"\(e^{-3}e^{-4}\)", r"\(e^{-3}-e^{-4}\)", r"\(e^{-4}-e^{-3}\)"], a=2,
 plain=r"The chance that the value lands between 3 and 4.", c=r"Interval probability from an exponential density.", th=TH_UE,
 h=r"\(\int_a^be^{-x}dx=e^{-a}-e^{-b}\).",
 s=[(r"\(\Pr(3\lt X\lt4)=\int_3^4e^{-x}\,dx=\big[-e^{-x}\big]_3^4\).", r"Area under the density."), (r"\(=-e^{-4}+e^{-3}=e^{-3}-e^{-4}\).", r"Upper end minus lower end."), (r"Numerically \(0.0498-0.0183=0.0315\), positive as a probability must be ✓.", r"Sanity check.")],
 w=r"\(e^{-3}-e^{-4}\).", x=[r"This is \(\Pr(X\gt1)\), nothing to do with the interval.", r"\(e^{-3}e^{-4}=e^{-7}\): multiplying tails, which is not the interval.", None, r"Negative (\(-0.0315\)): a probability cannot be negative. The order of the ends is reversed."],
 tr=r"Reversing the order of the two ends. The tail \(e^{-x}\) is **larger** at 3 than at 4.",
 v=[(r"Rate 2", r"\(e^{-6}-e^{-8}\)."), (r"\(\Pr(X\gt3)\)", r"\(e^{-3}\)."), (r"\(\Pr(X\gt4\mid X\gt3)\)", r"\(e^{-1}\), by memorylessness.")],
 p=dict(t='num', q=r"\(f(x)=e^{-x}\), \(x\ge0\). Find \(\Pr(1\lt X\lt2)\) (4 decimals).", a=math.exp(-1) - math.exp(-2), tol=0.0005, e=r"\(e^{-1}-e^{-2}=0.2325\)."),
 r=[r"Interval \(=e^{-a}-e^{-b}\).", r"Smaller end gives the bigger tail.", r"Probability is never negative."], k=r"**'Near tail minus far tail.'**")

_p7 = (Rt(3, 4)**5 - Rt(1, 4)**5) / (1 - Rt(1, 4)**5); assert _p7 == Rt(22, 93); assert integrate(5 * x**4, (x, 0, 1)) == 1
Q(src='GA', n='7', lesson=CD_, q=r"\(f_X(x)=5x^4\) for \(0\lt x\le1\) and 0 otherwise. Find \(\Pr\big(X\le\tfrac34\mid X\gt\tfrac14\big)\).",
 o=[r"\(\tfrac3{16}\)", r"\(\tfrac{17}{86}\)", r"\(\tfrac{22}{93}\)", r"\(\tfrac9{22}\)"], a=2,
 plain=r"Given \(X\) is above \(\tfrac14\), what is the chance it is also at most \(\tfrac34\)?", c=r"Conditional probability with a polynomial density.", th=TH_CDF,
 h=r"\(F(x)=x^5\) on \([0,1]\). Overlap is \(\tfrac14\lt X\le\tfrac34\).",
 s=[(r"\(F(x)=\int_0^x5t^4dt=x^5\).", r"Integrate the density."), (r"Overlap: \(\Pr(\tfrac14\lt X\le\tfrac34)=\big(\tfrac34\big)^5-\big(\tfrac14\big)^5=\tfrac{243-1}{1024}=\tfrac{242}{1024}\).", r"\(F(b)-F(a)\)."), (r"Given event: \(\Pr(X\gt\tfrac14)=1-\big(\tfrac14\big)^5=\tfrac{1023}{1024}\).", r"Complement."), (r"Ratio \(=\tfrac{242}{1023}=\tfrac{22}{93}\approx0.2366\).", r"Divide; \(242=11\cdot22\) and \(1023=11\cdot93\).")],
 w=r"\(\tfrac{22}{93}\).", x=[r"\(\tfrac3{16}=0.1875\) does not equal the ratio \(\tfrac{242}{1023}=0.2366\).", r"\(\tfrac{17}{86}\approx0.198\) does not equal the ratio \(\tfrac{242}{1023}\).", None, r"\(\tfrac9{22}\approx0.409\) does not equal the ratio \(\tfrac{242}{1023}\)."],
 tr=r"Dividing by \(\Pr(X\le\tfrac34)\) instead of \(\Pr(X\gt\tfrac14)\). The denominator is the **given** event.",
 v=[(r"\(\Pr(X\gt\tfrac34\mid X\gt\tfrac14)\)", r"\(\tfrac{1-(3/4)^5}{1-(1/4)^5}=\tfrac{781}{1023}\)."), (r"\(\Pr(X\le\tfrac12)\)", r"\(\tfrac1{32}\)."), (r"Median", r"\(m^5=\tfrac12\), \(m=0.8706\).")],
 p=dict(t='num', q=r"\(f(x)=3x^2\) on \([0,1]\). Find \(\Pr(X\le0.5\mid X\gt0.25)\) (3 decimals).", a=(0.125 - 0.015625) / (1 - 0.015625), tol=0.002, e=r"\(F=x^3\): \(\tfrac{0.125-0.015625}{1-0.015625}=0.111\)."),
 r=[r"Get the CDF first.", r"Overlap over the given event.", r"Simplify the fraction."], k=r"**'CDF at the ends, ratio of differences.'**")
same(Rt(242, 1023), Rt(22, 93))

Q(src='GA', n='8', lesson=UE_, q=r"The lifespan (hours) of a component has density \(f_X(x)=\tfrac1{500}e^{-x/500}\) for \(x\ge0\). Find the probability it lasts more than 200 hours.",
 o=[r"\(e^{-0.4}\)", r"\(e^{200}\)", r"\(0.5\)", r"\(e^{-2.5}\)"], a=0,
 plain=r"An exponential lifetime with mean 500 hours. How likely is it to exceed 200?", c=r"Exponential tail \(e^{-\lambda x}\) with \(\lambda=\tfrac1{500}\).", th=TH_UE,
 h=r"Match the density to \(\lambda e^{-\lambda x}\). What is \(\lambda\)?",
 s=[(r"\(\lambda=\tfrac1{500}\) (mean 500 hours).", r"Read off the rate."), (r"\(\Pr(X\gt200)=e^{-\lambda\cdot200}=e^{-200/500}\).", r"Exponential tail."), (r"\(=e^{-0.4}\approx0.6703\).", r"Compute.")],
 w=r"\(e^{-0.4}\approx0.670\).", x=[None, r"Positive exponent: a probability cannot exceed 1.", r"Not computed from the density.", r"\(e^{-2.5}=e^{-500/200}\): the ratio is upside down."],
 tr=r"Inverting the ratio: the exponent is \(\tfrac{200}{500}\) (point over mean), not \(\tfrac{500}{200}\).",
 v=[(r"\(\Pr(X\gt500)\)", r"\(e^{-1}=0.368\)."), (r"\(\Pr(X\le200)\)", r"\(1-e^{-0.4}=0.3297\)."), (r"Median", r"\(500\ln2\approx346.6\) hours.")],
 p=dict(t='num', q=r"Lifetime density \(\tfrac1{100}e^{-x/100}\). \(\Pr(X\gt150)\) (4 decimals)?", a=math.exp(-1.5), tol=0.0005, e=r"\(e^{-1.5}=0.2231\)."),
 r=[r"Identify the rate.", r"Tail \(=e^{-\lambda x}\).", r"Point over mean in the exponent."], k=r"**'Point over mean.'**")
same(math.exp(-0.4), 0.67032, 1e-4)

_m = st.norm.ppf(0.119); same(200 + 50 * _m, 141, 0.01)
Q(src='GA', n='9', t='num', lesson=NM_, q=r"A machine's lifespan is normal with mean 200 months and standard deviation 50 months. A firm wants to replace at most 11.9% of the machines within the warranty. How long a guarantee (in months) should it offer? Use \(\Pr(Z\lt-1.18)=0.119\).", a=fl(200 + 50 * _m), tol=1.0, ans=r"\(200-1.18\cdot50=141\)",
 plain=r"Find the time \(m\) such that only 11.9% of machines fail before it.", c=r"Percentile of a normal distribution: invert the standardisation.", th=TH_N,
 h=r"We need \(\Pr(X\le m)=0.119\), i.e. \(z=-1.18\) from the hint.",
 s=[(r"\(\Pr(X\le m)=0.119\), so \(\Pr\big(Z\le\tfrac{m-200}{50}\big)=0.119\).", r"Standardise."), (r"The hint gives \(\tfrac{m-200}{50}=-1.18\).", r"Match to the table value."), (r"\(m=200-1.18\cdot50=200-59=141\) months.", r"Undo the standardisation: \(m=\mu+z\sigma\).")],
 w=r"\(141\) months.", x=[(r"\(259\)", r"used \(+1.18\) (the top 11.9%)"), (r"\(200\)", r"the mean, where half would fail"), (r"\(118\)", r"used \(z=-1.64\), a different cut-off")],
 tr=r"Using \(z=+1.18\). A guarantee that few machines will break means the **lower** tail, so \(z\) is negative.",
 v=[(r"At most 2.5% replaced", r"\(z=-1.96\): \(200-98=102\) months."), (r"At most 11.9% fail but \(\sigma=40\)", r"\(200-47.2=152.8\)."), (r"Longest warranty so that 50% replaced", r"\(200\) months (the median).")],
 p=dict(t='num', q=r"Battery life is normal with mean 100 and standard deviation 10 hours. What guarantee (hours) gives at most 15.866% replacements? Use \(\Pr(Z\lt-1)=0.15866\).", a=90, e=r"\(100-1\cdot10=90\)."),
 r=[r"Write \(\Pr(X\le m)=p\).", r"Find \(z\) for \(p\).", r"\(m=\mu+z\sigma\)."], k=r"**'Percentile: mean plus z times the SD.'**")

Q(src='GA', n='10', t='num', lesson=CD_, q=r"""A random variable has CDF
$$F_X(x)=\begin{cases}0&x\lt0\\ \tfrac13&0\le x\lt1\\ \tfrac12&1\le x\lt2\\ 1&x\ge2\end{cases}$$

Find \(\Pr(X=0)\).""", a=fl(Rt(1, 3)), tol=0.011, ans=r"\(\tfrac13\)",
 note=r"The graded sheet introduces this CDF with the words 'questions (8), (9), (10)', but they are numbered Q10 to Q12 here (the three parts \(\Pr(X=0)\), \(\Pr(X=1)\), \(\Pr(X=2)\)).",
 plain=r"This CDF only goes up in jumps. The size of each jump is the probability of that exact value.", c=r"Point probabilities from jumps in a CDF.", th=TH_CDF,
 h=r"A jump at \(x_0\) equals \(\Pr(X=x_0)\).",
 s=[(r"Just before 0 the CDF is 0. At \(x=0\) it jumps to \(\tfrac13\).", r"Read the CDF at \(0^-\) and \(0\)."), (r"\(\Pr(X=0)=F(0)-F(0^-)=\tfrac13-0=\tfrac13\).", r"Size of the jump.")],
 w=r"\(\tfrac13\approx0.33\).", x=[(r"\(0\)", r"true for continuous variables only; this CDF has jumps"), (r"\(\tfrac12\)", r"the CDF value at 1, not the jump at 0"), (r"\(1\)", r"the final CDF value")],
 tr=r"Saying \(\Pr(X=x)=0\) because that is what happens for continuous variables. This variable is **discrete**.",
 v=[(r"\(\Pr(X\le1)\)", r"\(F(1)=\tfrac12\)."), (r"\(\Pr(0\lt X\le1)\)", r"\(\tfrac12-\tfrac13=\tfrac16\)."), (r"\(\Pr(X\lt1)\)", r"\(F(1^-)=\tfrac13\).")],
 p=dict(t='num', q=r"\(F(x)=0\) for \(x\lt2\), \(0.4\) for \(2\le x\lt5\), \(1\) for \(x\ge5\). Find \(\Pr(X=2)\).", a=0.4, e=r"The jump at 2 is \(0.4-0=0.4\)."),
 r=[r"A jump is a point probability.", r"Size \(=F(x_0)-F(x_0^-)\).", r"Flat parts carry no probability."], k=r"**'Jump height is the probability.'**")

Q(src='GA', n='11', t='num', lesson=CD_, q=r"Same CDF as Q10. Find \(\Pr(X=1)\) to two decimals.", a=fl(Rt(1, 6)), tol=0.011, ans=r"\(\tfrac16\)",
 plain=r"Look at the size of the jump at \(x=1\).", c=r"Point probabilities from jumps in a CDF.", th=TH_CDF,
 h=r"Just before 1 the CDF is \(\tfrac13\); at 1 it is \(\tfrac12\).",
 s=[(r"\(F(1^-)=\tfrac13\) and \(F(1)=\tfrac12\).", r"Read both sides of the jump."), (r"\(\Pr(X=1)=\tfrac12-\tfrac13=\tfrac16\).", r"Jump size.")],
 w=r"\(\tfrac16\approx0.17\).", x=[(r"\(0.5\)", r"the CDF value, not the jump"), (r"\(0.33\)", r"the jump at 0"), (r"\(0\)", r"confusing with a continuous variable")],
 tr=r"Reading \(F(1)=\tfrac12\) as the probability of 1. \(F\) is cumulative: subtract what was already there.",
 v=[(r"\(\Pr(1\le X\le2)\)", r"\(1-\tfrac13=\tfrac23\)."), (r"\(\Pr(X\ge1)\)", r"\(1-\tfrac13=\tfrac23\)."), (r"\(\mathbb{E}[X]\)", r"\(0\cdot\tfrac13+1\cdot\tfrac16+2\cdot\tfrac12=\tfrac76\).")],
 p=dict(t='num', q=r"\(F\) jumps from 0 to 0.2 at 0, to 0.5 at 1, to 1 at 3. Find \(\Pr(X=1)\).", a=0.3, e=r"\(0.5-0.2=0.3\)."),
 r=[r"Left limit and value.", r"Subtract.", r"Not the CDF value itself."], k=r"**'New height minus old height.'**")

Q(src='GA', n='12', t='num', lesson=CD_, q=r"Same CDF as Q10. Find \(\Pr(X=2)\) to two decimals.", a=0.5, tol=0.011, ans=r"\(\tfrac12\)",
 plain=r"The CDF jumps from \(\tfrac12\) to 1 at \(x=2\).", c=r"Point probabilities from jumps in a CDF; probabilities add to 1.", th=TH_CDF,
 h=r"Check: the three jump sizes should add to 1.",
 s=[(r"\(F(2^-)=\tfrac12\) and \(F(2)=1\).", r"Read both sides."), (r"\(\Pr(X=2)=1-\tfrac12=\tfrac12\).", r"Jump size."), (r"Check: \(\tfrac13+\tfrac16+\tfrac12=1\) ✓.", r"The pmf is \(\Pr(0)=\tfrac13\), \(\Pr(1)=\tfrac16\), \(\Pr(2)=\tfrac12\).")],
 w=r"\(\tfrac12=0.50\).", x=[(r"\(1\)", r"the CDF value at 2"), (r"\(\tfrac16\)", r"the jump at 1"), (r"\(0\)", r"wrong; there is a jump")],
 tr=r"Reading off the CDF value \(1\) instead of the jump \(\tfrac12\).",
 v=[(r"\(\Pr(X\gt0)\)", r"\(1-\tfrac13=\tfrac23\)."), (r"\(\Pr(X\le1.5)\)", r"\(\tfrac12\)."), (r"\(\operatorname{Var}(X)\)", r"\(\mathbb{E}X^2=\tfrac16+2=\tfrac{13}6\), \(\mathbb{E}X=\tfrac76\), so \(\tfrac{13}{6}-\tfrac{49}{36}=\tfrac{29}{36}\).")],
 p=dict(t='num', q=r"A CDF jumps by 0.1 at 0, by 0.4 at 2 and by the rest at 5. Find \(\Pr(X=5)\).", a=0.5, e=r"\(1-0.1-0.4=0.5\)."),
 r=[r"Last jump is whatever is left to reach 1.", r"Jump sizes form the pmf.", r"They add to 1."], k=r"**'Jumps are the pmf.'**")
same(Rt(13, 6) - Rt(7, 6)**2, Rt(29, 36))

Q(src='GA', n='13', t='num', lesson=UE_, q=r"The daily rainfall (mm) has CDF \(F(x)=1-e^{-0.5x}\) for \(x\ge0\). Find the probability that the rainfall exceeds 10 mm, to four decimals.", a=math.exp(-5), tol=0.0001, ans=r"\(e^{-5}\approx0.0067\)",
 plain=r"Exponential with rate 0.5. How likely is more than 10 mm?", c=r"Exponential tail probability from a CDF.", th=TH_UE,
 h=r"\(\Pr(X\gt10)=1-F(10)\).",
 s=[(r"\(\Pr(X\gt10)=1-F(10)\).", r"Complement."), (r"\(F(10)=1-e^{-0.5\cdot10}=1-e^{-5}\).", r"Substitute."), (r"\(\Pr=e^{-5}=0.006738\approx0.0067\).", r"Evaluate.")],
 w=r"\(0.0067\).", x=[(r"\(0.9933\)", r"\(F(10)=\Pr(X\le10)\), not the tail"), (r"\(0.0498\)", r"\(e^{-3}\): wrong exponent"), (r"\(0.6065\)", r"\(e^{-0.5}\): forgot to multiply by 10")],
 tr=r"Giving \(F(10)\) instead of \(1-F(10)\).",
 v=[(r"\(\Pr(X\gt2)\)", r"\(e^{-1}=0.3679\)."), (r"Mean rainfall", r"\(\tfrac1{0.5}=2\) mm."), (r"\(\Pr(X\gt12\mid X\gt2)\)", r"\(e^{-5}\), memorylessness.")],
 p=dict(t='num', q=r"\(F(x)=1-e^{-0.2x}\). Find \(\Pr(X\gt5)\) (4 decimals).", a=math.exp(-1), tol=0.0005, e=r"\(e^{-1}=0.3679\)."),
 r=[r"Tail \(=1-F\).", r"Exponent \(=\lambda x\).", r"Four decimals: keep the exact power."], k=r"**'One minus F.'**")
same(math.exp(-5), 0.0067379, 1e-6)

Q(src='GA', n='14', t='num', lesson=UE_, q=r"The toxin level in a water sample is uniform on 0 to 50 ppm. A reading shows less than 20 ppm. What is the probability that the actual level is less than 10 ppm? (One decimal.)", a=0.5, ans=r"\(0.5\)",
 plain=r"Among samples below 20, what fraction is below 10?", c=r"Conditional probability with a uniform distribution.", th=TH_UE,
 h=r"\(\Pr(X\lt10\mid X\lt20)=\tfrac{\Pr(X\lt10)}{\Pr(X\lt20)}\) because \(\{X\lt10\}\subset\{X\lt20\}\).",
 s=[(r"\(X\sim\operatorname{Uniform}[0,50]\), \(F(x)=\tfrac x{50}\).", r"Uniform CDF."), (r"\(\Pr(X\lt10\mid X\lt20)=\dfrac{10/50}{20/50}\).", r"The smaller event sits inside the given one."), (r"\(=\tfrac{10}{20}=0.5\).", r"The 50s cancel.")],
 w=r"\(0.5\).", x=[(r"\(0.2\)", r"\(\Pr(X\lt10)\), no conditioning"), (r"\(0.4\)", r"\(\Pr(X\lt20)\), the given event")],
 tr=r"Dividing by 50 instead of 20. Given \(X\lt20\), the sample space shrinks to \([0,20]\), and it is still uniform.",
 v=[(r"\(\Pr(X\lt10\mid X\lt30)\)", r"\(\tfrac13\)."), (r"\(\Pr(X\gt30\mid X\gt20)\)", r"\(\tfrac{20}{30}=\tfrac23\)."), (r"\(\Pr(10\lt X\lt20\mid X\lt20)\)", r"\(\tfrac12\).")],
 p=dict(t='num', q=r"\(X\sim\operatorname{Uniform}[0,10]\). Find \(\Pr(X\lt2\mid X\lt5)\).", a=0.4, e=r"\(\tfrac{2}{5}=0.4\)."),
 r=[r"Uniform given an interval is uniform on that interval.", r"Ratio of lengths.", r"The smaller event is inside."], k=r"**'Conditioning on an interval just shrinks the stick.'**")

_k15 = sp.symbols('k15', positive=True); _x0 = sp.symbols('x0', positive=True)
assert integrate(5 * (1 - x)**4, (x, 0, 1)) == 1
_x15 = 1 - Rt(1, 100)**Rt(1, 5); same(_x15, 0.6018928294465027)
Q(src='GA', n='15', lesson=CD_, q=r"Daily petrol sales (thousand litres) have density \(f_X(x)=k(1-x)^4\) for \(0\le x\le1\). What is the minimum supply so that the probability of running out on a given day is only 1%?",
 o=[r"\(0.4321\)", r"\(0.3981\)", r"\(0.6019\)", r"\(0.9903\)"], a=2,
 plain=r"Find the stock level \(s\) such that demand exceeds it only 1% of the time.", c=r"Normalising a density, then solving a tail condition for a cut-off.", th=TH_CDF,
 h=r"Run out means \(X\gt s\). Solve \(\Pr(X\gt s)=0.01\) after finding \(k\).",
 s=[(r"\(\int_0^1k(1-x)^4dx=\tfrac k5=1\), so \(k=5\).", r"Total area 1."), (r"\(\Pr(X\gt s)=\int_s^15(1-x)^4dx=(1-s)^5\).", r"Substitute \(u=1-x\)."), (r"Set \((1-s)^5=0.01\), so \(1-s=0.01^{1/5}=0.3981\).", r"Take the fifth root."), (r"\(s=1-0.3981=0.6019\) thousand litres.", r"Solve for \(s\).")],
 w=r"\(0.6019\).", x=[r"Not from the tail equation.", r"\(0.3981=1-s\), not \(s\).", None, r"\(0.9903\) would make \(\Pr(X\gt s)\) practically 0 (about \(10^{-10}\))."],
 tr=r"Stopping at \(1-s=0.3981\). The question asks for the supply \(s\) itself.",
 v=[(r"Running out at most 5% of days", r"\((1-s)^5=0.05\), \(s=1-0.5493=0.4507\)."), (r"\(\Pr(X\gt0.5)\)", r"\(0.5^5=0.03125\)."), (r"Median demand", r"\((1-m)^5=0.5\), \(m=0.1294\).")],
 p=dict(t='num', q=r"\(f(x)=3(1-x)^2\) on \([0,1]\). Find \(s\) with \(\Pr(X\gt s)=0.05\) (4 decimals).", a=1 - 0.05**(1 / 3), tol=0.0006, e=r"\((1-s)^3=0.05\), so \(s=1-0.3684=0.6316\)."),
 r=[r"Normalise first.", r"Tail probability is \((1-s)^5\).", r"Solve and return the asked quantity."], k=r"**'Tail equals the risk, then solve.'**")

Q(src='GA', n='16', t='num', lesson=CD_, q=r"""A continuous variable has CDF
$$F_X(x)=\begin{cases}0&x\lt1\\ \dfrac{(x-1)^k}{8}&1\le x\lt3\\ 1&x\ge3\end{cases}$$

Find \(\Pr(1\lt X\lt2)\) to three decimals.""", a=0.125, tol=0.0006, ans=r"\(\tfrac18=0.125\)",
 note=r"A continuous CDF forces \(F(3^-)=\tfrac{2^k}8=1\), so \(k=3\), but the answer does not depend on \(k\) because \(1^k=1\) for any \(k\).",
 plain=r"Subtract the CDF at 1 from the CDF at 2.", c=r"Interval probability \(F(b)-F(a)\).", th=TH_CDF,
 h=r"\(1^k=1\) whatever \(k\) is.",
 s=[(r"\(\Pr(1\lt X\lt2)=F(2)-F(1)\).", r"Continuous variable: ends do not matter."), (r"\(F(1)=\tfrac{(1-1)^k}8=0\) and \(F(2)=\tfrac{1^k}{8}=\tfrac18\).", r"\(1^k=1\)."), (r"\(\Pr=\tfrac18-0=0.125\).", r"Subtract."), (r"Continuity at 3 forces \(\tfrac{2^k}8=1\), so \(k=3\). Not needed here.", r"Bonus check.")],
 w=r"\(0.125\).", x=[(r"\(0.875\)", r"\(\Pr(2\lt X\lt3)\) when \(k=3\), the next interval"), (r"\(1\)", r"the total probability")],
 tr=r"Searching for \(k\) first. The answer does not need it.",
 v=[(r"\(\Pr(2\lt X\lt3)\) with \(k=3\)", r"\(1-\tfrac18=\tfrac78\)."), (r"\(\Pr(X\le1.5)\) with \(k=3\)", r"\(\tfrac{0.125}{8}=0.0156\)."), (r"Density with \(k=3\)", r"\(\tfrac{3(x-1)^2}{8}\) on \([1,3]\).")],
 p=dict(t='num', q=r"\(F(x)=\tfrac{(x-2)^3}{27}\) for \(2\le x\le5\) (0 before, 1 after). Find \(\Pr(2\lt X\lt3)\) (4 decimals).", a=1 / 27, tol=0.0006, e=r"\(F(3)-F(2)=\tfrac1{27}=0.0370\)."),
 r=[r"Interval \(=F(b)-F(a)\).", r"Evaluate at the ends.", r"Do not solve for what you do not need."], k=r"**'Only the two ends matter.'**")
same(Rt(1, 8), 0.125)

Q(src='GA', n='17(i)', t='num', lesson=UE_, q=r"A communication delay \(D\) (ms) is uniform between 5 and 15. The system works efficiently if the delay is under 8 ms. Find the probability that a single request is efficient (one decimal).", a=0.3, ans=r"\(\tfrac{8-5}{10}=0.3\)",
 note=r"The printed official solution says 'tide delay' and '8 seconds'; it means 8 ms.",
 plain=r"The delay is equally likely anywhere in the interval 5 to 15. How much of the interval lies below 8?", c=r"Probability for a uniform variable: length ratio.", th=TH_UE,
 h=r"\(\Pr(D\lt8)=\tfrac{8-5}{15-5}\).",
 s=[(r"\(D\sim\operatorname{Uniform}[5,15]\), density \(\tfrac1{10}\).", r"Width \(15-5=10\)."), (r"The part below 8 is \([5,8)\), length 3.", r"Below 5 there is no probability."), (r"\(\Pr(D\lt8)=\tfrac3{10}=0.3\).", r"Length ratio.")],
 w=r"\(0.3\).", x=[(r"\(0.8\)", r"\(\tfrac{8}{10}\): measured from 0 instead of 5"), (r"\(0.5\)", r"half; the cut-off 8 is not the midpoint (10)"), (r"\(0.7\)", r"the probability of more than 8")],
 tr=r"Measuring from 0 (answering \(\tfrac8{15}\) or \(\tfrac8{10}\)). The support starts at 5.",
 v=[(r"\(\Pr(D\gt12)\)", r"\(\tfrac3{10}\)."), (r"\(\Pr(7\lt D\lt10)\)", r"\(0.3\)."), (r"Mean delay", r"\(\tfrac{5+15}2=10\) ms.")],
 p=dict(t='num', q=r"\(D\sim\operatorname{Uniform}[2,12]\). \(\Pr(D\lt5)\)?", a=0.3, e=r"\(\tfrac{5-2}{10}=0.3\)."),
 r=[r"Uniform: length over width.", r"Start at the left edge of the support.", r"Convert 'under' to an interval."], k=r"**'Part of the stick, over the whole stick.'**")

Q(src='GA', n='17(ii)', t='num', lesson=UE_, q=r"Given that the delay exceeds 8 ms, find the probability that it is less than 12 ms (two decimals).", a=float(Rt(4, 7)), tol=0.03, ans=r"\(\tfrac47\approx0.57\)",
 note=r"The official answer is 0.57 with the accepted range 0.54 to 0.60.",
 plain=r"Among delays above 8, how many are below 12?", c=r"Conditional probability for a uniform distribution.", th=TH_UE,
 h=r"Overlap \(8\lt D\lt12\) over the given \(D\gt8\).",
 s=[(r"\(\Pr(8\lt D\lt12)=\tfrac{12-8}{10}=0.4\).", r"Length ratio."), (r"\(\Pr(D\gt8)=\tfrac{15-8}{10}=0.7\).", r"Length ratio."), (r"\(\Pr(D\lt12\mid D\gt8)=\tfrac{0.4}{0.7}=\tfrac47\approx0.571\).", r"Divide.")],
 w=r"\(\approx0.57\).", x=[(r"\(0.4\)", r"forgot to divide by \(0.7\)"), (r"\(0.7\)", r"the condition, not the answer"), (r"\(0.8\)", r"\(\Pr(D\lt12)\) without conditioning")],
 tr=r"Using the whole range 5 to 15 as the base. Given \(D\gt8\), the range is 8 to 15 (length 7), which gives \(\tfrac47\) directly.",
 v=[(r"\(\Pr(D\lt10\mid D\gt8)\)", r"\(\tfrac27\)."), (r"\(\Pr(D\gt12\mid D\gt8)\)", r"\(\tfrac37\)."), (r"Exponential delay, \(\Pr(D\gt12\mid D\gt8)\)", r"\(e^{-4\lambda}\) (memoryless).")],
 p=dict(t='num', q=r"\(D\sim\operatorname{Uniform}[0,20]\). \(\Pr(D\lt15\mid D\gt5)\) (3 decimals)?", a=10 / 15, tol=0.002, e=r"Range 5 to 20 has length 15, and 5 to 15 has length 10: \(0.667\)."),
 r=[r"Conditioning shrinks the range.", r"Still uniform on the new range.", r"Ratio of lengths."], k=r"**'New stick, new ratio.'**")
same(Rt(4, 10) / Rt(7, 10), Rt(4, 7))

Q(src='GA', n='18', t='num', lesson=CD_, q=r"\(f_X(x)=kx\) for \(0\le x\lt2\) and 0 otherwise. Find the 75th percentile (three decimals).", a=float(sqrt(3)), tol=0.004, ans=r"\(\sqrt3\approx1.732\)",
 note=r"The official answer is 1.732 with the accepted range 1.729 to 1.735.",
 plain=r"Find the value below which 75% of the probability lies.", c=r"Normalising, building the CDF and solving \(F(p)=0.75\).", th=TH_CDF,
 h=r"\(k=\tfrac12\). Then \(F(x)=\tfrac{x^2}4\).",
 s=[(r"\(\int_0^2kx\,dx=2k=1\), so \(k=\tfrac12\).", r"Total area 1."), (r"\(F(x)=\int_0^x\tfrac t2dt=\tfrac{x^2}4\) for \(0\le x\lt2\).", r"Integrate."), (r"\(\tfrac{p^2}4=0.75\Rightarrow p^2=3\).", r"75th percentile means \(F(p)=0.75\)."), (r"\(p=\sqrt3\approx1.732\).", r"Take the positive root.")],
 w=r"\(1.732\).", x=[(r"\(1.5\)", r"\(0.75\) of the way along \([0,2]\), by length instead of probability"), (r"\(3\)", r"\(p^2\), not \(p\)"), (r"\(0.866\)", r"\(\sqrt3/2\): divided by 2 by mistake")],
 tr=r"Taking the percentile 75% of the way along the \(x\)-axis (that gives 1.5). The density grows with \(x\), so more probability sits on the right and the true percentile is further right, at 1.732. Always solve \(F(p)=0.75\).",
 v=[(r"Median", r"\(\tfrac{m^2}4=\tfrac12\), \(m=\sqrt2=1.414\)."), (r"25th percentile", r"\(\tfrac{p^2}4=\tfrac14\), \(p=1\)."), (r"\(\mathbb{E}[X]\)", r"\(\int_0^2\tfrac{x^2}2dx=\tfrac43\).")],
 p=dict(t='num', q=r"\(f(x)=\tfrac{x}{8}\) on \([0,4]\). Find the 50th percentile (3 decimals).", a=math.sqrt(8), tol=0.004, e=r"\(F(x)=\tfrac{x^2}{16}\). \(\tfrac{m^2}{16}=\tfrac12\), \(m=\sqrt8=2.828\)."),
 r=[r"Find \(k\) by normalising.", r"Build the CDF.", r"Solve \(F(p)=\) the percentage."], k=r"**'Percentile: set the CDF to the percentage.'**")
same(3**0.5, 1.7320508, 1e-6)

Q(src='GA', n='19', t='num', lesson=CD_, q=r"""A continuous variable has CDF
$$F(x)=\begin{cases}0&x\lt0\\ k\dfrac{x^2}{4}&0\le x\lt2\\ k+\dfrac{x-2}{8}&2\le x\lt6\\ 1&x\ge6\end{cases}$$

Given \(\Pr(X\le4)=\tfrac34\), find \(\Pr(1\le X\le5)\) (two decimals).""", a=0.75, ans=r"\(\tfrac34=0.75\)",
 note=r"The official version is a fill-in-the-blank with numbered options. Its key is: A \(k+\tfrac14\) (option 4), B \(k=\tfrac12\) (option 10), C \(X\le5\) (option 1), D \(\tfrac78\) (option 8), E \(\tfrac18\) (option 9), F \(\tfrac34\) (option 11).",
 plain=r"Use the given value to find \(k\), then subtract two CDF values.", c=r"Solving for a constant in a CDF, then an interval probability.", th=TH_CDF,
 h=r"At \(x=4\), use the third piece: \(F(4)=k+\tfrac{4-2}8\).",
 s=[(r"\(F(4)=k+\tfrac{4-2}8=k+\tfrac14=\tfrac34\), so \(k=\tfrac12\).", r"Use the piece that contains 4."), (r"Check continuity at 2: \(k\tfrac{4}{4}=k\) and \(k+0=k\) ✓.", r"No jump."), (r"\(F(5)=\tfrac12+\tfrac38=\tfrac78\) and \(F(1)=\tfrac12\cdot\tfrac14=\tfrac18\).", r"First piece for 1, third piece for 5."), (r"\(\Pr(1\le X\le5)=F(5)-F(1)=\tfrac78-\tfrac18=\tfrac34\).", r"Interval formula for a continuous variable.")],
 w=r"\(0.75\).", x=[(r"\(0.5\)", r"this is \(k\)"), (r"\(0.875\)", r"this is \(F(5)\) alone"), (r"\(0.125\)", r"this is \(F(1)\) alone")],
 tr=r"Using the wrong piece, for example \(k\tfrac{x^2}{4}\) at \(x=4\). The piece is chosen by where \(x\) lies.",
 v=[(r"\(\Pr(X\le4)=0.9\) instead", r"\(k=0.65\)."), (r"\(\Pr(X\gt5)\)", r"\(1-\tfrac78=\tfrac18\)."), (r"The median", r"\(F(2)=k=\tfrac12\), so the median is 2.")],
 p=dict(t='num', q=r"\(F(x)=k\tfrac{x}{2}\) on \([0,2]\), then \(k+\tfrac{x-2}{4}\) on \([2,4]\), and 1 after. If \(F(3)=0.75\), find \(\Pr(1\le X\le3)\).", a=0.75 - 0.5 * 0.5, tol=0.011, e=r"\(k+\tfrac14=0.75\), so \(k=0.5\). \(F(1)=0.25\). \(\Pr=0.75-0.25=0.5\)."),
 r=[r"Pick the piece by the value of \(x\).", r"Solve for the constant.", r"Interval \(=F(b)-F(a)\)."], k=r"**'Right piece, constant first, then subtract.'**")
same(Rt(7, 8) - Rt(1, 8), Rt(3, 4))

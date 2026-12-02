from w5q import QUESTIONS
from w5p import PRACTICE
WEEK = dict(num=5, short='Mixed RVs, functions, E/Var', title='Discrete + continuous together, functions of a continuous random variable, expectation and Chebyshev',
 blurb=r"""Week 5 is the first part of the 70% block. You learn four tools: (1) a discrete label and a continuous measurement together, including Bayes' rule with densities; (2) the PDF of \(Y=g(X)\); (3) \(\mathbb{E}[X]\), \(\mathbb{E}[g(X)]\) and \(\operatorname{Var}(X)\) for a continuous random variable; (4) Markov and Chebyshev bounds. The week 5 practice assignment also starts joint densities. Those are taught from zero in week 6, and the links take you there.""",
 cheat=[r"Mixture: \(f_Y(y)=\sum_{x} p_X(x)\,f_{Y\mid X=x}(y)\)",
  r"Bayes with a density: \(\Pr(X=x\mid Y=y)=\dfrac{p_X(x)\,f_{Y\mid X=x}(y)}{f_Y(y)}\)",
  r"Monotone \(g\): \(f_Y(y)=\dfrac{f_X(g^{-1}(y))}{\lvert g'(g^{-1}(y))\rvert}\) on the new support",
  r"\(Y=aX+b\): \(f_Y(y)=\tfrac{1}{\lvert a\rvert}f_X\!\left(\tfrac{y-b}{a}\right)\); \(X\sim\operatorname{Normal}(\mu,\sigma^2)\Rightarrow Y\sim\operatorname{Normal}(a\mu+b,a^2\sigma^2)\)",
  r"\(\mathbb{E}[g(X)]=\int g(x)f_X(x)\,dx\); \(\operatorname{Var}(X)=\mathbb{E}[X^2]-(\mathbb{E}[X])^2\); \(\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)\)",
  r"Markov (\(X\ge0\)): \(\Pr(X\ge c)\le\dfrac{\mathbb{E}[X]}{c}\). Chebyshev: \(\Pr(\lvert X-\mu\rvert\ge k\sigma)\le\dfrac1{k^2}\)",
  r"\(X\sim\operatorname{Uniform}[0,1]\Rightarrow -\ln X\sim\operatorname{Exp}(1)\)"],
 formulas=[('Marginal of a mixture', r"$$f_Y(y)=\sum_{x\in T_X}p_X(x)\,f_{Y\mid X=x}(y)$$"),
  ('Bayes rule, discrete given continuous', r"$$f_{X\mid Y=y}(x)=\Pr(X=x\mid Y=y)=\frac{p_X(x)\,f_{Y\mid X=x}(y)}{f_Y(y)}$$"),
  ('Monotone differentiable transformation', r"$$f_Y(y)=\frac{1}{\lvert g'(g^{-1}(y))\rvert}\,f_X\big(g^{-1}(y)\big),\quad y\in g(\text{support of }X)$$"),
  ('General method: CDF first', r"$$F_Y(y)=\Pr(g(X)\le y),\qquad f_Y(y)=\frac{d}{dy}F_Y(y)$$"),
  ('Affine transformation of a normal', r"$$X\sim\operatorname{Normal}(\mu,\sigma^2)\ \Rightarrow\ aX+b\sim\operatorname{Normal}(a\mu+b,\ a^2\sigma^2)$$"),
  ('Expectation of a function', r"$$\mathbb{E}[g(X)]=\int_{-\infty}^{\infty}g(x)\,f_X(x)\,dx$$"),
  ('Variance', r"$$\operatorname{Var}(X)=\mathbb{E}\big[(X-\mu)^2\big]=\mathbb{E}[X^2]-\mu^2,\qquad \operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)$$"),
  ('Common means and variances', r"$$\begin{aligned}\operatorname{Uniform}[a,b]&:\ \tfrac{a+b}{2},\ \tfrac{(b-a)^2}{12}\\ \operatorname{Exp}(\lambda)&:\ \tfrac1\lambda,\ \tfrac1{\lambda^2}\\ \operatorname{Normal}(\mu,\sigma^2)&:\ \mu,\ \sigma^2\end{aligned}$$"),
  ('Markov and Chebyshev', r"$$\Pr(X\ge c)\le\frac{\mathbb{E}[X]}{c}\ (X\ge 0),\qquad \Pr(\lvert X-\mu\rvert\ge c)\le\frac{\sigma^2}{c^2},\qquad \Pr(\lvert X-\mu\rvert\lt c)\ge1-\frac{\sigma^2}{c^2}$$")],
 lastnight=[r"Mixture density = weighted sum of the group densities. The weights are \(p_X(x)\) and they add to 1.",
  r"Bayes with densities: plug the observed value into each group's PDF, multiply by the group's prior, then divide by the total. Use \(\operatorname{Exp}(\lambda)\) density \(\lambda e^{-\lambda y}\); with an average life of 4, \(\lambda=\tfrac14\).",
  r"\(\operatorname{Normal}(\mu,\sigma^2)\): the second number is the <b>variance</b>. \(\operatorname{Normal}(60,25)\) has \(\sigma=5\).",
  r"Transformation: (1) find the new support, (2) invert \(x=g^{-1}(y)\), (3) divide by \(\lvert g'\rvert\). Never forget the absolute value.",
  r"Chebyshev with an interval: centre it at \(\mu\) and read \(c\). Lower bound \(1-\sigma^2/c^2\)."],
 unclear=[r"GA Q13 options print the support as \(5\le x\le 8\). It should read \(5\le y\le 8\) (the support of \(Y\)). The answer (B) is unaffected.",
  r"GA Q11(ii) asks \(\mathbb{E}[Y]\) for \(Y=-\ln X\). The official solution integrates by parts and also notes \(Y\sim\operatorname{Exp}(1)\), so \(\mathbb{E}[Y]=1\)."],
 gloss=[(r"Mixture distribution", r"A distribution built by first picking a group at random, then drawing from that group's distribution. Its density is a weighted sum."),
  (r"Prior \(p_X(x)\)", r"The probability of each group before you see any measurement."),
  (r"Posterior \(\Pr(X=x\mid Y=y)\)", r"The updated probability of a group after you see the measurement \(Y=y\)."),
  (r"Likelihood \(f_{Y\mid X=x}(y)\)", r"How well group \(x\) explains the observed value \(y\): that group's density evaluated at \(y\)."),
  (r"Support", r"The set of values where a density is positive. A transformation moves the support."),
  (r"Monotone function", r"A function that only increases or only decreases. It is one-to-one, so it can be inverted."),
  (r"Jacobian factor \(\tfrac{1}{\lvert g'\rvert}\)", r"The stretch correction in the transformation formula. Stretching the axis thins the density by the same factor."),
  (r"Expected value \(\mathbb{E}[X]\)", r"The balance point of the density: \(\int x f_X(x)\,dx\)."),
  (r"Variance", r"Average squared distance from the mean: \(\mathbb{E}[(X-\mu)^2]\)."),
  (r"Markov inequality", r"For \(X\ge0\): \(\Pr(X\ge c)\le\mathbb{E}[X]/c\). It needs only the mean."),
  (r"Chebyshev inequality", r"\(\Pr(\lvert X-\mu\rvert\ge c)\le\sigma^2/c^2\). It needs the mean and variance and works for any distribution.")],
 pairs=[(r"\(\Pr(X=x\mid Y=y)\) with \(Y\) continuous", r"\(\Pr(Y=y\mid X=x)\)", r"The second is 0 for continuous \(Y\). You use the density \(f_{Y\mid X=x}(y)\) instead."),
  (r"\(\operatorname{Normal}(\mu,\sigma^2)\)", r"\(\operatorname{Normal}(\mu,\sigma)\)", r"The course writes the <b>variance</b> second. \(\operatorname{Normal}(3,4)\) means \(\sigma=2\)."),
  (r"\(\operatorname{Exp}(\lambda)\), rate", r"Average life \(\tfrac1\lambda\)", r"An average life of 6 years means \(\lambda=\tfrac16\), with density \(\tfrac16e^{-y/6}\)."),
  (r"\(f_Y(y)=f_X(g^{-1}(y))\)", r"\(f_Y(y)=\dfrac{f_X(g^{-1}(y))}{\lvert g'(g^{-1}(y))\rvert}\)", r"The first forgets the stretch factor. It does not integrate to 1."),
  (r"\(\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)\)", r"\(a\operatorname{Var}(X)+b\)", r"Shifting by \(b\) does not change spread. Scaling by \(a\) multiplies the variance by \(a^2\)."),
  (r"Chebyshev upper bound \(\Pr(\lvert X-\mu\rvert\ge c)\le\tfrac{\sigma^2}{c^2}\)", r"Lower bound \(\Pr(\lvert X-\mu\rvert\lt c)\ge1-\tfrac{\sigma^2}{c^2}\)", r"Same inequality, complement form. Read whether the question asks for 'inside' (lower bound) or 'outside' (upper bound).")],
 flash=[(r"Marginal density of \(Y\) when \(X\) is discrete and \(Y\mid X=x\) has density \(f_{Y\mid X=x}\)?", r"\(f_Y(y)=\sum_x p_X(x)f_{Y\mid X=x}(y)\)"),
  (r"\(\Pr(X=x\mid Y=y)\) for discrete \(X\), continuous \(Y\)?", r"\(\dfrac{p_X(x)f_{Y\mid X=x}(y)}{\sum_{x'}p_X(x')f_{Y\mid X=x'}(y)}\)"),
  (r"Density of \(\operatorname{Exp}(\lambda)\)?", r"\(\lambda e^{-\lambda y}\) for \(y\ge0\). Mean \(\tfrac1\lambda\), variance \(\tfrac1{\lambda^2}\)."),
  (r"Density of \(\operatorname{Normal}(\mu,\sigma^2)\)?", r"\(\dfrac{1}{\sqrt{2\pi}\sigma}e^{-(y-\mu)^2/(2\sigma^2)}\)"),
  (r"PDF of \(Y=g(X)\) for monotone differentiable \(g\)?", r"\(f_Y(y)=f_X(g^{-1}(y))/\lvert g'(g^{-1}(y))\rvert\) on the image of the support"),
  (r"If \(X\sim\operatorname{Normal}(\mu,\sigma^2)\), what is \(aX+b\)?", r"\(\operatorname{Normal}(a\mu+b,\ a^2\sigma^2)\)"),
  (r"\(X\sim\operatorname{Uniform}[0,1]\). Distribution of \(-\ln X\)?", r"\(\operatorname{Exp}(1)\)"),
  (r"\(\mathbb{E}[g(X)]\) for continuous \(X\)?", r"\(\int g(x)f_X(x)\,dx\). No need to find the density of \(g(X)\)."),
  (r"Shortcut formula for variance?", r"\(\operatorname{Var}(X)=\mathbb{E}[X^2]-(\mathbb{E}[X])^2\)"),
  (r"Mean and variance of \(\operatorname{Uniform}[a,b]\)?", r"\(\tfrac{a+b}{2}\) and \(\tfrac{(b-a)^2}{12}\)"),
  (r"Markov inequality?", r"For \(X\ge0,\ c\gt0\): \(\Pr(X\ge c)\le\mathbb{E}[X]/c\)"),
  (r"Chebyshev inequality (two forms)?", r"\(\Pr(\lvert X-\mu\rvert\ge c)\le\sigma^2/c^2\) and \(\Pr(\lvert X-\mu\rvert\lt c)\ge1-\sigma^2/c^2\)"),
  (r"Chebyshev with \(c=k\sigma\)?", r"\(\Pr(\lvert X-\mu\rvert\ge k\sigma)\le 1/k^2\). For \(k=2\): at most 25% outside."),
  (r"\(\operatorname{Var}(6X+5)\) if \(\operatorname{Var}(X)=\tfrac16\)?", r"\(36\cdot\tfrac16=6\)")],
)

PRE_DENS = (r"Density (PDF)", r"For a continuous random variable, probability is <b>area</b> under its density \(f_X\): \(\Pr(a\lt X\lt b)=\int_a^b f_X(x)\,dx\). The density value itself is not a probability. It can be bigger than 1.")
PRE_COND = (r"Conditional probability", r"\(\Pr(A\mid B)=\dfrac{\Pr(A\cap B)}{\Pr(B)}\). 'Given \(B\)' means: shrink your world to \(B\), then ask how much of it is \(A\).")
PRE_TOTAL = (r"Total probability", r"If the groups \(B_1,B_2,\dots\) split the world, then \(\Pr(A)=\sum_i\Pr(B_i)\Pr(A\mid B_i)\). Add up the contribution of each group.")

LESSONS = [
dict(id='w5-mixed', sub='w5-mixed', subname='Discrete + continuous: mixtures and Bayes', title='One discrete, one continuous: mixtures and Bayes with densities', mins=35,
 lead=r'A random group label and a continuous measurement. How to write the joint picture, and how to work backwards from the measurement to the group.',
 pre=[PRE_DENS, PRE_COND, PRE_TOTAL, (r"Exponential and normal densities", r"\(\operatorname{Exp}(\lambda)\): \(f(y)=\lambda e^{-\lambda y}\) for \(y\ge0\), with mean \(\tfrac1\lambda\). \(\operatorname{Normal}(\mu,\sigma^2)\): \(f(y)=\tfrac{1}{\sqrt{2\pi}\,\sigma}e^{-(y-\mu)^2/(2\sigma^2)}\). The second parameter is the <b>variance</b>.")],
 big=r"""Many real situations have a **label** that is discrete (battery type A or B, male or female, science or commerce) and a **measurement** that is continuous (battery life, age, exam score). The label is chosen first, at random. Then the measurement follows a density that **depends on the label**.

Two questions come up again and again:

- **Forward:** what is the overall density of the measurement \(Y\), ignoring the label? Answer: mix the group densities.
- **Backward (Bayes):** I saw \(Y=y\). Which group did it probably come from? Answer: compare how tall each group's density is at \(y\), weighted by the group's size.""",
 analogy=r"""A shop sells two brands of bulbs: 40% brand A and 60% brand B. Brand A bulbs usually die around 4 years and brand B around 6 years. You pick a bulb blindly, so its lifetime follows a **blend** of the two lifetime curves (forward question). Now a friend says "my bulb died at exactly 5 years. Which brand was it?" You check how common a 5-year death is for each brand, and you weigh that by how many bulbs of each brand the shop sells (backward question).""",
 defn=r"""If \(X\) is discrete with PMF \(p_X\), and for each \(x\) the conditional density of \(Y\) is \(f_{Y\mid X=x}(y)\), then \(Y\) has the **mixture density** \(f_Y(y)=\sum_x p_X(x)f_{Y\mid X=x}(y)\). The **posterior** is \(\Pr(X=x\mid Y=y)=p_X(x)f_{Y\mid X=x}(y)/f_Y(y)\).""",
 tiny=r"""A fair coin decides the group: \(X=0\) or \(X=1\), each with probability \(\tfrac12\). If \(X=0\), \(Y\sim\operatorname{Uniform}[0,2]\) with density \(\tfrac12\). If \(X=1\), \(Y\sim\operatorname{Uniform}[0,1]\) with density \(1\).

**Forward.** For \(0\le y\le 1\): \(f_Y(y)=\tfrac12\cdot\tfrac12+\tfrac12\cdot1=\tfrac34\). For \(1\lt y\le2\): only group 0 can produce it, so \(f_Y(y)=\tfrac12\cdot\tfrac12=\tfrac14\). Check: the area is \(\tfrac34\cdot1+\tfrac14\cdot1=1\). ✓

**Backward.** We observe \(Y=0.5\). Then
$$\Pr(X=1\mid Y=0.5)=\frac{\tfrac12\cdot 1}{\tfrac12\cdot\tfrac12+\tfrac12\cdot1}=\frac{1/2}{3/4}=\frac23.$$
Group 1 packs all its probability into \([0,1]\), so its density there is taller. That makes it the more likely source.""",
 layers=[('different shapes (exponential groups)', r"""Let \(X\sim\operatorname{Bernoulli}(0.6)\), \(Y\mid X=0\sim\operatorname{Exp}(1)\) and \(Y\mid X=1\sim\operatorname{Exp}(3)\). Then \(p_X(1)=0.6\) and \(p_X(0)=0.4\), so
$$f_Y(y)=0.4\cdot e^{-y}+0.6\cdot 3e^{-3y}=0.4e^{-y}+1.8e^{-3y},\quad y\ge0.$$
Note the \(3\) in front of \(e^{-3y}\). The density of \(\operatorname{Exp}(3)\) is \(3e^{-3y}\), not \(e^{-3y}\). Forgetting it is the classic trap."""),
  ('Bayes with an observed value', r"""Batteries: 40% are type A with average life 4 (so \(\lambda=\tfrac14\)) and 60% are type B with average life 6 (\(\lambda=\tfrac16\)). A battery lasts 5 years. Then
$$\Pr(A\mid Y=5)=\frac{0.4\cdot\tfrac14e^{-5/4}}{0.4\cdot\tfrac14e^{-5/4}+0.6\cdot\tfrac16e^{-5/6}}=\frac{0.1e^{-5/4}}{0.1e^{-5/4}+0.1e^{-5/6}}=\frac{1}{1+e^{5/12}}.$$
Divide top and bottom by the numerator to get the neat form. Numerically it is about \(0.397\)."""),
  ('the label changes a normal (scaling trick)', r"""If \(Y=XZ+X=X(Z+1)\) with \(X\) discrete and \(Z\sim\operatorname{Normal}(1,4)\) independent, then **given** \(X=x\) the value \(x\) is a constant. So \(Y\mid X=x\sim\operatorname{Normal}(2x,\ 4x^2)\), using \(aZ+b\sim\operatorname{Normal}(a\mu+b,a^2\sigma^2)\) with \(a=x\), \(b=x\).

Then Bayes works exactly as before. Evaluate each group's normal density at the observed \(y\), weight it by \(p_X(x)\), and normalise. A group whose support does not contain \(y\) (for example a uniform on \([5,15]\) when \(y=4\)) contributes **zero**.""")],
 formula=r"""$$f_Y(y)=\sum_{x\in T_X}p_X(x)\,f_{Y\mid X=x}(y)\qquad\qquad \Pr(X=x\mid Y=y)=\frac{p_X(x)\,f_{Y\mid X=x}(y)}{f_Y(y)}$$""",
 symbols=[(r"\(T_X\)", r"the set of values \(X\) can take (its support)"), (r"\(p_X(x)\)", r"prior: the probability of group \(x\)"), (r"\(f_{Y\mid X=x}(y)\)", r"likelihood: group \(x\)'s density evaluated at the observed \(y\)"), (r"\(f_Y(y)\)", r"the total: a weighted sum over all groups"), (r"\(\Pr(X=x\mid Y=y)\)", r"posterior: also written \(f_{X\mid Y=y}(x)\) in the course")],
 checks=dict(
  big=dict(q=r"You observe the continuous measurement and want the probability of each group. Which quantity are you after?", o=[r"\(\Pr(X=x\mid Y=y)\)", r"\(f_{Y\mid X=x}(y)\)", r"\(f_Y(y)\)", r"\(p_X(x)\)"], a=0, e=r"Going backward from measurement to group is the posterior \(\Pr(X=x\mid Y=y)\). The others are ingredients: [[B]] is the likelihood, [[C]] the normaliser and [[D]] the prior."),
  tiny=dict(t='num', q=r"Same set-up as the tiny example. Find \(\Pr(X=0\mid Y=1.5)\).", a=1, e=r"Only group 0 can produce \(1.5\) (group 1 lives on \([0,1]\)). So the numerator equals the whole total: \(\tfrac{(1/2)(1/2)}{(1/2)(1/2)+0}=1\)."),
  L1=dict(q=r"\(X\sim\operatorname{Uniform}\{1,2\}\), \(Y\mid X=1\sim\operatorname{Exp}(2)\), \(Y\mid X=2\sim\operatorname{Exp}(4)\). What is \(f_Y(y)\) for \(y\ge0\)?", o=[r"\(e^{-2y}+2e^{-4y}\)", r"\(\tfrac12e^{-2y}+\tfrac12e^{-4y}\)", r"\(2e^{-2y}+4e^{-4y}\)", r"\(e^{-2y}+e^{-4y}\)"], a=0, e=r"\(\tfrac12\cdot2e^{-2y}+\tfrac12\cdot4e^{-4y}=e^{-2y}+2e^{-4y}\). Option [[B]] forgot the rate factors \(\lambda\). Option [[C]] forgot the weights \(\tfrac12\)."),
  L2=dict(t='num', q=r"60% of a city is male with age \(\sim\operatorname{Normal}(60,25)\) and 40% female with age \(\sim\operatorname{Normal}(55,36)\). Find \(\Pr(\text{male}\mid\text{age}=60)\) to 2 decimals.", a=0.6*(1/5)/(0.6*(1/5)+0.4*(1/6)*2.718281828459045**(-25/72)), tol=0.01, e=r"Numerator \(0.6\cdot\tfrac{1}{5\sqrt{2\pi}}\). Denominator adds \(0.4\cdot\tfrac{1}{6\sqrt{2\pi}}e^{-25/72}\). The \(\sqrt{2\pi}\) cancels, leaving \(\tfrac{0.12}{0.12+0.0667\,e^{-0.347}}=\tfrac{9}{9+5e^{-25/72}}\approx0.72\)."),
  L3=dict(q=r"\(Z\sim\operatorname{Normal}(0,1)\), \(X\in\{1,2\}\) independent of \(Z\), and \(Y=XZ\). What is \(Y\mid X=2\)?", o=[r"\(\operatorname{Normal}(0,4)\)", r"\(\operatorname{Normal}(0,2)\)", r"\(\operatorname{Normal}(2,1)\)", r"\(\operatorname{Normal}(0,1)\)"], a=0, e=r"Given \(X=2\), \(Y=2Z\). Its variance is \(2^2\cdot1=4\), so it is \(\operatorname{Normal}(0,4)\). Option [[B]] scaled the variance by \(a\) instead of \(a^2\)."),
  formula=dict(t='msq', q=r"Which are true for the posterior \(\Pr(X=x\mid Y=y)\)? Select all that apply.", o=[r"Summed over all \(x\), it equals 1", r"Its denominator \(f_Y(y)\) is the same for every \(x\)", r"It can exceed 1 because densities can exceed 1", r"If \(f_{Y\mid X=x}(y)=0\) then the posterior of \(x\) is 0"], a=[0, 1, 3], e=r"It is a genuine probability over the groups, so it sums to 1 and never exceeds 1. The common denominator is what normalises it. A group that cannot produce \(y\) gets posterior 0.")),
 traps=[r"**Forgetting the rate factor.** The density of \(\operatorname{Exp}(3)\) is \(3e^{-3y}\), not \(e^{-3y}\).", r"**Mean versus rate.** An average life of 4 years means \(\lambda=\tfrac14\).", r"**Variance versus SD.** \(\operatorname{Normal}(55,36)\) has \(\sigma=6\). The exponent is \(-\tfrac{(y-55)^2}{72}\) and the front factor is \(\tfrac{1}{6\sqrt{2\pi}}\).", r"**Writing \(\Pr(Y=5\mid A)\).** It is 0 for a continuous \(Y\). Use the density value \(f_{Y\mid A}(5)\) in Bayes' rule.", r"**Look-alike:** Bayes for two discrete events uses probabilities; here the measurement part uses densities. The algebra is identical."],
 summary=[r"Label first, then measurement: \(f_Y=\sum_x p_X(x)f_{Y\mid X=x}\).", r"Backward: posterior \(\propto\) prior \(\times\) density at the observed value.", r"Normalise by dividing by the sum over all groups. Common factors such as \(\sqrt{2\pi}\) cancel."],
 trick=r"**'Prior times Height, over the Total'** (P·H/T). Height means the group's density curve height at the observed value.",
 practice=dict(q=r"70% of users are regular learners with session time \(\sim\operatorname{Uniform}[40,90]\). 30% are occasional, with time \(\sim\operatorname{Uniform}[20,60]\). A session lasts 50 minutes. Find \(\Pr(\text{regular}\mid T=50)\).", sol=r"""Heights at 50: regular \(\tfrac1{50}\), occasional \(\tfrac1{40}\). Both supports contain 50.
$$\Pr(R\mid T=50)=\frac{0.7\cdot\tfrac1{50}}{0.7\cdot\tfrac1{50}+0.3\cdot\tfrac1{40}}=\frac{0.014}{0.014+0.0075}=\frac{0.014}{0.0215}\approx0.651.$$""")),

dict(id='w5-transform', sub='w5-transform', subname='Functions of a continuous random variable', title='Functions of a continuous random variable: the PDF of a transformed variable', mins=35,
 lead=r'From the density of \(X\) to the density of \(Y=g(X)\): the CDF method, the monotone formula, and the normal shortcut.', widget='dist',
 pre=[PRE_DENS, (r"CDF", r"\(F_X(x)=\Pr(X\le x)\). The density is its derivative: \(f_X(x)=F_X'(x)\)."), (r"Inverse function", r"If \(y=g(x)=3x+2\), then \(x=g^{-1}(y)=\tfrac{y-2}{3}\). You undo the steps in reverse order."), (r"Chain rule", r"\(\tfrac{d}{dy}F(h(y))=f(h(y))\,h'(y)\). You need this to differentiate a CDF of a transformed variable.")],
 big=r"""You know how \(X\) behaves (its density). You build a new quantity \(Y=g(X)\), for example a cost from a delivery time or a temperature in °F from °C. What is the density of \(Y\)?

There is one safe, general method: **go through the CDF.** Find \(F_Y(y)=\Pr(g(X)\le y)\) by turning the event into an event about \(X\), then differentiate. When \(g\) is strictly increasing or decreasing (monotone) and differentiable, this always produces one ready-made formula.""",
 analogy=r"""Spread a fixed amount of sand (total probability 1) along a rubber ruler. Now stretch the ruler by a factor of 3. The same sand covers 3 times the length, so it is **3 times thinner** everywhere. The density divides by the stretch factor \(\lvert g'\rvert\). Squeeze the ruler and the sand piles up taller.""",
 defn=r"""For a strictly monotone, differentiable \(g\), the random variable \(Y=g(X)\) has density \(f_Y(y)=f_X(g^{-1}(y))\,/\,\lvert g'(g^{-1}(y))\rvert\) for \(y\) in the image of the support of \(X\), and 0 elsewhere.""",
 tiny=r"""\(X\sim\operatorname{Uniform}[0,1]\) and \(Y=2X\).

**CDF method.** For \(0\le y\le2\): \(F_Y(y)=\Pr(2X\le y)=\Pr(X\le \tfrac y2)=\tfrac y2\). Differentiate: \(f_Y(y)=\tfrac12\) on \([0,2]\).

**Formula.** \(g(x)=2x\), \(g^{-1}(y)=\tfrac y2\), \(g'=2\). So \(f_Y(y)=\tfrac{1}{2}f_X(\tfrac y2)=\tfrac12\) for \(0\le y\le 2\). Same answer: twice as wide, half as tall.""",
 layers=[('a linear map with a non-flat density', r"""\(f_X(x)=\tfrac{x^2}{81}\) on \(-6\lt x\lt3\), and \(Y=\tfrac13(12-X)\).

1. **New support.** \(x=-6\Rightarrow y=6\) and \(x=3\Rightarrow y=3\). So \(3\lt y\lt6\). The map is decreasing, so the ends swap.
2. **Invert.** \(x=12-3y\).
3. **Stretch.** \(g'(x)=-\tfrac13\), so \(\lvert g'\rvert=\tfrac13\) and we multiply by 3.

$$f_Y(y)=3\cdot\frac{(12-3y)^2}{81}=\frac{(12-3y)^2}{27},\qquad 3\lt y\lt6.$$"""),
  ('a non-linear monotone map', r"""\(f_X(x)=3(1-x)^2\) on \((0,1)\), and \(Y=(1-X)^3\). Then \(g'(x)=-3(1-x)^2\). This is exactly \(-f_X(x)\), so
$$f_Y(y)=\frac{f_X(x)}{\lvert g'(x)\rvert}=\frac{3(1-x)^2}{3(1-x)^2}=1,\qquad 0\lt y\lt1.$$
\(Y\) is \(\operatorname{Uniform}(0,1)\). In fact, plugging a variable into its own CDF (here \(1-F_X\)) always gives a uniform."""),
  ('logs, and the normal shortcut', r"""**Log.** \(X\sim\operatorname{Uniform}[0,1]\) and \(Y=-\ln X\) (decreasing). Support \((0,\infty)\). \(x=e^{-y}\), \(\lvert dx/dy\rvert=e^{-y}\), so \(f_Y(y)=1\cdot e^{-y}\): this is \(\operatorname{Exp}(1)\).

**Normal shortcut.** If \(X\sim\operatorname{Normal}(\mu,\sigma^2)\) then \(aX+b\sim\operatorname{Normal}(a\mu+b,a^2\sigma^2)\). Example: \(X\sim\operatorname{Normal}(3,4)\), \(Y=2X+9\Rightarrow Y\sim\operatorname{Normal}(15,16)\), so
$$f_Y(y)=\frac{1}{\sqrt{32\pi}}e^{-(y-15)^2/32}.$$
(\(\sqrt{2\pi\cdot16}=\sqrt{32\pi}\) and \(2\sigma^2=32\).)

**Not monotone?** For \(Y=X^2\), use the CDF: \(F_Y(y)=\Pr(-\sqrt y\le X\le\sqrt y)\), then differentiate.""")],
 formula=r"""$$f_Y(y)=\frac{1}{\lvert g'(g^{-1}(y))\rvert}\,f_X\big(g^{-1}(y)\big)\quad\text{for }y\in g(S_X),\qquad\text{linear case: } f_Y(y)=\frac1{\lvert a\rvert}f_X\!\Big(\frac{y-b}{a}\Big)$$""",
 symbols=[(r"\(g\)", r"the function applied to \(X\); must be strictly monotone and differentiable for the formula"), (r"\(g^{-1}(y)\)", r"the \(x\) that maps to \(y\)"), (r"\(\lvert g'(\cdot)\rvert\)", r"stretch factor; the absolute value handles decreasing \(g\)"), (r"\(S_X\)", r"support of \(X\); \(g(S_X)\) is the new support")],
 checks=dict(
  big=dict(q=r"Which method works for <b>any</b> function \(g\), monotone or not?", o=[r"Find \(F_Y(y)=\Pr(g(X)\le y)\), then differentiate", r"Use \(f_Y(y)=f_X(g^{-1}(y))\)", r"Use \(f_Y(y)=g(f_X(y))\)", r"Replace \(x\) by \(y\) in \(f_X\)"], a=0, e=r"The CDF method is general. The monotone formula is a special case of it."),
  tiny=dict(t='num', q=r"\(X\sim\operatorname{Uniform}[0,1]\), \(Y=4X+1\). What is the (constant) value of \(f_Y(y)\) on its support?", a=0.25, e=r"Support \([1,5]\), length 4, so the height is \(\tfrac14\). Formula: \(\tfrac{1}{\lvert 4\rvert}\cdot1\)."),
  L1=dict(q=r"\(X\) has support \((0,2)\) and \(Y=5-2X\). What is the support of \(Y\)?", o=[r"\((1,5)\)", r"\((5,9)\)", r"\((0,2)\)", r"\((-1,5)\)"], a=0, e=r"\(x=0\mapsto5\) and \(x=2\mapsto1\). The map is decreasing, so the ends swap: \((1,5)\)."),
  L2=dict(q=r"\(X\sim\operatorname{Uniform}(0,1)\), \(Y=X^3\). What is \(f_Y(y)\) on \((0,1)\)?", o=[r"\(\tfrac13y^{-2/3}\)", r"\(3y^2\)", r"\(y^{1/3}\)", r"\(1\)"], a=0, e=r"\(x=y^{1/3}\) and \(g'(x)=3x^2=3y^{2/3}\). So \(f_Y=\tfrac{1}{3y^{2/3}}\). Option [[B]] multiplied by \(g'\) instead of dividing."),
  L3=dict(q=r"\(X\sim\operatorname{Normal}(1,9)\). Distribution of \(Y=-2X+3\)?", o=[r"\(\operatorname{Normal}(1,36)\)", r"\(\operatorname{Normal}(1,-18)\)", r"\(\operatorname{Normal}(5,36)\)", r"\(\operatorname{Normal}(1,18)\)"], a=0, e=r"Mean \(-2\cdot1+3=1\). Variance \((-2)^2\cdot9=36\). A variance is never negative ([[B]])."),
  formula=dict(t='num', q=r"\(f_X(x)=2x\) on \((0,1)\) and \(Y=3X+2\). Find \(f_Y(3.5)\).", a=2*0.5/3, tol=0.005, e=r"\(x=\tfrac{3.5-2}{3}=0.5\). \(f_Y=\tfrac13\cdot2(0.5)=\tfrac13\approx0.333\).")),
 traps=[r"**Multiplying by \(g'\) instead of dividing.** Stretching makes the density thinner, so you divide.", r"**Dropping the absolute value** when \(g\) is decreasing gives a negative density, which is impossible.", r"**Forgetting the new support.** The options often differ only in the support, as in GA Q4 (\(3\lt y\lt 6\) versus \(-6\lt y\lt3\)).", r"**Normal with variance.** \(aX+b\) has variance \(a^2\sigma^2\), not \(a\sigma^2\). The PDF needs \(2a^2\sigma^2\) in the exponent's denominator.", r"**Using the formula for non-monotone \(g\)** such as \(X^2\) on \((-1,1)\). Use the CDF and add both branches."],
 summary=[r"Support → invert → divide by \(\lvert g'\rvert\).", r"Linear: \(f_Y(y)=\tfrac1{\lvert a\rvert}f_X(\tfrac{y-b}{a})\). For a normal, just update the mean and variance.", r"If in doubt, use the CDF: \(F_Y(y)=\Pr(g(X)\le y)\) and differentiate."],
 trick=r"**'Sand on a rubber ruler'**: stretch by \(\lvert g'\rvert\), so the density is divided by \(\lvert g'\rvert\). Say: 'Support, Swap, Stretch.'",
 practice=dict(q=r"\(f_X(x)=ax+\tfrac1{10}\) on \(1\le x\le2\). Find \(a\), then the PDF of \(Y=3X+2\) and \(\mathbb{E}[Y]\).", sol=r"""Normalise: \(\int_1^2(ax+\tfrac1{10})dx=\tfrac32a+\tfrac1{10}=1\Rightarrow a=\tfrac35\).

\(x=\tfrac{y-2}{3}\) and \(\lvert g'\rvert=3\):
$$f_Y(y)=\frac13\Big(\frac35\cdot\frac{y-2}{3}+\frac1{10}\Big)=\frac{2y-3}{30},\quad 5\le y\le 8.$$
\(\mathbb{E}[Y]=\int_5^8 y\,\tfrac{2y-3}{30}\,dy=\tfrac{1197}{180}=6.65\). Check: \(\mathbb{E}[X]=\int_1^2x(\tfrac35x+\tfrac1{10})dx=\tfrac{7}{5}+\tfrac{3}{20}=1.55\), and \(3(1.55)+2=6.65\). ✓""")),

dict(id='w5-expect', sub='w5-expect', subname='Expectation and variance of continuous RVs', title='Expected value and variance of a continuous random variable', mins=30,
 lead=r'Balance point and spread of a density, the \(\mathbb{E}[g(X)]\) shortcut, and an optimisation example.',
 pre=[PRE_DENS, (r"Expected value, discrete version", r"\(\mathbb{E}[X]=\sum_x x\,p_X(x)\): a probability-weighted average. For a die it is \(3.5\)."), (r"Power rule of integration", r"\(\int_a^b x^n\,dx=\tfrac{b^{n+1}-a^{n+1}}{n+1}\). Split piecewise densities: \(\int_0^2=\int_0^1+\int_1^2\).")],
 big=r"""The mean tells you where a density **balances**. The variance tells you how **spread out** it is around that point. For continuous variables, sums become integrals: replace \(p_X(x)\) by \(f_X(x)\,dx\).

The most useful trick: to get \(\mathbb{E}[g(X)]\) you do **not** need the density of \(g(X)\). Just integrate \(g(x)f_X(x)\).""",
 analogy=r"""Cut the shape of the density out of cardboard. The point where it balances on your finger is \(\mathbb{E}[X]\). A fat, wide shape wobbles a lot when spun around that point (big variance). A tall, thin one barely wobbles (small variance).""",
 defn=r"""\(\mathbb{E}[X]=\int x f_X(x)\,dx\), \(\mathbb{E}[g(X)]=\int g(x)f_X(x)\,dx\), and \(\operatorname{Var}(X)=\mathbb{E}[(X-\mathbb{E}X)^2]=\mathbb{E}[X^2]-(\mathbb{E}X)^2\).""",
 tiny=r"""\(f_X(x)=2x\) on \([0,1]\).
$$\mathbb{E}[X]=\int_0^1x\cdot2x\,dx=\frac23,\qquad \mathbb{E}[X^2]=\int_0^1x^2\cdot2x\,dx=\frac12,\qquad \operatorname{Var}(X)=\frac12-\frac49=\frac1{18}.$$
The mass leans to the right, so the mean \(\tfrac23\) is past the middle.""",
 layers=[('piecewise density (triangle)', r"""\(f_X(x)=x\) on \([0,1]\) and \(2-x\) on \((1,2]\).
$$\mathbb{E}[X]=\int_0^1x^2dx+\int_1^2x(2-x)dx=\frac13+\frac23=1\ \text{(symmetric about 1)},$$
$$\mathbb{E}[X^2]=\int_0^1x^3dx+\int_1^2x^2(2-x)dx=\frac14+\frac{11}{12}=\frac76,\qquad \operatorname{Var}(X)=\frac76-1=\frac16.$$
Then for \(Y=6X+5\): \(\operatorname{Var}(Y)=36\cdot\tfrac16=6\). The \(+5\) does nothing to the spread."""),
  ('E of a function without its density', r"""Waiting time \(X\sim\operatorname{Uniform}(0,20)\) and \(Y=X^3+22\).
$$\mathbb{E}[X^3]=\int_0^{20}x^3\cdot\frac1{20}dx=\frac{20^4}{4\cdot20}=2000,\qquad \mathbb{E}[Y]=2000+22=2022.$$
Linearity: \(\mathbb{E}[aX+b]=a\mathbb{E}[X]+b\), and more generally \(\mathbb{E}[g(X)+c]=\mathbb{E}[g(X)]+c\). But careful: \(\mathbb{E}[X^3]\ne(\mathbb{E}X)^3=1000\)."""),
  ('choosing a parameter to minimise an expected cost', r"""\(X\sim\operatorname{Uniform}[0,100]\). A cost is \(2(a-x)\) if \(x\le a\) and \(x-a\) if \(x\gt a\). Then
$$\mathbb{E}[f(X)]=\frac1{100}\Big[\int_0^a2(a-x)dx+\int_a^{100}(x-a)dx\Big]=\frac1{100}\Big[a^2+\frac{(100-a)^2}{2}\Big].$$
Set the derivative to 0: \(2a-(100-a)=0\Rightarrow a=\tfrac{100}{3}\approx33.33\). Being short costs double, so you aim low.""")],
 formula=r"""$$\mathbb{E}[X]=\int_{-\infty}^{\infty}x f_X(x)\,dx,\qquad \mathbb{E}[g(X)]=\int_{-\infty}^{\infty}g(x)f_X(x)\,dx,\qquad \operatorname{Var}(X)=\mathbb{E}[X^2]-\big(\mathbb{E}[X]\big)^2$$""",
 symbols=[(r"\(\mathbb{E}[X]\), \(\mu\)", r"mean: the balance point"), (r"\(\mathbb{E}[X^2]\)", r"second moment, needed for the variance"), (r"\(\operatorname{Var}(X)\), \(\sigma^2\)", r"variance: average squared distance from \(\mu\)"), (r"\(\sigma\)", r"standard deviation \(=\sqrt{\operatorname{Var}(X)}\), in the same units as \(X\)")],
 checks=dict(
  big=dict(q=r"To find \(\mathbb{E}[X^2+1]\) for continuous \(X\), you must first find the density of \(X^2+1\).", o=[r"False: integrate \((x^2+1)f_X(x)\)", r"True"], a=0, e=r"Use \(\mathbb{E}[g(X)]=\int g(x)f_X(x)dx\). No transformation needed.", noshuffle=True),
  tiny=dict(t='num', q=r"\(f_X(x)=3x^2\) on \([0,1]\). Find \(\mathbb{E}[X]\).", a=0.75, e=r"\(\int_0^1 3x^3dx=\tfrac34\)."),
  L1=dict(t='num', q=r"\(\operatorname{Var}(X)=2\). Find \(\operatorname{Var}(-3X+7)\).", a=18, e=r"\((-3)^2\cdot2=18\). The sign and the shift do not matter."),
  L2=dict(t='num', q=r"\(X\sim\operatorname{Uniform}(0,2)\). Find \(\mathbb{E}[X^2]\).", a=4/3, tol=0.01, e=r"\(\int_0^2x^2\cdot\tfrac12dx=\tfrac{8}{6}=\tfrac43\approx1.33\)."),
  L3=dict(q=r"In the cost example, if being short and being over cost the same (\(\lvert a-x\rvert\)), which \(a\) minimises the expected cost?", o=[r"50, the median", r"33.33", r"66.67", r"0"], a=0, e=r"With equal penalties the best \(a\) is the median of \(X\), which is 50 for \(\operatorname{Uniform}[0,100]\)."),
  formula=dict(t='num', q=r"\(X\sim\operatorname{Exp}(2)\). Find \(\operatorname{Var}(X)\).", a=0.25, e=r"\(\tfrac1{\lambda^2}=\tfrac14\).")),
 traps=[r"\(\mathbb{E}[X^2]\ne(\mathbb{E}[X])^2\) and \(\mathbb{E}[X^3]\ne(\mathbb{E}X)^3\).", r"\(\operatorname{Var}(aX+b)=a^2\operatorname{Var}(X)\): the shift \(b\) vanishes and \(a\) is squared.", r"For piecewise densities, split the integral at the break points. Do not integrate one formula over the whole range.", r"Standard deviation versus variance: the question decides which one to report."],
 summary=[r"Mean = \(\int xf\). Function mean = \(\int g(x)f\).", r"Variance = \(\mathbb{E}[X^2]-\mu^2\). Scaling by \(a\) gives \(a^2\).", r"Optimise an expected cost: write it as a function of the parameter, then differentiate and set to 0."],
 trick=r"**'Mean of square minus square of mean'** (MSMSM) for the variance.",
 practice=dict(q=r"\(f_X(x)=x^3(6x^2+5x-4)\) on \((0,1]\). Find \(\mathbb{E}[X]\).", sol=r"""$$\mathbb{E}[X]=\int_0^1\big(6x^6+5x^5-4x^4\big)dx=\frac67+\frac56-\frac45=\frac{180+175-168}{210}=\frac{187}{210}\approx0.890.$$""")),

dict(id='w5-cheb', sub='w5-cheb', subname='Markov and Chebyshev inequalities', title='Markov and Chebyshev: bounds that need almost nothing', mins=20,
 lead='Guaranteed probability bounds from just the mean (Markov) or the mean and variance (Chebyshev).',
 pre=[(r"Complement", r"\(\Pr(\text{inside})=1-\Pr(\text{outside})\)."), (r"Absolute value as distance", r"\(\lvert X-50\rvert\lt8\) means \(42\lt X\lt58\): within 8 of 50."), (r"Standard deviation", r"\(\sigma=\sqrt{\operatorname{Var}(X)}\). The variance 16 gives \(\sigma=4\).")],
 big=r"""Often you know only the **mean** and maybe the **variance**, not the whole distribution. Can you still say something about probabilities? Yes: you get a guaranteed **bound** that holds for every distribution with that mean and variance. It is usually loose, but it is never wrong.""",
 analogy=r"""If the average salary in a room is 50k, at most half the people can earn 100k or more. Otherwise the average would be higher. That is Markov. If you also know the salaries rarely stray far (a small variance), you can say even more about how many are near the average. That is Chebyshev.""",
 defn=r"""Markov: for \(X\ge0\) and \(c\gt0\), \(\Pr(X\ge c)\le\mathbb{E}[X]/c\). Chebyshev: for any \(X\) with mean \(\mu\) and variance \(\sigma^2\), \(\Pr(\lvert X-\mu\rvert\ge c)\le\sigma^2/c^2\).""",
 tiny=r"""Mean 50, variance 16. Bound \(\Pr(42\lt X\lt58)\). The interval is centred at 50 with \(c=8\). Chebyshev:
$$\Pr(\lvert X-50\rvert\lt8)\ge1-\frac{16}{64}=0.75.$$
So at least 75% of the probability is inside, whatever the distribution.""",
 layers=[('in units of standard deviation', r"""Put \(c=k\sigma\): \(\Pr(\lvert X-\mu\rvert\ge k\sigma)\le\tfrac1{k^2}\). At most \(25\%\) is beyond \(2\sigma\), at most \(11.1\%\) beyond \(3\sigma\). (For a normal the true values are \(4.6\%\) and \(0.27\%\): Chebyshev is loose but universal.)"""),
  ('Binomial example', r"""Ten fair coins, \(X\)= number of heads, so \(\mu=5\) and \(\sigma^2=10\cdot\tfrac14=2.5\). Bound \(\Pr(\lvert X-5\rvert\ge3)\le\tfrac{2.5}{9}\approx0.278\).

Note: for integer \(X\), "\(X\le2\) or \(X\ge8\)" is the event \(\lvert X-5\rvert\ge3\). Read carefully whether it is \(\ge\) or \(\gt\)."""),
  ('sample size from Chebyshev (used again in week 7)', r"""For the sample mean \(\overline X\) of \(n\) i.i.d. values, \(\operatorname{Var}(\overline X)=\tfrac{\sigma^2}{n}\). To make \(\Pr(\lvert\overline X-\mu\rvert\lt c)\ge1-\delta\), you need \(\tfrac{\sigma^2}{nc^2}\le\delta\), that is \(n\ge\tfrac{\sigma^2}{\delta c^2}\).""")],
 formula=r"""$$\Pr(X\ge c)\le\frac{\mathbb{E}[X]}{c}\ \ (X\ge0),\qquad \Pr\big(\lvert X-\mu\rvert\ge c\big)\le\frac{\sigma^2}{c^2},\qquad \Pr\big(\lvert X-\mu\rvert\lt c\big)\ge1-\frac{\sigma^2}{c^2}$$""",
 symbols=[(r"\(c\)", r"distance from the mean (half-width of a centred interval)"), (r"\(k\)", r"the same distance measured in standard deviations, \(c=k\sigma\)"), (r"\(\sigma^2\)", r"variance")],
 checks=dict(
  big=dict(q=r"A bound from Chebyshev is...", o=[r"guaranteed for every distribution with that mean and variance", r"the exact probability", r"only valid for normal distributions", r"only valid for discrete variables"], a=0, e=r"It holds for all distributions. That is why it is usually loose."),
  tiny=dict(t='num', q=r"Mean 20, variance 9. Using Chebyshev, the greatest lower bound for \(\Pr(14\lt X\lt26)\) is?", a=0.75, e=r"\(c=6\), \(1-\tfrac{9}{36}=0.75\)."),
  L1=dict(t='num', q=r"Chebyshev upper bound on \(\Pr(\lvert X-\mu\rvert\ge 4\sigma)\)?", a=1/16, tol=0.001, e=r"\(\tfrac1{16}=0.0625\)."),
  L2=dict(t='num', q=r"\(X\ge0\) with \(\mathbb{E}[X]=3\). Markov bound on \(\Pr(X\ge12)\)?", a=0.25, e=r"\(\tfrac{3}{12}=0.25\)."),
  L3=dict(t='num', q=r"\(\sigma^2=16\). The smallest \(n\) with \(\tfrac{\sigma^2}{nc^2}\le0.05\) when \(c=2\)?", a=80, e=r"\(n\ge\tfrac{16}{0.05\cdot4}=80\)."),
  formula=dict(q=r"Which needs \(X\ge0\)?", o=[r"Markov", r"Chebyshev", r"Both", r"Neither"], a=0, e=r"Markov needs a non-negative variable. Chebyshev works for any variable with finite variance.")),
 traps=[r"Using \(\sigma\) where \(\sigma^2\) belongs: the bound is \(\sigma^2/c^2\), not \(\sigma/c^2\).", r"An interval not centred at \(\mu\): Chebyshev needs a symmetric interval. If the interval is lopsided, use the largest centred interval inside it.", r"Mixing up the forms: 'at least' (inside) is \(1-\sigma^2/c^2\); 'at most' (outside) is \(\sigma^2/c^2\).", r"If \(c\le\sigma\), the bound is useless (\(\ge 1\) or \(\le 0\))."],
 summary=[r"Markov: mean only, \(X\ge0\): \(\Pr(X\ge c)\le\mu/c\).", r"Chebyshev: mean and variance: outside \(\le\sigma^2/c^2\), inside \(\ge1-\sigma^2/c^2\).", r"Centre the interval at \(\mu\) and read off \(c\)."],
 trick=r"**'Two SDs out, a quarter out.'** \(k=2\) gives at most \(\tfrac14\) outside. Then scale: \(k=3\) gives \(\tfrac19\).",
 practice=dict(q=r"A random variable has mean 100 and standard deviation 10. Give a lower bound for \(\Pr(75\lt X\lt125)\).", sol=r"""\(c=25\) and \(\sigma^2=100\). So \(\Pr(\lvert X-100\rvert\lt25)\ge1-\tfrac{100}{625}=0.84\)."""))
]

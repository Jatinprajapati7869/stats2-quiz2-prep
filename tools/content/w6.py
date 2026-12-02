from w6q import QUESTIONS
from w6p import PRACTICE
WEEK = dict(num=6, short='Joint densities', title='Two continuous random variables: joint density, marginals, independence and conditioning',
 blurb=r"""Week 6 moves from one continuous variable to two. A **joint density** \(f_{XY}(x,y)\) is a surface over the plane. Probabilities are **volumes** under it. From it you get **marginals** (squash one axis), test **independence** (does it factor on a rectangle?), and take **conditional densities** (slice and rescale). Most graded questions are really about drawing the right region and setting the right limits, so there is a full lesson on that.""",
 cheat=[r"Valid joint density: \(f_{XY}\ge0\) and \(\iint f_{XY}\,dx\,dy=1\)",
  r"\(\Pr((X,Y)\in A)=\iint_A f_{XY}\,dx\,dy\); uniform on \(D\): \(\dfrac{\text{area}(A\cap D)}{\text{area}(D)}\)",
  r"Marginals: \(f_X(x)=\int f_{XY}(x,y)\,dy\), \(f_Y(y)=\int f_{XY}(x,y)\,dx\) (limits may depend on \(x\) or \(y\))",
  r"Independent \(\iff f_{XY}(x,y)=f_X(x)f_Y(y)\) everywhere; needs a product form <b>and</b> a rectangular support",
  r"Conditional: \(f_{X\mid Y=y}(x)=\dfrac{f_{XY}(x,y)}{f_Y(y)}\); \(\mathbb{E}[X\mid Y=y]=\int x\,f_{X\mid Y=y}(x)\,dx\)",
  r"Word problems: name the variables, write the event as an inequality, shade it inside the support, integrate (or use areas if uniform)"],
 formulas=[('Normalisation', r"$$\int_{-\infty}^{\infty}\int_{-\infty}^{\infty}f_{XY}(x,y)\,dx\,dy=1$$"),
  ('Probability of a region', r"$$\Pr\big((X,Y)\in A\big)=\iint_A f_{XY}(x,y)\,dx\,dy$$"),
  ('2D uniform', r"$$f_{XY}(x,y)=\frac{1}{\text{area}(D)}\ \text{on }D,\qquad \Pr(A)=\frac{\text{area}(A\cap D)}{\text{area}(D)}$$"),
  ('Marginal densities', r"$$f_X(x)=\int f_{XY}(x,y)\,dy,\qquad f_Y(y)=\int f_{XY}(x,y)\,dx$$"),
  ('Independence', r"$$X,Y\text{ independent}\iff f_{XY}(x,y)=f_X(x)\,f_Y(y)\ \text{ for all }x,y$$"),
  ('Conditional density and expectation', r"$$f_{X\mid Y=y}(x)=\frac{f_{XY}(x,y)}{f_Y(y)},\qquad \mathbb{E}[X\mid Y=y]=\int x\,f_{X\mid Y=y}(x)\,dx$$"),
  ('Conditional probability on an event', r"$$\Pr(Y\gt b\mid X\gt a)=\frac{\Pr(X\gt a,\ Y\gt b)}{\Pr(X\gt a)}$$")],
 lastnight=[r"Before integrating anything, <b>draw the support</b>. Triangles such as \(0\le y\le x\) change the limits.",
  r"Normalise first if there is a \(k\), \(c\) or \(a\).", r"Uniform on a region: probability = area ratio. No integration needed.",
  r"Independence: product form <b>and</b> rectangle. A triangle support is always dependent.",
  r"Conditional density: slice at the given value, divide by the marginal <b>at that value</b>, then integrate over the requested range.",
  r"Word problems: \(X-Y\lt5\), \(X+Y\lt30\), \(Y\lt X/2\). Turn each into a line and shade the correct side."],
 unclear=[r"GA Q8: the exact answer is \(\tfrac{5}{24}\approx0.2083\), which rounds to 0.21. The official solution prints 0.20. Both are likely inside the accepted range.",
  r"GA Q10: exact \(\tfrac59\approx0.556\); the solution prints 0.55.", r"GA Q12: exact \(k=\tfrac27\approx0.2857\); the solution prints 0.285 (three decimals would be 0.286).",
  r"GA Q14: the density \(2(x+y-3xy^2)\) integrates to 1 but is negative near \((1,1)\) (for example, \(-2\) at \((1,1)\)), so strictly it is not a valid PDF. The answers follow the stated formula.",
  r"GA Q3 and Q16(ii): the solution PDF does not print all the options. The options shown here are reconstructed and marked as such.",
  r"The week 6 practice assignment is identical to week 5 practice Q4 to Q10. Both copies are kept so the numbering matches your portal."],
 gloss=[(r"Joint density \(f_{XY}\)", r"A non-negative surface over the plane with total volume 1. Volumes under it are probabilities."),
  (r"Support of \((X,Y)\)", r"The region of the plane where \(f_{XY}\gt0\)."), (r"Marginal density", r"The density of one variable alone, obtained by integrating the other one out."),
  (r"Independent continuous random variables", r"The joint density factors into the product of the marginals everywhere."),
  (r"Conditional density \(f_{X\mid Y=y}\)", r"The slice of the joint density at \(Y=y\), rescaled to integrate to 1."),
  (r"Conditional expectation \(\mathbb{E}[X\mid Y=y]\)", r"The mean of the conditional density."),
  (r"2D uniform distribution", r"Constant density \(1/\text{area}(D)\) on a region \(D\)."),
  (r"Region of integration", r"The part of the support where the event happens. Its shape sets the integration limits.")],
 pairs=[(r"\(f_X(x)=\int f_{XY}\,dy\)", r"\(f_X(x)=\int f_{XY}\,dx\)", r"To get the marginal of \(X\), integrate out \(y\). The result must not contain \(y\)."),
  (r"\(f_{X\mid Y=y}(x)\)", r"\(f_{XY}(x,y)\)", r"The conditional is the joint slice <b>divided by</b> \(f_Y(y)\). Only the conditional integrates to 1 over \(x\)."),
  (r"Product formula \(8xy\) on a triangle", r"\(4xy\) on a square", r"Same product shape, but only the square version is independent."),
  (r"Uniform on a rectangle", r"Uniform on a triangle or disk", r"Rectangle: independent. Any other shape: dependent."),
  (r"\(\Pr(Y\gt2\mid X=1)\)", r"\(\Pr(Y\gt2\mid X\gt1)\)", r"The first conditions on a point (use the conditional density). The second conditions on an event (ratio of two probabilities)."),
  (r"Volume (joint density)", r"Area (2D uniform)", r"For a uniform density the volume equals height times area, so area ratios work. For any other density you must integrate.")],
 flash=[(r"What makes \(f_{XY}\) a valid joint density?", r"\(f_{XY}\ge0\) and \(\iint f_{XY}=1\)"),
  (r"How do you get \(f_X\) from \(f_{XY}\)?", r"Integrate out \(y\): \(f_X(x)=\int f_{XY}(x,y)\,dy\), with limits for that fixed \(x\)"),
  (r"Uniform on \(D\): density?", r"\(1/\text{area}(D)\) on \(D\)"),
  (r"Test for independence?", r"\(f_{XY}=f_Xf_Y\) everywhere. Quick check: product form and rectangular support."),
  (r"Formula for \(f_{X\mid Y=y}(x)\)?", r"\(f_{XY}(x,y)/f_Y(y)\)"),
  (r"\(\mathbb{E}[X\mid Y=y]\)?", r"\(\int x\,f_{X\mid Y=y}(x)\,dx\)"),
  (r"Uniform on the triangle \(0\le y\le x\le1\): \(f_X(x)\)?", r"\(f_{XY}=2\), so \(f_X(x)=2x\)"),
  (r"\(f_{XY}=e^{-(x+y)}\), \(x,y\ge0\). \(\Pr(X\ge a,Y\le b)\)?", r"\(e^{-a}(1-e^{-b})\) (independent exponentials)"),
  (r"\(X\sim\operatorname{U}(0,15)\), \(Y\sim\operatorname{U}(20,30)\) independent. \(\Pr(X+Y\lt30)\)?", r"Triangle area \(50\) over \(150\): \(\tfrac13\)"),
  (r"Uniform on \([0,5]\times[0,2]\): density?", r"\(\tfrac1{10}\)"),
  (r"Why is a triangular support never independent?", r"Knowing \(X\) restricts the range of \(Y\), so the conditional of \(Y\) changes with \(X\)."),
  (r"Disk uniform centred on the line \(y=x\): \(\Pr(X\ge Y)\)?", r"\(\tfrac12\) by symmetry")],
)
PRE_1D = (r"One-variable density", r"\(\Pr(a\lt X\lt b)=\int_a^bf_X(x)\,dx\): probability is area under a curve, and the total area is 1.")
PRE_DBL = (r"Double integrals", r"\(\int_c^d\int_a^b g(x,y)\,dx\,dy\): do the inner integral first, treating the outer variable as a constant, then integrate the result.")
PRE_REG = (r"Regions from inequalities", r"\(x+y\lt1\) is the part of the plane below the line \(y=1-x\). \(0\le y\le x\) is the triangle under the diagonal.")
LESSONS = [
dict(id='w6-joint', sub='w6-joint', subname='Joint densities and region probabilities', title='Joint density: probability as volume', mins=35,
 lead=r'What \(f_{XY}(x,y)\) means, how to find the constant \(k\), and how to compute the probability of a region (including the 2D uniform shortcut).', 
 pre=[PRE_1D, PRE_DBL, PRE_REG, (r"Area of a triangle", r"\(\tfrac12\times\text{base}\times\text{height}\). The triangle \(x+y\lt4\), \(x,y\gt0\) has area \(\tfrac12\cdot4\cdot4=8\).")],
 big=r"""With one continuous variable, probability was **area under a curve**. With two, \((X,Y)\) lands somewhere in the plane, and the joint density \(f_{XY}(x,y)\) is a **surface** above the plane. The probability that \((X,Y)\) lands in a region \(A\) is the **volume** under the surface above \(A\).

Two rules: the surface is never negative, and the total volume is 1. Everything else (marginals, independence, conditionals) follows from these.""",
 analogy=r"""Spread 1 kg of sand on a table. The height of the sand at each point is the joint density. The probability of a region is how much sand sits on that region. If the sand is spread **perfectly flat** (uniform), the amount on a region is just its area as a fraction of the total area.""",
 defn=r"""A joint density is a function \(f_{XY}(x,y)\ge0\) with \(\iint f_{XY}\,dx\,dy=1\), such that \(\Pr((X,Y)\in A)=\iint_Af_{XY}\,dx\,dy\) for every region \(A\).""",
 tiny=r"""\(f_{XY}(x,y)=1\) on the unit square \([0,1]\times[0,1]\). The volume is \(1\times\text{area }1=1\) ✓.

\(\Pr(X\lt\tfrac12,\ Y\lt\tfrac12)\): this region is a \(\tfrac12\times\tfrac12\) square, so the volume is \(1\cdot\tfrac14=\tfrac14\).

\(\Pr(X+Y\lt1)\): a triangle of area \(\tfrac12\), so the probability is \(\tfrac12\).""",
 layers=[('find the constant', r"""\(f_{XY}=kxy\) on \(0\lt x\lt4,\ 0\lt y\lt1\). On a rectangle a product splits:
$$\int_0^1\int_0^4kxy\,dx\,dy=k\Big(\int_0^4x\,dx\Big)\Big(\int_0^1y\,dy\Big)=k\cdot8\cdot\tfrac12=4k=1\ \Rightarrow\ k=\tfrac14.$$
On a triangle the inner limit depends on the outer variable. For \(cxy\) on \(0\le y\le x\le2\):
$$c\int_0^2x\Big(\int_0^xy\,dy\Big)dx=c\int_0^2\frac{x^3}{2}dx=2c=1\Rightarrow c=\tfrac12.$$"""),
  ('2D uniform: probability is an area ratio', r"""\((X,Y)\) uniform on \(D=\{x+y\lt4,\ x,y\gt0\}\) (area 8). Then \(\Pr(2X+Y\le2)\) is the triangle with corners \((0,0),(1,0),(0,2)\), area 1, so \(\Pr=\tfrac18\) and \(\Pr(2X+Y\gt2)=\tfrac78\).

Symmetry also helps: uniform on a disk centred on the line \(y=x\) gives \(\Pr(X\ge Y)=\tfrac12\)."""),
  ('non-uniform density over a triangle', r"""\(f_{XY}=x+y\) on the unit square. \(\Pr(X+Y\lt1)\):
$$\int_0^1\int_0^{1-y}(x+y)\,dx\,dy=\int_0^1\frac{1-y^2}{2}dy=\frac13.$$
The triangle is half the square, but the density is low there, so the probability is only \(\tfrac13\). For a non-uniform density you **must integrate**.""")],
 formula=r"""$$\iint_{\mathbb{R}^2}f_{XY}(x,y)\,dx\,dy=1,\qquad \Pr\big((X,Y)\in A\big)=\iint_Af_{XY}(x,y)\,dx\,dy,\qquad \text{uniform: }\Pr(A)=\frac{\lvert A\cap D\rvert}{\lvert D\rvert}$$""",
 symbols=[(r"\(f_{XY}(x,y)\)", r"joint density: height of the surface at \((x,y)\)"), (r"\(A\)", r"the event, as a region of the plane"), (r"\(D\)", r"the support (where the density is positive)"), (r"\(\lvert D\rvert\)", r"area of \(D\)")],
 checks=dict(
  big=dict(q=r"For a joint density, the probability of a region is", o=[r"the volume under the surface above the region", r"the value of \(f_{XY}\) at the centre of the region", r"the area of the region", r"always \(\le f_{XY}\)"], a=0, e=r"Volume. Area works only when the density is flat (uniform), and then you divide by the total area."),
  tiny=dict(t='num', q=r"Uniform on the unit square. \(\Pr(Y\gt X)\)?", a=0.5, e=r"The diagonal splits the square into two equal triangles: \(\tfrac12\)."),
  L1=dict(t='num', q=r"\(f_{XY}=k(x+y)\) on \([0,2]\times[0,2]\). Find \(k\).", a=1/8, tol=0.001, e=r"\(\iint(x+y)=\int_0^2(2x+2)dx=4+4=8\), so \(k=\tfrac18\)."),
  L2=dict(t='num', q=r"Uniform on \([0,5]\times[0,2]\). \(\Pr(X+Y\lt4)\)?", a=0.6, e=r"Area where \(x\lt4-y\): \(\int_0^2(4-y)dy=6\). Divide by 10: \(0.6\)."),
  L3=dict(t='num', q=r"\(f_{XY}=4xy\) on the unit square. \(\Pr(X\lt\tfrac12,\ Y\lt\tfrac12)\)?", a=1/16, tol=0.001, e=r"It factors: \(\Big(\int_0^{1/2}2x\,dx\Big)^2=\big(\tfrac14\big)^2=\tfrac1{16}\)."),
  formula=dict(q=r"\(f_{XY}=2\) on the triangle \(0\le y\le x\le1\). Is it valid?", o=[r"Yes: area \(\tfrac12\) times height 2 is 1", r"No: 2 is bigger than 1", r"No: it is not a product", r"Only if \(x=y\)"], a=0, e=r"Densities can exceed 1. Only the total volume must be 1.")),
 traps=[r"Treating a non-uniform density as uniform (using area ratios). Only flat densities allow area ratios.", r"Wrong limits on a triangle: write the support as inequalities first, e.g. \(0\le y\le x\le2\).", r"Answering the complement. Re-read \(\gt\) versus \(\le\) before the final step.", r"Forgetting to normalise when there is a \(k\)."],
 summary=[r"Joint density = surface; probability = volume.", r"Normalise: total volume 1.", r"Uniform: area ratio. Otherwise: integrate with limits from the drawing."],
 trick=r"**'Draw, Bound, Integrate'** (DBI): draw the support and the event, write the bounds, then integrate.",
 practice=dict(q=r"\((X,Y)\sim\operatorname{Uniform}(D)\) where \(D=\{y\le2x,\ 0\lt x\lt1\}\cup[1,2]\times[0,2]\). Find the area of \(D\) and \(\Pr(X\lt1)\).", sol=r"""The triangle part has area \(\tfrac12\cdot1\cdot2=1\) and the square part has area 2, so \(\lvert D\rvert=3\) and \(f_{XY}=\tfrac13\).

\(\Pr(X\lt1)=\tfrac{1}{3}\) (the triangle's share).""")),

dict(id='w6-marginal', sub='w6-marginal', subname='Marginals and independence', title='Marginal densities and independence', mins=35,
 lead=r'Squash a joint density onto one axis to get a marginal, and decide whether \(X\) and \(Y\) are independent.',
 pre=[PRE_DBL, PRE_REG, (r"Marginal PMF (discrete)", r"In week 1 you summed a joint table across a row: \(p_X(x)=\sum_yp_{XY}(x,y)\). The continuous version replaces the sum by an integral."), (r"Independence of events", r"\(\Pr(A\cap B)=\Pr(A)\Pr(B)\): knowing \(B\) does not change the chance of \(A\).")],
 big=r"""A joint density holds the full story of \(X\) and \(Y\) together. Often you need just one of them. The **marginal density** \(f_X(x)\) collects all the probability at a given \(x\), whatever \(y\) is. You get it by integrating \(y\) out, along the vertical line at that \(x\), **inside the support**.

**Independence** asks: does learning \(X\) tell you anything about \(Y\)? For densities it means the joint is exactly the product of the marginals.""",
 analogy=r"""Shine a torch sideways at the sand pile. The shadow on the wall is the marginal: it shows how much sand there is at each \(x\), adding up all the \(y\) values. Independence is like a pile built as 'row profile times column profile'. Its shape along \(y\) is the same at every \(x\), just scaled.""",
 defn=r"""\(f_X(x)=\int f_{XY}(x,y)\,dy\) and \(f_Y(y)=\int f_{XY}(x,y)\,dx\). \(X\) and \(Y\) are independent if and only if \(f_{XY}(x,y)=f_X(x)f_Y(y)\) for all \(x,y\).""",
 tiny=r"""\(f_{XY}=4xy\) on the unit square.
$$f_X(x)=\int_0^14xy\,dy=2x,\qquad f_Y(y)=\int_0^14xy\,dx=2y.$$
\(f_Xf_Y=4xy=f_{XY}\), so \(X\) and \(Y\) are independent.""",
 layers=[('limits that depend on x (triangle)', r"""\(f_{XY}=8xy\) on \(0\le y\le x\le1\). For fixed \(x\), \(y\) runs from 0 to \(x\):
$$f_X(x)=\int_0^x8xy\,dy=4x^3,\qquad f_Y(y)=\int_y^18xy\,dx=4y(1-y^2).$$
The product \(16x^3y(1-y^2)\ne8xy\), so they are dependent. A faster argument: the support is a triangle, so knowing \(X=0.1\) forces \(Y\le0.1\)."""),
  ('piecewise marginals', r"""Uniform on \(D=\{y\le2x,0\lt x\lt1\}\cup[1,2]\times[0,2]\), with density \(\tfrac13\):
$$f_X(x)=\begin{cases}\int_0^{2x}\tfrac13dy=\tfrac{2x}{3}, & 0\lt x\lt1\\[2pt] \int_0^{2}\tfrac13dy=\tfrac23, & 1\le x\le2\end{cases}$$
Check: \(\tfrac13+\tfrac23=1\) ✓."""),
  ('product form on an unbounded rectangle', r"""\(f_{XY}=e^{-(x+y)}\) on \(x,y\ge0\) equals \(e^{-x}\cdot e^{-y}\): independent \(\operatorname{Exp}(1)\) variables. So
$$\Pr(X\ge5,\ Y\le5)=\Pr(X\ge5)\Pr(Y\le5)=e^{-5}(1-e^{-5}).$$
By contrast, \(f_{XY}=xe^{-x(y+1)}\) on \(x,y\gt0\) does **not** factor (\(x\) and \(y\) are tied together in the exponent). Its marginal is \(f_X(x)=e^{-x}\).""")],
 formula=r"""$$f_X(x)=\int_{-\infty}^{\infty}f_{XY}(x,y)\,dy,\qquad f_Y(y)=\int_{-\infty}^{\infty}f_{XY}(x,y)\,dx,\qquad X\perp Y\iff f_{XY}=f_Xf_Y$$""",
 symbols=[(r"\(f_X\)", r"marginal density of \(X\)"), (r"\(X\perp Y\)", r"\(X\) and \(Y\) are independent")],
 checks=dict(
  big=dict(q=r"The marginal \(f_X(x)\) is obtained by", o=[r"integrating \(f_{XY}\) over \(y\)", r"integrating \(f_{XY}\) over \(x\)", r"setting \(y=0\)", r"dividing by \(f_Y\)"], a=0, e=r"Integrate out the other variable, \(y\)."),
  tiny=dict(q=r"\(f_{XY}=6x^2y\) on the unit square. \(f_Y(y)=\)", o=[r"\(2y\)", r"\(3x^2\)", r"\(6y\)", r"\(y\)"], a=0, e=r"\(\int_0^16x^2y\,dx=2y\)."),
  L1=dict(q=r"Uniform on \(0\le y\le x\le1\) (density 2). \(f_Y(y)=\)", o=[r"\(2(1-y)\)", r"\(2y\)", r"\(1\)", r"\(2\)"], a=0, e=r"For fixed \(y\), \(x\) runs from \(y\) to 1: \(\int_y^12\,dx=2(1-y)\)."),
  L2=dict(t='num', q=r"In the piecewise example, find \(\Pr(X\gt1.5)\).", a=1/3, tol=0.005, e=r"\(\int_{1.5}^2\tfrac23dx=\tfrac13\)."),
  L3=dict(q=r"Which pair is independent?", o=[r"\(f=6e^{-2x-3y}\), \(x,y\gt0\)", r"\(f=xe^{-x(y+1)}\)", r"\(f=8xy\) on \(y\le x\)", r"uniform on a disk"], a=0, e=r"Only [[A]] factors on a rectangle: \(2e^{-2x}\cdot3e^{-3y}\)."),
  formula=dict(t='num', q=r"\(f_{XY}=\tfrac23(x+1)\) on the unit square. Find \(f_Y(0.3)\).", a=1, e=r"\(\int_0^1\tfrac23(x+1)dx=\tfrac23\cdot\tfrac32=1\) for every \(y\): \(Y\) is uniform.")),
 traps=[r"Constant limits on a triangle. For \(0\le y\le x\), the marginal of \(X\) integrates \(y\) from 0 to \(x\).", r"A marginal of \(X\) that still contains \(y\).", r"Product formula, non-rectangular support: still dependent.", r"Forgetting the 'otherwise 0' part and the piecewise pieces."],
 summary=[r"Marginal: integrate out the other variable, with limits from the support.", r"Independent: \(f_{XY}=f_Xf_Y\) everywhere.", r"Shortcut: product form on a rectangle means independent; any other support means dependent."],
 trick=r"**'Shadow on the wall'** for marginals, and **'Rectangle and product'** for independence.",
 practice=dict(q=r"\(f_{XY}=\tfrac23(x+1)\) on the unit square. Are \(X,Y\) independent? Find \(\Pr(X\gt Y)\).", sol=r"""\(f_X=\tfrac23(x+1)\) and \(f_Y=1\). The product equals \(f_{XY}\): independent.
$$\Pr(X\gt Y)=\int_0^1\int_0^x\tfrac23(x+1)\,dy\,dx=\tfrac23\int_0^1(x^2+x)dx=\tfrac23\cdot\tfrac56=\tfrac59\approx0.556.$$""")),

dict(id='w6-cond', sub='w6-cond', subname='Conditional densities and conditional expectation', title='Conditional density and conditional expectation', mins=30,
 lead=r'Given \(Y=y\), what is the distribution of \(X\)? Slice the joint density and rescale it. Then take probabilities and expectations.',
 pre=[PRE_1D, (r"Conditional probability", r"\(\Pr(A\mid B)=\Pr(A\cap B)/\Pr(B)\)."), (r"Marginal densities", r"\(f_Y(y)=\int f_{XY}(x,y)\,dx\). See the previous lesson.")],
 big=r"""Suppose you learn that \(Y=1.5\) exactly. The possible \((X,Y)\) pairs now lie on the horizontal line \(y=1.5\). The joint density along that line (the **slice**) has the right **shape** for \(X\), but its area is not 1. Divide by that area, which is exactly \(f_Y(1.5)\), and you get the **conditional density** of \(X\).""",
 analogy=r"""Cut a loaf of bread (the joint density) at \(y=1.5\). The cut face shows the profile. To turn the profile into a probability curve, rescale it so its area is 1. The rescaling factor is the size of the face, \(f_Y(1.5)\).""",
 defn=r"""\(f_{X\mid Y=y}(x)=\dfrac{f_{XY}(x,y)}{f_Y(y)}\) for \(f_Y(y)\gt0\). It is a density in \(x\) (it integrates to 1), and \(\mathbb{E}[X\mid Y=y]=\int x\,f_{X\mid Y=y}(x)\,dx\).""",
 tiny=r"""\(f_{XY}=x+y\) on the unit square, given \(Y=0\). Slice: \(f_{XY}(x,0)=x\). Area: \(\int_0^1x\,dx=\tfrac12=f_Y(0)\). So
$$f_{X\mid Y=0}(x)=\frac{x}{1/2}=2x,\quad 0\lt x\lt1.$$""",
 layers=[('conditional probability from the conditional density', r"""\(f_{XY}=\tfrac18(x+y)\) on \([0,2]^2\). Find \(\Pr(\tfrac12\le Y\le1\mid X=\tfrac12)\).

\(f_X(\tfrac12)=\int_0^2\tfrac18(\tfrac12+y)dy=\tfrac38\). The conditional is \(f_{Y\mid X=1/2}(y)=\tfrac{(1/2+y)/8}{3/8}=\tfrac{1/2+y}{3}\), so
$$\Pr=\int_{1/2}^1\frac{1/2+y}{3}dy=\frac{0.625}{3}=\frac{5}{24}\approx0.208.$$"""),
  ('conditional expectation', r"""\(f=\tfrac27(x+2y)\) on \(0\lt x\lt1,\ 1\lt y\lt2\). At \(y=1.5\): the slice is \(\tfrac27(x+3)\) and \(f_Y(1.5)=\tfrac27(\tfrac12+3)=1\). So
$$\mathbb{E}[X\mid Y=1.5]=\int_0^1x\cdot\tfrac27(x+3)\,dx=\tfrac27\Big(\tfrac13+\tfrac32\Big)=\tfrac{11}{21}\approx0.52.$$"""),
  ('conditioning on an event, not a point', r"""\(f=xe^{-x(y+1)}\), \(x,y\gt0\). Find \(\Pr(Y\gt2\mid X\gt1)\). This conditions on an **event**, so use the ratio of probabilities:
$$\Pr(X\gt1,Y\gt2)=\int_1^\infty\int_2^\infty xe^{-x(y+1)}dy\,dx=\int_1^\infty e^{-3x}dx=\frac{e^{-3}}{3},\qquad \Pr(X\gt1)=e^{-1}.$$
Ratio: \(\tfrac{e^{-2}}{3}\). On a triangle, the conditional support moves too. For uniform on \(\{0\le y\le1,\ 3y\le x\le3\}\), \(f_{X\mid Y=y}=\tfrac{1}{3(1-y)}\) on \(3y\le x\le3\).""")],
 formula=r"""$$f_{X\mid Y=y}(x)=\frac{f_{XY}(x,y)}{f_Y(y)},\qquad \Pr(X\in A\mid Y=y)=\int_Af_{X\mid Y=y}(x)\,dx,\qquad \mathbb{E}[X\mid Y=y]=\int x\,f_{X\mid Y=y}(x)\,dx$$""",
 symbols=[(r"\(f_{X\mid Y=y}\)", r"conditional density of \(X\) given \(Y=y\) (a function of \(x\))"), (r"\(f_Y(y)\)", r"marginal of \(Y\) at the given value: the rescaling constant")],
 checks=dict(
  big=dict(q=r"Why divide the slice by \(f_Y(y)\)?", o=[r"So that it integrates to 1 over \(x\)", r"To make it smaller than 1", r"Because \(X\) and \(Y\) are independent", r"To remove \(x\)"], a=0, e=r"\(\int f_{XY}(x,y)\,dx=f_Y(y)\), so dividing by it makes the area 1."),
  tiny=dict(q=r"\(f_{XY}=x+y\) on the unit square. \(f_{X\mid Y=1}(x)=\)", o=[r"\(\tfrac23(x+1)\)", r"\(x+1\)", r"\(2x\)", r"\(\tfrac{x+1}{2}\)"], a=0, e=r"\(f_Y(1)=\tfrac12+1=\tfrac32\). So \(\tfrac{x+1}{3/2}=\tfrac23(x+1)\)."),
  L1=dict(t='num', q=r"\(f_{XY}=3xy(1-x)\) on \([0,1]\times[0,2]\). Find \(\Pr(X\gt\tfrac12\mid Y=1)\).", a=0.5, e=r"Given \(Y=1\), the slice \(3x(1-x)\) is symmetric about \(\tfrac12\), so the answer is \(\tfrac12\)."),
  L2=dict(t='num', q=r"\(f_{XY}=4xy\) on the unit square. \(\mathbb{E}[X\mid Y=0.3]\)?", a=2/3, tol=0.005, e=r"Independent, so the conditional is \(2x\) and the mean is \(\tfrac23\)."),
  L3=dict(t='num', q=r"\(f_{XY}=e^{-(x+y)}\), \(x,y\gt0\). \(\Pr(Y\gt1\mid X\gt2)\)?", a=2.718281828459045**-1, tol=0.002, e=r"Independent: \(\Pr(Y\gt1)=e^{-1}\approx0.368\)."),
  formula=dict(q=r"Uniform on \(0\le y\le x\le1\). \(f_{X\mid Y=y}(x)=\)", o=[r"\(\tfrac{1}{1-y}\) on \(y\le x\le1\)", r"\(2\) on \(y\le x\le1\)", r"\(\tfrac1y\) on \(0\le x\le y\)", r"\(1\) on \(0\le x\le1\)"], a=0, e=r"The slice is flat with height 2 and length \(1-y\). \(f_Y(y)=2(1-y)\), so the ratio is \(\tfrac{1}{1-y}\).")),
 traps=[r"Forgetting to divide by \(f_Y(y)\). It hides when \(f_Y(y)=1\).", r"Using the old support: on a triangle the conditional support depends on \(y\).", r"Mixing up point-conditioning (\(Y=y\), use the density) with event-conditioning (\(X\gt1\), use a ratio of probabilities).", r"\(f_{Y\mid X}\) versus \(f_{X\mid Y}\): read which variable is given."],
 summary=[r"Slice at the given value.", r"Divide by the marginal at that value.", r"Integrate the conditional for probabilities, or \(x\) times it for the conditional mean."],
 trick=r"**'Slice, scale, use.'**",
 practice=dict(q=r"\(f_{XY}=\tfrac{x^2y}{k}\) on \(0\lt x\lt1,\ 0\lt y\lt2\). Find \(k\), then \(\Pr(0.5\lt Y\lt1.5\mid X=0.5)\).", sol=r"""\(\int_0^1\int_0^2x^2y\,dy\,dx=\tfrac13\cdot2=\tfrac23\), so \(k=\tfrac23\).

Given \(X=0.5\), the slice is proportional to \(y\) on \((0,2)\), so \(f_{Y\mid X=0.5}(y)=\tfrac y2\) and
$$\Pr(0.5\lt Y\lt1.5\mid X=0.5)=\int_{0.5}^{1.5}\frac y2dy=\frac{2.25-0.25}{4}=0.5.$$""")),

dict(id='w6-regions', sub='w6-regions', subname='Word problems: events as regions', title='Word problems: turning a story into a region', mins=25,
 lead=r'Milk left over, arriving before 7:30, dough used: how to translate a story into an inequality, draw it, and integrate.',
 pre=[PRE_REG, (r"Lines in the plane", r"\(x-y=5\) is the line \(y=x-5\). The side \(x-y\lt5\) is above it."), (r"Area of a trapezium", r"\(\tfrac12(a+b)h\), or a big shape minus a triangle.")],
 big=r"""Graded questions often hide a joint density inside a story. The method never changes: **name** the variables, write the event as an **inequality** in \(x\) and \(y\), **draw** the support and the event, then **integrate** (or take an area ratio if uniform).""",
 analogy=r"""It is like reading a map. The story gives directions ('less than 5 litres left'), you mark the area on the map (the region), and the density tells you how crowded each part of the map is.""",
 defn=r"""An event about two variables is a region \(A=\{(x,y):\text{condition}\}\), and its probability is \(\iint_{A}f_{XY}\,dx\,dy\).""",
 tiny=r"""Riya leaves at \(X\sim\operatorname{U}(0,15)\) minutes after 7:00 and travels \(Y\sim\operatorname{U}(20,30)\) minutes, independently. 'Reach before 7:30' means \(X+Y\lt30\).

The support is a \(15\times10\) rectangle (area 150) and the density is \(\tfrac1{150}\). The event \(x+y\lt30\) inside it is the triangle with corners \((0,20),(10,20),(0,30)\), area 50. So \(\Pr=\tfrac{50}{150}=\tfrac13\).""",
 layers=[('milk left over', r"""Milk at the start is \(X\) and the amount sold is \(Y\le X\), with \(f_{XY}=\tfrac1{50}\) on \(0\le y\le x\le10\). 'Less than 5 litres left' means \(X-Y\lt5\).

The support is a triangle of area 50. The part where \(x-y\ge5\) is the small triangle with corners \((5,0),(10,0),(10,5)\), area 12.5. So \(\Pr(X-Y\lt5)=\tfrac{50-12.5}{50}=0.75\)."""),
  ('fraction of the amount (non-uniform)', r"""Dough prepared \(X\) and used \(Y\le X\), with \(f_{XY}=\tfrac12xy\) on \(0\le y\le x\le2\). 'Used less than half' means \(Y\lt\tfrac X2\):
$$\int_0^2\int_0^{x/2}\tfrac12xy\,dy\,dx=\int_0^2\frac{x^3}{16}dx=\frac{16}{64}=0.25.$$"""),
  ('a curved boundary', r"""\(f=2(x+y-3xy^2)\) on the unit square. \(\Pr(Y\lt\tfrac X2)\):
$$2\int_0^1\int_0^{x/2}(x+y-3xy^2)\,dy\,dx=2\int_0^1\Big(\frac{x^2}{2}+\frac{x^2}{8}-\frac{x^4}{8}\Big)dx=2\Big(\frac16+\frac1{24}-\frac1{40}\Big)=\frac{11}{30}\approx0.37.$$""")],
 formula=r"""$$\Pr(\text{event})=\iint_{\{(x,y)\,:\,\text{condition}\}\cap\,\text{support}}f_{XY}(x,y)\,dx\,dy$$""",
 symbols=[(r"condition", r"the story written as an inequality, e.g. \(x-y\lt5\)"), (r"support", r"where the density is positive")],
 checks=dict(
  big=dict(q=r"'The bakery cannot use more dough than it prepared' tells you", o=[r"the support is \(0\le y\le x\)", r"\(X\) and \(Y\) are independent", r"the density is uniform", r"\(Y\gt X\)"], a=0, e=r"It is a support constraint: \(Y\le X\)."),
  tiny=dict(t='num', q=r"Riya again: find \(\Pr(X+Y\lt25)\).", a=12.5/150, tol=0.002, e=r"Triangle \((0,20),(5,20),(0,25)\) with area 12.5, so \(\tfrac{12.5}{150}\approx0.083\)."),
  L1=dict(t='num', q=r"Milk example: \(\Pr(X-Y\lt2)\)?", a=(50-0.5*8*8)/50, tol=0.002, e=r"The complement triangle has legs 8: area 32. So \(\tfrac{50-32}{50}=0.36\)."),
  L2=dict(t='num', q=r"Dough example: \(\Pr(Y\lt\tfrac X4)\)?", a=1/16, tol=0.002, e=r"\(\int_0^2\tfrac12x\cdot\tfrac{(x/4)^2}{2}dx=\int_0^2\tfrac{x^3}{64}dx=\tfrac{1}{16}\)."),
  L3=dict(q=r"For \(Y\lt\tfrac X2\) in the unit square, the inner limits are", o=[r"\(y\) from 0 to \(\tfrac x2\), for \(x\) from 0 to 1", r"\(y\) from \(\tfrac x2\) to 1", r"\(x\) from 0 to \(\tfrac y2\)", r"\(y\) from 0 to \(2x\)"], a=0, e=r"For each \(x\), \(y\) runs from 0 up to the line \(y=\tfrac x2\)."),
  formula=dict(q=r"'At least 5 litres left' is the event", o=[r"\(X-Y\ge5\)", r"\(Y\ge5\)", r"\(X\ge5\)", r"\(X+Y\ge5\)"], a=0, e=r"What is left is start minus sold, \(X-Y\).")),
 traps=[r"Mixing up 'sold' and 'left': left \(=X-Y\).", r"Forgetting the support when shading (for example \(x+y\lt30\) also needs \(y\ge20\)).", r"Using area ratios for a non-uniform density."],
 summary=[r"Name the variables, write the inequality.", r"Draw the support and shade the event inside it.", r"Area ratio if uniform; otherwise integrate."],
 trick=r"**'Name, Inequality, Draw, Integrate'** (NIDI).",
 practice=dict(q=r"\(X\) is the departure time, \(\operatorname{U}(0,20)\) minutes after 8:00, and \(Y\) is the travel time, \(\operatorname{U}(10,20)\), independent. Find \(\Pr(\text{arrive before 8:25})\).", sol=r"""The event is \(X+Y\lt25\). The support is \(20\times10\) (area 200). For each \(y\in[10,20]\), \(x\) runs from 0 to \(25-y\) (which stays below 20), so the area is
$$\int_{10}^{20}(25-y)\,dy=\Big[25y-\frac{y^2}{2}\Big]_{10}^{20}=300-200=100.$$
So \(\Pr=\tfrac{100}{200}=0.5\).""")),
]

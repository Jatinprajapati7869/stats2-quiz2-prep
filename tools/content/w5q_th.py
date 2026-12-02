TH_MIX = r"""When a discrete label \(X\) picks which density \(Y\) follows, the overall density of \(Y\) is the **weighted sum** of the group densities:
$$f_Y(y)=\sum_{x}p_X(x)\,f_{Y\mid X=x}(y).$$
To go backwards (from an observed \(y\) to the label) use Bayes:
$$\Pr(X=x\mid Y=y)=f_{X\mid Y=y}(x)=\frac{p_X(x)\,f_{Y\mid X=x}(y)}{f_Y(y)}.$$
Remember the densities: \(\operatorname{Exp}(\lambda)\) is \(\lambda e^{-\lambda y}\) and \(\operatorname{Normal}(\mu,\sigma^2)\) is \(\tfrac{1}{\sqrt{2\pi}\sigma}e^{-(y-\mu)^2/(2\sigma^2)}\)."""
TH_JOINT = r"""A joint density \(f_{XY}(x,y)\ge0\) must have total volume 1: \(\iint f_{XY}\,dx\,dy=1\). Probabilities are volumes over regions: \(\Pr((X,Y)\in A)=\iint_A f_{XY}\,dx\,dy\). For a uniform density on a region \(D\), the probability is simply \(\tfrac{\text{area}(A\cap D)}{\text{area}(D)}\)."""
TH_MARG = r"""Marginal density: integrate the other variable out over its range **for that fixed value**:
$$f_X(x)=\int f_{XY}(x,y)\,dy,\qquad f_Y(y)=\int f_{XY}(x,y)\,dx.$$
Independence means \(f_{XY}(x,y)=f_X(x)f_Y(y)\) for all \(x,y\). A non-rectangular support (such as \(0\le y\le x\)) already rules independence out."""
TH_COND = r"""Conditional density: fix the given value, then rescale the slice so it integrates to 1:
$$f_{X\mid Y=y}(x)=\frac{f_{XY}(x,y)}{f_Y(y)}.$$
Probabilities given \(Y=y\) are areas under this one-dimensional density."""

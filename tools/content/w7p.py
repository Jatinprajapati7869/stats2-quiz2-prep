from qh import *
from scipy.stats import norm
S, L, P, W = 'w7-sample', 'w7-lincomb', 'w7-prop', 'w7-wlln'
R = sp.Rational
def svar(d):
    """Sample variance with n-1."""
    m = sum(map(R, d)) / len(d); return sum((R(v) - m) ** 2 for v in d) / (len(d) - 1)
def nmin(s2, d, c, strict=False):
    """Smallest integer n with 1 - s2/(n d^2) >= c (or > c if strict)."""
    b = R(s2) / (R(d) ** 2 * (1 - R(c)))
    return int(b) + 1 if (strict and b == int(b)) else int(sp.ceiling(b))
V_EXP = sp.exp(-1) * (1 - sp.exp(-1)) / 100
V_UPD = R(100, 200) * R(100, 200) / 200
def cheb(s2, n, d): return 1 - R(s2) / (n * R(d) ** 2)
PRACTICE = [
# ---- samples, sample mean, sample variance ----
num(S, 1, r"Population mean 40 and standard deviation 8. Samples of size 64. Find \(\operatorname{Var}(\overline{X})\).", R(64, 64), r"\(\tfrac{8^2}{64}={A}\)."),
num(S, 1, r"Samples \(3,5,7,9\). Find the sample mean.", sum(R(v) for v in [3, 5, 7, 9]) / 4, r"\(\tfrac{24}{4}={A}\)."),
num(S, 2, r"Samples \(3,5,7,9\). Find the sample variance \(s^2\) (divide by \(n-1\), 4 decimals).", svar([3, 5, 7, 9]), r"Mean 6. Squared deviations \(9,1,1,9\), total 20. \(\tfrac{20}{3}\approx{A}\).", tol=0.001),
num(S, 1, r"The standard deviation of \(\overline{X}\) is 1.5 with \(n=16\). Find the population standard deviation.", R(3, 2) * 4, r"\(\sigma=1.5\sqrt{16}={A}\)."),
num(S, 2, r"Sample \(2,0,1,2,2,1,0,2\). Find \(p(2)\) in the empirical distribution.", R([2, 0, 1, 2, 2, 1, 0, 2].count(2), 8), r"Four 2s out of 8: \({A}\)."),
num(S, 2, r"iid samples with variance 6, \(n=12\). \(T=\tfrac1n\sum(X_i-\overline{X})^2\). Find \(\mathbb{E}[T]\).", R(11, 12) * 6, r"\(\tfrac{n-1}{n}\sigma^2=\tfrac{11}{12}\cdot6={A}\)."),
msq(S, 2, r"\(X_1,\dots,X_n\) iid with mean \(\mu\) and variance \(\sigma^2\). Select all true statements.", [r"\(\mathbb{E}[\overline{X}]=\mu\)", r"\(\operatorname{Var}(\overline{X})=\tfrac{\sigma}{n}\)", r"\(\mathbb{E}[S^2]=\sigma^2\) when \(S^2\) divides by \(n-1\)", r"\(\overline{X}\) is a constant"], [0, 2],
    r"[[B]] should be \(\tfrac{\sigma^2}{n}\). [[D]] is false: \(\overline{X}\) changes from sample to sample."),
num(S, 3, r"A population has \(\mathbb{E}[X^2]=29\) and \(\mathbb{E}[X]=5\). Samples of size 8. Find \(\mathbb{E}[\overline{X}^2]\).", R(29 - 25, 8) + 25, r"\(\sigma^2=29-25=4\). \(\mathbb{E}[\overline{X}^2]=\operatorname{Var}(\overline{X})+\mu^2=\tfrac48+25={A}\)."),
# ---- linear combinations ----
num(L, 1, r"\(X,Y\) independent with \(\operatorname{Var}(X)=4\), \(\operatorname{Var}(Y)=9\). Find \(\operatorname{Var}(X-2Y)\).", 4 + 4 * 9, r"\(4+(-2)^2\cdot9={A}\)."),
num(L, 1, r"\(\mathbb{E}[X]=3\), \(\mathbb{E}[Y]=-1\). Find \(\mathbb{E}[2X-5Y+4]\).", 2 * 3 - 5 * (-1) + 4, r"\(6+5+4={A}\)."),
num(L, 2, r"Three independent dice are rolled. Find the variance of the total (4 decimals).", 3 * (R(91, 6) - R(7, 2) ** 2), r"One die: \(\tfrac{91}{6}-3.5^2=\tfrac{35}{12}\). Three dice: \(\tfrac{35}{4}={A}\).", tol=0.001),
mcq(L, 2, r"iid \(X_1,X_2,X_3\) with variance \(\sigma^2\). Which weighted average has the largest variance?", [r"\(0.6X_1+0.2X_2+0.2X_3\)", r"\(\tfrac13(X_1+X_2+X_3)\)", r"\(0.4X_1+0.3X_2+0.3X_3\)", r"\(0.5X_1+0.25X_2+0.25X_3\)"], 0,
    r"\(\sum a_i^2\): \(0.44\), \(0.333\), \(0.34\), \(0.375\). The most unequal weights give the largest variance.", check=lambda: R(44, 100) > max(R(1, 3), R(34, 100), R(375, 1000))),
num(L, 2, r"Exam score \(=0.4X+0.6Y\), uncorrelated, \(\operatorname{Var}(X)=25\), \(\operatorname{Var}(Y)=16\). Find the variance.", R(16, 100) * 25 + R(36, 100) * 16, r"\(0.16\cdot25+0.36\cdot16=4+5.76={A}\)."),
num(L, 2, r"\(X_1,\dots,X_4\) iid \(\operatorname{Normal}(3,4)\). Find \(\Pr(X_1+X_2+X_3+X_4\gt16)\) (4 decimals).", 1 - norm.cdf((16 - 12) / 4), r"The sum is \(\operatorname{Normal}(12,16)\). \(\Pr(Z\gt1)={A}\).", tol=0.001),
num(L, 3, r"\(X\sim\operatorname{Normal}(10,9)\), \(Y\sim\operatorname{Normal}(8,16)\), independent. Find \(\Pr(X\gt Y)\) (4 decimals).", 1 - norm.cdf((0 - 2) / 5), r"\(X-Y\sim\operatorname{Normal}(2,25)\). \(\Pr(X-Y\gt0)=\Pr(Z\gt-0.4)={A}\).", tol=0.001),
num(L, 3, r"\(X_i\sim\operatorname{Normal}(0,\tfrac{1}{i})\) independent, \(i=1,\dots,6\). Find \(\operatorname{Var}\big(\sum_{i=1}^6iX_i\big)\).", sum(R(i * i, i) for i in range(1, 7)), r"\(\sum i^2\cdot\tfrac1i=\sum i=21\). So \({A}\)."),
msq(L, 2, r"\(X,Y\) independent, each with variance 2. Select all true statements.", [r"\(\operatorname{Var}(X+Y)=4\)", r"\(\operatorname{Var}(X-Y)=0\)", r"\(\operatorname{Var}(3X)=18\)", r"\(\operatorname{Var}(X+Y)=\operatorname{Var}(X-Y)\)"], [0, 2, 3],
    r"Variances add for both \(X+Y\) and \(X-Y\) (so [[B]] is false). \(\operatorname{Var}(3X)=9\cdot2=18\)."),
# ---- sample proportion ----
num(P, 1, r"\(p=0.3\), \(n=50\). Find \(\operatorname{Var}(S(A))\) (4 decimals).", R(3, 10) * R(7, 10) / 50, r"\(\tfrac{0.21}{50}={A}\).", tol=0.00005),
num(P, 1, r"Samples \(1.2,\ -0.4,\ 2.5,\ 0.8,\ -1.1,\ 3.0\). Find \(S(X\gt1)\) (4 decimals).", R(3, 6), r"\(1.2,2.5,3.0\): \(\tfrac36={A}\)."),
num(P, 2, r"A poll of 400 voters, true support \(p=0.5\). Find the standard deviation of the sample proportion.", sp.sqrt(R(1, 4) / 400), r"\(\sqrt{\tfrac{0.25}{400}}={A}\)."),
num(P, 2, r"\(p\approx0.3\). Smallest \(n\) so that the standard deviation of \(S(A)\) is at most 0.03?", sp.ceiling(R(21, 100) / R(9, 10000)), r"\(n\ge\tfrac{0.21}{0.0009}=233.3\), round up: \({A}\)."),
num(P, 2, r"\(X\sim\operatorname{Exp}(1)\), \(A=\{X\gt1\}\), \(n=100\). Find \(\operatorname{Var}(S(A))\) (5 decimals).", V_EXP, r"\(p=e^{-1}\approx0.3679\). \(\tfrac{p(1-p)}{100}\approx" + fmt(V_EXP, 6) + r"\).", tol=0.00002, ans_tex=fmt(V_EXP, 6)),
mcq(P, 2, r"For which \(p\) is \(\operatorname{Var}(S(A))\) largest (fixed \(n\))?", [r"\(p=0.5\)", r"\(p=0.9\)", r"\(p=0.1\)", r"\(p=1\)"], 0, r"\(p(1-p)\) peaks at \(\tfrac14\) when \(p=\tfrac12\).", check=lambda: max([R(1, 2), R(9, 10), R(1, 10), 1], key=lambda q: q * (1 - q)) == R(1, 2)),
num(P, 3, r"150 people surveyed, 90 say yes. 50 more join and 10 of them say yes. Find the new variance of the sample proportion, using the new proportion as \(p\) (6 decimals).", V_UPD, r"New proportion \(\tfrac{100}{200}=0.5\). Variance \(\tfrac{0.25}{200}=" + fmt(V_UPD, 6) + r"\).", tol=0.000005, ans_tex=fmt(V_UPD, 6)),
msq(P, 2, r"A product is defective with probability 0.1. 50 products are tested and \(S\) is the proportion defective. Select all true statements.", [r"\(\mathbb{E}[S]=0.1\)", r"\(\operatorname{Var}(S)=0.0018\)", r"\(\mathbb{E}[S]=5\)", r"\(\operatorname{Var}(S)=0.09\)"], [0, 1],
    r"\(\operatorname{Var}(S)=\tfrac{0.09}{50}=0.0018\). [[C]] is the expected count; [[D]] forgets \(n\).", check=lambda: R(9, 100) / 50 == R(18, 10000)),
# ---- WLLN / Chebyshev for the sample mean ----
num(W, 1, r"\(\sigma^2=25\), \(n=100\), \(\delta=1\). Upper bound on \(\Pr(\lvert\overline{X}-\mu\rvert\ge1)\).", R(25, 100), r"\(\tfrac{25}{100}={A}\)."),
num(W, 1, r"\(\sigma=2\), \(n=50\), \(\delta=0.5\). Lower bound on \(\Pr(\lvert\overline{X}-\mu\rvert\lt0.5)\).", cheb(4, 50, R(1, 2)), r"\(1-\tfrac{4}{50\cdot0.25}={A}\)."),
num(W, 2, r"Samples from Uniform\([0,10]\), \(n=60\). Lower bound on \(\Pr(3\lt\overline{X}\lt7)\) (4 decimals).", cheb(R(100, 12), 60, 2), r"\(\mu=5\), \(\sigma^2=\tfrac{100}{12}\), \(\delta=2\). \(1-\tfrac{100/12}{240}\approx{A}\).", tol=0.0005),
num(W, 2, r"\(\sigma^2=12\), \(\delta=0.5\). Minimum \(n\) so that \(\Pr(\lvert\overline{X}-\mu\rvert\lt0.5)\ge0.95\).", nmin(12, R(1, 2), R(95, 100)), r"\(n\ge\tfrac{12}{0.25\cdot0.05}=960\). So \({A}\)."),
num(W, 2, r"Bernoulli\((0.2)\) samples. Minimum \(n\) so that the sample mean is within 0.05 of 0.2 with probability at least 0.9.", nmin(R(16, 100), R(5, 100), R(9, 10)), r"\(\sigma^2=0.16\). \(n\ge\tfrac{0.16}{0.0025\cdot0.1}=640\). So \({A}\)."),
num(W, 3, r"\(\sigma^2=8\), \(\delta=1\). Minimum \(n\) with \(\Pr(\lvert\overline{X}-\mu\rvert\lt1)\) <b>more than</b> 0.9 (strict).", nmin(8, 1, R(9, 10), strict=True), r"\(\tfrac8n\lt0.1\iff n\gt80\). Strict, so the next integer: \({A}\)."),
num(W, 3, r"\(\operatorname{Exp}(2)\) samples, \(n=40\). Lower bound on \(\Pr(0.3\lt\overline{X}\lt0.7)\) (4 decimals).", cheb(R(1, 4), 40, R(1, 5)), r"\(\mu=0.5\), \(\sigma^2=0.25\), \(\delta=0.2\). \(1-\tfrac{0.25}{40\cdot0.04}={A}\).", tol=0.0005),
num(W, 3, r"\(X\) takes values \(1,2,3\) with probabilities \(0.25,0.5,0.25\). Minimum \(n\) so that \(\Pr(\lvert\overline{X}-2\rvert\lt0.1)\ge0.95\).", nmin(R(1, 2), R(1, 10), R(95, 100)), r"\(\sigma^2=\tfrac14+0+\tfrac14=0.5\). \(n\ge\tfrac{0.5}{0.01\cdot0.05}=1000\). So \({A}\)."),
mcq(W, 2, r"Keeping the target probability fixed, you halve \(\delta\). The Chebyshev minimum \(n\)", [r"is multiplied by 4", r"doubles", r"halves", r"stays the same"], 0, r"\(n\propto\tfrac{1}{\delta^2}\): halving \(\delta\) multiplies \(n\) by 4.", check=lambda: nmin(4, R(1, 4), R(9, 10)) == 4 * nmin(4, R(1, 2), R(9, 10))),
msq(W, 2, r"\(X_i\) iid with \(\mu=10\), \(\sigma^2=4\), \(n=25\). Select all statements that follow from Chebyshev.", [r"\(\Pr(\lvert\overline{X}-10\rvert\ge1)\le0.16\)", r"\(\Pr(\lvert\overline{X}-10\rvert\lt1)\ge0.84\)", r"\(\Pr(\lvert\overline{X}-10\rvert\ge1)=0.16\)", r"\(\Pr(\lvert\overline{X}-10\rvert\lt1)\le0.84\)"], [0, 1],
    r"\(\tfrac{4}{25}=0.16\). Chebyshev gives an upper bound on the miss and a lower bound on the hit, never an exact value.", check=lambda: R(4, 25) == R(16, 100)),
]

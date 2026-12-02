from qh import *
import scipy.stats as st
import math
CD_, UE_, NM_ = 'w4-cdf', 'w4-unexp', 'w4-normal'
_t = sp.symbols('t', real=True)
Phi = st.norm.cdf
PRACTICE = [
num(CD_, 1, r"\(f_X(x)=kx\) on \(0\le x\le3\), 0 elsewhere. Find \(k\) (3 decimals).", 1 / I(x, (x, 0, 3)), r"\(\int_0^3x\,dx=\tfrac92\), so \(k=\tfrac29\approx{A}\).", tol=0.001),
num(CD_, 1, r"\(F_X(x)=\tfrac{x^2}{9}\) on \([0,3]\) (0 before, 1 after). Find \(\Pr(1\lt X\le2)\) (3 decimals).", sp.Rational(4, 9) - sp.Rational(1, 9), r"\(F(2)-F(1)=\tfrac49-\tfrac19=\tfrac13\approx{A}\).", tol=0.001),
num(CD_, 2, r"\(f_X(x)=6x(1-x)\) on \([0,1]\). Find \(\Pr(X\lt\tfrac14)\) (4 decimals).", I(6 * x * (1 - x), (x, 0, sp.Rational(1, 4))), r"\(\int_0^{1/4}(6x-6x^2)dx=3\cdot\tfrac1{16}-2\cdot\tfrac1{64}=\tfrac{5}{32}={A}\).", tol=0.0006),
num(CD_, 2, r"\(F(x)=0\) for \(x\lt0\), \(0.5+0.1x\) for \(0\le x\le5\), 1 for \(x\gt5\). Find \(\Pr(X=0)\).", 0.5, r"The CDF jumps from 0 to 0.5 at \(x=0\): \(\Pr(X=0)={A}\)."),
num(CD_, 2, r"Same CDF as the previous question. Find \(\Pr(1\lt X\le3)\).", 0.5 + 0.3 - (0.5 + 0.1), r"\(F(3)-F(1)=0.8-0.6={A}\)."),
msq(CD_, 2, r"Which are properties of every CDF \(F_X\)?", [r"Non-decreasing", r"\(F_X(x)\to1\) as \(x\to\infty\)", r"\(F_X(x)\) can exceed 1", r"For a continuous \(X\) it has no jumps"], [0, 1, 3], r"A CDF is a probability, so it stays in \([0,1]\)."),
num(CD_, 3, r"\(f_X(x)=2(1-x)\) on \([0,1]\). Find the 90th percentile (4 decimals).", 1 - math.sqrt(0.1), r"\(F(x)=1-(1-x)^2\). \(1-(1-p)^2=0.9\Rightarrow p=1-\sqrt{0.1}={A}\).", tol=0.0006),
num(CD_, 3, r"\(f_X(x)=2x\) on \([0,1]\). Find \(\Pr(X\lt0.6\mid X\gt0.2)\) (3 decimals).", (0.36 - 0.04) / (1 - 0.04), r"\(F(x)=x^2\). \(\tfrac{0.36-0.04}{1-0.04}={A}\).", tol=0.002),
num(UE_, 1, r"\(X\sim\operatorname{Uniform}[-10,10]\). Find \(\Pr(-3\le X\le2)\).", 5 / 20, r"Length \(5\) out of \(20\): \({A}\)."),
num(UE_, 1, r"\(X\sim\operatorname{Exp}(0.5)\) (rate 0.5). Find \(\Pr(X\gt3)\) (4 decimals).", math.exp(-1.5), r"\(e^{-0.5\cdot3}=e^{-1.5}\approx{A}\).", tol=0.0006),
num(UE_, 2, r"A waiting time is exponential with mean 8 minutes. Find \(\Pr(X\gt12\mid X\gt4)\) (4 decimals).", math.exp(-1), r"Memoryless: it equals \(\Pr(X\gt8)=e^{-8/8}=e^{-1}\approx{A}\).", tol=0.0006),
num(UE_, 2, r"\(X\sim\operatorname{Uniform}[-10,10]\). Find \(\Pr(X\gt7\mid X\gt3)\) (3 decimals).", 3 / 7, r"Given \(X\gt3\), the range is \([3,10]\) with length 7, and the favourable part \([7,10]\) has length 3: \(\tfrac37\approx{A}\).", tol=0.002),
mcq(UE_, 2, r"A lamp lasts on average 4 years, exponentially. Its density is", [r"\(\tfrac14e^{-x/4}\)", r"\(4e^{-4x}\)", r"\(\tfrac14e^{-4x}\)", r"\(4e^{-x/4}\)"], 0, r"Mean 4 gives rate \(\lambda=\tfrac14\), and the density is \(\lambda e^{-\lambda x}\).", check=lambda: True),
msq(UE_, 2, r"Select all true statements.", [r"\(\operatorname{Exp}(\lambda)\) has mean \(\tfrac1\lambda\)", r"\(\operatorname{Uniform}[a,b]\) has density \(\tfrac1{b-a}\) on \([a,b]\)", r"The exponential distribution is memoryless", r"\(\Pr(X\gt x)=1-e^{-\lambda x}\) for an exponential"], [0, 1, 2], r"The tail is \(e^{-\lambda x}\). The expression \(1-e^{-\lambda x}\) is the CDF."),
num(UE_, 3, r"A waiting time is exponential with mean 20 minutes. Find its median in minutes (2 decimals).", 20 * math.log(2), r"\(1-e^{-x/20}=\tfrac12\Rightarrow x=20\ln2\approx{A}\).", tol=0.02),
num(UE_, 3, r"Two components fail independently, each with an \(\operatorname{Exp}(0.1)\) lifetime. Find the probability both last more than 10 hours (4 decimals).", math.exp(-1)**2, r"Each survives with probability \(e^{-1}\); independence gives \(e^{-2}\approx{A}\).", tol=0.0006),
num(NM_, 1, r"\(X\sim\operatorname{Normal}(50,25)\). Find \(\Pr(X\le60)\) (4 decimals).", Phi(2), r"\(\sigma=5\). \(z=\tfrac{60-50}{5}=2\), \(\Phi(2)\approx{A}\).", tol=0.0006),
num(NM_, 2, r"\(X\sim\operatorname{Normal}(100,16)\). Find \(\Pr(96\lt X\lt108)\) (4 decimals).", Phi(2) - Phi(-1), r"\(\sigma=4\): \(z\) from \(-1\) to \(2\). \(\Phi(2)-\Phi(-1)\approx{A}\).", tol=0.0006),
num(NM_, 2, r"\(X\sim\operatorname{Normal}(70,100)\). Find the 90th percentile (2 decimals).", 70 + 10 * st.norm.ppf(0.9), r"\(\sigma=10\), \(z_{0.9}=1.2816\). \(70+12.816\approx{A}\).", tol=0.02),
mcq(NM_, 2, r"\(X\sim\operatorname{Normal}(20,9)\). \(\Pr(X\gt23)\) is approximately", [r"\(0.1587\)", r"\(0.8413\)", r"\(0.0228\)", r"\(0.5\)"], 0, r"\(\sigma=3\), \(z=1\), tail \(=1-0.8413=0.1587\).", check=lambda: abs(1 - Phi(1) - 0.1587) < 1e-3),
num(NM_, 3, r"\(X\sim\operatorname{Normal}(10,4)\) and \(Y=3X-5\). Find \(\Pr(Y\gt30)\) (4 decimals).", 1 - Phi(5 / 6), r"\(Y\sim\operatorname{Normal}(25,36)\). \(z=\tfrac{30-25}{6}=\tfrac56\). \(1-\Phi(0.8333)\approx{A}\).", tol=0.0006),
msq(NM_, 2, r"Select all true statements for \(X\sim\operatorname{Normal}(\mu,\sigma^2)\).", [r"\(\Pr(X\le\mu)=\tfrac12\)", r"\(\Phi(-z)=1-\Phi(z)\)", r"\(\sigma^2\) is the standard deviation", r"About 68% of the probability lies within one standard deviation of \(\mu\)"], [0, 1, 3], r"\(\sigma^2\) is the **variance**; \(\sigma\) is the standard deviation."),
num(NM_, 3, r"A normal variable has \(\Pr(X\lt40)=0.15866\) and \(\Pr(X\lt60)=0.84134\). Find \(\sigma\).", 10, r"The values are \(\Phi(-1)\) and \(\Phi(1)\), so \(40=\mu-\sigma\) and \(60=\mu+\sigma\). Then \(\sigma=\tfrac{60-40}2={A}\)."),
]

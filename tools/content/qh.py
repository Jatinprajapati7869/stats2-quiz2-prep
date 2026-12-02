"""Helpers for authoring practice questions. Numeric answers are COMPUTED here (sympy/scipy), never typed by hand."""
import sympy as sp
from fractions import Fraction
x, y, z, t, u, k = sp.symbols('x y z t u k', real=True)
def fmt(v, dp=4):
    v = float(v); s = f'{v:.{dp}f}'.rstrip('0').rstrip('.')
    return s if s not in ('-0', '') else '0'
def num(sub, d, q, a, e, tol=None, hint=None, ans_tex=None):
    """Numeric-entry question. a is a computed value; {A} in e/ans_tex is replaced by its rounded value."""
    a = float(a); A = fmt(a)
    return dict(t='num', sub=sub, d=d, q=q, a=round(a, 6), tol=tol, e=e.replace('{A}', A), hint=hint, ans_tex=(ans_tex or A).replace('{A}', A))
def mcq(sub, d, q, o, a, e, hint=None, check=None):
    """Single-answer MCQ. a = index of the right option in o (as written). check(): optional assertion run at build time."""
    if check is not None: assert check(), ('check failed', q[:60])
    return dict(t='mcq', sub=sub, d=d, q=q, o=o, a=a, e=e, hint=hint)
def msq(sub, d, q, o, a, e, hint=None, check=None):
    if check is not None: assert check(), ('check failed', q[:60])
    return dict(t='msq', sub=sub, d=d, q=q, o=o, a=list(a), e=e, hint=hint)
def close(a, b, eps=1e-9): return abs(float(a) - float(b)) < eps
def I(f, *lims): return sp.integrate(f, *lims)

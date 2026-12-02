"""Table helpers shared by week 1 and week 2 content. Every probability is a Fraction computed in code."""
from fractions import Fraction as F
import itertools, math
def tx(v):
    """TeX for a Fraction / int."""
    v = F(v)
    if v.denominator == 1: return str(v.numerator)
    s = '-' if v < 0 else ''
    return s + r'\tfrac{%d}{%d}' % (abs(v.numerator), v.denominator)
def dec(v, dp=4):
    s = f'{float(v):.{dp}f}'.rstrip('0').rstrip('.')
    return s if s not in ('', '-0') else '0'
def tab(d, xs, ys, xn='X', yn='Y', margins=False, dp=None):
    """Joint table with X across the top and Y down the side (course layout). d: {(x,y): value}. Returns TeX (no delimiters)."""
    def cell(v):
        if isinstance(v, str): return v
        return tx(v) if dp is None else dec(v, dp)
    cols = 'c|' + 'c' * len(xs) + ('|c' if margins else '')
    head = r'\begin{array}{%s} %s & %s%s \\ \hline ' % (cols, r'\scriptstyle ' + yn + r'\,\backslash\,' + xn, ' & '.join(str(x) for x in xs), (r' & f_{%s}' % yn) if margins else '')
    rows = []
    for y in ys:
        r = ' & '.join(cell(d.get((x, y), 0)) for x in xs)
        if margins: r += ' & ' + cell(sum(d.get((x, y), 0) for x in xs))
        rows.append(f'{y} & {r}')
    body = r' \\ '.join(rows)
    if margins:
        body += r' \\ \hline f_{%s} & ' % xn + ' & '.join(cell(sum(d.get((x, y), 0) for y in ys)) for x in xs) + ' & ' + cell(sum(d.values()))
    return head + body + r' \end{array}'
def D(s): return r'$$' + s + r'$$'
def I_(s): return r'\(' + s + r'\)'
def total(d): return sum(d.values())
def marg_x(d, x): return sum(v for (a, b), v in d.items() if a == x)
def marg_y(d, y): return sum(v for (a, b), v in d.items() if b == y)
def comb(n, k): return math.comb(n, k)

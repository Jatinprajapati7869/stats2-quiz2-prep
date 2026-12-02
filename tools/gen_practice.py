"""Collects the new practice questions from each week file and builds the two mock papers."""
import importlib
def bank():
    out = []
    for n in range(1, 9):
        try: m = importlib.import_module(f'w{n}')
        except ModuleNotFoundError: continue
        for i, q in enumerate(getattr(m, 'PRACTICE', []), 1):
            q = {k: v for k, v in q.items() if v is not None}; q['w'] = n; q['id'] = f'p{n}-{i:02d}'
            out.append(q)
    return out
def mocks(bank):
    """Two disjoint papers, 20 questions each: 14 from weeks 5-8 (70%) and 6 from weeks 1-4 (30%), mixed difficulty."""
    per = {5: 4, 6: 4, 7: 3, 8: 3, 1: 1, 2: 2, 3: 2, 4: 1}
    papers = [[], []]
    for w, c in per.items():
        pool = [q for q in bank if q['w'] == w]
        pool.sort(key=lambda q: (-(q['d'] >= 2), q['id']))  # prefer exam-level questions
        hard = [q for q in pool if q['d'] >= 2] + [q for q in pool if q['d'] < 2]
        for j in range(2):
            papers[j] += [q['id'] for q in hard[j::2][:c]]
    return [dict(id=i + 1, title=f'Mock Quiz 2: Paper {i + 1}', mins=60, items=p) for i, p in enumerate(papers)]

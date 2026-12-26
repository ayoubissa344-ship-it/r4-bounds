"""CNF encoding of 'there is a good colouring of {k..N}'.
Variable = one pair; true means red. Each potential bad set gives one clause."""
from itertools import combinations
from .core import pairs


def encode(k, N):
    var = {p: i + 1 for i, p in enumerate(pairs(k, N))}
    clauses = []
    for a in range(k, N + 1):
        size = max(3, a)
        for rest in combinations(range(a + 1, N + 1), size - 1):
            lits = [var[e] for e in combinations((a, *rest), 2)]
            clauses.append([-x for x in lits])                 # not all red
            clauses.append(lits)                               # not all green
    return var, clauses


def to_dimacs(var, clauses):
    head = f"p cnf {len(var)} {len(clauses)}\n"
    return head + "".join(" ".join(map(str, c)) + " 0\n" for c in clauses)


def solve(clauses):
    """Small complete DPLL with unit propagation, for cross-checks on tiny cases."""
    def assign(cls, lit):
        out = []
        for c in cls:
            if lit in c:
                continue
            if -lit in c:
                c = [x for x in c if x != -lit]
                if not c:
                    return None
            out.append(c)
        return out

    def rec(cls, model):
        while True:
            unit = next((c[0] for c in cls if len(c) == 1), None)
            if unit is None:
                break
            cls, model = assign(cls, unit), model + [unit]
            if cls is None:
                return None
        if not cls:
            return model
        short = min(cls, key=len)
        for lit in (short[0], -short[0]):
            nxt = assign(cls, lit)
            if nxt is not None:
                res = rec(nxt, model + [lit])
                if res is not None:
                    return res
        return None

    return rec(clauses, [])

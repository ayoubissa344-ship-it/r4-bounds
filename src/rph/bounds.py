"""Arithmetic of the case analysis for R(4) <= 461 (the logic is in the paper)."""
from math import floor, log


def shearer(t):
    """Largest order of a triangle-free graph with independence number <= t."""
    return floor(t * (t - 1) ** 2 / (t * log(t) - t + 1))


def case_analysis():
    a1 = 8                                                     # R(3,4) - 1
    b1 = shearer(12)                                           # case I
    c1 = 4 + 3 + a1 + b1
    c2 = 4 + 3 + a1 + b1 + (c1 - 1)
    case_i = 3 + 3 + a1 + b1 + (c1 - 1) + (c2 - 1)
    cap = sum(c - 2 for c in (5, 12, 13, 14))                  # capacity lemma
    case_iia = 3 + 3 + a1 + 13 + shearer(24) + cap
    b2 = 4 + 3 + a1 + 10 + shearer(22)                         # case II(b)
    case_iib = 3 + 3 + a1 + 10 + shearer(22) + (b2 - 1)
    return {"I": case_i, "II(a)": case_iia, "II(b)": case_iib, "capacity": cap,
            "upper_bound": max(case_i, case_iia, case_iib) + 1}

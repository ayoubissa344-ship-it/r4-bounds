"""Colourings of pairs of {k..N}: I/O and exhaustive goodness check.
Colour 0 = green, 1 = red. A set H is *bad* if homogeneous and |H| >= max(3, min H)."""
import math
from itertools import combinations


def pairs(k, N):
    return list(combinations(range(k, N + 1), 2))


def load(path, k=4):
    with open(path) as fh:
        bits = fh.read().strip()
    if set(bits) - {"0", "1"}:
        raise ValueError("certificate may contain only 0 and 1")
    n = (math.isqrt(8 * len(bits) + 1) + 1) // 2          # number of vertices
    if n * (n - 1) // 2 != len(bits):
        raise ValueError("length is not a triangular number")
    N = k + n - 1
    return N, dict(zip(pairs(k, N), map(int, bits)))


def adjacency(col, N):
    adj = [[0] * (N + 1), [0] * (N + 1)]
    for (i, j), c in col.items():
        adj[c][i] |= 1 << j
        adj[c][j] |= 1 << i
    return adj


def max_clique(adj, cand, stop=10**9, size=0, best=0):
    """Size of a largest clique inside bitmask `cand` (stops once `stop` is reached)."""
    if size > best:
        best = size
    while cand and best < stop and size + bin(cand).count("1") > best:
        v = (cand & -cand).bit_length() - 1
        cand &= cand - 1
        best = max(best, max_clique(adj, cand & adj[v], stop, size + 1, best))
    return best


def profile(col, k, N):
    """For each minimum a and colour c: size of the largest homogeneous set."""
    adj = adjacency(col, N)
    out = []
    for a in range(k, N + 1):
        above = ~((1 << (a + 1)) - 1)
        out.append((a, *(1 + max_clique(adj[c], adj[c][a] & above) for c in (0, 1))))
    return out


def bad_set_minimum(col, k, N):
    """Return (a, colour) witnessing a bad set, or None if the colouring is good."""
    adj = adjacency(col, N)
    for a in range(k, N + 1):
        above = ~((1 << (a + 1)) - 1)
        for c in (0, 1):
            need = max(3, a) - 1
            if max_clique(adj[c], adj[c][a] & above, stop=need) >= need:
                return a, c
    return None

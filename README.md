# r4-bounds

**45 ≤ R(4) ≤ 278** for the Ramsey–Paris–Harrington number of pairs in two colours.

* Lower bound R(4) ≥ 45: **this repository** (explicit certificate).
* Upper bound R(4) < 279: G. Mills, *JCTA* 38 (1985) 30–37.
* The proof of R(4) ≤ 461 in `paper/` is weaker than Mills' bound and is not claimed as an improvement.

R(k) is the least N such that every 2-colouring of the pairs of {k..N} has a
homogeneous set H with |H| ≥ max(3, min H).

Not to be confused with the classical Ramsey number R(4,4) = 18.

## Quick start

    git clone https://github.com/ayoubissa344-ship-it/r4-bounds.git && cd r4-bounds


    make all          # tests, two verifiers, bound arithmetic, small values
    make reproduce    # rebuild the 43- and 44-certificates byte for byte
    make figures paper

Python ≥ 3.8 and a C++17 compiler suffice for `make all`. Or use Docker:

    docker build -t r4 . && docker run --rm r4

## Layout
| Path | Content |
|---|---|
| `src/rph/` | checker, bound arithmetic, SAT encoding, CLI |
| `cpp/` | second verifier, search, small values |
| `tests/` | unit tests, brute-force and SAT cross-checks |
| `data/certificates/` | good colourings |
| `paper/` | full paper, short note, figures |
| `docs/` | claims, method, format |

## SAT solvers
    PYTHONPATH=src python3 -m rph dimacs 3 13 > r3.cnf
The direct encoding grows very fast; it is meant for small instances. Pushing
R(4) further with SAT needs a lazy (CEGAR) loop, which is not included.

See `docs/CLAIMS.md` for exactly what is and is not machine-checked.

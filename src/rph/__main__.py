import argparse, sys
from . import core, bounds, sat


def main():
    p = argparse.ArgumentParser(prog="rph", description="Ramsey-Paris-Harrington tools")
    s = p.add_subparsers(dest="cmd", required=True)
    v = s.add_parser("verify", help="check certificates"); v.add_argument("files", nargs="+")
    s.add_parser("bounds", help="recompute the upper-bound arithmetic")
    d = s.add_parser("dimacs", help="write CNF for an external SAT solver")
    d.add_argument("k", type=int); d.add_argument("N", type=int)
    q = s.add_parser("decide", help="decide a small instance with the built-in solver")
    q.add_argument("k", type=int); q.add_argument("N", type=int)
    a = p.parse_args()
    if a.cmd == "verify":
        ok = True
        for f in a.files:
            N, col = core.load(f)
            w = core.bad_set_minimum(col, 4, N)
            ok &= w is None
            print(f"{f}: " + (f"GOOD on {{4..{N}}}, so R(4) >= {N+1}" if w is None else f"BAD {w}"))
        sys.exit(0 if ok else 1)
    if a.cmd == "bounds":
        print(bounds.case_analysis())
    elif a.cmd == "dimacs":
        sys.stdout.write(sat.to_dimacs(*sat.encode(a.k, a.N)))
    else:
        model = sat.solve(sat.encode(a.k, a.N)[1])
        print("SAT: good colouring exists" if model is not None else f"UNSAT: R({a.k}) <= {a.N}")


main()

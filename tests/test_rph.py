import pathlib, random, sys, unittest
from itertools import combinations
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from rph import bounds, core, sat

CERTS = ROOT / "data" / "certificates"


class Certificates(unittest.TestCase):
    def test_all_good(self):
        for N in (42, 43, 44):
            M, col = core.load(CERTS / f"good_4_{N}.txt")
            self.assertEqual(M, N)
            self.assertIsNone(core.bad_set_minimum(col, 4, N))

    def test_planted_bad_set_is_found(self):
        N, col = core.load(CERTS / "good_4_44.txt")
        for e in combinations((6, 10, 20, 30, 40, 44), 2):
            col[e] = 1
        self.assertIsNotNone(core.bad_set_minimum(col, 4, N))

    def test_checker_against_brute_force(self):
        rng = random.Random(0)
        for _ in range(300):
            N = rng.randint(6, 11)
            col = {p: rng.randint(0, 1) for p in core.pairs(3, N)}
            brute = any(
                len({col[e] for e in combinations(H, 2)}) == 1
                for a in range(3, N + 1)
                for H in ((a, *r) for r in combinations(range(a + 1, N + 1), max(3, a) - 1)))
            self.assertEqual(core.bad_set_minimum(col, 3, N) is not None, brute)


class Theory(unittest.TestCase):
    def test_shearer(self):
        self.assertEqual([bounds.shearer(t) for t in (12, 22, 24)], [77, 206, 238])

    def test_cases(self):
        r = bounds.case_analysis()
        self.assertEqual((r["I"], r["II(a)"], r["II(b)"], r["upper_bound"]), (364, 301, 460, 461))


class KnownValues(unittest.TestCase):
    """SAT cross-check of the Erdos-Mills values R(1)=6, R(2)=8, R(3)=13."""
    def test_values(self):
        for k, R in ((1, 6), (2, 8), (3, 13)):
            self.assertIsNotNone(sat.solve(sat.encode(k, R - 1)[1]), k)
            self.assertIsNone(sat.solve(sat.encode(k, R)[1]), k)


if __name__ == "__main__":
    unittest.main(verbosity=2)

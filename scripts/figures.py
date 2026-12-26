"""Regenerates the R(4) figures from the certificate and the bound arithmetic."""
import pathlib, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch
ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))
from rph import bounds, core
OUT = ROOT / "paper" / "fig"; OUT.mkdir(exist_ok=True)
G, R, B = "#3f7d5c", "#a23b2a", "#1b3a5b"
plt.rcParams.update({"font.family": "serif", "mathtext.fontset": "cm", "font.size": 9,
                     "axes.spines.top": False, "axes.spines.right": False})

def save(f, n):
    f.tight_layout(); f.savefig(OUT / f"{n}.pdf", metadata={"CreationDate": None}); plt.close(f)

N, col = core.load(ROOT / "data/certificates/good_4_44.txt")
n = N - 3
M = np.full((n, n), np.nan)
for (i, j), c in col.items():
    M[i - 4, j - 4] = M[j - 4, i - 4] = c
f, a = plt.subplots(figsize=(4.8, 4.8))
a.imshow(M, cmap=matplotlib.colors.ListedColormap([G, R]))
t = range(0, n, 4); a.set_xticks(t, [x + 4 for x in t]); a.set_yticks(t, [x + 4 for x in t])
save(f, "certificate")

prof = core.profile(col, 4, N)
x = [p[0] for p in prof]
f, a = plt.subplots(figsize=(6, 3.2))
a.step(x, [v - 1 for v in x], where="mid", color="black", label="largest allowed, $a-1$")
a.plot(x, [p[1] for p in prof], "o-", ms=3, color=G, label="green")
a.plot(x, [p[2] for p in prof], "s-", ms=3, color=R, label="red")
a.set_ylim(0, 14); a.set_xlabel("minimum $a$"); a.set_ylabel("largest homogeneous set"); a.legend(frameon=False)
save(f, "profile")

adj = core.adjacency(col, N)
f, a = plt.subplots(figsize=(6, 2.8))
v = list(range(4, N + 1))
red = [bin(adj[1][i]).count("1") for i in v]
a.bar(v, red, color=R, label="red degree")
a.bar(v, [n - 1 - r for r in red], bottom=red, color=G, label="green degree")
a.set_xlabel("vertex"); a.legend(frameon=False, ncol=2, loc="lower center", bbox_to_anchor=(.5, 1))
save(f, "degrees")

def box(a, x, y, s, c=B, w=2.2):
    a.add_patch(FancyBboxPatch((x - w / 2, y - .32), w, .64, boxstyle="round,pad=.05", fc="white", ec=c))
    a.text(x, y, s, ha="center", va="center", fontsize=8)

def arrow(a, p, q, s="", c="gray"):
    a.annotate("", q, p, arrowprops=dict(arrowstyle="->", color=c))
    a.text((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, s, fontsize=8, ha="center", backgroundcolor="white", color=c if s else "black")

f, a = plt.subplots(figsize=(6, 3.6)); a.axis("off")
box(a, 3, 3.5, "vertex 4")
box(a, 1.5, 2.4, "$A$: green to 4", G); box(a, 4.5, 2.4, "$B$: red to 4", R)
arrow(a, (2.6, 3.15), (1.7, 2.75), "", G); arrow(a, (3.4, 3.15), (4.3, 2.75), "", R)
box(a, .6, 1.1, "$A_1$: red to 5\n$|A_1|\\leq 8$", R, 1.5); box(a, 2.3, 1.1, "$A_2$: green to 5\nred clique", G, 1.5)
box(a, 3.9, 1.1, "$B_1$: green to $b_1$\nno red triangle", G, 1.5); box(a, 5.6, 1.1, "$B_2$: red to $b_1$\ngreen clique", R, 1.5)
for p, q in (((1.3, 2.05), (.7, 1.45)), ((1.7, 2.05), (2.2, 1.45)), ((4.3, 2.05), (3.9, 1.45)), ((4.7, 2.05), (5.5, 1.45))):
    arrow(a, p, q)
a.set_xlim(-.3, 6.5); a.set_ylim(.5, 4); save(f, "decomposition")

r = bounds.case_analysis()
f, a = plt.subplots(figsize=(6, 3)); a.axis("off")
box(a, 3, 3, "$b_1 = \\min B$")
for xx, s, lab in ((.8, f"I: $b_1\\leq14$\n$N\\leq{r['I']}$", ""), (3, "II: $15\\leq b_1\\leq26$", ""), (5.2, "III: $b_1\\geq27$\nimpossible", "")):
    box(a, xx, 1.9, s, B, 1.8); arrow(a, (3, 2.65), (xx, 2.28))
box(a, 1.9, .7, f"II(a): red triangle\n$N\\leq{r['II(a)']}$", G, 2); box(a, 4.3, .7, f"II(b): none\n$N\\leq{r['II(b)']}$", R, 2)
arrow(a, (2.8, 1.55), (2, 1.08)); arrow(a, (3.2, 1.55), (4.2, 1.08))
a.set_xlim(-.2, 6.3); a.set_ylim(.2, 3.5); save(f, "cases")

f, a = plt.subplots(figsize=(6, 2.8))
t = range(3, 27); a.plot(t, [bounds.shearer(i) for i in t], "o-", ms=3, color=B)
for i in (12, 22, 24):
    a.annotate(f"({i}, {bounds.shearer(i)})", (i, bounds.shearer(i)), xytext=(-42, 4), textcoords="offset points")
a.set_xlabel("independence bound $t$"); a.set_ylabel("max vertices $\\lfloor t/f(t)\\rfloor$"); save(f, "shearer")

f, a = plt.subplots(figsize=(6, 2.6))
for y, lo, hi, lab in ((2, None, 687, "1981: Erdős–Mills"), (1, None, 685, "1981: note added in proof"), (0, 45, 278, "1985 (Mills) upper; this work lower")):
    a.plot([lo or 4, hi], [y, y], lw=5, color=B if lo else "gray", solid_capstyle="butt")
    a.text(hi + 8, y, str(hi), va="center")
    if lo: a.text(lo, y + .25, str(lo), ha="center")
    a.text(470, y + .35, lab, ha="right", fontsize=8)
a.set_yticks([]); a.set_xlim(0, 740); a.set_ylim(-.5, 2.8); a.set_xlabel("$R(4)$"); save(f, "history")

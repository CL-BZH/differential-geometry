"""Data of the figures of Chapter 4 (Smooth manifolds).

Writes book/figures/manifolds-partition.dat: a smooth partition of unity
on ]0, 6[ subordinate to the cover by ]-2, 3[, ]0, 5[, ]2, 7[, ]4, 8[,
built as in the proof of the existence theorem: bumps f_i positive
exactly on ]-1, 2[, ]1, 4[, ]3, 6[, ]5, 7[ (so that the support of f_i
lies in the i-th open set), and psi_i = f_i / sum_j f_j.  Columns: x, the
four bumps f_1..f_4, the four functions psi_1..psi_4 and their sum.

Run from the repository root:  python3 tools/manifolds_data.py
"""
import numpy as np


def h(t):
    """exp(-1/t) for t > 0, 0 for t <= 0 (smooth, not analytic)."""
    out = np.zeros_like(t)
    pos = t > 0
    out[pos] = np.exp(-1.0 / t[pos])
    return out


def bump(x, a, b):
    """Smooth function, > 0 exactly on ]a, b[."""
    return h(x - a) * h(b - x)


x = np.linspace(0.0, 6.0, 241)
intervals = [(-1, 2), (1, 4), (3, 6), (5, 7)]
f = np.array([bump(x, a, b) for a, b in intervals])
# scale each bump to maximum 1 on its interval, for the picture
for i, (a, b) in enumerate(intervals):
    m = (a + b) / 2
    f[i] /= bump(np.array([m]), a, b)[0]
s = f.sum(axis=0)
assert np.all(s > 0)
psi = f / s
lines = ["x f1 f2 f3 f4 p1 p2 p3 p4 sum"]
for k in range(len(x)):
    row = [x[k]] + list(f[:, k]) + list(psi[:, k]) + [psi[:, k].sum()]
    lines.append(" ".join("%.4f" % v for v in row))
open("book/figures/manifolds-partition.dat", "w").write("\n".join(lines) + "\n")
print("max |sum psi - 1| = %.2e" % np.max(np.abs(psi.sum(axis=0) - 1)))

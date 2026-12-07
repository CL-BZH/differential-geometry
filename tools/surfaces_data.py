"""Data of the figures of Chapter 2 (Surfaces in space).

Writes book/figures/surfaces-torus.dat: the torus
  sigma(u, v) = ((R + r cos v) cos u, (R + r cos v) sin u, r sin v)
with R = 2, r = 1, sampled on a 61 x 31 grid (one block per value of v,
blocks separated by a blank line, as pgfplots' surf expects), with its
Gaussian curvature K = cos v / (r (R + r cos v)).

Run from the repository root:  python3 tools/surfaces_data.py
"""
import numpy as np

R, r = 2.0, 1.0
u = np.linspace(0, 2 * np.pi, 61)
v = np.linspace(0, 2 * np.pi, 31)
lines = ["x y z K"]
for vv in v:
    for uu in u:
        x = (R + r * np.cos(vv)) * np.cos(uu)
        y = (R + r * np.cos(vv)) * np.sin(uu)
        z = r * np.sin(vv)
        K = np.cos(vv) / (r * (R + r * np.cos(vv)))
        lines.append("%.4f %.4f %.4f %.4f" % (x, y, z, K))
    lines.append("")
open("book/figures/surfaces-torus.dat", "w").write("\n".join(lines) + "\n")
print("K ranges over [%.4f, %.4f]" % (-1 / (r * (R - r)), 1 / (r * (R + r))))

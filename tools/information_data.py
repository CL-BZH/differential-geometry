"""Data of the figures of Chapter 17 (information geometry).

The simplex of distributions on three outcomes is drawn as the triangle
with vertices (0,0), (1,0), (1/2, sqrt(3)/2) (outcomes 1, 2, 3): the
distribution p goes to p_2 (1,0) + p_3 (1/2, sqrt(3)/2).

1. Between p = (0.85, 0.1, 0.05) and q = (0.05, 0.15, 0.8): the m-geodesic
   (1-t) p + t q, the e-geodesic p^(1-t) q^t / Z(t), and the geodesic of
   the Fisher metric (the great circle between sqrt(p) and sqrt(q),
   squared).

2. The e-flat curve E = {q_t = q0^(1-t) q1^t / Z(t)}, q0 = (0.6, 0.3,
   0.1), q1 = (0.1, 0.2, 0.7), and the point p = (0.15, 0.7, 0.15).  The
   m-projection q* of p on E minimises D(p || q_t); it is found by
   bisection on the moment condition E_{q_t}[T] = E_p[T], T = log(q1/q0).
   For r = q_{t* + 0.8} the generalised Pythagorean theorem
   D(p || r) = D(p || q*) + D(q* || r) is checked.

3. The Fisher geodesic between the Gaussians N(-1.5, 0.5^2) and
   N(1.5, 0.5^2).  With x = mu / sqrt(2), the Fisher metric is
   2 (dx^2 + dsigma^2) / sigma^2, so the geodesic is the half-circle of the
   (x, sigma) half-plane centred on the axis through both points; five
   points equally spaced for the Fisher distance are marked, and their
   densities are tabulated.

Writes, in book/figures/:
  info-m.dat, info-e.dat, info-fisher.dat, info-family.dat   columns x y;
  info-pts-a.dat    p and q of part 1, info-pts-b.dat  p, q*, r of
                    part 2 (columns x y label);
  info-proj.dat, info-pr.dat   the segments p q* and p r of part 2;
  info-gauss-geo.dat   the geodesic (columns mu sigma);
  info-gauss-marks.dat the five marked points (columns mu sigma);
  info-gauss-dens.dat  columns y d0 ... d4, the five densities;
  info.tex          macros: t*, the three divergences, the Fisher
                    distance between the two Gaussians.

Run from the repository root:  python3 tools/information_data.py
"""
import numpy as np

OUT = "book/figures/"
V = np.array([[0.0, 0.0], [1.0, 0.0], [0.5, np.sqrt(3) / 2]])


def xy(p):
    return p @ V


def write(name, pts):
    with open(OUT + name, "w") as f:
        f.write("x y\n")
        for p in pts:
            f.write("%.4f %.4f\n" % tuple(xy(p)))


def egeo(a, b, t):
    w = a ** (1 - t) * b ** t
    return w / w.sum()


def KL(a, b):
    return float(np.sum(a * np.log(a / b)))


p = np.array([0.85, 0.1, 0.05])
q = np.array([0.05, 0.15, 0.8])
ts = np.linspace(0, 1, 41)
write("info-m.dat", [(1 - t) * p + t * q for t in ts])
write("info-e.dat", [egeo(p, q, t) for t in ts])
a, b = np.sqrt(p), np.sqrt(q)
om = np.arccos(a @ b)
write("info-fisher.dat",
      [((np.sin((1 - t) * om) * a + np.sin(t * om) * b) / np.sin(om)) ** 2
       for t in ts])

q0 = np.array([0.6, 0.3, 0.1])
q1 = np.array([0.1, 0.2, 0.7])
p2 = np.array([0.15, 0.7, 0.15])
T = np.log(q1 / q0)
lo, hi = -2.0, 3.0           # E_{q_t}[T] is increasing in t
for _ in range(100):
    mid = (lo + hi) / 2
    if egeo(q0, q1, mid) @ T < p2 @ T:
        lo = mid
    else:
        hi = mid
tstar = (lo + hi) / 2
qs = egeo(q0, q1, tstar)
r = egeo(q0, q1, tstar + 0.8)
write("info-family.dat",
      [egeo(q0, q1, t) for t in np.linspace(-0.6, 1.6, 45)])
# the last column is the TikZ anchor of each label, chosen to keep the
# label off the curves drawn through the point
with open(OUT + "info-pts-a.dat", "w") as f:
    f.write("x y label anchor\n")
    for pt, lab, anc in [(p, "p", "north west"), (q, "q", "south")]:
        f.write("%.4f %.4f $%s$ {%s}\n" % (tuple(xy(pt)) + (lab, anc)))
with open(OUT + "info-pts-b.dat", "w") as f:
    f.write("x y label anchor\n")
    for pt, lab, anc in [(p2, "p", "south west"), (qs, "q^*", "south east"),
                         (r, "r", "south west")]:
        f.write("%.4f %.4f $%s$ {%s}\n" % (tuple(xy(pt)) + (lab, anc)))
write("info-proj.dat", [p2, qs])
write("info-pr.dat", [p2, r])
d_pr, d_pq, d_qr = KL(p2, r), KL(p2, qs), KL(qs, r)
assert abs(d_pr - d_pq - d_qr) < 1e-9
# ---------------------------------------------------------------- 3
s2 = np.sqrt(2.0)
MU0, SG0 = 1.5, 0.5                   # end points N(-+MU0, SG0^2)
x1, x2, sg = -MU0 / s2, MU0 / s2, SG0
c, R = (x1 + x2) / 2, np.hypot((x2 - x1) / 2, sg)
ph1 = np.arctan2(sg, x2 - c)          # angle of the right end point
ph2 = np.pi - ph1                     # angle of the left end point


def on_geo(ph):
    return np.array([s2 * (c + R * np.cos(ph)), R * np.sin(ph)])


# hyperbolic arclength along the circle: s = log tan(phi / 2)
sa, sb = np.log(np.tan(ph1 / 2)), np.log(np.tan(ph2 / 2))
geo = [on_geo(2 * np.arctan(np.exp(u))) for u in np.linspace(sa, sb, 61)]
marks = [on_geo(2 * np.arctan(np.exp(u))) for u in np.linspace(sa, sb, 5)]
fisher = s2 * (sb - sa)               # metric 2 x hyperbolic
with open(OUT + "info-gauss-geo.dat", "w") as f:
    f.write("mu sigma\n")
    for m in geo:
        f.write("%.4f %.4f\n" % tuple(m))
with open(OUT + "info-gauss-marks.dat", "w") as f:
    f.write("mu sigma\n")
    for m in marks:
        f.write("%.4f %.4f\n" % tuple(m))
with open(OUT + "info-gauss-dens.dat", "w") as f:
    f.write("y " + " ".join("d%d" % i for i in range(5)) + "\n")
    for y in np.linspace(-4, 4, 161):
        f.write("%.3f " % y + " ".join(
            "%.4f" % (np.exp(-(y - m) ** 2 / (2 * s ** 2))
                      / (s * np.sqrt(2 * np.pi))) for m, s in marks) + "\n")

with open(OUT + "info.tex", "w") as f:
    f.write("% Generated by tools/information_data.py -- do not edit.\n")
    f.write("\\newcommand{\\infotstar}{%.3f}\n" % tstar)
    f.write("\\newcommand{\\infoDpr}{%.4f}\n" % d_pr)
    f.write("\\newcommand{\\infoDpq}{%.4f}\n" % d_pq)
    f.write("\\newcommand{\\infoDqr}{%.4f}\n" % d_qr)
    f.write("\\newcommand{\\infofisher}{%.3f}\n" % fisher)
    f.write("\\newcommand{\\infotop}{%.3f}\n" % (R))
    # Fisher length of the path with sigma fixed: |delta mu| / sigma
    f.write("\\newcommand{\\infoflat}{%.3f}\n" % (2 * MU0 / sg))
    f.write("\\newcommand{\\infomu}{%g}\n" % MU0)
    f.write("\\newcommand{\\infosigma}{%g}\n" % SG0)
print("t* = %.6f  D(p||r) = %.6f  D(p||q*) + D(q*||r) = %.6f + %.6f"
      % (tstar, d_pr, d_pq, d_qr))

"""Data of the figures of Chapter 16 (optimisation on manifolds).

1. Rayleigh quotient f(x) = x^T A x on the unit sphere S^5, with
   A = Q diag(1, 2, ..., 6) Q^T and Q a product of Givens rotations by
   fixed angles, so that the minimiser x* = Q e_1 is known exactly.
   Riemannian gradient descent (step 1/(2 (lambda_max - lambda_min)),
   retraction x -> x / |x|) and Riemannian Newton's method (same
   retraction) start from the same point; the error |x_k - x*| is
   recorded until it falls below 1e-10 (the distance to the nearer of
   the two minimisers x* and -x*).

2. f([Y]) = -tr(Y^T A Y) on the Grassmannian Gr(2, 8), with
   A = Q diag(8, 7, ..., 1) Q^T.  Gradient descent on the horizontal
   lifts, H = 2 (I - Y Y^T) A Y, Y <- orth(Y + eta H) (Gram--Schmidt),
   eta = 1/(2 (lambda_1 - lambda_8)); the error is the Grassmann
   distance (sum of squared principal angles)^(1/2) to the dominant
   subspace span(Q e_1, Q e_2), computed from the sines of the angles.

3. Frechet mean of seven points on S^2 by the iteration
   x <- Exp_x((1/N) sum_i Log_x(x_i)), started at the first point.

Writes, in book/figures/:
  opt-sphere-rgd.dat, opt-sphere-newton.dat, opt-grassmann.dat
                    columns k err;
  opt-frechet-points.dat, opt-frechet-path.dat   columns x y z;
  opt-frechet-geodesics.dat   geodesics from the mean to the points,
                    separated by blank lines;
  opt.tex           macros (numbers of iterations, final gradient norm).

Run from the repository root:  python3 tools/optimisation_data.py
"""
import numpy as np

OUT = "book/figures/"


def givens(n, i, j, a):
    G = np.eye(n)
    c, s = np.cos(a), np.sin(a)
    G[i, i] = c
    G[j, j] = c
    G[i, j] = -s
    G[j, i] = s
    return G


def rotation(n):
    Q = np.eye(n)
    for i in range(n):
        for j in range(i + 1, n):
            Q = Q @ givens(n, i, j, 0.3 + 0.17 * i + 0.11 * j)
    return Q


def write(name, rows, header="k err", fmt="%d %.3e"):
    """Errors below 1e-14 are rounding noise: they are written as 1e-16."""
    with open(OUT + name, "w") as f:
        f.write(header + "\n")
        for r in rows:
            if header == "k err" and r[1] < 1e-14:
                r = (r[0], 1e-16)
            f.write(fmt % tuple(r) + "\n")


# ---------------------------------------------------------------- 1
n = 6
Q = rotation(n)
lam = np.arange(1.0, n + 1)
A = Q @ np.diag(lam) @ Q.T
xs = Q[:, 0]
x0 = Q @ np.array([1.0, 0.25, 0.2, 0.15, 0.1, 0.05])
x0 /= np.linalg.norm(x0)
TOL = 1e-10


def grad(x):
    return 2 * (A @ x - (x @ A @ x) * x)


rgd = []
x = x0.copy()
eta = 1 / (2 * (lam[-1] - lam[0]))
for k in range(1000):
    e = min(np.linalg.norm(x - xs), np.linalg.norm(x + xs))
    rgd.append((k, e))
    if e < TOL:
        break
    y = x - eta * grad(x)
    x = y / np.linalg.norm(y)

newton = []
x = x0.copy()
for k in range(20):
    e = min(np.linalg.norm(x - xs), np.linalg.norm(x + xs))
    newton.append((k, e))
    if e < TOL:
        break
    rho = x @ A @ x
    # Hess f(x)[s] = -grad f(x) with s tangent: 2 (P A s - rho s) = -g.
    # Unknowns (s, mu): (A - rho I) s + mu x = -(A x - rho x), x . s = 0.
    K = np.zeros((n + 1, n + 1))
    K[:n, :n] = A - rho * np.eye(n)
    K[:n, n] = x
    K[n, :n] = x
    rhs = np.concatenate([-(A @ x - rho * x), [0.0]])
    s = np.linalg.solve(K, rhs)[:n]
    y = x + s
    x = y / np.linalg.norm(y)
write("opt-sphere-rgd.dat", rgd)
write("opt-sphere-newton.dat", newton)

# ---------------------------------------------------------------- 2
n, p = 8, 2
Q = rotation(n)
lam = np.arange(n, 0, -1.0)
A = Q @ np.diag(lam) @ Q.T
U = Q[:, :p]


def orth(Y):
    a = Y[:, 0] / np.linalg.norm(Y[:, 0])
    b = Y[:, 1] - (a @ Y[:, 1]) * a
    return np.column_stack([a, b / np.linalg.norm(b)])


def gdist(Y):
    B = Y - U @ (U.T @ Y)           # sines of the angles: sing. values
    G = B.T @ B
    tr, det = G[0, 0] + G[1, 1], G[0, 0] * G[1, 1] - G[0, 1] ** 2
    disc = np.sqrt(max(tr * tr / 4 - det, 0.0))
    s2 = np.array([tr / 2 + disc, max(tr / 2 - disc, 0.0)])
    return np.sqrt(np.sum(np.arcsin(np.sqrt(s2)) ** 2))


Y = orth(Q @ np.array([[1.0, 0.3], [0.2, 1.0], [0.6, 0.5],
                       [0.4, 0.7], [0.3, 0.2], [0.5, 0.4],
                       [0.2, 0.6], [0.1, 0.3]]))
eta = 1 / (2 * (lam[0] - lam[-1]))
grass = []
for k in range(2000):
    e = gdist(Y)
    grass.append((k, e))
    if e < TOL:
        break
    H = 2 * (A @ Y - Y @ (Y.T @ A @ Y))
    Y = orth(Y + eta * H)
write("opt-grassmann.dat", grass)

# ---------------------------------------------------------------- 3


def sph(lat, lon):
    a, b = np.radians(lat), np.radians(lon)
    return np.array([np.cos(a) * np.cos(b), np.cos(a) * np.sin(b),
                     np.sin(a)])


def Exp(x, v):
    t = np.linalg.norm(v)
    return x if t == 0 else np.cos(t) * x + np.sin(t) * v / t


def Log(x, y):
    w = y - (x @ y) * x
    nw = np.linalg.norm(w)
    return np.zeros(3) if nw == 0 else np.arctan2(nw, x @ y) * w / nw


pts = [sph(a, b) for a, b in [(10, -40), (35, -20), (55, 10), (25, 30),
                              (5, 15), (40, 45), (-5, -10)]]
x = pts[0].copy()
path = [x.copy()]
for k in range(100):
    g = sum(Log(x, q) for q in pts) / len(pts)
    if np.linalg.norm(g) < 1e-12:
        break
    x = Exp(x, g)
    path.append(x.copy())
gnorm = np.linalg.norm(sum(Log(x, q) for q in pts) / len(pts))
write("opt-frechet-points.dat", pts, "x y z", "%.4f %.4f %.4f")
write("opt-frechet-path.dat", path[:6], "x y z", "%.4f %.4f %.4f")
with open(OUT + "opt-frechet-geodesics.dat", "w") as f:
    f.write("x y z\n")
    for q in pts:
        v = Log(x, q)
        for t in np.linspace(0, 1, 21):
            f.write("%.4f %.4f %.4f\n" % tuple(Exp(x, t * v)))
        f.write("\n")

with open(OUT + "opt.tex", "w") as f:
    f.write("% Generated by tools/optimisation_data.py -- do not edit.\n")
    f.write("\\newcommand{\\optrgdits}{%d}\n" % rgd[-1][0])
    f.write("\\newcommand{\\optnewtonits}{%d}\n" % newton[-1][0])
    f.write("\\newcommand{\\optgrassits}{%d}\n" % grass[-1][0])
    f.write("\\newcommand{\\optfrechetits}{%d}\n" % (len(path) - 1))
print("RGD", rgd[-1], "Newton", newton, "Grassmann", grass[-1],
      "Frechet iterations", len(path) - 1, "final |grad|", gnorm)

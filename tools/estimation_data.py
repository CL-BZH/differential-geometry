"""Data of the figures of Chapter 18 (estimation on Lie groups).

SE(2) with tangent coordinates tau = (rho_1, rho_2, theta), right
perturbations X (+) tau = X Exp(tau).

1. The banana distribution.  A robot starts at the identity and applies
   K = 10 times the motion Exp(u + w_k), u = (0.2, 0, 0), with independent
   noises w_k ~ N(0, Q), Q = diag(0.02^2, 0.005^2, 0.12^2).  Monte Carlo
   samples of the final pose (seeded generator), the compounded Lie
   Gaussian (mean Exp(u)^K, covariance by Sigma <- Ad Sigma Ad^T + Q' with
   Ad = Ad_{Exp(u)^{-1}} and Q' = Jr(u) Q Jr(u)^T), the image under
   tau -> mean (+) tau of its two-standard-deviation ellipse in the plane
   of the two largest principal directions, and, for comparison, the
   two-standard-deviation ellipse of the Gaussian in (x, y) fitted to the
   samples.

2. A pose graph.  24 poses on a circle of radius 3, odometry between
   consecutive poses and one loop closure, all measured with noise
   (seeded generator).  The initial estimate composes the odometry (dead
   reckoning); Gauss--Newton on SE(2)^23 (the first pose is fixed) with
   the analytic Jacobians of the chapter, checked here against finite
   differences.

Writes, in book/figures/:
  est-samples.dat, est-banana.dat, est-ellipse.dat   columns x y;
  est-truth.dat, est-dead.dat, est-opt.dat           columns x y;
  est.tex   macros (iterations, RMS position errors, and the parameters
            of both experiments).

Run from the repository root:  python3 tools/estimation_data.py
"""
import numpy as np

OUT = "book/figures/"


def rot(t):
    return np.array([[np.cos(t), -np.sin(t)], [np.sin(t), np.cos(t)]])


def V(t):
    if abs(t) < 1e-9:
        return np.eye(2)
    return np.array([[np.sin(t), -(1 - np.cos(t))],
                     [1 - np.cos(t), np.sin(t)]]) / t


def Exp(tau):
    X = np.eye(3)
    X[:2, :2] = rot(tau[2])
    X[:2, 2] = V(tau[2]) @ tau[:2]
    return X


def Log(X):
    t = np.arctan2(X[1, 0], X[0, 0])
    return np.concatenate([np.linalg.solve(V(t), X[:2, 2]), [t]])


def inv(X):
    Y = np.eye(3)
    Y[:2, :2] = X[:2, :2].T
    Y[:2, 2] = -X[:2, :2].T @ X[:2, 2]
    return Y


def Ad(X):
    A = np.eye(3)
    A[:2, :2] = X[:2, :2]
    A[:2, 2] = [X[1, 2], -X[0, 2]]
    return A


def Jr(tau):
    r1, r2, t = tau
    if abs(t) < 1e-9:
        return np.array([[1, 0, -r2 / 2], [0, 1, r1 / 2], [0, 0, 1.0]])
    s, c = np.sin(t), np.cos(t)
    return np.array([
        [s / t, (1 - c) / t, (t * r1 - r2 + r2 * c - r1 * s) / t ** 2],
        [(c - 1) / t, s / t, (r1 + t * r2 - r1 * c - r2 * s) / t ** 2],
        [0, 0, 1.0]])


def write(name, pts):
    with open(OUT + name, "w") as f:
        f.write("x y\n")
        for p in pts:
            f.write("%.4f %.4f\n" % (p[0], p[1]))


# checks of the formulas against finite differences
tau = np.array([0.3, -0.7, 0.9])
X = Exp(np.array([1.0, 2.0, -0.4]))
h = 1e-6
for k in range(3):
    d = np.zeros(3)
    d[k] = h
    num = Log(inv(Exp(tau)) @ Exp(tau + d)) / h
    assert np.allclose(num, Jr(tau)[:, k], atol=1e-5)
    assert np.allclose(X @ Exp(d) @ inv(X), Exp(Ad(X) @ d), atol=1e-12)
assert np.allclose(Log(Exp(tau)), tau)

# ---------------------------------------------------------------- 1
rng = np.random.default_rng(20261207)
K, u = 10, np.array([0.2, 0.0, 0.0])
Q = np.diag([0.02 ** 2, 0.005 ** 2, 0.12 ** 2])
Lq = np.linalg.cholesky(Q)
M = 400
samples = []
for m in range(M):
    X = np.eye(3)
    for k in range(K):
        X = X @ Exp(u + Lq @ rng.standard_normal(3))
    samples.append(X[:2, 2])
samples = np.array(samples)
Xbar = np.linalg.matrix_power(Exp(u), K)
S = np.zeros((3, 3))
A = Ad(inv(Exp(u)))
Qe = Jr(u) @ Q @ Jr(u).T          # Exp(u + w) = Exp(u) Exp(Jr(u) w + ...)
for k in range(K):
    S = A @ S @ A.T + Qe
w, E = np.linalg.eigh(S)
e1, e2 = E[:, 2] * np.sqrt(w[2]), E[:, 1] * np.sqrt(w[1])
ph = np.linspace(0, 2 * np.pi, 121)
banana = [(Xbar @ Exp(2 * (np.cos(a) * e1 + np.sin(a) * e2)))[:2, 2]
          for a in ph]
mu = samples.mean(axis=0)
C = np.cov(samples.T)
wc, Ec = np.linalg.eigh(C)
ell = [mu + 2 * (np.cos(a) * np.sqrt(wc[1]) * Ec[:, 1]
                 + np.sin(a) * np.sqrt(wc[0]) * Ec[:, 0]) for a in ph]
write("est-samples.dat", samples)
write("est-banana.dat", banana)
write("est-ellipse.dat", ell)

# ---------------------------------------------------------------- 2
N, Rad = 24, 3.0
truth = []
for k in range(N):
    a = 2 * np.pi * k / N
    X = np.eye(3)
    X[:2, :2] = rot(a + np.pi / 2)
    X[:2, 2] = [Rad * np.cos(a), Rad * np.sin(a)]
    truth.append(X)
sig = np.array([0.05, 0.05, 0.04])
edges = [(k, k + 1) for k in range(N - 1)] + [(N - 1, 0)]
meas = {}
for (i, j) in edges:
    Z = inv(truth[i]) @ truth[j]
    meas[(i, j)] = Z @ Exp(sig * rng.standard_normal(3))
# dead reckoning: compose the odometry, ignore the loop closure
est = [truth[0]]
for k in range(N - 1):
    est.append(est[-1] @ meas[(k, k + 1)])
dead = [X.copy() for X in est]
W = np.diag(1 / sig)


def residual(Xs, i, j):
    return Log(inv(meas[(i, j)]) @ inv(Xs[i]) @ Xs[j])


def jacobians(Xs, i, j):
    r = residual(Xs, i, j)
    Ji = np.linalg.inv(Jr(r))
    return r, -Ji @ Ad(inv(Xs[j]) @ Xs[i]), Ji


# finite-difference check of the edge Jacobians
r0, Ai, Aj = jacobians(est, 3, 4)
for k in range(3):
    d = np.zeros(3)
    d[k] = h
    Xs = list(est)
    Xs[3] = est[3] @ Exp(d)
    assert np.allclose((residual(Xs, 3, 4) - r0) / h, Ai[:, k], atol=1e-5)
    Xs = list(est)
    Xs[4] = est[4] @ Exp(d)
    assert np.allclose((residual(Xs, 3, 4) - r0) / h, Aj[:, k], atol=1e-5)

n = 3 * (N - 1)
its = 0
for it in range(30):
    H = np.zeros((n, n))
    g = np.zeros(n)
    for (i, j) in edges:
        r, Ai, Aj = jacobians(est, i, j)
        r, Ai, Aj = W @ r, W @ Ai, W @ Aj
        blocks = [(i, Ai), (j, Aj)]
        for (a, Ja) in blocks:
            if a == 0:
                continue
            g[3 * (a - 1):3 * a] += Ja.T @ r
            for (b, Jb) in blocks:
                if b == 0:
                    continue
                H[3 * (a - 1):3 * a, 3 * (b - 1):3 * b] += Ja.T @ Jb
    delta = np.linalg.solve(H, -g)
    for a in range(1, N):
        est[a] = est[a] @ Exp(delta[3 * (a - 1):3 * a])
    its = it + 1
    if np.linalg.norm(delta) < 1e-10:
        break


def rms(Xs):
    return np.sqrt(np.mean([np.sum((X[:2, 2] - T[:2, 2]) ** 2)
                            for X, T in zip(Xs, truth)]))


def loop(Xs):
    return [X[:2, 2] for X in Xs] + [Xs[0][:2, 2]]


write("est-truth.dat", loop(truth))
write("est-dead.dat", [X[:2, 2] for X in dead])
write("est-opt.dat", loop(est))
with open(OUT + "est.tex", "w") as f:
    f.write("% Generated by tools/estimation_data.py -- do not edit.\n")
    f.write("\\newcommand{\\estits}{%d}\n" % its)
    f.write("\\newcommand{\\estdead}{%.3f}\n" % rms(dead))
    f.write("\\newcommand{\\estopt}{%.3f}\n" % rms(est))
    f.write("\\newcommand{\\estsamples}{%d}\n" % M)
    # parameters of the two experiments, quoted in the captions
    f.write("\\newcommand{\\eststeps}{%d}\n" % K)
    f.write("\\newcommand{\\eststep}{%g}\n" % u[0])
    f.write("\\newcommand{\\estsdspeed}{%g}\n" % np.sqrt(Q[0, 0]))
    f.write("\\newcommand{\\estsdside}{%g}\n" % np.sqrt(Q[1, 1]))
    f.write("\\newcommand{\\estsdheading}{%g}\n" % np.sqrt(Q[2, 2]))
    f.write("\\newcommand{\\estposes}{%d}\n" % N)
    f.write("\\newcommand{\\estfree}{%d}\n" % (N - 1))
print("GN iterations", its, "RMS dead reckoning %.4f optimised %.4f"
      % (rms(dead), rms(est)))

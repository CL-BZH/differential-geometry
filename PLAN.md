# Plan of the book and state of the work

This file lets the writing resume where it stopped. Update it with every
commit that changes the state of a chapter.

## Sources and their roles

To be fixed when the source books are uploaded. Candidates:

- **Lee**, *Introduction to Smooth Manifolds* (2nd edition) — abstract
  manifolds, bundles, forms, Stokes, Lie groups.
- **Lee**, *Introduction to Riemannian Manifolds* (2nd edition) —
  connections, geodesics, curvature.
- **do Carmo**, *Differential Geometry of Curves and Surfaces*, and
  *Riemannian Geometry* — Part I and Part IV.
- **Tu**, *An Introduction to Manifolds* — a gentler route through Part II.
- **Boumal**, *An Introduction to Optimization on Smooth Manifolds* (open
  access) — Chapter 16.
- **Amari**, *Information Geometry and Its Applications* — Chapter 17.
- **Solà, Deray, Atchuthan**, *A micro Lie theory for state estimation in
  robotics* (arXiv 1812.01537); **Barfoot**, *State Estimation for
  Robotics* — Chapter 18.

Nothing is copied: statements, proofs, examples and exercises are our own.

## Prerequisites in the series

- *Topology*: Hausdorff and second-countable spaces, compactness,
  connectedness, quotient topology, covering spaces where needed.
- *Linear Algebra*: duality, inner products, the spectral theorem, the
  tensor and exterior algebras (Chapters 4, 9–10, 13–15).
- *Advanced Calculus for Machine Learning*: the differential, the
  inverse and implicit function theorems, the rank theorem, ODE
  existence and uniqueness, forms on open sets of R^n. Cite by number,
  do not prove again.
- *Real Analysis*, *Measure Theory*: integrals, change of variables.

## Design decisions

- Manifolds are abstract from Chapter 4 on: a topological space
  (Hausdorff, second countable) with a maximal smooth atlas. Chapters 1–3
  study subsets of R^n only to motivate the definitions; Chapter 4 shows
  that embedded submanifolds are manifolds, and Chapter 5 gives the
  manifolds that are not naturally subsets (projective spaces,
  Grassmannians as quotients). Whitney's embedding theorem is quoted,
  not proved.
- "Smooth" means C^infinity.
- Tangent vectors are first defined as velocities of curves (classes of
  curves with the same velocity in one, hence every, chart); derivations
  come right after as an equivalent description, with the proof. The
  reason is stated: curves are what one draws, derivations are what one
  computes with.
- Sums are written out; the summation convention is introduced in
  Chapter 12 and used only from then on.
- Curvature sign: R(X,Y)Z = nabla_X nabla_Y Z - nabla_Y nabla_X Z -
  nabla_[X,Y] Z; sectional curvature K(u,v) = <R(u,v)v,u> / |u ^ v|^2,
  so that the round sphere has K = +1.
- Lie groups: matrix groups first (SO(3), SE(3), exp by power series),
  then general Lie groups; the theorem that a closed subgroup is a Lie
  subgroup is proved for matrix groups.
- Representation theory stays out.
- Every chapter has at least one figure per section where a picture
  helps. Quantitative figures (curves, geodesics, curvature plots,
  optimisation trajectories) are computed by scripts in tools/ that
  write book/figures/*-data.tex; CI reruns them and checks the output.

## Chapters

| # | File | Content | State |
|---|---|---|---|
| 1 | 01-curves | regular curves, arc length, curvature and torsion, Frenet frame, fundamental theorem of curves | written |
| 2 | 02-surfaces | parametrised surfaces, first and second fundamental forms, Gauss map, principal and Gaussian curvature, Theorema Egregium | written |
| 3 | 03-submanifolds | submanifolds of R^n: graphs, level sets, images of immersions; tangent spaces; the regular value theorem | written |
| 4 | 04-manifolds | charts, atlases, smooth structures, smooth maps, examples; partitions of unity | written |
| 5 | 05-quotients | quotient spaces (Hausdorff criterion), RP^n as a quotient, covering actions of discrete groups (tori, Klein bottle), Grassmannians by graph charts | written |
| 6 | 06-tangent-spaces | tangent vectors (curves and derivations), the differential, tangent and cotangent bundles, immersions and submersions | to write |
| 7 | 07-vector-fields | vector fields, integral curves, flows, the Lie bracket and Lie derivative | to write |
| 8 | 08-differential-forms | covector fields, tensor fields, differential forms, exterior derivative, pull-back | to write |
| 9 | 09-integration | orientation, integration of forms, Stokes' theorem, de Rham cohomology (first look) | to write |
| 10 | 10-lie-groups | Lie groups, Lie algebra, exponential map, SO(3), SE(3), adjoint representation, BCH to second order | to write |
| 11 | 11-homogeneous-spaces | group actions, quotient manifold theorem for free proper Lie group actions, homogeneous spaces G/H, spheres, Stiefel and Grassmann manifolds, fixed-rank matrices as a quotient, principal angles | to write |
| 12 | 12-riemannian-metrics | metrics, lengths, the Levi-Civita connection, induced metric, Riemannian submersions | to write |
| 13 | 13-geodesics | geodesics, exponential map, normal coordinates, distance, Hopf–Rinow (statement and the easy parts) | to write |
| 14 | 14-curvature | Riemann tensor, sectional, Ricci and scalar curvature, Gauss equation, Gauss–Bonnet for surfaces | to write |
| 15 | 15-laplace-beltrami | gradient, divergence, Laplace–Beltrami operator; discrete Laplacians on meshes and graphs | to write |
| 16 | 16-optimisation | Riemannian gradient and Hessian, retractions, vector transport, gradient descent and trust regions; Grassmann and fixed-rank examples | to write |
| 17 | 17-information-geometry | statistical manifolds, Fisher metric, natural gradient, exponential families, alpha-connections (brief) | to write |
| 18 | 18-estimation-lie-groups | uncertainty on SE(3), Gaussian on a Lie group, Gauss–Newton on manifolds, pose-graph SLAM | to write |

Machine-learning threads (mlthread boxes): optimisation on Grassmann and
fixed-rank manifolds, natural gradient and information geometry,
geometric deep learning (equivariance, homogeneous spaces,
Laplace–Beltrami on meshes and graphs), state estimation for robots.

## State

- Sources received (December 2026): Pressley, Tapp, Araújo, Kobayashi,
  Needham (curves and surfaces); Tu, Gross--Meinrenken, Lafontaine,
  Gorodski, Spivak vol. 1 (scanned), Sasane ch. 1 (manifolds);
  Guillemin--Haine, Fortney, Edwards (forms); Lee, *Introduction to
  Riemannian Manifolds* (2nd ed.); Boumal; Absil--Mahony--Sepulchre;
  Amari; Barfoot; Solà--Deray--Atchuthan (arXiv 1812.01537v9).
- Chapters 1-5 written, with solutions. Figure data: tools/curves_data.py,
  surfaces_data.py, manifolds_data.py.
- Forward references to resolve: tangent:thm:whitney-compact (Ch. 6).

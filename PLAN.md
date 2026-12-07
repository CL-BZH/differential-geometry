# Plan of the book and state of the work

This file lets the writing resume where it stopped. Update it with every
commit that changes the state of a chapter.

## Sources and their roles

- Curves and surfaces (Ch. 1–2, 13–14 for surfaces): **Pressley**,
  **Tapp**, **Araújo**, **Kobayashi**, **Needham** (*Visual Differential
  Geometry and Forms*).
- Manifolds (Ch. 3–11): **Tu**, **Gross–Meinrenken**, **Lafontaine**,
  **Gorodski**, **Spivak** vol. 1 (scanned copy), **Sasane** ch. 1.
- Forms and integration (Ch. 8–9): **Guillemin–Haine**, **Fortney**,
  **Edwards**.
- Riemannian geometry (Ch. 12–15): **Lee**, *Introduction to Riemannian
  Manifolds* (2nd ed.).
- Optimisation (Ch. 16, and quotients in Ch. 5 and 11): **Boumal**,
  **Absil–Mahony–Sepulchre**.
- Information geometry (Ch. 17): **Amari**, *Information Geometry and Its
  Applications*.
- Estimation on Lie groups (Ch. 10 and 18): **Solà–Deray–Atchuthan**
  (arXiv 1812.01537v9), **Barfoot**, *State Estimation for Robotics*.

Nothing is copied: statements, proofs, examples and exercises are our own.

## Prerequisites in the series

- *Topology*: Hausdorff and second-countable spaces, compactness,
  connectedness, quotient topology, covering spaces where needed.
- *Linear Algebra*: duality, inner products, the spectral theorem, the
  tensor and exterior algebras (Chapters 4, 9–10, 13–15).
- *Advanced Calculus for Machine Learning*: analysis in R^n only (the
  inverse and implicit function theorems, change of variables, ODE
  existence and uniqueness, the matrix exponential), stated with
  references in Appendix A. The geometry does not depend on it: the
  exterior algebra comes from *Linear Algebra*, and differential forms,
  Poincaré's lemma, retractions and the convergence of Riemannian
  gradient descent, the Fisher metric and exponential families are
  developed in the book (decision of December 2026). Appendix A also
  proves the smooth dependence of solutions on initial values, which no
  other book of the series proves.
- *Measure Theory*: integrals, differentiation under the integral sign
  (the change of variables formula is taken from *Advanced Calculus for
  ML*, Theorem 20.1).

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
  write book/figures/*.dat and *.tex; CI reruns them and checks that the
  committed output is unchanged.

## Chapters

| # | File | Content | State |
|---|---|---|---|
| 1 | 01-curves | regular curves, arc length, curvature and torsion, Frenet frame, fundamental theorem of curves | reviewed |
| 2 | 02-surfaces | parametrised surfaces, first and second fundamental forms, Gauss map, principal and Gaussian curvature, Theorema Egregium | reviewed |
| 3 | 03-submanifolds | submanifolds of R^n: graphs, level sets, images of immersions; tangent spaces; the regular value theorem | reviewed |
| 4 | 04-manifolds | charts, atlases, smooth structures, smooth maps, examples; partitions of unity | reviewed |
| 5 | 05-quotients | quotient spaces (Hausdorff criterion), RP^n as a quotient, covering actions of discrete groups (tori, Klein bottle), Grassmannians by graph charts | reviewed |
| 6 | 06-tangent-spaces | tangent vectors (curves and derivations), the differential, tangent and cotangent bundles, immersions and submersions | reviewed |
| 7 | 07-vector-fields | vector fields, integral curves, flows, the Lie bracket and Lie derivative | reviewed |
| 8 | 08-differential-forms | covector fields, tensor fields, differential forms, exterior derivative, pull-back | reviewed |
| 9 | 09-integration | orientation, integration of forms, Stokes' theorem, de Rham cohomology (first look) | reviewed |
| 10 | 10-lie-groups | Lie groups, Lie algebra, exponential map, SO(3), SE(3), adjoint representation, BCH to second order | reviewed |
| 11 | 11-homogeneous-spaces | group actions, quotient manifold theorem for free proper Lie group actions, homogeneous spaces G/H, spheres, Stiefel and Grassmann manifolds, fixed-rank matrices as a quotient, principal angles | reviewed |
| 12 | 12-riemannian-metrics | metrics, lengths and distance, gradient, connections, parallel transport, the Levi-Civita connection, holonomy | reviewed |
| 13 | 13-geodesics | geodesics, exponential map, normal coordinates, distance, Hopf–Rinow (statement and the easy parts) | reviewed |
| 14 | 14-curvature | Riemann tensor, sectional, Ricci and scalar curvature, Gauss equation, Gauss–Bonnet for surfaces | reviewed |
| 15 | 15-laplace-beltrami | volume form, divergence theorem, Laplace–Beltrami operator, Green's identities, spectra; graph and cotangent Laplacians | reviewed |
| 16 | 16-optimisation | Riemannian Hessian, Newton's method (local quadratic convergence), second-order retractions, Fréchet mean, Riemannian submersions and the Grassmannian, fixed-rank matrices, vector transport and trust regions (quoted) | reviewed |
| 17 | 17-information-geometry | information monotonicity, dual connections, alpha-connections, e/m-flat families, dually flat structure, Pythagorean and projection theorems, MLE as a projection, Gaussians as a hyperbolic plane, natural gradient in dual coordinates | reviewed |
| 18 | 18-estimation-lie-groups | plus/minus and Jacobians on Lie groups, right and left Jacobians of Exp, Gaussians on groups and compounding, Gauss–Newton on groups, pose graphs, filtering (brief) | reviewed |
| A | A-analysis | results from analysis in R^n with references; smooth dependence of solutions on initial values (proved) | reviewed |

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
- All 18 chapters written, with solutions. Figure data:
  tools/curves_data.py, surfaces_data.py, manifolds_data.py,
  vector_fields_data.py, lie_data.py, riemannian_data.py,
  geodesics_data.py, laplacian_data.py, optimisation_data.py,
  information_data.py, estimation_data.py.
- Full pass done (December 2026): seven fresh reviewers, one per block
  of chapters, with the brief of the series; every finding fixed, in one
  commit per block (Chapters 1-2, 3-5, 6-8, 9-11, 12-14, 15-16, 17-18).
  Main additions: the tensoriality lemma (Ch. 8), locality of
  connections, the product rule along curves, the Koszul existence proof
  and bi-invariant metrics (Ch. 12), the geodesic vector field and local
  isometries (Ch. 13), the structure equations of a Riemannian surface
  and precise Gauss--Bonnet hypotheses (Ch. 14), dually flat manifolds
  and the canonical divergence lemma (Ch. 17). Results that are quoted
  rather than proved say so, with a reference. No overfull lines in
  either volume.
- Possible next steps: a second, lighter review of the new proofs; more
  exercises on Chapters 15-18.

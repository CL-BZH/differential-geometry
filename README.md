# Differential Geometry

A course in differential geometry, from curves and surfaces to abstract
manifolds, differential forms, Lie groups and Riemannian geometry, with
three applied chapters: optimisation on manifolds, information geometry,
and estimation on Lie groups for robotics. Manifolds are abstract
(defined by charts) from Chapter 4 on; curves, surfaces and submanifolds
of R^n come first, as the setting where everything can be drawn.

The book follows several textbooks, listed below; each chapter ends with
a box giving the matching sections. Nothing is copied from them: the
statements, proofs, examples and exercises are written for this book.

- **The book** (`book/`) explains each topic once, with step-by-step
  proofs and a figure wherever a picture helps. Each chapter ends with
  exercises; the solutions are in a separate volume.
- **The Essentials** (`book/essentials.tex`), a revision volume: for each
  chapter of the book, the definitions, statements, methods, proofs worth
  knowing, classic examples, pitfalls and typical exercises, ranked by
  stars (0 to 3), without the full proofs. Every box can be read on its
  own; its corner gives the number and page of the result in the book.
  Appendix A has no Essentials.

**Prerequisites.** The geometry does not depend on the other books of
the series: differential forms, Poincaré's lemma, flows, Riemannian
optimisation and the Fisher metric are all developed here (the few
theorems only quoted are attributed where they appear). The book builds
on
[*Topology*](https://github.com/CL-BZH/topology) (Hausdorff and compact
spaces, quotient topologies), [*Linear
Algebra*](https://github.com/CL-BZH/linear-algebra) (duality,
determinants, inner products, the exterior algebra) and, for analysis
in R^n only, [*Advanced Calculus for Machine
Learning*](https://github.com/CL-BZH/advanced-calculus-for-ml) (inverse
and implicit function theorems, change of variables, existence of
solutions of differential equations), with differentiation under the
integral sign from [*Measure
Theory*](https://github.com/CL-BZH/measure-theory). The analytic results are
collected in Appendix A, which also proves the smooth dependence of
solutions on initial values. Results of other books are cited by number
and not proved again.

**Status: in progress.** All chapters are *drafted* (written, not yet
checked). `PLAN.md` records the plan of the book and the state of the
work.

The PDFs are rebuilt by GitHub Actions on every push to `main`:

- [the book](https://github.com/CL-BZH/differential-geometry/releases/download/latest/Differential_Geometry.pdf)
- [solutions to the exercises](https://github.com/CL-BZH/differential-geometry/releases/download/latest/Differential_Geometry_Solutions.pdf)
- [the Essentials](https://github.com/CL-BZH/differential-geometry/releases/download/latest/Differential_Geometry_Essentials.pdf) (revision volume)

## Contents and main sources

| | Chapter | Status | Main sources |
|---|---|---|---|
| 1 | Curves | drafted | Pressley 1–2, Tapp 1–2, Araújo 1, Kobayashi 1 |
| 2 | Surfaces in Space | drafted | Pressley 4–8, Tapp 3–5, Araújo 2–4, Kobayashi 2 |
| 3 | Submanifolds of Euclidean Space | drafted | Tu §9, §11; Gross–Meinrenken 1, 4; Lafontaine 1 |
| 4 | Smooth Manifolds | drafted | Tu §5–6, Gross–Meinrenken 2, Lafontaine 2–3, Spivak 1–2 |
| 5 | Quotient Manifolds | drafted | Tu §7, Gross–Meinrenken 2, Lafontaine 2, Gorodski A |
| 6 | Tangent Spaces and the Differential | drafted | Tu §8, Gross–Meinrenken 4–5, Lafontaine 2–3, Spivak 3 |
| 7 | Vector Fields and Flows | drafted | Tu §14, Gross–Meinrenken 6, Lafontaine 3 |
| 8 | Differential Forms | drafted | Tu §17–20, Guillemin–Haine 1–2, Fortney, Edwards |
| 9 | Integration and Stokes' Theorem | drafted | Tu §21–24, Guillemin–Haine 3–5, Lafontaine 6 |
| 10 | Lie Groups | drafted | Tu §15–16, Gorodski 3, Barfoot 6–7, Solà et al. |
| 11 | Group Actions and Homogeneous Spaces | drafted | Gorodski 3, Lafontaine 4, Absil et al. 3, Boumal 9 |
| 12 | Riemannian Metrics and Connections | drafted | Lee (IRM) 2–5, Needham IV, Tapp 5 |
| 13 | Geodesics | drafted | Lee (IRM) 4–6, Tapp 5, Boumal 10 |
| 14 | Curvature | drafted | Lee (IRM) 7–10, Needham III–IV, Tapp 6 |
| 15 | The Laplace–Beltrami Operator | drafted | Lee (IRM) 2, Gross–Meinrenken 8 |
| 16 | Optimisation on Manifolds | drafted | Boumal 3–11, Absil et al. 3–8 |
| 17 | Information Geometry | drafted | Amari 1–3, 6, 8, 12 |
| 18 | Estimation on Lie Groups | drafted | Solà et al., Barfoot 7–9 |
| A | Results from Analysis | drafted | Lafontaine 1, 3; Lee (ISM) D |

The textbooks: A. Pressley, *Elementary Differential Geometry*; K. Tapp,
*Differential Geometry of Curves and Surfaces*; P. V. Araújo,
*Differential Geometry*; S. Kobayashi,
*Differential Geometry of Curves and Surfaces*; T. Needham, *Visual
Differential Geometry and Forms*; L. W. Tu, *An Introduction to
Manifolds*; G. Gross and E. Meinrenken, *Manifolds, Vector Fields, and
Differential Forms*; J. Lafontaine, *An Introduction to Differential
Manifolds*; C. Gorodski, *Smooth Manifolds*; M. Spivak, *A Comprehensive
Introduction to Differential Geometry*, vol. 1; V. Guillemin and P.
Haine, *Differential Forms*; J. P. Fortney, *A Visual Introduction to
Differential Forms and Calculus on Manifolds*; H. M. Edwards, *Advanced
Calculus: A Differential Forms Approach*; J. M. Lee, *Introduction to
Riemannian Manifolds* (IRM), 2nd edition; N. Boumal, *An Introduction to
Optimization on Smooth Manifolds*; P.-A. Absil, R. Mahony and R.
Sepulchre, *Optimization Algorithms on Matrix Manifolds*; S. Amari,
*Information Geometry and Its Applications*; T. D. Barfoot, *State
Estimation for Robotics*; J. Solà, J. Deray and D. Atchuthan, *A micro
Lie theory for state estimation in robotics* (arXiv 1812.01537).

## Layout

```
book/main.tex            the book            book/chapters/NN-slug.tex
book/solutions.tex       the solutions       book/solutions/NN-slug.tex
book/essentials.tex      the Essentials      book/essentials/NN-slug.tex
tex/                     packages and style shared by all documents
tools/                   scripts that compute the data of figures
STYLE.md                 conventions (environments, notation, writing)
PLAN.md                  plan of the book and state of the work
```

Build with `make` in `book/` (`make solutions` for the solutions volume,
`make essentials` for the Essentials; both read their numbers from
`book/main.aux`), or `latexmk -pdf main.tex`. The figure data are produced by
`python3 tools/<name>_data.py` from the repository root (NumPy); the
continuous integration reruns every script and checks that the committed
data are unchanged.

## Conventions

See `STYLE.md`. In short: every result is proved or attributed, proofs
are cut into labelled steps, a definition only defines, and every result
that has a picture has a figure.

## License

MIT, see `LICENSE`.

# Style guide

Conventions shared by the book and its solutions volume. All environments
and macros are defined in `tex/style.tex`; the visual language is the one
of the companion books of the series. Documents use only the
environments listed here.

## Structure of a chapter of the book

```latex
\chapter{Title}
\label{ch:slug}
\chaptersubtitle{One-line subtitle}

\begin{chapterintro}
  One or two paragraphs of motivation, then "You will learn" + itemize.
  \prerequisites{...}
\end{chapterintro}

\section{...}   % motivation, definitions, results with proofs, examples

\begin{mlthread}[Title] where the mathematics shows up in ML \end{mlthread}
\begin{sources} matching sections of the textbooks \end{sources}
\begin{chaptersummary} itemize of the key results \end{chaptersummary}

\section*{Exercises}
\begin{exercise}[Title] \label{prefix:exr:name} ... \hint{...} \end{exercise}
```

Labels are prefixed with the chapter prefix: `prefix:sec:...`,
`prefix:def:...`, `prefix:thm:...`, `prefix:prop:...`, `prefix:ex:...`,
`prefix:fig:...`, `prefix:exr:...`. The prefixes are: `curves`,
`surfaces`, `submanifolds`, `manifolds`, `quotients`, `tangent`,
`vector-fields`, `forms`, `integration`, `lie-groups`, `homogeneous`,
`riemannian`, `geodesics`, `curvature`, `laplacian`, `optimisation`,
`information`, `estimation`, and `analysis` for Appendix A. Cross
references in the book use `\cref`.

Each exercise has a solution in `book/solutions/NN-slug.tex`, introduced
by `\solution{prefix:exr:name}`. The solutions volume reads the numbers
from `book/main.aux` (package `xr-hyper`, prefix `book-`): references to
the book are written `Theorem~\ref*{book-prefix:thm:name}`, not with
`\cref`.

## The textbooks

| Short name | Book |
|---|---|
| Pressley | A. Pressley, *Elementary Differential Geometry*, Springer |
| Tapp | K. Tapp, *Differential Geometry of Curves and Surfaces*, Springer |
| Araújo | P. V. Araújo, *Differential Geometry* |
| Kobayashi | S. Kobayashi, *Differential Geometry of Curves and Surfaces*, Springer |
| Needham | T. Needham, *Visual Differential Geometry and Forms*, Princeton |
| Tu | L. W. Tu, *An Introduction to Manifolds*, 2nd edition, Springer (cited by §) |
| Gross–Meinrenken | G. Gross, E. Meinrenken, *Manifolds, Vector Fields, and Differential Forms*, Springer |
| Lafontaine | J. Lafontaine, *An Introduction to Differential Manifolds*, Springer |
| Gorodski | C. Gorodski, *Smooth Manifolds*, Birkhäuser |
| Spivak | M. Spivak, *A Comprehensive Introduction to Differential Geometry*, vol. 1 (scanned copy) |
| Sasane | A. Sasane, *A Mathematical Introduction to General Relativity*, Chapter 1 |
| Guillemin–Haine | V. Guillemin, P. Haine, *Differential Forms*, World Scientific |
| Fortney | J. P. Fortney, *A Visual Introduction to Differential Forms and Calculus on Manifolds*, Birkhäuser |
| Edwards | H. M. Edwards, *Advanced Calculus: A Differential Forms Approach*, Birkhäuser |
| Lee | J. M. Lee, *Introduction to Riemannian Manifolds*, 2nd edition, Springer (GTM 176) |
| Boumal | N. Boumal, *An Introduction to Optimization on Smooth Manifolds*, Cambridge |
| Absil–Mahony–Sepulchre | P.-A. Absil, R. Mahony, R. Sepulchre, *Optimization Algorithms on Matrix Manifolds*, Princeton |
| Amari | S. Amari, *Information Geometry and Its Applications*, Springer |
| Barfoot | T. D. Barfoot, *State Estimation for Robotics*, Cambridge |
| Solà–Deray–Atchuthan | J. Solà, J. Deray, D. Atchuthan, *A micro Lie theory for state estimation in robotics*, arXiv 1812.01537 |

## Cross-references to the other books of the series

Results of *Advanced Calculus for Machine Learning* (`\acml{...}`),
*Topology* (`\topo{...}`), *Linear and Multilinear Algebra*
(`\linalg{...}`), *Real Analysis* (`\realan{...}`) and *Measure Theory*
(`\measure{...}`) are cited by number and not proved again. The book is
independent of *Advanced Calculus for Machine Learning* for its
geometry: cite it only for analysis in R^n, through Appendix A
(`\cref{analysis:...}`), and in the sources boxes as further reading.

## Structure of a chapter of the Essentials

One file per chapter of the book in `book/essentials/` (Appendix A has
none), opened by `\esschapter{chapter label}{title}{what to retain, in
one or two sentences}`, in one column. The boxes (defined in
`tex/essentials.tex`) take the stars and the label of the book result
they restate: `\begin{essthm}[stars]{Title}{label}`. `essdef`, `essthm`,
`essex`, `essproof` (the idea of a proof worth knowing, a few sentences)
and `essmethod[stars]{what it does}` (numbered `steps`) are followed by
one `esspitfall` box and one `essexercises` box per chapter. Rules:

- Every box is readable on its own, in full sentences: it states its
  setting ("Let $M$ be a Riemannian manifold and \dots") and all its
  hypotheses. The book reference in the corner is a pointer, never a
  prerequisite.
- A definition box only defines; a result it needs is cited with `\bk`
  or given its own box.
- A proof box follows the book's proof, cut into `\emph{Step k.}` when
  it is longer.
- A pitfall gives the counterexample itself; an exercise line says what
  the exercise shows.
- Stars: 3 core (statement by heart, and the proof idea if a box gives
  it), 2 working knowledge, 1 recognise, 0 reference. They are proposed
  from how often a result is cited later in the book and the solutions,
  then adjusted by hand and against the weight the result has in standard
  textbooks of the same level.
- Nothing that is not in the book or its solutions.

## Environments

| Environment | Use |
|---|---|
| `theorem`, `proposition`, `lemma`, `corollary` | results that are proved, or quoted with an attribution |
| `definition` | definitions |
| `example` | worked examples |
| `example*` | unnumbered worked example added after the numbering was fixed: `\begin{example*}[Title]\phantomsection\label{prefix:ex:name}`, cited by title and page (`p.~\pageref{...}`) |
| `remark` | side comments |
| `intuition` | what a definition or result says, in words |
| `pitfall` | common mistakes |
| `mlthread` | where the mathematics shows up in machine learning |
| `sources` | matching sections of the textbooks |
| `chapterintro`, `chaptersummary`, `chapterplan` | chapter frame |
| `exercise` (+ `\hint`) | exercises of the book, numbered per chapter |

## Notation and conventions

- A tuple (vector or point of R^n given by numbers) has round brackets
  and commas; a matrix has square brackets (`bmatrix`, `bsmallmatrix`) and
  no commas, rows included. A vector has a column, it is not one: no
  transposed tuple, and a column of numbers only inside a product of
  matrices.
- Manifolds are Hausdorff and second countable, with a maximal smooth
  atlas; "smooth" means C^infinity. Chapters 1–3 work in R^n, Chapter 4
  on are abstract.
- Tangent vectors are first classes of curves, then derivations.
- Sums are written out until Chapter 12; the summation convention is
  used from Chapter 12 on.
- Curvature: R(X,Y)Z = ∇_X∇_YZ − ∇_Y∇_XZ − ∇_[X,Y]Z,
  Rm(X,Y,Z,W) = ⟨R(X,Y)Z,W⟩, K(u,v) = Rm(u,v,v,u)/|u∧v|², so that the
  round sphere has K = +1 (Lee's conventions).
- Lie groups: `\sk{\omega}` is the skew matrix of ω ∈ R³; twists of
  SE(3) are (ρ, ω); `\Ad`, `\ad`. In Chapter 18, `\Exp` and `\Log` map
  R^m to the group, with right perturbations X ⊕ τ = X Exp(τ).
- `\grad`, `\Hess`, `\divg`, `\Exp`, `\Log`, `\dist`, `\vol`, `\Ric`,
  `\scal`, `\Lie` (Lie derivative), `\intp` (interior product), `\dd V`
  (volume form), `\de` (exterior derivative and differential).

## Proofs and figures

- Proofs are written step by step. A proof longer than a few lines is
  cut into labelled steps (`\emph{Step 1: title.}`), each saying what it
  proves before proving it. Most proofs start by saying why the result
  should be true and how the argument goes.
- A figure accompanies every definition or result that has a picture.
  Figures are drawn with TikZ or pgfplots in the source, and are
  labelled `prefix:fig:...`.
- Data of figures that are read quantitatively are computed by a script
  `tools/<name>_data.py` (NumPy only, seeded random generators), which
  writes `book/figures/*.dat` and `book/figures/*.tex` (macros for the
  numbers quoted in captions). Numbers in captions come from these
  macros, never typed by hand. The continuous integration reruns every
  script and checks that the committed files are unchanged. File names
  in `book/figures` must stay distinct when case is ignored.

## Writing

- Explain before formalising: motivation, then definition, then result
  and proof, then an example.
- A definition only defines. When a definition relies on a fact, the
  fact gets its own statement and proof.
- Every result that is stated is proved; a result that is only quoted is
  attributed.
- Nothing is copied from the textbooks: statements, proofs and exercises
  are written in our own words, and a textbook is cited where it is
  followed.
- LaTeX sources are wrapped at 80 columns.

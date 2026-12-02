# Phase 5H — Numerical Analysis Track (MATH 105A/B, MATH 107)

Drawn from UCI's Computational Physics concentration. This is the track that most directly supports quantum-computing simulation and algorithm work.

## Prereqs

- [PHYSICS 53](../../../../physics/notes/phase-3-math-methods-modern/3d-physics-53-computational), linear algebra.

## Learning objectives

- **105A (Numerical Analysis I)**: error analysis, root-finding, interpolation, numerical differentiation/integration.
- **105B (Numerical Analysis II)**: numerical ODE solvers (Runge-Kutta, multistep), stability, PDE methods (finite difference, finite element at a preview level).
- **107 (Numerical Linear Algebra)**: LU, QR, Cholesky, eigenvalue algorithms (power, Lanczos, Arnoldi), SVD, iterative solvers (CG, GMRES), conditioning.

## Primary resources

- **[MIT 18.303 numerical PDE path](../../../external-courses/mit-18-303-linear-pdes-fall-2014.md#choose-a-learning-path)** — use the finite-difference, stability, and FEM blocks for the PDE objectives, with selected Spring 2026 MIT notes and a solver checked against an analytical benchmark.
- **Trefethen & Bau — *Numerical Linear Algebra*** (gold standard for 107).
- **Burden, Faires, Burden — *Numerical Analysis*** (105A/B).
- **Heath — *Scientific Computing***.
- **Golub & Van Loan — *Matrix Computations*** (reference).

## Deliverables

- A small numerical library under [`phys/common/`](../../../../physics/phys/common) with tested implementations of QR, CG, and an RK4 integrator.

## Exit criteria

- Implement QR and SVD from scratch and compare to NumPy.
- Solve a stiff ODE with an implicit method; explain why explicit RK4 fails.
- Diagonalize a sparse Hamiltonian with Lanczos.

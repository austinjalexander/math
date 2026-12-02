# Phase 3H — Probability & Statistics

Not part of the UCI Physics B.S. core requirements, but a genuine prereq for statistical physics, experimental error analysis, and the entire quantum-information layer. Scheduled here (rather than as a Phase 6 overlay) so it precedes the courses that actually use it.

Tagged in [`docs/CURRICULUM.md`](../../../../physics/docs/CURRICULUM.md) as §13A. Checkboxes live in [`PROGRESS.md`](../../../../physics/PROGRESS.md) under §13A.

## Prereqs

- Calculus I–II complete (integrals, limits, series).
- Linear algebra ([`3a`](../../phase-2-calculus-linear-algebra/linear-algebra/README.md)) complete or in progress — needed for covariance matrices, Markov-chain transition matrices, and the probabilistic structure of measurement in QM.

## Learning objectives

- Probability spaces, events, conditional probability, independence.
- Random variables (discrete and continuous), distributions, CDFs/PDFs.
- Expectation, variance, covariance, correlation, moment-generating functions.
- Common distributions: Bernoulli, binomial, Poisson, geometric, uniform, exponential, Gaussian.
- Multivariate Gaussians; marginal and conditional distributions; linearity of expectation.
- Law of large numbers, central limit theorem — and when they fail.
- Point estimation (MLE, method of moments); confidence intervals; basic hypothesis testing.
- Bayesian thinking: priors, likelihoods, posteriors, Bayes factors.
- Markov chains: transition matrices, stationary distributions, eigenvalue interpretation.
- **QC-relevant bridge:** probability over a Hilbert space, Born rule as a probability measure, classical vs quantum probability.

## Primary resources

- **Default opening reading, December 1 preference:** [Events, axioms and counting](01-probability-spaces/README.md) — concise original notes, 14 required problems including an original MIT transfer problem, separate checked solutions and a local 15-minute exit test. First proposed task: notes §§1–3 and problems 1–3 in 20 minutes. No calculus required for this finite-model entry. Use *Probability!* selectively as a reference rather than assigning continuous reading; later course prerequisites remain.

- **[CU Boulder / Coursera — Foundations of Probability and Statistics learning path](coursera-foundations/README.md)** — requested November 30, 2026; selected provider sequence for probability, chains/Monte Carlo and estimation, with MIT benchmarks and measurement applications. Public outlines mapped; December 1 screenshots show Axioms of Probability at 0:01 / 19:30 and the Intro to Probability video checked. Book stop: Concept 1.2, Multiplication Rule. Use the concise local unit as default reading; *Probability!* online beta is a selective reference. Calculus/programming readiness and actual book-reading completion remain unverified. Keep the full parent exit coverage below, including Bayesian, testing and quantum-probability gaps. [Provider record](../../../external-courses/cu-boulder-foundations-probability-statistics.md).

- **Blitzstein & Hwang — *Introduction to Probability*** — primary. Excellent physical/stochastic intuition; used by Harvard Stat 110.
- **Harvard Stat 110** ([course site](https://projects.iq.harvard.edu/stat110), [YouTube playlist](https://www.youtube.com/playlist?list=PL2SOU6wwxB0uwwH80KTQ6ht66KWxbzTIo)) — Blitzstein's own lectures.
- **Pitman — *Probability*** — alternative, more example-driven.
- **Wasserman — *All of Statistics*** — stretch, for faster statistical inference coverage once probability is solid.

- **MIT 18.05 — Introduction to Probability and Statistics.** The archived Open Learning Library run supplied November 13, 2026 offers original problems, concept questions and R studios. Preview counting in Week 1 when an application slot opens. MIT lists 18.02 before the full course. Use the corresponding Spring 2022 OCW edition for the public slides and assignments. Learner activity in the OLL run is unreported. [OLL course outline](https://openlearninglibrary.mit.edu/courses/course-v1:MITx+18.05r_10+2022_Summer/course/) · [OCW materials](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/)

## Exit criteria

- Solve a multi-step conditional-probability problem (Bayes update, conditioning chain) without reaching for formulas.
- Compute $E[X]$, $\text{Var}(X)$, and $\text{Cov}(X, Y)$ for both discrete and continuous joint distributions.
- State and apply the CLT; produce a normal approximation with an error estimate.
- Derive the MLE for a simple parametric family (e.g., exponential with rate $\lambda$), and interpret it against a Bayesian posterior with a conjugate prior.
- Write a small Python notebook that simulates a Markov chain and confirms convergence to its stationary distribution via the dominant eigenvector of the transition matrix.
- Explain, in your own words, how the Born rule $|\langle\psi|\phi\rangle|^2$ differs structurally from a classical probability measure.

## Suggested subtopic breakdown

The first finite-model unit is authored; later units remain to author with `author-module`. Conditional probability and broader independence work extend beyond its current scope:

1. [01-probability-spaces](01-probability-spaces/README.md) — sample spaces, events, axioms and counting; conditional probability and an independence bridge remain later work.
2. `02-random-variables` — discrete and continuous, CDFs, PDFs, transformations.
3. `03-expectation-variance` — moments, MGFs, inequalities (Markov, Chebyshev).
4. `04-common-distributions` — Bernoulli/binomial/Poisson/geometric; uniform/exponential/Gaussian; when each applies.
5. `05-joint-and-multivariate` — joint distributions, covariance, multivariate Gaussians.
6. `06-limit-theorems` — LLN, CLT, concentration intuition.
7. `07-estimation-and-inference` — MLE, method of moments, confidence intervals, basic hypothesis testing.
8. `08-bayesian` — priors, posteriors, conjugate families, Bayesian decision theory.
9. `09-markov-chains` — transition matrices, stationary distributions, mixing.
10. `10-probability-for-qc` — Born rule as a probability measure, POVMs as generalized measurements, classical vs quantum probability (short capstone).

## Connections forward

- **Computational physics / optics:** the [physics Monte Carlo strand](../../../../physics/notes/phase-3-math-methods-modern/3d-physics-53-computational/monte-carlo-track.md) uses independence, expectation, variance, distributions, and the CLT before photon transport; bring these specific foundations forward as readiness allows. Its later thermal MCMC also needs Markov chains and autocorrelation analysis.
- **Phase 3E (Thermal, PHYSICS 60)**: basic statistical distributions appear directly; probability here makes the Maxwell-Boltzmann derivation mechanical rather than mysterious.
- **Phase 4F (Statistical physics, PHYSICS 115A)**: this course is mostly probability in thermodynamic clothing. Ensembles are measures on microstate spaces; partition functions are normalizing constants.
- **Phase 2E / Phase 4G (labs)**: error propagation is a covariance computation; least-squares fitting is a Gaussian MLE.
- **Phase 4E and 5A/B (QM I–III)**: measurement outcomes are random variables; expectation values are honest-to-God expectations.
- **Phase 6 (QC overlay)**: error correction thresholds, decoherence rates, and algorithm success probabilities are all probabilistic statements.

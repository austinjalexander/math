# MIT 18.445 — Introduction to Stochastic Processes

- Origin: [MIT OCW Spring 2015](https://ocw.mit.edu/courses/18-445-introduction-to-stochastic-processes-spring-2015/), Hao Wu. Planned November 12, 2026 as a mathematical path for Markov chains, random walks and mixing.
- Primary materials: public [syllabus](https://ocw.mit.edu/courses/18-445-introduction-to-stochastic-processes-spring-2015/pages/syllabus/), [lecture notes](https://ocw.mit.edu/courses/18-445-introduction-to-stochastic-processes-spring-2015/pages/lecture-notes/) and [five assignment groups with solutions](https://ocw.mit.edu/courses/18-445-introduction-to-stochastic-processes-spring-2015/pages/assignments/). For Sets 1–3, use the assigned first edition of Levin, Peres and Wilmer's *Markov Chains and Mixing Times*. The [author's edition page](https://pages.uoregon.edu/dlevin/MARKOV/) and a [readable first-edition PDF](https://www.stat.berkeley.edu/~aldous/260-FMIE/Levin-Peres-Wilmer.pdf) are available. Sets 4–5 have public prompts. No matching recording or public exam prompts located.
- Reading, viewing, attempts and mastery are unestablished.

## Staged learning path

MIT expects 18.440 or 6.041SC-level probability. Bring transition matrices and conditional expectation from [Phase 3H](../notes/phase-4-analysis-probability/probability-statistics/README.md). For an initial 45-minute session after readiness, read Lecture 2 and compute the stationary distribution of a small irreducible chain, replacing the corresponding Phase 3H session.

1. **Finite chains and mixing, Lectures 1–7.** Use Sets 1–2. Check stationarity, detailed balance, periodicity and convergence separately. Compare a simulated distribution to the exact iterated distribution and quantify distance to stationarity.
2. **Random walks and hitting times, Lectures 8–13.** Use Set 3. Solve a hitting-time problem by first-step analysis and check it with independent simulated paths. Distinguish finite network properties from countable-state recurrence.
3. **Martingales and branching, Lectures 15–19.** Use Set 4 and the Lecture 19 notes. Verify the hypotheses of optional stopping or convergence before applying a theorem. Use a finite stopped walk as a worked check.
4. **Poisson processes and continuous-time chains, Lectures 20–24.** Use Set 5 and derive a generator and stationary distribution for a small birth–death model. Compare this block with [6.262](../../physics/external-courses/mit-6-262-discrete-stochastic-processes-spring-2011.md) for the engineering treatment.

For optional earlier video support, pair [6.262 videos](https://ocw.mit.edu/courses/6-262-discrete-stochastic-processes-spring-2011/video_galleries/video-lectures/) 7–8 with finite-chain basics, 17–20 with countable chains, and 23–24 with martingales. Topic-level matches are provisional. Use 18.445's notes for its mixing-time and network arguments.

## Pacing and evidence

Proposed 20–30 hours for finite chains and network random walks, or 70–100 hours for the broader route and a small simulation project. Reuse the transition-matrix and random-walk work in [thermal Monte Carlo](../../physics/notes/phase-3-math-methods-modern/3d-physics-53-computational/monte-carlo-track.md) and 6.262. Reserve a fresh original assignment item after checking the prompt, or a topic-matched 6.262 exam item with its origin stated. Verify timing, aids and scoring when activated. MIT's published course schedule mentions exams and the syllabus lists a project. Use the available assignments as the practice benchmark.

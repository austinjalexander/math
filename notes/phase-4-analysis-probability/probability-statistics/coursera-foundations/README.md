# Foundations of Probability and Statistics — learning path

Created November 30, 2026 at the learner's request for [CU Boulder's Coursera specialization](https://www.coursera.org/specializations/foundations-probability-statistics). Use its three courses as the selected provider sequence supporting [Phase 3H](../README.md), with original MIT work as the academic benchmark. [Provider/access/source record](../../../../external-courses/cu-boulder-foundations-probability-statistics.md) · [learner work](learner-work.md).

Goal: reason about uncertain measurements, model evolving random systems, and estimate physical parameters with defensible uncertainty. Applications connect to [photon-transmission Monte Carlo](../../../../../physics/notes/phase-3-math-methods-modern/3d-physics-53-computational/monte-carlo-track.md), optical measurement and later statistical physics. Status: **Course 1/module 1 active**, supported by November 30 screenshots. Introductory lesson access is shown; quantitative readiness, assignments and grades remain unverified.

## Default reading — updated December 1, 2026

The learner dislikes the book’s presentation and requests original local learning material drawing selectively on its useful ideas. Begin with [Events, axioms and counting](../01-probability-spaces/README.md): concise notes, focused worked examples, 14 required problems including MIT transfer practice, separate checked solutions and a later local exit test. Use the book for targeted source checks rather than continuous assigned reading. Future units will follow the same approach as the learner reaches them; the entire specialization has not been authored. Preserve the last actual book stop independently.

## Readiness and study method

The provider specifies calculus through **Calculus II**, preferably multivariable calculus, and some R or Python programming. Course 2 assumes a prior basic probability course. These are substantial mathematical prerequisites despite the specialization's introductory title. Current learner evidence does not establish them.

Before quantitative study, check algebra, finite sums, derivatives, definite/improper integrals, elementary series and basic programming. Add double integrals before continuous joint distributions; matrix multiplication, linear systems and eigenvectors before advanced chain analysis; logarithms and optimization before estimation. Reuse [Calculus I](../../../phase-2-calculus-linear-algebra/differential-calculus/README.md), [Calculus II](../../../phase-2-calculus-linear-algebra/integral-calculus/README.md), [linear algebra](../../../phase-2-calculus-linear-algebra/linear-algebra/README.md) and existing diagnostics, verifying the actual blocking skill. A short readiness diagnostic establishes a starting point, not prerequisite mastery. A qualitative preview can begin earlier.

For each topic: study one manageable lesson/reading → attempt the provider practice → correct and explain it → complete matching MIT transfer practice when selected → record the exact stopping point. Prefer Python for local applications, but verify the actual provider notebook language before assigning work: public listings include R-only items in Courses 1 and 3 and paired R/Python items in Course 2. Do not presume a Python alternative or require both language versions. Preserve required provider work if pursuing its credential.

**Course 1 textbook identified November 30:** [Probability! — online beta](https://bookdown.org/probability/beta/), named in the course resources screenshot. The preface describes Matt DosSantos DiSorbo's thesis project with Joe Blitzstein; this is distinct from Blitzstein/Hwang's textbook. Retain the online source for selective context and any explicit provider reading requirements; the December 1 local-reading preference above governs the proposed self-study sequence. The current displayed book position is [Chapter 1 → Naive Probability](https://bookdown.org/probability/beta/counting.html#naive-probability), not evidence of completed chapter reading. Focus first on when equally likely outcomes justify a counting ratio. [Identity, library search and evidence](../../../../external-courses/cu-boulder-foundations-probability-statistics.md#textbook-identity-access-and-reading). Track book reading, course-PDF reading and viewing independently; actual slide files and later-course texts remain unverified.

## Sequence

Module numbers include onboarding and retain the provider's displayed order. The paraphrased module map below covers all **18 modules** from the public outlines inspected November 30. Lesson-level mappings remain provisional. Outputs are proposed local practice; they are not unseen provider assignment requirements.

### 0. Orientation and readiness — 2–3 hours

Locate the course resources, assessment/AI policies and notebook requirements. The subsequent screenshot establishes an introductory video position; resume as specified below instead of restarting orientation. Select one recurring application: estimating transmission through an idealized optical sample. Preserve existing study and schedule prerequisite repair explicitly if needed. The original 30-minute proposal remains below as history, not a completed task.

### 1. Probability foundations — 50–65 hours

Source: [Course 1](https://www.coursera.org/learn/probability-theory-foundation-for-data-science). The specialization card estimates **43 hours**.

- **M1:** descriptive summaries, probability axioms and counting.
- **M2:** conditioning, Bayes updates and independence.
- **M3:** discrete variables, expectation and variance.
- **M4:** continuous models and normal-distribution calculations.
- **M5:** joint distributions, covariance and correlation.
- **M6:** central-limit reasoning and approximations.

Connect sample spaces to measurement outcomes, distinguish an assumed model probability from an observed fraction, and explain when independence is defensible. Reuse the existing [guided photon-count work](../../../../../physics/notes/phase-3-math-methods-modern/3d-physics-53-computational/01-monte-carlo-estimators/learner-work.md#october-27-2026--opening-calculation-completed): the 30% calculation is complete; the next finite-batch reasoning question is pending.

Proposed output: an annotated distribution/model choice, a checked expectation/variance calculation, and repeated simulated transmission batches with an uncertainty interpretation. Follow the existing [estimator module](../../../../../physics/notes/phase-3-math-methods-modern/3d-physics-53-computational/01-monte-carlo-estimators) for its required work and exit gate, counting shared practice once. Use [MIT 18.600 original problem sets](https://ocw.mit.edu/courses/18-600-probability-and-random-variables-fall-2019/pages/assignments/) for matching probability depth after item inspection.

### 2. Markov models and simulation — 38–50 hours

Source: [Course 2](https://www.coursera.org/learn/discrete-time-markov-chains-monte-carlo-methods). The specialization card estimates **33 hours**. Begin after probability readiness and the matrix skills needed by the selected topic.

- **M1:** onboarding and notebook setup.
- **M2:** transition models, basic calculations and absorption.
- **M3:** communicating classes, recurrence, periodicity and limits.
- **M4:** equilibrium probabilities and first-step calculations.
- **M5:** random sampling, rejection methods and MCMC.
- **M6:** rewards, decisions and policy calculations.

Proposed output: a small state-transition model with explicit row/column conventions; analytic stationary probabilities checked against simulations; a counterexample showing why stationarity alone does not guarantee convergence. Then compare an MCMC estimate against a simple known target and discuss correlated samples, burn-in and uncertainty. A histogram alone does not establish mixing or independent draws.

Keep M6 in the full specialization route; for physics preparation it is a secondary decision-model application. Reuse the [existing stochastic-process course map](../../../../external-courses/mit-18-175-theory-of-probability-spring-2014.md#related-mit-opencourseware-courses) for later MIT Markov-chain benchmarks. Thermal MCMC requires separate physics preparation; this course does not supply it.

### 3. Statistical estimation — 35–47 hours

Source: [Course 3](https://www.coursera.org/learn/statistical-inference-for-estimation-in-data-science). The specialization card estimates **29 hours**. Probability, calculus/optimization and sampling-distribution readiness are the dependencies; finishing every Markov/decision topic is not a mathematical prerequisite for estimation.

- **M1:** course orientation.
- **M2:** estimator properties, sampling distributions and moments.
- **M3:** likelihood-based estimation and error comparisons.
- **M4:** asymptotic behavior and information bounds.
- **M5:** normal-based intervals for means and their differences.
- **M6:** intervals for proportions, variances and other targets.

Proposed output: derive and check a simple parameter estimate, compare bias/variance or mean-squared error across repeated synthetic datasets, and test interval coverage by simulation. Explain assumptions and repeated-sampling meaning. Keep random measurement variability, calibration bias and model error distinct.

Use [MIT 18.05 practice](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/pages/problem-sets/) and its [exam archive](https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/pages/exams/) for selected inference benchmarks once actual items are inspected. Bayesian inference and hypothesis testing need additional matching study; the supplied specialization does not establish full Phase 3H coverage.

### 4. Measurement synthesis and review — 5–10 hours

Combine previous outputs into one reproducible report: estimate an optical transmission probability from explicitly labeled synthetic data, quantify uncertainty, compare an analytic result with simulation and state the model's limitations. Include a short chain-sampling comparison if applicable, distinguishing correlated and independent sampling. Save seeds, sample sizes, assumptions and software versions. This is a proposed computational application; no experimental measurements or instrument validation are implied.

## Coverage limits and assessment

The strongest public-outline fit is probability/distributions, expectation/covariance, introductory chains, simulation and estimation/intervals. Phase 3H also requires hypothesis testing, broader Bayesian inference/Bayes factors, multivariate Gaussian and moment-generating-function depth, CLT limitations/error control and the Born-rule bridge. Verify these separately rather than crediting the whole module for provider completion. Reuse the existing parent objectives and [mastery policy](../../../../../physics/docs/agents/tutoring.md#mastery-gate).

MIT sources provide depth checks, not a second complete homework track. Before each quantitative block activates, inspect exact original prompts, select practice by objective, reserve unseen exam items, and record item IDs, permitted aids, timing, rubric and a local pass threshold in the learner log. Keep checked solutions separate and closed during first attempts. No new exam items are assigned or reserved by this roadmap. Detailed local lessons/required work and concrete timed assessments remain to author where existing modules do not supply them.

Completion requires corrected required work, a passed timed unaided exit assessment and a dated learner-authored 2–4 sentence reflection for each claimed local topic. Provider grades and credentials are recorded independently. Existing learner work and pending diagnostics retain their own conditions and exposure history.

## Workload and next action

The proposed blocks sum to **130–175 hours after prerequisite readiness**. The three provider cards total **105 hours**; the larger local allowance includes selected transfer practice, corrections, review and synthesis. Major prerequisite repair, access/setup problems and repeated assessments extend it. This expands the historical 60-hour Phase 3H inventory if activated; it is not 130–175 extra hours plus that same overlapping inventory. Reconcile reused Monte Carlo/math work once. The provider's banner/FAQ calendar estimates differ; neither is an adopted completion date.

Retain the shared **8–10 total hours/week**, pending reconfirmation. Start one block at a time in place of overlapping probability/computation study. The first preview replaces another application preview in the existing two-hour application slot. A future recurring allocation needs an explicit within-budget tradeoff; preserve current chemistry, materials and optics positions.

**Current resume — December 1 update:** [Axioms of Probability](https://www.coursera.org/learn/probability-theory-foundation-for-data-science/lecture/Y0Amk/axioms-of-probability) at **0:01 / 19:30**; Intro to Probability now displays completed. Book stop: Chapter 1 → Naive Probability → Concept 1.2, Multiplication Rule. At the learner’s request, use [the concise local unit](../01-probability-spaces/README.md) as default reading and the book as a selective reference. **Next proposed task: 20 minutes on notes §§1–3 and problems 1–3**, replacing overlapping course reading. Video continuation is an alternative; do not add a continuous-book assignment. New material has not been studied, and readiness/mastery remain pending. [Evidence and preference](../../../../external-courses/cu-boulder-foundations-probability-statistics.md#december-1-2026--axioms-stop-and-local-reading-preference). Earlier November 30 positions remain in canonical history.

**Original first task — 30 minutes, proposed before screenshots:**

1. **10 minutes:** open Course 1, module 1; locate its resources, assessment policy and notebook language. Record actual access or the blocker.
2. **10 minutes:** preview *Intro to Probability* if accessible; otherwise use the public outline. Identify a possible measurement outcome and one uncertainty question without claiming a finished lesson.
3. **10 minutes:** record the exact lesson/page/timestamp and earliest calculus/programming gap in [learner work](learner-work.md). Use that to choose a focused readiness check before the first quantitative assignment.

**Optional next video:** [MIT probability models and axioms](../../../../../physics/videos/youtube/j9WZyLZCBzs/notes.md), from the 2010 lectures used with the 2013 6.041SC materials. At the next probability preview, spend up to 20 minutes rather than adding another preview. Explain the difference between a sample space and a probability law, and name each for the transmission model. This is an official-outline-based recommendation; no playback, captions, completed viewing or timestamp boundary is claimed.

Return after the current video/reading segment, a notebook/access update, a prerequisite milestone or a substantive question/attempt. The MIT video remains an optional later companion; the current Coursera segment is the next viewing task. No recurring schedule or fixed review date is created.

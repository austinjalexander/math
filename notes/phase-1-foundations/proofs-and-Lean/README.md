# Mathematical proofs — learning path

Learn to turn definitions and assumptions into justified conclusions, write readable proofs, and use Lean 4 to inspect the same reasoning formally. This supporting mathematics strand begins alongside elementary algebra and continues into calculus and linear algebra. It is a self-study addition, not a UCI course requirement.

Added October 20, 2026. No dedicated proofs path existed in the curriculum; earlier proof-oriented references remain useful. Learner proof-writing and Lean experience are unknown.

## Prerequisites and placement

- Begin with signed integers, substitution, and simple symbolic manipulation from [algebra](../precalculus/01-algebra/README.md). Check readiness rather than treating that module as complete.
- Stages 1–5 need no calculus. Introduce them as useful alongside foundations; completing this entire path is not a condition for starting calculus or optics.
- Stage 6 waits for the relevant [calculus](../../phase-2-calculus-linear-algebra/differential-calculus/README.md) or [linear algebra](../../phase-2-calculus-linear-algebra/linear-algebra/README.md) concepts. Formalizing advanced analysis waits for its mathematical prerequisites.

## Staged route

1. **Statements, definitions, and direct proofs — 4–6 hours.** Read a claim's domain, assumptions, and conclusion; distinguish examples from proofs; use definitions of parity and divisibility; disprove a false claim with a counterexample. Output: [entry module](../01-statements-direct-proofs/README.md) with 14 required problems, a separate key, and a 15-minute unaided exit test. Lean companion: recognize hypotheses and a goal; introduce an assumption and apply an implication.
2. **Logic and quantifiers — 6–8 hours.** Translate “and,” “or,” “not,” implication, and “if and only if”; distinguish universal from existential claims; negate quantified statements and explain why quantifier order matters. Output: translations, truth-table checks, and witness/counterexample arguments. Lean companion: conjunctions, disjunctions, `intro`, `constructor`, `cases`, and explicit witnesses.
3. **Choosing a proof strategy — 6–8 hours.** Write direct, contrapositive, contradiction, and case proofs; prove both directions of an equivalence; identify circular reasoning and unjustified division. Output: two approaches to a parity/divisibility claim and a critique of a flawed proof. Lean companion: `have`, `apply`, `rw`, and structured case splits; explain any use of classical reasoning.
4. **Induction and recursive reasoning — 6–8 hours.** State a base case, induction hypothesis, and induction step; prove a finite-sum identity and an inequality; distinguish ordinary from strong induction. Output: two induction proofs and a repaired proof with a missing base case. Lean companion: induction on natural numbers, with explicit base and successor goals. Reuse an appropriate Natural Number Game exercise when it fits.
5. **Sets, functions, and relations — 8–10 hours.** Prove a subset inclusion and set equality; establish injectivity/surjectivity from definitions; prove a composition result; check equivalence-relation properties. Output: elementwise set proofs, a function proof, and a counterexample to an invalid converse. Lean companion: extensionality, membership, function definitions, and simple Mathlib lemma searches.
6. **Transfer to scientific mathematics — 8–12 hours.** Once the host topics are ready, prove a kernel/subspace property in linear algebra and a simple sequence-limit statement using an explicit bound. Identify assumptions in a physics derivation and distinguish an exact theorem from an approximation or empirical model. Output: a small portfolio containing written proofs, counterexamples, and two corresponding Lean proofs, with assumptions and toolchain recorded.

Stages 2–6 are a roadmap: detailed local lessons, required problem sets, and timed exit tests must be authored before their mastery gates can be assessed. The entry module is ready to study. Generated files and game completion alone do not establish mastery.

## How Lean fits

Use [the Lean companion](lean-guide.md) alongside written reasoning: explain a proof in ordinary mathematical language, formalize a small part, inspect each goal, then explain the result without the script. Early work should expose the reasoning before introducing broad automation. Lean checks the formal statement supplied; choosing the right assumptions and interpreting a physical model remain part of the mathematical work.

The primary entry material is the local module. The companion links current official tutorials, the Natural Number Game, and later Mathlib material. It does not assign a second full programming course.

## Time and next session

The six blocks total **38–52 estimated study hours**, including reading, written practice, correction, assessment, and roughly 6–10 hours of Lean practice distributed across the path. Prerequisite repair is additional. These hours are outside the historical physics inventory estimate; subtract reused host-course proof work when refining the combined total.

Inside the existing 8–10-hour week, choose a **30–45-minute proof session** within the foundation allocation, replacing the same amount of other foundation enrichment. Keep required prerequisite repair and the unfinished MIT readiness check primary. Do not add this path on top of the existing schedule or replace the optical-application slot automatically. A session can contain a readiness check, one short proof attempt, and an explanation; Lean can occupy 10 minutes of that session once the written reasoning is clear.

First task when this strand is selected: check integer/algebra readiness, open [the entry README](../01-statements-direct-proofs/README.md), and attempt problems 1–3. No session, time spent, or learner success has been recorded.

## Evidence and connections

Record attempts, assistance, corrections, actual elapsed assessment time, and the learner's own dated 2–4 sentence reflection in a learner-work or reflections file when work occurs. Use [PROGRESS.md](../../../../physics/PROGRESS.md#mathematical-proofs-and-lean-self-study) and the [shared mastery gate](../../../../physics/docs/agents/tutoring.md#mastery-gate). Track written-proof mastery and Lean practice separately; a compiler result does not replace an unaided written assessment.

This path supports definitions and convergence in calculus, subspaces and linear maps in linear algebra, probability arguments, and assumption checking in mathematical physics. See [resources](../../../../physics/RESOURCES.md#mathematical-proofs-and-lean) and [study-plan placement](../../../../physics/STUDY_PLAN.md#mathematical-proofs-and-lean--added-october-20-2026).

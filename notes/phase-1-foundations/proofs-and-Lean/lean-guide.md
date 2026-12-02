# Lean 4 — proof-learning companion

[Lean](https://lean-lang.org/) is a programming language and proof assistant. Here its role is to make hypotheses, goals, definitions, and missing proof steps visible while learning [mathematical proofs](README.md).

## Start small

The official [Learn Lean hub](https://lean-lang.org/learn/) recommends the [Natural Number Game](https://adam.math.hhu.de/#/g/leanprover-community/nng4) for beginners. Use a short browser session to learn how a proof goal changes; explain each move in words. The game uses a teaching dialect, so its permitted tactics and available lemmas may differ from a normal Lean project.

Public documentation and links were inspected October 20, 2026. The game server requires JavaScript; gameplay, learner access/progress, and saved game state were not inspected. No Lean installation or successful local compilation is recorded. Use [the official installation guide](https://lean-lang.org/install/) when local setup is wanted; it currently recommends VS Code with the Lean 4 extension and its setup guide.

## Route alongside the math

- **Stages 1–2:** learn the distinction between a proposition (`Prop`) and a proof of it. Read local hypotheses and the goal. Use `intro` to assume the premise of an implication and `exact` to provide a proof of the current goal.
- **Stage 3:** split a proof into justified intermediate steps and apply known implications. Consult the official [tactics tutorial](https://lean-lang.org/theorem_proving_in_lean4/Tactics/) for syntax. Prefer short explicit steps before automation.
- **Stage 4:** express an induction proof after identifying its mathematical base case and induction hypothesis.
- **Stages 5–6:** consult [Mathematics in Lean](https://leanprover-community.github.io/mathematics_in_lean/) for examples with sets, functions, and later linear algebra. Use each resource's own project/toolchain instructions; do not mix snippets from Lean 3 and Lean 4 or assume tutorial-specific tactics are standard Lean.

The full [Theorem Proving in Lean 4](https://lean-lang.org/theorem_proving_in_lean4/) is a reference for syntax and proof concepts as needed. Advanced type theory and a full functional-programming course can wait; the immediate objective is to explain and check small mathematical arguments.

## First practice task

After a written proof of implication transitivity, represent this claim in Lean: given propositions $P,Q,R$, a proof of $P\to Q$, and a proof of $Q\to R$, prove $P\to R$. Name the hypotheses, introduce a proof of $P$, and show how each implication is used. A worked version is kept in the entry module's [separate solutions](../01-statements-direct-proofs/earlier-physics-variant/solutions.md#lean-companion--implication-transitivity).

Do this during ordinary practice, after attempting the written argument. The written exit assessment remains unaided and uses no Lean environment.

## What to save

For each actual Lean session, save the theorem statement, `.lean` source when applicable, Lean version, project/library versions, imports, diagnostics, and assistance used. Record browser/game level or exact tutorial stopping point separately from written work. Treat a proof as checked only after it runs with no unsolved goals or errors and no `sorry`, `admit`, or added axioms standing in for the intended argument. State inherited assumptions when they matter. Explain in words why the checked statement matches the intended claim.

A game score, generated script, or use of automation is tool-practice evidence. Written mastery still needs corrected required problems, the timed unaided assessment, and the learner's own reflection. No progress has been inferred from adding this guide.

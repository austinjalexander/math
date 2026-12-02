# Events, axioms and counting — notes

Prerequisites: fractions, percentages and elementary multiplication. Start with §§1–3; pause to try problems 1–3 before continuing. The aim is a usable measurement model, with assumptions you can check.

## 1. Specify what one outcome records

A **sample space**, written $\Omega$, lists all outcomes in the model. An **event** is a subset of that list. Decide what one trial records before assigning numbers.

**Example.** A simplified photon model records exactly one label: transmitted $T$, reflected $R$, or absorbed $A$. Then $\Omega=\{T,R,A\}$. The event “not absorbed” is $\{T,R\}$.

**Check.** Those labels cover the stipulated model and cannot occur together for one trial. If the real apparatus also loses photons without recording them, add an outcome or explain the conditioning; do not quietly treat this ideal model as a calibrated instrument.

Three outcomes do **not** imply probability $1/3$ each. A list says what can happen. A probability law says how much weight each event receives.

## 2. Combine events carefully

For events $E$ and $F$:

- $E\cup F$: $E$ **or** $F$, including both.
- $E\cap F$: $E$ **and** $F$.
- $E^c$: outcomes in $\Omega$ outside $E$.
- $\emptyset$: no outcomes. Events are **disjoint** when their intersection is empty.

**Example.** On a numbered six-outcome model, let $E=\{1,2,3\}$ and $F=\{3,4\}$. Then $E\cup F=\{1,2,3,4\}$, $E\cap F=\{3\}$ and $E^c=\{4,5,6\}$.

**Check.** The overlap appears once in the union. The complement depends on the specified sample space, not just on the event's name.

## 3. Give outcomes consistent weights

For the finite models here, the probability rules are:

1. $P(E)\geq0$ for every event.
2. $P(\Omega)=1$.
3. For disjoint events, $P(E\cup F)=P(E)+P(F)$.

The full third axiom is countable additivity over pairwise disjoint events. Its finite consequence is enough here. Probability zero need not mean logical impossibility in a later continuous model; do not generalize finite intuition without checking.

**Example.** Assign $P(T)=0.50$, $P(R)=0.35$ and $P(A)=0.15$. All weights are nonnegative and total one. Because $T$ and $R$ are disjoint labels, “not absorbed” has probability $0.50+0.35=0.85$.

**Check.** $0.85+0.15=1$. All event probabilities in this model lie between zero and one.

Since $E$ and $E^c$ partition $\Omega$, additivity and normalization give

$$
1=P(E)+P(E^c),\qquad P(E^c)=1-P(E).
$$

## 4. Subtract overlap when adding probabilities

Adding $P(E)$ and $P(F)$ counts their shared part twice. Partition the union into “only $E$,” “both,” and “only $F$,” then count each part once:

$$
P(E\cup F)=P(E)+P(F)-P(E\cap F).
$$

**Example.** In an explicitly specified pulse model, detector $D_1$ clicks with probability $0.60$, $D_2$ with $0.45$, and both click with $0.25$. At least one click has probability $0.60+0.45-0.25=0.80$; neither clicks with probability $0.20$.

**Check.** The four disjoint categories have probabilities $0.35$ (only $D_1$), $0.20$ (only $D_2$), $0.25$ (both) and $0.20$ (neither). They total one. These are model probabilities, not reported measurements.

Common mistakes: “or” usually includes both; add probabilities directly only for disjoint alternatives. Disjoint and independent mean different things. Independence requires $P(E\cap F)=P(E)P(F)$; positive-probability disjoint events fail that test. This unit only introduces that distinction; conditional probability follows later.

## 5. Count choices by counting branches

Suppose each of four light-source choices allows the same three filter choices. For each source there are three distinct pairs, so the total is

$$
3+3+3+3=4\times3=12.
$$

That is the **multiplication rule for counting**: when each partial choice has the stated number of continuations, multiply the counts. For several stages with $n_1,n_2,\ldots,n_r$ available continuations at each respective stage, the total is $n_1n_2\cdots n_r$. Each full path must identify one outcome exactly once.

**Example.** Select two distinct filters in order from five. There are five first choices and four remaining second choices, giving $5\times4=20$ arrangements.

**Check.** Fix one first filter and list its four allowed successors. Doing this for all five first filters enumerates 20 unique ordered pairs. Order is part of the outcome: “red then blue” differs from “blue then red.”

**Restriction example.** Source $U$ works with three filters, but source $V$ works with only two. The total is $3+2=5$, not $2\times3$. Unequal branch lengths need separate counts before adding.

**Check.** Explicitly list $(U,1),(U,2),(U,3),(V,1),(V,2)$. Nothing about this count requires random selection or probabilistic independence. Independence is needed for the separate formula $P(E\cap F)=P(E)P(F)$, not for counting allowed branches.

## 6. Turn a count into probability only with a model

For a finite sample space of $N$ **equally likely** outcomes, normalization gives each outcome weight $1/N$. An event containing $m$ outcomes therefore has

$$
P(E)=\frac{m}{N}=\frac{|E|}{|\Omega|}.
$$

Vertical bars here mean the number of elements, not absolute value of a probability.

**Example.** Choose uniformly among the 12 source/filter pairs above. Three pairs use a particular filter, so its probability is $3/12=1/4$.

**Check.** The three filters partition the pairs; their equal probabilities total one. If a selection program favors one filter, the same 12 allowed pairs remain, but their weights change. You must sum the relevant weights instead of using the counting ratio.

“Detected” and “not detected” are two event labels, not a reason to assign probability $1/2$. Ask what makes the elementary outcomes equally likely. A model choice is an assumption to justify, not a result of counting labels.

## Next connections

These finite ideas support [photon-transmission estimation](../../../../../physics/notes/phase-3-math-methods-modern/3d-physics-53-computational/01-monte-carlo-estimators) and measurement uncertainty. Relative frequencies from actual batches and specified model probabilities remain distinct. Bring conditioning, permutations/combinations and independent trials forward only when this language is secure.

## Exit test — 15 minutes

Without notes, solutions or tutor help, consider an instrument configuration chosen uniformly from every combination of source $S_1,S_2,S_3$, filter $F_1,F_2$, and mode $M_1,M_2,M_3,M_4$. Define an outcome and the sample space. Let $A$ mean “source $S_1$ and filter $F_2$” and $B$ mean “mode $M_1$.” Count the sample space, $A$, $B$ and $A\cap B$. Find $P(A\cup B)$ and $P((A\cup B)^c)$, explaining the overlap correction. State which probability axiom justifies the complement calculation and why the counting ratios would need reconsideration if the selection were not uniform. Show your reasoning. A basic calculator is allowed; record actual start/finish time and assistance.

Use the pass conditions in [README](README.md). This test is for a later unaided sitting; no test has started.

## References and source boundaries

- [Probability!, Chapter 1](https://bookdown.org/probability/beta/counting.html#naive-probability), online beta inspected December 1, 2026: useful finite-outcome, set and branch-counting ideas. The learner stopped at Concept 1.2 and requested a different presentation. These notes use original examples and explanations; no further book reading is required for this lesson.
- [MIT 6.041SC lecture 1](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/pages/unit-i/lecture-1/): formal-model and axioms benchmark. [Original Recitation 1](https://ocw.mit.edu/courses/6-041sc-probabilistic-systems-analysis-and-applied-probability-fall-2013/resources/mit6_041scf13_rec01/), problem 3, is required transfer practice. The PDF identifies Fall 2010; it is distributed in the Fall 2013 Scholar course. Its weighted finite model tests the equal-likelihood assumption. Prompt and official solution inspected; keep the key closed until an attempt.
- Inspected MIT Quiz 1 requires later random-variable or conditional/independence work. It does not supply a matching stand-alone assessment for every objective here. The local exit test fills that narrow gap without claiming MIT exam equivalence. Reserve Quiz 1 problem 2.1 for the later independence bridge; its learner exposure and assessment conditions must be checked before use, and its solution is not included here.
- Focused December 1 Roam search found the Probability hub and both saved MIT probability pages; their already inspected subtrees are recorded in the [course provenance](../../../../external-courses/cu-boulder-foundations-probability-statistics.md#roam-discovery--november-30-2026). They support reusing the MIT benchmark; no additional book or graph edit was adopted. This was not an exhaustive graph inventory.
- The Coursera lesson URL could not be fetched publicly (404). Its screenshot proves the displayed topic and stop, not an inspected transcript. These notes are aligned to the public module topic, not a reconstruction of the lecture.

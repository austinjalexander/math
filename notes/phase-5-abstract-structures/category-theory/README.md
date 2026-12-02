# Category theory learning paths — 5f

[Phase map](../README.md) · [Curriculum](../../../docs/CURRICULUM.md#5f-category-theory) · [Progress](../../../PROGRESS.md) · [Resources](../../../RESOURCES.md#category-theory-5f)

Category theory studies mathematical structures through their maps and composition. Start with small, explicit examples; use abstraction to explain a construction you can already compute. This plan has a shared core and three optional branches. Only the first module is fully authored; all later units below are plans, not available lesson sets or completed learning.

## Entry and readiness

For the first module, use the relevant parts of **1c**: sets, functions with specified domains/codomains, function equality, quantifiers, and a short direct proof. Basic function notation from **1b** is enough; calculus and trigonometry are unnecessary. Readiness is currently unknown. The existing [direct-proofs lesson](../../phase-1-foundations/01-statements-direct-proofs/README.md) helps with reasoning but does not supply the whole sets/functions bridge.

Before teaching, use a short diagnostic: evaluate a composite of two finite functions; identify a domain mismatch; compare two functions using their types and all their values; and explain why equality at a single input does not prove equality of functions on a general domain. This is an entry check, not a new assessment of all **1c**. Repair only observed gaps. Author a sets/functions bridge if needed; do not silently assume it already exists. Review injectivity, surjectivity, and bijections before unit 02.

Groups (**5b**), linear algebra (**2d/5a**), and topology (**5d**) provide later examples. They may be learned alongside category theory when a branch needs them. There is no requirement to finish phases 2–4 first.

## Shared core

Use the original local notes and problems as the primary exercise track. The numbered units are dependency steps within **5f**, not new curriculum IDs.

1. **Objects, arrows, and composition — authored.** [Start here](01-objects-arrows-composition/README.md). Specify hom-sets, compose typed arrows, prove identity and associativity laws for functions, and distinguish a graph from a category. Required work: 14 problems, an optional stretch, a 15-minute unaided test, and a learner-authored reflection. Estimate: 4–6 hours, including corrections.
2. **Isomorphisms, opposite categories, and small examples — planned.** After 01. Construct inverses, reverse arrows and composition, and build categories from preorders and monoids. Milestone: classify isomorphisms in a finite preorder and prove that a bijection is precisely an isomorphism in the category of sets. Estimate: 4–6 hours.
3. **Functors — planned.** After 02. Define object/arrow assignments, verify identity and composition preservation, and distinguish faithful, full, and essentially surjective. Milestone: construct and check a functor between two finite categories and refute a failed candidate. Estimate: 5–7 hours.
4. **Natural transformations and equivalence — planned.** After 03. Type each component, check naturality squares, compose transformations, and distinguish equivalence from equality/isomorphism of categories. Milestone: verify a natural transformation on a small example and explain a failed naturality square. Estimate: 5–7 hours.
5. **Universal properties, limits, and colimits — planned.** After 04. Prove existence and uniqueness of a mediating map; construct initial/terminal objects, products, coproducts, equalizers, and pullbacks in sets. Introduce diagrams and cones. Milestone: prove a pullback universal property and uniqueness up to unique compatible isomorphism. Estimate: 7–10 hours.
6. **Representability and Yoneda — planned.** After 05. Build hom-functors, track covariance/contravariance, prove the Yoneda correspondence, and use it to identify a represented construction. Milestone: give both maps of the correspondence and show they are inverse and natural. Estimate: 6–9 hours.
7. **Adjunctions and monads — planned.** After 06. Relate natural hom-set bijections to units/counits, verify triangle identities, and derive the monad of an adjunction. Milestone: work a free/forgetful example, then check a concrete monad's unit and associativity laws. Estimate: 8–12 hours. Add elementary monoids before the free-monoid example; groups are needed only for a free-group example.
8. **Core synthesis — planned.** After 01–07. Explain a new construction using functors, a universal property, and an adjunction, with a proof rather than just diagrams. Author a separate 30-minute unaided assessment and rubric before administering it. Estimate: 3–5 hours including corrections and reflection.

The core estimate is **42–62 hours**, not a weekly schedule or learner time record. Re-estimate later units when their lessons and rubrics are authored. The milestones specify intended evidence; they do not substitute for those future assessments. Complete **5f** only after all core units and the synthesis have their required corrected work, timed passes, and dated learner-authored reflections. One introductory pass does not complete the topic.

## Programming branch

**Entry:** core 01–05 plus basic functional programming: immutable values, total functions, higher-order functions, and algebraic data types. No language or compiler is required for 01. Use mathematical total functions as the model; actual languages can add effects, nontermination, and other behavior that needs separate treatment.

Use [Bartosz Milewski's author-hosted series](https://bartoszmilewski.com/2014/10/28/category-theory-for-programmers-the-preface/) as the primary outside exposition. Your [saved video checkpoint](https://roamresearch.com/#/app/omnia-aja/page/YYYRNubpY) is lecture **1.1 at 4:06**; it is historical, with no study date or assessed work established. The written opening chapter was inspected December 1, 2026; the video page could not be fetched.

Planned sequence: products/coproducts as data types → functor laws → natural transformations → core 06–07 → monads and Kleisli composition. Use one law-based exercise track; do not add every video challenge on top of local required work. The exit project is a small typed API with a mathematical model, proofs of its functor/monad laws, finite checks labeled as checks, and one deliberately invalid implementation explained by a law failure. This optional extension needs its own project scope and rubric before work; it is not part of the current **5f** gate.

## Applied and compositional branch

**Entry:** the sets/functions bridge and core 01–03. Begin with preorders; core 04–05 can run alongside the course. Its preorder adjunctions can give an early concrete preview of core 07. Basic linear algebra is needed before signal-flow examples, and application-specific prerequisites must be checked before circuits or control.

Primary outside source: [MIT 18.S097, Applied Category Theory, January IAP 2019](https://ocw.mit.edu/courses/18-s097-applied-category-theory-january-iap-2019/), with Fong and Spivak's *Seven Sketches in Compositionality*. The public syllabus and chapter outline were inspected December 1, 2026. This is a selected planning source, not a claim of enrollment or progress. MIT lists no formal prerequisite; the local entry skills above are our preparation choice.

Planned sequence: orders and Galois connections → monoidal preorders/resources → database schemas and functors → co-design → signal-flow graphs/circuits. Treat sheaves and toposes as a later preview requiring a new scope, not mastery promised by the core. Choose one application for an exit project: specify objects/maps/composition, verify the laws, compute a concrete result, and state what the model omits. Before assignment, inspect the relevant source sections/problems and author the local project rubric. Do not require all seven course sketches to begin category theory.

## Pure mathematics branch

**Entry:** core 01–05, proof fluency, and a working stock of algebra/topology examples. Add **5b** groups/homomorphisms, relevant **5c** rings, and **5d** topology as the chosen examples demand. Proof-based linear algebra (**5a**) provides another useful source of examples.

Primary later source: [Emily Riehl, *Category Theory in Context*](https://math.jhu.edu/~eriehl/context/), 2016, through the author's official page. Its contents and audience guidance were inspected December 1, 2026. Riehl explicitly distinguishes minimal logical prerequisites from the mathematical experience that makes the book useful; it is a later reference rather than the default first lesson. No textbook exercises or page numbers are assigned here.

Planned sequence: revisit core 03–05 using algebra/topology → core 06–07 with proofs → preservation of limits by right adjoints → optional Kan extensions. The exit project proves a categorical statement and specializes it to a familiar construction, identifying every hypothesis. Higher category theory, homological algebra, and topos theory each require separate prerequisite plans; this branch does not claim to teach them yet.

## Saved orientation and next action

Your [Roam Category Theory page](https://roamresearch.com/#/app/omnia-aja/page/O2IxD8ieh), inspected December 1, 2026, also saves *A Sensible Introduction to Category Theory* at **11:56**, with a note to rewind and take notes. [The marker](https://roamresearch.com/#/app/omnia-aja/page/f-gdbesV1) and [Milewski marker](https://roamresearch.com/#/app/omnia-aja/page/MSty5RBvg) are source bookmarks, not assessment evidence. Their study dates, assistance, and present viewing access are unknown. YouTube fetches failed; no new viewing occurred. A focused Roam search found no Spivak or Riehl bookmarks. Roam was left unchanged; these links preserve context rather than transfer course tracking.

Next action when study begins: check sets/functions readiness, repair any specific gaps, then work through [module 01](01-objects-arrows-composition/README.md). No branch preference, weekly allocation, or learner completion is inferred from authoring this plan. Keep actual study in module learner logs and [progress](../../../PROGRESS.md).

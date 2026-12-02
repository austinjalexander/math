# Objects, arrows, and composition

Use the [overview](README.md) to check prerequisites. These notes and exercises are original. The model throughout is ordinary sets and mathematical functions, with exact equality; no numerical tolerance is involved.

## 1. Start with typed functions

A function $f:A\to B$ assigns each element of its domain $A$ exactly one element of its codomain $B$. It is **total** on $A$. Its actual image may be smaller than $B$. Here a morphism's domain and codomain are part of its data: the same assignment into different codomains gives different typed morphisms.

If $f:A\to B$ and $g:B\to C$, their composite is the function $g\circ f:A\to C$ defined by

$$
(g\circ f)(a)=g(f(a))\qquad(a\in A).
$$

Read $g\circ f$ as “$g$ after $f$.” The matching object $B$ ensures that every output of $f$ is a permitted input of $g$. For categorical composition, the stated target of $f$ must be the stated source of $g$. An inclusion or a restriction may permit a related composition, but that is additional data and should be explicit.

**Worked example.** Let $A=\{0,1\}$, $B=\{2,3\}$, $C=\{u,v\}$; let $f(0)=2$, $f(1)=3$, $g(2)=v$, and $g(3)=u$. Then $g\circ f$ sends $0$ to $v$ and $1$ to $u$. The expression $f\circ g$ is not defined with these types.

**Check.** Both elements of the finite domain $A$ have been evaluated, so this lists the entire composite. Exhaustive evaluation proves equality of functions on this finite domain when the domain and codomain also agree.

## 2. State the category data and laws

A **category** $\mathcal C$ consists of:

- A collection of objects, written $A,B,C,\ldots$.
- For each ordered pair of objects, a collection $\operatorname{Hom}_{\mathcal C}(A,B)$ of morphisms from $A$ to $B$.
- For every object $A$, a specified identity morphism $\operatorname{id}_A:A\to A$.
- For each pair $f:A\to B$, $g:B\to C$, a specified composite $g\circ f:A\to C$.

Composition must satisfy **associativity**: for every composable triple $f:A\to B$, $g:B\to C$, $h:C\to D$,

$$
h\circ(g\circ f)=(h\circ g)\circ f.
$$

It must also satisfy the **identity laws**: for every $f:A\to B$,

$$
f\circ\operatorname{id}_A=f=\operatorname{id}_B\circ f.
$$

Objects need not themselves be sets, and morphisms need not themselves be functions. An abstract category supplies composition and laws, not an automatic ability to evaluate a morphism on an element. Write $f(a)$ only when an example gives that meaning.

In this lesson all examples are **locally small**: each hom-collection is a set, called a hom-set. A category is **small** if its objects and all its morphisms form sets. The category $\mathbf{Set}$ of sets and functions is a familiar large example in the usual set-theoretic convention; we do not posit a set of all sets. Our finite examples avoid these size issues.

## 3. Prove the laws for functions

In $\mathbf{Set}$, objects are sets, morphisms are total functions with specified types, and $\operatorname{id}_A(a)=a$.

For an arbitrary composable triple and an arbitrary $a\in A$,

$$
\bigl(h\circ(g\circ f)\bigr)(a)=h(g(f(a)))
=\bigl((h\circ g)\circ f\bigr)(a).
$$

Both sides have type $A\to D$ and agree on every element of $A$, so they are equal functions. This also covers $A=\varnothing$: agreement at every input is then vacuous. For an arbitrary $f:A\to B$,

$$
(f\circ\operatorname{id}_A)(a)=f(a),\qquad
(\operatorname{id}_B\circ f)(a)=f(a).
$$

The types and values agree with $f$, proving both identity laws.

**Check.** The argument uses arbitrary permitted functions and inputs. Computing three selected integer values would not establish the laws on an infinite domain.

Associativity changes **parentheses**, not order. For functions $f,g:\mathbb Z\to\mathbb Z$ given by $f(n)=n+1$, $g(n)=3n$, one obtains $(g\circ f)(n)=3n+3$ and $(f\circ g)(n)=3n+1$. They differ, though both composites exist. Categories do not require commutativity.

**Check.** At $n=0$, the two functions return $3$ and $1$. One disagreement suffices to disprove equality.

## 4. Build a finite category from a relation

Let $P=\{p,q,r\}$ ordered by $p<q<r$. Put one morphism $x\to y$ precisely when $x\le y$. There are six morphisms: three identities and one for each of $p\to q$, $q\to r$, and $p\to r$. The names $p,q,r$ are objects, not sets on which these arrows act.

Define a composite of the unique arrows $x\to y$ and $y\to z$ to be the unique arrow $x\to z$. It exists by transitivity of $\le$. Identity arrows exist by reflexivity. Composing with an identity has the same endpoints as the original arrow; uniqueness in that hom-set proves the identity laws. For any composable triple $x\to y\to z\to w$, both parenthesizations are arrows $x\to w$. There is exactly one such arrow, so they agree. This proves associativity, including triples containing identities.

**Check.** Existence and uniqueness do different jobs: transitivity supplies a composite, while the single-arrow property proves equality. In an arbitrary category, parallel arrows need not be equal. The same proof works for any preorder, meaning a reflexive and transitive relation; antisymmetry is not needed.

## 5. Graphs, paths, and commuting diagrams

A directed graph supplies vertices and edges with sources and targets. It need not supply identities, composites, or laws. If it lists only edges $A\to B$ and $B\to C$, it does not already list a categorical composite $A\to C$ or any identities.

There is a systematic construction: make vertices objects and **finite directed paths** morphisms. Include a length-zero path at each vertex as its identity. Compose by concatenating paths in traversal order. Length-zero paths do nothing, and concatenating path sequences is associative. This is the **free category** on the graph. For a one-vertex graph with one loop edge $e$, its morphisms are distinct paths of lengths $0,1,2,\ldots$, not just the original edge.

**Check.** Adding only a drawn loop and a few shortcut edges is not a definition of composition in general. One must specify which arrow each composite equals and prove the laws. In the path construction, paths with the same endpoints can still be different morphisms.

Suppose $f:A\to B$, $g:B\to C$, and $k:A\to C$ are morphisms. The corresponding triangle **commutes** when $k=g\circ f$. Merely drawing parallel routes does not make them equal. In sets, one can prove this equation by showing $k(a)=g(f(a))$ for every $a\in A$; in an abstract category, use its specified composition and equalities.

## Common mistakes and next connections

- Reversing composition order or hiding a source/target mismatch.
- Checking identities only on one side, or only for nonidentity arrows.
- Assuming a loop is an identity without checking its behavior.
- Confusing associativity with permission to reorder arrows.
- Treating morphisms as elementwise functions in every category.
- Inferring equality merely from shared endpoints; that works only when the relevant hom-set has at most one member.
- Using successful finite samples as a proof about an infinite domain.

Next, planned core unit 02 will study when arrows have inverses and how reversing all arrows gives an opposite category. Core unit 03 will ask which translations between categories preserve identities and composition. The [three branches](../README.md) reuse this same foundation.

## References and inspection limits

The [path's source notes](../README.md#saved-orientation-and-next-action) retain the Roam bookmarks inspected December 1, 2026. An optional companion is Milewski's [Category: The Essence of Composition](https://bartoszmilewski.com/2014/11/04/category-the-essence-of-composition/), whose exposition through the category laws was inspected that day. Our finite-function, relation, path, and assessment problems are original; no textbook exercise numbers or video segments are assigned as required work. See [resources](../../../../RESOURCES.md#category-theory-5f) for the distinct later roles of MIT's applied course and Riehl's book.

## Exit test — 15 minutes, unaided

Let $P=\{2,6,18\}$. Define a proposed category with objects the elements of $P$ and exactly one morphism $a\to b$ when $a\mid b$, and no morphism otherwise. List all morphisms and identities, define composition, and prove the identity and associativity laws. Finally, decide whether the data still define a category if the morphism $2\to18$ alone is deleted while all other morphisms are retained; justify your answer.

Use no notes, tutor, solutions, or computer. Pass only with the complete morphism list, correctly typed composition, valid proofs of both identity laws and associativity for every composable triple, and a justified decision about the deletion. All five requirements are critical. Record actual elapsed time and assistance; after grading, write your own dated 2–4 sentence reflection. Required practice must also be attempted and corrected before the module is complete.

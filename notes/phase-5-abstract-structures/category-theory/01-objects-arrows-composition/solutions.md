# Solutions: objects, arrows, and composition

Separate answer key. Keep closed during first attempts and unaided assessment. These are reference solutions, not learner evidence.

## 1

$g\circ f:A\to C$ sends $0$ to $6$ and $1$ to $5$. The proposed $f\circ g$ has a mismatch: $g$ targets $C$, whereas $f$ starts at $A$, and these sets differ.

**Check.** Both permitted inputs were evaluated, and the composite's values lie in $C$.

## 2

$g\circ f:A\to C$, $h\circ(g\circ f):A\to D$, and $k\circ f:A\to B$. For $f\circ g$ one needs $C=A$; for $f\circ k$ one needs $B=A$. Those equalities were not given, so neither composite is guaranteed.

**Check.** Each condition compares the target of the right-hand arrow to the source of the left-hand arrow. Containment alone would not be the required object equality.

## 3

$\operatorname{id}_A(u)=u$, $\operatorname{id}_A(v)=v$, $\operatorname{id}_A(w)=w$. Both $f\circ\operatorname{id}_A$ and $\operatorname{id}_{\{0,1\}}\circ f$ send $u,v,w$ to $0,1,0$, respectively.

**Check.** All three inputs are covered, and the left identity belongs to the codomain of $f$, while the right identity belongs to its domain.

## 4

$(g\circ f)(n)=2n-1$ and $(f\circ g)(n)=2n-2$. At $n=0$, they return $-1$ and $-2$, so they are unequal functions $\mathbb Z\to\mathbb Z$.

**Check.** One input with unequal outputs refutes universal function equality. Each formula returns an integer for every integer input.

## 5

For every $a\in A$, $(f\circ\operatorname{id}_A)(a)=f(a)$ and $(\operatorname{id}_B\circ f)(a)=f(a)$. Both composites and $f$ have type $A\to B$, so pointwise equality proves both laws. If $A=\varnothing$, there are no inputs at which equality could fail, and the same universal argument applies.

**Check.** No nonempty-domain assumption was introduced; both identities have their required types.

## 6

Both parenthesizations have type $A\to D$. For every $a\in A$,

$$
\bigl(h\circ(g\circ f)\bigr)(a)=h(g(f(a)))
=\bigl((h\circ g)\circ f\bigr)(a).
$$

Thus they are equal functions. Totality and the matching intermediate sets ensure all evaluations exist.

**Check.** The proof covers arbitrary functions and all permitted inputs, including an empty domain; it changes grouping but never order.

## 7

The graph lacks identities at all three vertices and a morphism $A\to C$ for $g\circ f$. Its free category adds exactly the three length-zero paths and the length-two path $(f,g)$, retaining the two length-one paths. There are no longer paths because no edge leaves $C$ or enters $A$. Compose by path concatenation; the only composite of two nonidentity arrows is $(f,g)$. Empty paths are identities; associativity follows from concatenation of sequences.

**Check.** There are six arrows altogether, and every composable pair has a result. The three objects are distinct, so no cycles generate further paths.

## 8

The given rules make $e$ a two-sided identity. Encode $e$ by $0$ and $s$ by $1$; composition corresponds to addition modulo $2$. For any $i,j,k\in\{0,1\}$, both grouped sums are the remainder of $i+j+k$ modulo $2$. Hence composition is associative for all eight triples, and the data form a category.

**Check.** The encoding matches all four specified products. Addition modulo $2$ is closed on the two labels, and $0$ is a two-sided identity.

## 9

$e$ cannot be identity because $s\circ e=e\ne s$. The candidate $s$ cannot be identity because $e\circ s=s\ne e$ (also $s\circ s=e\ne s$). There are no other arrows, so the identity axiom cannot be satisfied.

**Check.** Both possible identities were ruled out by explicit required equalities; failure of one category axiom is enough, so no associativity calculation is needed.

## 10

Associativity equates two parenthesizations of three composable arrows; it never swaps arrows. For $f:A\to B$ and $g:B\to C$, $g\circ f$ exists, but $f\circ g$ needs $C=A$, and even then has type $B\to B$, while $g\circ f$ has type $A\to A$. The equation itself needs matching endpoints. For a well-typed counterexample, use the two endomorphisms of $\mathbb Z$ from problem 4; their composites disagree at $0$.

**Check.** The counterexample uses a common domain and codomain, so its failure cannot be attributed solely to a type mismatch.

## 11

Write $[a,b]$ for the unique arrow when $a\mid b$. The six arrows are $[1,1]$, $[2,2]$, $[4,4]$, $[1,2]$, $[1,4]$, $[2,4]$. The identities are $[a,a]$. Define $[b,c]\circ[a,b]=[a,c]$. If $b=ar$ and $c=bt$ for integers $r,t$, then $c=a(rt)$, so this arrow exists. For $[a,b]$, composing with either required identity produces the unique $[a,b]$. For any composable triple, both groupings are the unique arrow from its first object to its last, proving associativity.

**Check.** Integer witnesses prove transitivity, and each relevant hom-set has exactly one member. This includes triples with repeated objects and identities; no unlisted reverse arrow is assumed.

## 12

The objects are $\varnothing$, $\{x\}$, $\{y\}$, $S$. There are four identity arrows and five nonidentity arrows: $\varnothing\to\{x\}$, $\varnothing\to\{y\}$, $\varnothing\to S$, $\{x\}\to S$, $\{y\}\to S$. Define the composite $U\to V\to W$ as the unique arrow $U\to W$, which exists because inclusion is transitive. Reflexivity supplies identities. Uniqueness for each allowed pair gives both identity laws and associativity for every composable triple. There is no arrow $\{x\}\to\{y\}$ because $x\notin\{y\}$.

**Check.** Nine arrows are listed. The two length-two routes from $\varnothing$ to $S$ give the same inclusion morphism here; this is not the free category of those two routes.

## 13

The triangle commutes exactly when $c=s\circ v$ as functions $R\to S$, meaning $c(r)=s(v(r))$ for every $r\in R$. Agreement on 100 inputs in an infinite domain does not cover every input. A proof needs a general argument from the definitions of $c,s,v$ showing the equality for arbitrary $r$. If normalization can fail to return an element of $N$, it does not satisfy the stated total-function model. One can explicitly change the target to include a failure value and define downstream behavior, or adopt a category of partial maps with its own laws; neither change is automatic.

**Check.** The condition requires equality of functions, not equality on sampled outputs. A failed normalization violates an explicit model assumption rather than the laws for total functions.

## 14

Associativity gives $(g\circ f)\circ u=g\circ(f\circ u)=g\circ f$. To refute necessity, let $A=B=\{0,1\}$, $C=\{*\}$, let $f$ be the identity on $A$, let $u$ swap $0$ and $1$, and let $g$ send both elements of $B$ to $*$. Then $f\circ u=u\ne f$, but $g\circ f$ and $(g\circ f)\circ u$ are the same constant function $A\to C$.

**Check.** Every function is total with the declared type. The downstream map loses the distinction, so the converse fails while the sufficient condition remains proved in every category.

## 15 — optional

Every finite path consists of $n$ copies of $e$ for a unique $n\in\mathbb N_0$. There is one object and one morphism for each such length, including the empty path of length $0$. Concatenation adds lengths; addition of nonnegative integers is associative and has identity $0$. The resulting data therefore form a category. Distinct path lengths remain distinct by construction; no relation equating paths of lengths $1$ and $2$ has been imposed.

**Check.** Every finite length is represented, and concatenation remains finite. Identical endpoints do not collapse paths, so this example has infinitely many parallel arrows.

## Exit-test solution

Use $[a,b]$ to denote the unique arrow $a\to b$. The six morphisms are $[2,2]$, $[6,6]$, $[18,18]$, $[2,6]$, $[6,18]$, $[2,18]$. The three loops $[a,a]$ are identities, since $a\mid a$. Define $[b,c]\circ[a,b]=[a,c]$. To justify existence, if $b=ar$ and $c=bt$, then $c=a(rt)$ with integer witness $rt$. For each arrow $[a,b]$, its two identity composites equal $[a,b]$ because that is the unique arrow of their type. For an arbitrary composable triple $a\to b\to c\to d$, both parenthesizations exist by transitivity and have type $a\to d$. That hom-set has one member, so the results are equal. This includes triples involving identities and proves associativity in full.

Deleting $[2,18]$ destroys the required composite of $[2,6]$ and $[6,18]$. These arrows remain composable but their required target hom-set is empty, so the remaining data cannot be a category with those objects and arrows.

**Check.** All divisibility pairs in the specified finite set were listed, including all identities and excluding all strict reverse pairs. Existence was justified before uniqueness was used. A passing response needs all five critical requirements stated in the prompt, within 15 minutes unaided; no such learner attempt is recorded by this reference solution.

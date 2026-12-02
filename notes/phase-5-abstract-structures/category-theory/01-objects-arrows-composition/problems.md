# Problems: objects, arrows, and composition

Problems **1–14 are required**; **15 is optional**. Specify domains, codomains, and proof scope. Keep [the separate key](solutions.md) closed during first attempts and unaided work. Record assistance and corrections.

## Drill

1. Let $A=\{0,1\}$, $B=\{a,b,c\}$, $C=\{5,6\}$. Define $f:A\to B$ by $f(0)=a$, $f(1)=c$ and $g:B\to C$ by $g(a)=6$, $g(b)=5$, $g(c)=5$. List $g\circ f$ and its type. Does $f\circ g$ exist as typed?
2. Given $f:A\to B$, $g:B\to C$, $h:C\to D$, and $k:B\to B$, type $g\circ f$, $h\circ(g\circ f)$, and $k\circ f$. Write the endpoint equalities needed to form $f\circ g$ and $f\circ k$; do not silently assume the named objects coincide.
3. Write the identity function on $A=\{u,v,w\}$. For $f:A\to\{0,1\}$ with $f(u)=0$, $f(v)=1$, $f(w)=0$, evaluate both identity composites on every input.
4. For $f,g:\mathbb Z\to\mathbb Z$ given by $f(n)=2n$, $g(n)=n-1$, compute both orders of composition and disprove their equality.
5. Prove the two identity laws for arbitrary functions $f:A\to B$, including the case $A=\varnothing$.
6. Prove associativity of composition for arbitrary total functions $f:A\to B$, $g:B\to C$, $h:C\to D$.

## Conceptual reasoning

7. A directed graph has distinct vertices $A,B,C$ and exactly two edges $f:A\to B$, $g:B\to C$. Explain why these exact data do not define a category. List the missing arrows in its free category and define composition there.
8. A proposed category has one object $*$, two morphisms $e,s:*\to *$, and composition specified by $e\circ e=e$, $e\circ s=s$, $s\circ e=s$, $s\circ s=e$. Prove the category laws. Check all triples or give a justified general argument.
9. On the same two-arrow set, replace the rule $s\circ e=s$ by $s\circ e=e$ and retain the other three rules from problem 8. Can either arrow serve as identity? Justify your answer.
10. A learner claims that $f\circ g=g\circ f$ follows from associativity. Identify the error, including what can go wrong with the types, and give a counterexample where both composites are well typed and unequal.

## Applied or structural

11. Let $P=\{1,2,4\}$, with exactly one arrow $a\to b$ if $a\mid b$. List all arrows, define composition, and prove all category laws. Use integer witnesses to justify existence of composites; explain where uniqueness is used.
12. Let $S=\{x,y\}$. Form objects from all subsets of $S$, and put exactly one arrow $U\to V$ when $U\subseteq V$. List all objects and arrows. Prove the category laws and decide whether an arrow exists from $\{x\}$ to $\{y\}$.
13. A data pipeline uses sets $R$ (raw records), $N$ (normalized records), and $S$ (summaries), with total functions $v:R\to N$ and $s:N\to S$. A cache is a proposed total function $c:R\to S$. State exactly what equation makes the cache triangle commute. Does agreement on 100 tested records prove that equation for arbitrary infinite $R$? Explain what a proof would require, and what happens if normalization can fail to return an element of $N$.
14. Let $f:A\to B$, $g:B\to C$. Prove the following sufficient condition: if $u:A\to A$ obeys $f\circ u=f$, then $(g\circ f)\circ u=g\circ f$. Is it necessary? Give a finite-function counterexample to the converse, with all types and values specified.

## Optional stretch

15. Take the directed graph with one vertex $*$ and one loop edge $e$. Construct its free category. Prove that morphisms correspond to $\mathbb N_0=\{0,1,2,\ldots\}$ with composition given by addition and identity $0$. Explain why the paths of lengths $1$ and $2$ remain different morphisms despite having the same endpoints.

## Exit test — 15 minutes, unaided

Let $P=\{2,6,18\}$. Define a proposed category with objects the elements of $P$ and exactly one morphism $a\to b$ when $a\mid b$, and no morphism otherwise. List all morphisms and identities, define composition, and prove the identity and associativity laws. Finally, decide whether the data still define a category if the morphism $2\to18$ alone is deleted while all other morphisms are retained; justify your answer.

Use no notes, tutor, solutions, or computer. Pass only with the complete morphism list, correctly typed composition, valid proofs of both identity laws and associativity for every composable triple, and a justified decision about the deletion. All five requirements are critical. Record actual elapsed time and assistance; after grading, write your own dated 2–4 sentence reflection. Required practice must also be attempted and corrected before the module is complete.

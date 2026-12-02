# Statements and direct proofs — solutions

Open after attempting the required problems. Reading these solutions or copying the Lean examples is assisted practice. Keep the key closed during an unaided assessment.

## 1

“Seven is odd” is a proposition (true). “$x+1=4$” is open because the truth depends on the unspecified $x$. “For every integer $n$, $n+0=n$” is a proposition (true).

**Check.** The open sentence is true at $x=3$ and false at $x=0$; the quantifier in the third sentence binds its variable.

## 2

Domain: $n\in\mathbb Z$. Hypothesis: $n$ is even. Conclusion: $n+6$ is even. The assertion ranges over all integers, with the conclusion required when the hypothesis holds.

**Check.** Assuming the conclusion would reverse the proof's intended direction; the hypothesis here concerns $n$, not $n+6$.

## 3

Converse: every even integer is divisible by four. It is false: $2=2(1)$ is even, but $2=4k$ requires $k=1/2$, which is not an integer.

**Check.** The counterexample satisfies the converse's premise and fails its conclusion.

## 4

$-7=2(-4)+1$, so $k=-4$ is an integer witness. The integer condition matters: allowing arbitrary real witnesses would classify every real number $x$ as “odd” via $k=(x-1)/2$.

**Check.** Substitution gives $-8+1=-7$. The domain condition carries mathematical content.

## 5

Take an arbitrary even integer $n$. There exists $k\in\mathbb Z$ with $n=2k$. Then $n+6=2k+6=2(k+3)$. Since $k+3\in\mathbb Z$, the conclusion follows from the definition of even.

**Check.** The constructed witness is $k+3$; expanding $2(k+3)$ recovers $n+6$.

## 6

Let $a=2r+1$ and $b=2s+1$ with $r,s\in\mathbb Z$. Then $a+b=2r+2s+2=2(r+s+1)$. The witness $r+s+1$ is an integer, so the sum is even.

**Check.** Independent witnesses allow any two odd integers. For $a=-3,b=5$, $r=-2,s=2$, so the witness is $1$ and the sum is $2$.

## 7

From $a\mid b$ obtain $b=ar$ with $r\in\mathbb Z$. From $b\mid c$ obtain $c=bs$ with $s\in\mathbb Z$. Substitute: $c=(ar)s=a(rs)$. The product $rs$ is an integer, so $a\mid c$.

**Check.** No factor was divided out. If $a=0$, the hypotheses force $b=c=0$, and the same witness construction still works.

## 8

The three checks leave other nonnegative integers untested. At $n=41$,

$$
n^2+n+41=41^2+41+41=41(41+2)=41\cdot43=1763.
$$

Both integer factors exceed one, so this value is composite. One counterexample disproves the universal claim.

**Check.** $1681+82=1763=41\cdot43$; $41$ belongs to the stated domain.

## 9

The earliest unjustified step is division by $x$ without establishing $x\ne0$. The counterexample $x=0$ satisfies $x^2=x$ but is not $1$. A repaired statement is: if $x\in\mathbb R$, $x^2=x$, and $x\ne0$, then $x=1$; under these assumptions division by $x$ is valid.

**Check.** Alternatively, $x^2-x=x(x-1)=0$ yields the full solution set $\{0,1\}$.

## 10

Divisibility by four is sufficient: $n=4k=2(2k)$ with integer $k$ implies evenness. It is not necessary: $n=2$ is even but not divisible by four. “$A$ is sufficient for $B$” means $A\to B$; “$A$ is necessary for $B$” means $B\to A$.

**Check.** The false necessity claim is precisely the converse disproved in problem 3.

## 11

The counting model assumes exactly two distinct sensors per pair, with no sensor shared across pairs and no unpaired sensors in the total. Thus $N=2n$. Since $n$ is an integer, it is a witness that $N$ is even.

**Check.** At $n=0$, $N=0=2(0)$ is even. The proof concerns the stipulated array, not whether a real assembly matches it.

## 12

Subtract $L_0$ from the model equation to get $L-L_0=d>0$, which is equivalent to $L>L_0$. If $d=0$, the strict-positivity hypothesis fails and instead $L=L_0$. Algebra establishes the conclusion conditional on the model; measurements and uncertainty are needed to judge its physical applicability.

**Check.** The subtraction compares lengths in the same units, and positive $d$ has the same units as $L-L_0$.

## 13

If $v=0$, the product $fv$ equals $0$, contradicting the assumed equation $fv=1$. Therefore $v\ne0$ and division by $v$ yields $f=1/v$.

**Check.** Substitution gives $(1/v)v=1$ on exactly the justified domain $v\ne0$; the units of $f$ are reciprocal to those of $v$.

## 14

Choose $g(x)=ax+b+x(x-1)$. It agrees with $ax+b$ at $x=0,1$ because the added term vanishes there, but at $x=2$ the difference is $2$. Finite experimental observations can test a model within a measured scope; they do not logically prove a formula for every real input without additional assumptions.

**Check.** Direct substitution at the two tested inputs verifies the agreement, while the untested input distinguishes the functions.

## 15 — optional stretch

Assume $h_1:P\to Q$ and $h_2:P\to R$. To prove the implication, assume $P$. Applying $h_1$ gives $Q$; applying $h_2$ gives $R$. Both hold, so $Q\land R$ holds. By contrast, $P\to(Q\lor R)$ only guarantees at least one conclusion when $P$ holds. For $P$ true, $Q$ true, and $R$ false, that implication holds but $P\to(Q\land R)$ fails.

An optional Lean 4 representation is:

```lean
example (P Q R : Prop) (h1 : P → Q) (h2 : P → R) :
    P → (Q ∧ R) := by
  intro hP
  exact And.intro (h1 hP) (h2 hP)
```

**Check.** The two components have types $Q$ and $R$ under the same assumption $P$; the truth assignment above independently distinguishes conjunction from disjunction. The Lean snippet is reviewed against official tactic documentation but has not been run locally.

## Lean companion — implication transitivity

Assume $P$, obtain $Q$ using $P\to Q$, then obtain $R$ using $Q\to R$. In Lean 4:

```lean
example (P Q R : Prop) (hPQ : P → Q) (hQR : Q → R) : P → R := by
  intro hP
  exact hQR (hPQ hP)
```

**Check.** `hPQ hP` supplies a proof of $Q$, which is precisely the input needed by `hQR` to produce $R$. No Mathlib import is used. Execution remains unverified until a Lean environment checks it; no successful run is claimed.

## Exit test — 15 minutes, unaided

For every integer $n$, if $n$ is odd, then $3n+4$ is odd. Prove this directly from the definition of odd, identify the hypothesis and conclusion, give an explicit integer witness for the conclusion, and explain why checking three values of $n$ would not prove the claim.

### Worked solution and pass criteria

The hypothesis is that the arbitrary integer $n$ is odd; the conclusion is that $3n+4$ is odd. Write $n=2k+1$ with $k\in\mathbb Z$. Then

$$
3n+4=3(2k+1)+4=6k+7=2(3k+3)+1.
$$

The witness $3k+3$ is an integer, establishing oddness by definition for every allowed $n$. Three examples leave other odd integers unchecked; the symbolic argument covers all of them.

**Check.** Expanding $2(3k+3)+1$ gives $6k+7$. Negative inputs are included: $n=-1$ corresponds to $k=-1$ and yields $3n+4=1=2(0)+1$.

All elements are required to pass: correct hypothesis/conclusion, arbitrary-input argument, correct integer witness, and explanation of why sample checks are insufficient, within the recorded 15 minutes without assistance. Follow the normal correction, changed-problem retest, and learner-reflection policy; reading this key is not an unaided attempt.

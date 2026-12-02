# Statements and direct proofs — notes

Prerequisites: [integer arithmetic and simple algebra](../../precalculus/01-algebra/README.md). Here $\mathbb Z$ denotes the integers and $\mathbb R$ the real numbers. An arbitrary integer is any integer permitted by the assumptions, without choosing a special value.

## 1. Statements and their scope

A proposition is a statement with a truth value. “Seven is odd” is a proposition. “$x+1=4$” is an open sentence until a value or quantifier specifies $x$. A universal claim says that a property holds for every member of a stated domain. A single admissible counterexample disproves it.

**Worked example — domain matters.** Is “every $x$ satisfies $x^2\ge x$” true? Over the integers, $x^2-x=x(x-1)\ge0$: each integer is either at most zero or at least one, so the two factors have the same sign or one is zero. Over the reals, $x=1/2$ gives $1/4<1/2$, disproving the claim. **Check.** The counterexample is allowed in $\mathbb R$ but not in $\mathbb Z$.

Testing examples helps discover or challenge a claim. It proves a universal claim only when the domain is finite and every allowed case has been covered, or when a valid argument reduces the domain to the checked cases.

## 2. Implication and direct proof

An implication $P\to Q$ means “if $P$, then $Q$.” $P$ is the hypothesis and $Q$ the conclusion. A direct proof starts by taking an arbitrary allowed object and assuming $P$, then derives $Q$. The converse $Q\to P$ is a separate claim.

**Worked example — chain implications.** Given $P\to Q$ and $Q\to R$, prove $P\to R$. Assume $P$. The first implication gives $Q$; the second gives $R$. Thus assuming $P$ yields $R$. **Check.** Each step uses a stated premise; the proof never assumes its desired conclusion. The [Lean companion](../../proofs-and-Lean/lean-guide.md) later represents this same reasoning.

**Worked example — a false converse.** Every integer divisible by six is divisible by three: if $n=6k$ for integer $k$, then $n=3(2k)$ and $2k$ is an integer. The converse is false: $3$ is divisible by three but not six. **Check.** A counterexample must make the converse's hypothesis true and its conclusion false.

## 3. Definitions provide proof steps

For integers $n,a,b$:

- $n$ is **even** if there exists $k\in\mathbb Z$ with $n=2k$.
- $n$ is **odd** if there exists $k\in\mathbb Z$ with $n=2k+1$.
- $a$ **divides** $b$, written $a\mid b$, if there exists $k\in\mathbb Z$ with $b=ak$.

The integer $k$ is a witness. An existence proof must supply a witness and justify that it belongs to the required domain. Different hypotheses may need different witnesses.

**Worked example — even plus odd.** Suppose $a$ is even and $b$ is odd. Write $a=2r$ and $b=2s+1$, where $r,s\in\mathbb Z$. Then

$$
a+b=2r+2s+1=2(r+s)+1.
$$

Since $r+s$ is an integer, the definition makes $a+b$ odd. **Check.** The witness is $r+s$; using separate $r,s$ avoids silently assuming $a$ and $b$ are related. For $a=-4,b=7$, it gives $r=-2,s=3$ and $a+b=3=2(1)+1$. This example checks the algebra but does not replace the general proof.

**Worked example — divisibility under addition.** If $d\mid a$ and $d\mid b$, write $a=dr$ and $b=ds$ with integer witnesses. Then $a+b=d(r+s)$, so $d\mid(a+b)$. **Check.** Integer closure supplies the new witness. No division by $d$ was needed; the argument also covers $d=0$, where the assumptions force $a=b=0$.

## 4. Proof audit and common mistakes

**Worked example — an illegal cancellation.** A proposed proof says: “If $xy=xz$, divide by $x$, obtaining $y=z$.” This requires $x\ne0$. Without that assumption, $x=0,y=1,z=2$ satisfies the hypothesis but not the conclusion. With $x\ne0$, division is valid over the reals. **Check.** Verify both the hypothesis and failed conclusion for the counterexample.

Before accepting a proof, ask:

- Is the domain explicit? A statement about integers may fail for real numbers.
- Is the input arbitrary? Three successful examples leave infinitely many integers unchecked.
- Does every existential statement have an allowed witness?
- Was the conclusion assumed, the converse substituted, or a nonzero condition omitted?
- Are independent quantities given independent witness variables?

## Connections and resources

In physics, a derivation is conditional on its equations and assumptions. A correct algebraic proof of a model's prediction does not validate that model experimentally. In [calculus](../../../phase-2-calculus-linear-algebra/differential-calculus/README.md), precise domains and quantified bounds become important; in [linear algebra](../../../phase-2-calculus-linear-algebra/linear-algebra/README.md), definitions drive subspace and linear-map proofs. Later stages in [the path](../../proofs-and-Lean/README.md) develop quantifiers, other strategies, induction, sets, and functions.

Primary lesson: these original local notes and [problems](problems.md). Tool references: [Lean's learning hub](https://lean-lang.org/learn/) and the [official tactics tutorial](https://lean-lang.org/theorem_proving_in_lean4/Tactics/), inspected October 20, 2026. See [the resource index](../../../../../physics/RESOURCES.md#mathematical-proofs-and-lean).

## Exit test — 15 minutes, unaided

For every integer $n$, if $n$ is odd, then $3n+4$ is odd. Prove this directly from the definition of odd, identify the hypothesis and conclusion, give an explicit integer witness for the conclusion, and explain why checking three values of $n$ would not prove the claim.

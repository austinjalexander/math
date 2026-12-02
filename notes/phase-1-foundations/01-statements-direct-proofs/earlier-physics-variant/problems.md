# Statements and direct proofs — problems

**Required:** 1–14, including explanations and corrections. Problem 15 is optional. State domains and justify witnesses. Keep [solutions](solutions.md) closed during first attempts and the exit test.

## Drill — 1–7

### 1

Classify each as a proposition or an open sentence: “Seven is odd”; “$x+1=4$,” with $x\in\mathbb Z$ unspecified; “For every integer $n$, $n+0=n$.”

### 2

Identify the domain, hypothesis, and conclusion: “For every integer $n$, if $n$ is even, then $n+6$ is even.”

### 3

Write the converse of “Every integer divisible by four is even.” Disprove the converse with a counterexample.

### 4

Use the definition of odd to give an integer witness for $-7$. Explain why the witness must be an integer.

### 5

Prove that $n+6$ is even whenever the integer $n$ is even.

### 6

Prove that the sum of two odd integers is even. Use independent witnesses for the two integers.

### 7

For integers $a,b,c$, prove that $a\mid b$ and $b\mid c$ imply $a\mid c$, using the definition of divisibility.

## Conceptual — 8–10

### 8

A claim says $n^2+n+41$ is prime for every nonnegative integer $n$. Values $n=0,1,2$ give primes. Explain why those checks do not prove the claim, and use $n=41$ to disprove it.

### 9

Find the earliest unjustified step: “Let $x\in\mathbb R$ satisfy $x^2=x$. Divide by $x$ to obtain $x=1$. Therefore every solution is $1$.” Give a counterexample and repair the statement by adding a hypothesis.

### 10

Is divisibility by four sufficient for an integer to be even? Is it necessary? Justify both answers; explain “sufficient” and “necessary” using implication directions.

## Applied — 11–14

### 11

An ideal array has $n$ sensor pairs, with exactly two sensors per pair. For a nonnegative integer $n$, prove the total number of sensors is even. State the counting assumption that makes your model exact.

### 12

In an exact algebraic model, real lengths $L$ and $L_0$ are measured in the same units and $L=L_0+d$, where $d>0$ is a length. Prove $L>L_0$ and state the hypothesis that fails if $d=0$. Does the algebra alone establish that a physical instrument follows the model?

### 13

For an ideal reciprocal relation $fv=1$ with real $f,v$ (in mutually reciprocal units), prove that $v\ne0$ and $f=1/v$. Show where the original equation justifies division. This is an algebra exercise, not a complete optical model.

### 14

A calibration rule is claimed to be $y=ax+b$ for dimensionless real values. An engineer tests $x=0$ and $x=1$ and says these two observations prove the rule for all real inputs. Construct a different function agreeing at those inputs and explain the distinction between testing a physical model and proving a mathematical claim.

## Optional stretch

### 15

Let $P,Q,R$ be propositions. Prove that if $P\to Q$ and $P\to R$, then $P\to(Q\land R)$. Explain how this differs from assuming $P\to(Q\lor R)$, where $\land$ means “and” and $\lor$ means inclusive “or.” Lean formalization is optional practice after the written attempt.

## Exit test — 15 minutes, unaided

For every integer $n$, if $n$ is odd, then $3n+4$ is odd. Prove this directly from the definition of odd, identify the hypothesis and conclusion, give an explicit integer witness for the conclusion, and explain why checking three values of $n$ would not prove the claim.

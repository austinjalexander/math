# Algebra — Notes

> Refresh, not a textbook. The goal is to re-fluent the manipulations you need before calculus.

## Prereqs

Arithmetic with signed numbers, fractions, and the order of operations.

## 1. Polynomials

A **polynomial** in one variable is an expression

$$
P(x) = a_n x^n + a_{n-1} x^{n-1} + \cdots + a_1 x + a_0,
$$

with constant coefficients $a_k$ and non-negative integer exponents. The **degree** is the largest $k$ with $a_k \ne 0$.

### 1.1 Expanding

Distributive law. For two factors:

$$
(a + b)(c + d) = ac + ad + bc + bd.
$$

Memorize these three special products — you will use them constantly:

$$
(a + b)^2 = a^2 + 2ab + b^2,
$$

$$
(a - b)^2 = a^2 - 2ab + b^2,
$$

$$
(a + b)(a - b) = a^2 - b^2.
$$

### 1.2 Factoring

Factoring is recognition. In order of frequency:

1. **Common factor.** Pull it out first, always. Example: $12x^3 - 8x^2 + 4x = 4x(3x^2 - 2x + 1)$.
2. **Difference of squares.** $a^2 - b^2 = (a-b)(a+b)$.
3. **Perfect-square trinomial.** $a^2 \pm 2ab + b^2 = (a \pm b)^2$.
4. **Quadratic trinomial.** $x^2 + (p+q)x + pq = (x + p)(x + q)$. Find $p, q$ by guessing integer pairs whose product is the constant term and whose sum is the middle coefficient.
5. **Grouping.** For 4-term expressions: group pairs, factor each, look for a common binomial.
6. **Sum / difference of cubes.**

$$
a^3 + b^3 = (a + b)(a^2 - ab + b^2), \qquad a^3 - b^3 = (a - b)(a^2 + ab + b^2).
$$

**Worked example.** Factor $2x^3 + x^2 - 8x - 4$.

Group pairs: $(2x^3 + x^2) + (-8x - 4)$.
Pull common factors: $x^2(2x + 1) - 4(2x + 1)$.
Common binomial: $(2x + 1)(x^2 - 4) = (2x + 1)(x - 2)(x + 2)$.

## 2. Rational expressions

A ratio of polynomials, $R(x) = P(x)/Q(x)$. Always state domain restrictions: $Q(x) \ne 0$.

To **simplify**, factor both $P$ and $Q$ and cancel common factors. Example:

$$
\frac{x^2 - 9}{x^2 - x - 6} = \frac{(x - 3)(x + 3)}{(x - 3)(x + 2)} = \frac{x + 3}{x + 2}, \quad x \ne 3, -2.
$$

The $x \ne 3$ restriction is easy to forget but mathematically required — the simplified form has a value at $x=3$ that the original does not.

Addition / subtraction: use the **least common denominator**, which is the product of the distinct factors at their highest occurring powers.

Multiplication / division: multiply numerators and denominators separately. Dividing by a fraction means multiplying by its reciprocal.

## 3. Equations and inequalities

### 3.1 Linear equations

Isolate the variable via inverse operations. Always check by substitution.

### 3.2 Quadratic equations

Three tools:

- **Factoring.** If $x^2 + bx + c = 0$ factors nicely over the integers, this is fastest.
- **Quadratic formula.** For $ax^2 + bx + c = 0$ with $a \ne 0$,

$$
x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}.
$$

The **discriminant** $\Delta = b^2 - 4ac$ tells you the nature of the roots:

| $\Delta$ | roots |
|---------:|-------|
| $>0$ | two distinct real roots |
| $=0$ | one real (double) root |
| $<0$ | complex conjugate pair |

- **Completing the square.** Rewrite $ax^2 + bx + c$ as $a(x - h)^2 + k$. Procedure: factor $a$ from the $x$ terms, add and subtract the square of half the coefficient of $x$, collect.

  Example. $2x^2 - 12x + 5$.
  $= 2(x^2 - 6x) + 5$
  $= 2(x^2 - 6x + 9 - 9) + 5$
  $= 2((x-3)^2 - 9) + 5$
  $= 2(x-3)^2 - 13.$

  Completing the square is the *derivation* of the quadratic formula and the tool you'll reuse in the harmonic oscillator (Phase 3), so practice it even when factoring would be faster.

### 3.3 Polynomial and rational inequalities

1. Move everything to one side; get $0$ on the other.
2. Factor.
3. Find the critical values (where the expression is $0$ or undefined).
4. Test one point in each interval defined by the critical values.
5. Write the solution, being careful with strict vs non-strict inequalities at zeros and excluded points.

### 3.4 Absolute-value equations and inequalities

Use the case split:

$$
|X| = a \iff X = a \text{ or } X = -a \quad (a \ge 0).
$$

For inequalities:

$$
|X| < a \iff -a < X < a,
$$

$$
|X| > a \iff X > a \text{ or } X < -a.
$$

## 4. Exponents and radicals

Exponent laws (for $a > 0$ and real $m, n$):

$$
a^m a^n = a^{m+n}, \qquad \frac{a^m}{a^n} = a^{m-n}, \qquad (a^m)^n = a^{mn},
$$

$$
(ab)^n = a^n b^n, \qquad a^{-n} = \frac{1}{a^n}, \qquad a^{m/n} = \sqrt[n]{a^m}.
$$

Rationalizing a denominator: multiply top and bottom by the conjugate. Example: $\dfrac{1}{\sqrt{3} - 1} \cdot \dfrac{\sqrt{3} + 1}{\sqrt{3} + 1} = \dfrac{\sqrt{3} + 1}{2}$.

## 5. The binomial theorem (light touch)

For non-negative integer $n$,

$$
(a + b)^n = \sum_{k=0}^{n} \binom{n}{k} a^{n-k} b^k, \qquad \binom{n}{k} = \frac{n!}{k!(n-k)!}.
$$

You will reuse this constantly as a *Taylor-series template*: $(1 + x)^n \approx 1 + nx$ for small $x$, even for non-integer $n$ (that's the binomial series — coming back in Phase 1B).

## 6. Common mistakes

- **Dropping domain restrictions** when simplifying a rational expression.
- **"Distributing" a square.** $(a + b)^2 \ne a^2 + b^2$. The cross term is what makes physics interesting.
- **Sign errors under radicals.** $\sqrt{x^2} = |x|$, not $x$, unless you've argued $x \ge 0$.
- **Cancelling across a sum.** $\dfrac{a + c}{b + c} \ne \dfrac{a}{b}$ in general.
- **Forgetting the $\pm$** from a square root when solving an equation.

## 7. Connections

- This module directly enables single-variable calculus (Phase 1B). Every derivative is an algebraic simplification after a limit.
- Completing the square shows up again in: Gaussian integrals (stat mech), the quantum harmonic oscillator (Phase 4E), and every normal-mode analysis.
- The binomial theorem + small-$x$ approximation is the seed of Taylor series, perturbation theory, and special relativity ($\gamma \approx 1 + v^2/(2c^2)$).

## Exit test

Without references, in 20 minutes, solve:

1. Factor $6x^3 - x^2 - 21x + 10$ completely.
2. Solve $|2x - 5| \le 3$.
3. Complete the square on $2x^2 - 12x + 7$ and state the minimum value of the resulting expression.

Worked answers in [`solutions.md`](solutions.md) under "Exit test."

## References

- Axler, *Precalculus*, Chapter 0 and Section 2 (polynomials).
- Stewart, *Calculus: Early Transcendentals*, Appendix A.
- Khan Academy — *Algebra 2* unit list.

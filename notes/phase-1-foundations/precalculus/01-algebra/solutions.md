# Algebra — Solutions

> Each solution shows setup, algebra, and a check step. If your answer differs only in presentation, you're fine — what matters is that the manipulations are correct.

## 1. Expand $(2x - 3)(x^2 + 4x - 5)$

$$
(2x)(x^2 + 4x - 5) - 3(x^2 + 4x - 5)
$$

$$
= 2x^3 + 8x^2 - 10x - 3x^2 - 12x + 15
$$

$$
= 2x^3 + 5x^2 - 22x + 15.
$$

**Check.** Substitute $x = 1$: LHS $= (2 - 3)(1 + 4 - 5) = (-1)(0) = 0$; RHS $= 2 + 5 - 22 + 15 = 0$. ✓

## 2. Factor $x^3 - 4x^2 - x + 4$

Group: $(x^3 - 4x^2) + (-x + 4) = x^2(x - 4) - 1(x - 4) = (x - 4)(x^2 - 1)$.
Further: $x^2 - 1 = (x - 1)(x + 1)$.

$$
x^3 - 4x^2 - x + 4 = (x - 4)(x - 1)(x + 1).
$$

**Check.** The roots are $x = 4, 1, -1$; the sum is $4$, which matches the coefficient $-(-4)/1 = 4$ (Vieta). ✓

## 3. Factor $12x^2 - 5x - 3$

Look for integer $p, q$ with $pq = (12)(-3) = -36$ and $p + q = -5$. Try $p = 4, q = -9$: $4 \cdot (-9) = -36$, $4 + (-9) = -5$. ✓

Rewrite and group:

$$
12x^2 - 5x - 3 = 12x^2 + 4x - 9x - 3 = 4x(3x + 1) - 3(3x + 1) = (3x + 1)(4x - 3).
$$

**Check.** Expand: $12x^2 - 9x + 4x - 3 = 12x^2 - 5x - 3$. ✓

## 4. Simplify $\dfrac{x^2 - 25}{x^2 + 3x - 10}$

Factor:

$$
\frac{(x - 5)(x + 5)}{(x - 2)(x + 5)} = \frac{x - 5}{x - 2}.
$$

**Domain restrictions.** Original denominator zero at $x = 2, -5$. The simplification is valid for $x \ne 2$ and $x \ne -5$.

## 5. Solve $2x^2 + 3x - 5 = 0$ by factoring

Find $p, q$ with $pq = (2)(-5) = -10$, $p + q = 3$: $p = 5, q = -2$.

$$
2x^2 + 5x - 2x - 5 = x(2x + 5) - 1(2x + 5) = (2x + 5)(x - 1).
$$

So $x = -\tfrac{5}{2}$ or $x = 1$.

**Check.** $x = 1$: $2 + 3 - 5 = 0$. ✓ $x = -5/2$: $2(25/4) + 3(-5/2) - 5 = 25/2 - 15/2 - 5 = 10/2 - 5 = 0$. ✓

## 6. Solve $3x^2 - 4x - 2 = 0$

$a = 3, b = -4, c = -2$.

$$
x = \frac{4 \pm \sqrt{16 + 24}}{6} = \frac{4 \pm \sqrt{40}}{6} = \frac{4 \pm 2\sqrt{10}}{6} = \frac{2 \pm \sqrt{10}}{3}.
$$

## 7. Complete the square on $4x^2 + 16x + 7$

Factor $4$ from the quadratic-and-linear part:

$$
4(x^2 + 4x) + 7.
$$

Half the coefficient of $x$ is $2$; its square is $4$.

$$
4(x^2 + 4x + 4 - 4) + 7 = 4((x + 2)^2 - 4) + 7 = 4(x + 2)^2 - 16 + 7 = 4(x + 2)^2 - 9.
$$

Since $4(x + 2)^2 \ge 0$, the minimum value is $\boxed{-9}$, achieved at $x = -2$.

## 8. Solve $x^2 - x - 6 \ge 0$

Factor: $(x - 3)(x + 2) \ge 0$. Critical values $x = -2, 3$. Test intervals:

- $x < -2$, e.g. $x = -3$: $(-6)(-1) = 6 > 0$. ✓
- $-2 < x < 3$, e.g. $x = 0$: $(-3)(2) = -6 < 0$. ✗
- $x > 3$, e.g. $x = 4$: $(1)(6) = 6 > 0$. ✓

Because the inequality is non-strict, the endpoints are included.

$$
\text{Solution: } (-\infty, -2] \cup [3, \infty).
$$

## 9. Solve $|3x + 2| < 7$

$-7 < 3x + 2 < 7 \Rightarrow -9 < 3x < 5 \Rightarrow -3 < x < \tfrac{5}{3}$.

Solution: $(-3, 5/3)$.

## 10. Solve $\left|\dfrac{x - 1}{2}\right| \ge 4$

$|x - 1|/2 \ge 4 \Rightarrow |x - 1| \ge 8 \Rightarrow x - 1 \ge 8$ or $x - 1 \le -8$.

So $x \ge 9$ or $x \le -7$.

Solution: $(-\infty, -7] \cup [9, \infty)$.

## 11. Why completing the square always works

Any real quadratic $ax^2 + bx + c$ with $a \ne 0$ can be rewritten as $a\left(x + \tfrac{b}{2a}\right)^2 + c - \tfrac{b^2}{4a}$. The identity used is purely algebraic — expanding $a(x + h)^2 + k$ and matching coefficients always gives $h = b/(2a)$ and $k = c - b^2/(4a)$, regardless of the sign of the discriminant. If $\Delta < 0$, the roots end up being complex, but the completed-square form is still a real algebraic rewrite.

## 12. Minimum of a positive-leading quadratic

With $a > 0$, completing the square gives $a(x - h)^2 + k$ where $h = -b/(2a)$. Because $a(x - h)^2 \ge 0$ and equals $0$ only at $x = h$, the expression's minimum is $k$, attained at $x = h = -b/(2a)$. ∎

## 13. Projectile

$y(t) = 1.5 + 12t - 4.9 t^2$.

(a) Hit ground when $y = 0$. Quadratic formula with $a = -4.9$, $b = 12$, $c = 1.5$:

$$
t = \frac{-12 \pm \sqrt{144 + 4(4.9)(1.5)}}{-9.8} = \frac{-12 \pm \sqrt{144 + 29.4}}{-9.8} = \frac{-12 \pm \sqrt{173.4}}{-9.8}.
$$

$\sqrt{173.4} \approx 13.17$. Take the positive root of $t$: discard $t < 0$, giving

$$
t = \frac{-12 - 13.17}{-9.8} \approx \frac{-25.17}{-9.8} \approx 2.57~\mathrm{s}.
$$

(b) Max height by completing the square:

$y(t) = -4.9(t^2 - \tfrac{12}{4.9} t) + 1.5 = -4.9\left(t - \tfrac{6}{4.9}\right)^2 + 4.9 \cdot \tfrac{36}{4.9^2} + 1.5$.

Simplify: $4.9 \cdot 36 / 4.9^2 = 36/4.9 \approx 7.35$.

$$
y_\text{max} \approx 7.35 + 1.5 = 8.85~\mathrm{m}, \quad \text{at } t = \tfrac{6}{4.9} \approx 1.22~\mathrm{s}.
$$

**Sanity check.** With $v_0 = 12$ m/s, the rise time is $v_0/g = 12/9.8 \approx 1.22$ s. ✓ The additional rise is $v_0^2/(2g) = 144/19.6 \approx 7.35$ m, on top of $y_0 = 1.5$ m. ✓

## 14. Relativistic energy expansion

Let $x = v^2/c^2 \ll 1$. Then

$$
E = mc^2 (1 - x)^{-1/2} \approx mc^2 \left(1 + \tfrac{1}{2} x\right) = mc^2 + \tfrac{1}{2} m c^2 \cdot \tfrac{v^2}{c^2} = mc^2 + \tfrac{1}{2} m v^2.
$$

The first term $mc^2$ is the **rest energy** (present even when $v = 0$). The second term $\tfrac{1}{2} m v^2$ is the familiar Newtonian **kinetic energy**, recovered as the leading correction for slow speeds.

## 15. Rational equation

Domain: $x \ne \pm 1$.

Multiply both sides by $x^2 - 1 = (x-1)(x+1)$:

$$
(x + 1) + 2(x - 1) = 4.
$$

$$
3x - 1 = 4 \Rightarrow x = \tfrac{5}{3}.
$$

Check against domain: $5/3 \ne \pm 1$. ✓ Not an extraneous root.

**Solution:** $x = 5/3$.

*(Had the algebra produced $x = 1$ or $x = -1$, those would be extraneous — values that satisfy the cleared equation but not the original because they make the original denominators zero.)*

---

## Exit test solutions

### ET1. Factor $6x^3 - x^2 - 21x + 10$

Try rational roots $\pm 1, \pm 2, \pm 5, \pm 10, \pm 1/2, \pm 1/3, \pm 1/6, \pm 5/2, \pm 5/3, \pm 5/6$.

Test $x = 2$: $48 - 4 - 42 + 10 = 12 \ne 0$.
Test $x = -2$: $-48 - 4 + 42 + 10 = 0$. ✓ So $(x + 2)$ is a factor.

Polynomial divide $6x^3 - x^2 - 21x + 10$ by $(x + 2)$:

$6x^3 - x^2 - 21x + 10 = (x + 2)(6x^2 - 13x + 5)$.

Factor $6x^2 - 13x + 5$: need $pq = 30$, $p + q = -13$ → $p = -10, q = -3$.
$6x^2 - 10x - 3x + 5 = 2x(3x - 5) - 1(3x - 5) = (3x - 5)(2x - 1)$.

$$
6x^3 - x^2 - 21x + 10 = (x + 2)(3x - 5)(2x - 1).
$$

**Check.** Roots should be $x = -2, 5/3, 1/2$. Sum $= -2 + 5/3 + 1/2 = -12/6 + 10/6 + 3/6 = 1/6$; Vieta predicts $-(-1)/6 = 1/6$. ✓

### ET2. Solve $|2x - 5| \le 3$

$-3 \le 2x - 5 \le 3 \Rightarrow 2 \le 2x \le 8 \Rightarrow 1 \le x \le 4$.

Solution: $[1, 4]$.

### ET3. Complete the square on $2x^2 - 12x + 7$

$2(x^2 - 6x) + 7 = 2(x^2 - 6x + 9 - 9) + 7 = 2(x - 3)^2 - 18 + 7 = 2(x - 3)^2 - 11$.

Minimum value: $\boxed{-11}$ at $x = 3$.

# Curves and curvature — Notes

## Regularity, speed, and length

A smooth parametrized curve $\vec r(t)=(x(t),y(t))$ is regular on an interval when $\vec r'(t)\ne 0$ throughout. Its speed with respect to the parameter is $v(t)=\|\vec r'(t)\|$. The length traversed over $[a,b]$ is $\int_a^b v(t)\,dt$. If $t$ represents time, $v$ is physical speed.

For $\vec r(t)=(3\cos t,3\sin t)$ on $[0,\pi/2]$, the velocity is $(-3\sin t,3\cos t)$ and the speed is $3$. The length is $3\pi/2$. **Check.** This is a quarter of the circumference $6\pi$.

The arc length coordinate $s(t)=\int_a^t v(u)\,du$ has derivative $v(t)>0$ on a regular segment. It can be used as a new parameter, and the chain rule gives the unit tangent $\vec T=d\vec r/ds=\vec r'/v$.

## Signed curvature

Orient the plane with $x$ to the right and $y$ up. Define the left normal $\vec N=(-T_y,T_x)$. Differentiating $\vec T\cdot\vec T=1$ shows $d\vec T/ds$ is perpendicular to $\vec T$, so $d\vec T/ds=\kappa_s\vec N$. Taking a determinant with $\vec T$ and using $d/ds=(1/v)d/dt$ gives

$$
\kappa_s=\det(\vec T,d\vec T/ds)=\frac{\det(\vec r',\vec r'')}{v^3},
\qquad \kappa=|\kappa_s|.
$$

In the determinant, the term from differentiating $1/v$ is parallel to $\vec r'$ and contributes zero. Positive signed curvature turns left along the chosen orientation. For a graph $\vec r(x)=(x,f(x))$, substitution gives $\kappa_s=f''/(1+(f')^2)^{3/2}$.

For $f(x)=x^2$, at $x=1$ the derivative vectors are $(1,2)$ and $(0,2)$. Hence $\kappa_s=2/(5\sqrt5)$. **Check.** The upward bend gives a positive sign, and at the vertex the formula gives the larger curvature $2$.

For a regular change of parameter $t=h(u)$, the determinant gains a factor $(h')^3$, since the term involving $h''$ is parallel to the first derivative. The denominator gains $|h'|^3$. Thus increasing changes of parameter preserve signed curvature and decreasing ones reverse its sign. Unsigned curvature is preserved in either case.

## Motion along a curve

When $t$ is time, differentiate $\vec r'=v\vec T$ to obtain

$$
\vec r''=\frac{dv}{dt}\vec T+v^2\kappa_s\vec N.
$$

A path of radius $5~\mathrm m$ traversed at $4~\mathrm{m/s}$ has zero tangential acceleration at constant speed and inward acceleration $16/5~\mathrm{m/s^2}$. **Check.** $v^2\kappa$ has units of acceleration and vanishes as the turn radius tends to infinity at fixed speed.

## Common mistakes and what follows

- Divide by the cube of speed in the arbitrary-parameter curvature formula. The second derivative alone mixes turning with changes in speed.
- Check regularity before dividing by speed. A singular parametrization can describe part of a smooth geometric curve, but the formula does not apply at its zero velocity.
- Distinguish signed curvature in an oriented plane from the nonnegative magnitude. Curvature of a surface will require comparing directions in its tangent plane.

## Exit test

In **15 minutes**, unaided and without references, for $\vec r(t)=(t,2t^2)$ oriented by increasing $t$, show regularity, compute the unit tangent and signed curvature at $t=1/4$, and explain what happens to signed and unsigned curvature when traversal is reversed.

## Sources

[MIT 18.950, Chapter 1](https://ocw.mit.edu/courses/18-950-differential-geometry-fall-2008/pages/lecture-notes/) develops local and global plane-curve geometry. For the verified Fall 2015 Shifrin PDF, start with Chapter 1 §1, printed pages 1–9 (PDF pages 3–11). Use the opening of §2 for plane curvature. The later part of that section also treats space curves and the Frenet frame. [Textbook access](../README.md#textbook-access).

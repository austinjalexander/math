# Curves and curvature — Solutions

Open after attempting the relevant problems. Keep closed during the exit test.

1. $\vec r'=(2,3)$, so $v=\sqrt{13}$, length $2\sqrt{13}$, and $\vec T=(2,3)/\sqrt{13}$. **Check.** The length equals the endpoint distance, and the tangent has norm one.
2. $\vec r'=(2t,3t^2)$, so $v=|t|\sqrt{4+9t^2}$. The curve is regular exactly at $t\ne0$. **Check.** At $t=0$ both velocity components vanish, and elsewhere $2t\ne0$.
3. Speed is $4$ and the angular interval is $\pi/3$, giving length $4\pi/3$. The determinant of velocity and acceleration is $16$, so $\kappa_s=16/64=1/4$. **Check.** This is one sixth of the circumference, and the curvature is positive for counterclockwise travel.
4. The speed remains $4$, while reflection across the horizontal axis changes the determinant to $-16$. Thus $\kappa_s=-1/4$. **Check.** From $(4,0)$ the velocity initially points down, so traversal is clockwise.
5. For $f(x)=x^3$, $f'=3x^2$ and $f''=6x$, giving $\kappa_s=6x/(1+9x^4)^{3/2}$. The requested values are $-6/(10\sqrt{10})$, $0$, and $6/(10\sqrt{10})$. **Check.** The sign follows concavity and flips at the inflection point.
6. The derivative is $(-2\sin(2t),2\cos(2t))$ and the second derivative is $(-4\cos(2t),-4\sin(2t))$. Hence $v=2$ and $\kappa_s=8/8=1$. **Check.** The geometric path is a unit circle with counterclockwise orientation.
7. For $\vec r(t)=(t^2,0)$ with $t>0$, $\vec r''=(2,0)$ changes the speed along a fixed direction. The determinant is zero, so the curvature is zero. **Check.** The unit tangent $(1,0)$ has derivative zero.
8. If $t=h(u)$, the first derivative is $\vec r'h'$ and the second is $\vec r''(h')^2+\vec r'h''$. Their determinant scales by $(h')^3$, and the speed cubed scales by $|h'|^3$. Thus decreasing $h$ negates signed curvature and preserves its magnitude. **Check.** The two orientations of the radius-four circle give opposite signs and equal magnitudes.
9. The original derivative is $(3t^2,0)$ and vanishes at zero, making the curvature formula undefined there. The same line has a regular parametrization $\vec R(u)=(u,0)$ with constant unit tangent and zero curvature everywhere. **Check.** Taking $u=t^3$ matches the images, but the derivative of this parameter map vanishes at zero, so the regular-change argument cannot be applied there.
10. $a_n=v^2/R=100/20=5~\mathrm{m/s^2}$ toward the center. Doubling the speed multiplies $a_n$ by four to $20~\mathrm{m/s^2}$. **Check.** At fixed speed the result tends to zero as radius increases.
11. At zero, $\vec r'=(3,0)~\mathrm{m/s}$ and $\vec r''=(0,4)~\mathrm{m/s^2}$. Thus $\kappa_s=12/27=4/9~\mathrm{m^{-1}}$ and $v^2\kappa_s=4~\mathrm{m/s^2}$ in the positive $y$ direction. **Check.** Direct differentiation gives the same acceleration and its dot product with the velocity is zero.
12. From $v^2\kappa\le3~\mathrm{m/s^2}$, $\kappa\le1/12~\mathrm{m^{-1}}$ and $R\ge12~\mathrm m$ for a circular turn. **Check.** $36/12=3$, and decreasing the radius increases acceleration.
13. The signed curvature is $1/R$ and the arc length is $2\pi R$, so $\int \kappa_s\,ds=2\pi$. It is independent of $R$ and $v$. Reversal changes it to $-2\pi$. **Check.** The tangent makes one full turn in the traversal direction.

## Exit test

In **15 minutes**, unaided and without references, for $\vec r(t)=(t,2t^2)$ oriented by increasing $t$, show regularity, compute the unit tangent and signed curvature at $t=1/4$, and explain what happens to signed and unsigned curvature when traversal is reversed.

The derivative $\vec r'=(1,4t)$ has a nonzero first component everywhere. At $t=1/4$, $\vec r'=(1,1)$, so $\vec T=(1,1)/\sqrt2$. With $\vec r''=(0,4)$ the determinant is $4$, and $\kappa_s=4/(\sqrt2)^3=\sqrt2$. Reversal negates signed curvature to $-\sqrt2$ and keeps unsigned curvature $\sqrt2$.

**Check.** The tangent has norm one. The increasing-$t$ parabola bends to the left, giving a positive sign. The graph formula with $f'=1$ and $f''=4$ gives the same magnitude.

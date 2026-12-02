# 18.781 · Multiplicative order — separate assessment key

Read after the unaided attempt; preserve the original pass and reflection requirements.

Successive residues from exponents 1 through 6 are $2,4,8,16,11,1$. The first return gives order 6. The halfway power is 8, so $\gcd(8-1,21)=7$ and $\gcd(8+1,21)=3$. Multiples of the order also return 1. The first return, or elimination of all smaller candidates using the divisors of a known return exponent, establishes minimality.

**Check.** $8^2=64\equiv1\pmod{21}$ even though $8$ is neither $1$ nor $-1$ modulo 21. The factors multiply to 21.

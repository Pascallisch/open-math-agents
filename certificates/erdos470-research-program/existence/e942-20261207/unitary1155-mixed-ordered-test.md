# Complete mixed-terminal decision for one optional-631 prefix

Internal exact calculation, 8 December 2026. For the actual prefix H=317⁴·631·967·997·1051·1237·100003 from [the divisor certificate](unitary1155-mixed-prefix-control.md), no distinct fresh supported primes p,r satisfy

    Q=Hp²r,       104σ(Q)=105Q+157.

This decides this fixed prefix and these two terminal heights, with either prime ordering. It does not decide other prefixes or terminal heights. The [exact replay](unitary1155-mixed-ordered-test.py) uses trial primality and integer arithmetic only; no factorization of the earlier 124-digit cofactor is required.

Put A=104σ(H), B=105H, d=B−A and F(x)=dx²−Ax−A, with the integer values in the linked certificate. The target gives

    r = [A(p²+p+1)−157]/F(p).

The numerator is positive. For any solution F(p)>0; F has exactly one positive root because its leading coefficient is positive and its constant coefficient negative. Since F(979)<0<F(980), p≥980. Moreover

    r−A/d = [AB(p+1)−157d]/[dF(p)] > 0.

The displayed numerator is positive for p≥980. Since 978d<A<979d, every integer terminal r is at least 979. The quotient is strictly decreasing in real p≥980: after division by p², its numerator is A+A/p+(A−157)/p², strictly decreasing and positive, and its denominator B−A(1+1/p+1/p²) is strictly increasing and positive.

Put T(x)=A(x²+x+1)−157−xF(x). Exact evaluation yields T(1958)>0>T(1959). Thus p<r implies p≤1958. Conversely, if r<p, monotonicity gives p≥1959 and r<r(1959)<1959, so r≤1958. The distinctness hypothesis rules out equality. Therefore the smaller base always lies in the explicit interval 979 through 1958, even though the larger base has no bound from this argument alone.

The target modulo 3 gives σ(Q)≡2 mod 3. Here σ(H)≡1 mod 3, so necessarily p≡2 mod 3 and r≡1 mod 3. Also gcd(σ(Q),105·157)=1 follows from the target and the support, requiring gcd(r+1,105·157)=1. In the p<r ordering, the replay checks all 65 prime p in [980,1958] satisfying the necessary mod-3 and freshness conditions. None gives an integral r quotient.

In the r<p ordering, the replay checks all 38 primes r in [979,1958] satisfying the necessary mod-3, output-coprimality, and freshness conditions. Recover p using

    (rd−A)p² − A(r+1)p + 157−A(r+1) = 0.

Here rd−A>0 and the constant term is negative, so there is one positive root. None of the 38 discriminants produces an integral positive root. Both filters are necessary, and therefore their failures exclude the stated physical family.

Two planted exact controls on the same H validate both orderings. The genuine supported products (p,r)=(1013,1033) and (1019,1009) give positive literal shifts 83074847407212714261192066005907753871 and 83620191708394599378339226973322130375 respectively, not 157; direct substitution and the discriminant identity hold at each planted shift. These controls are not witnesses for the target. Duet's independently queued cofactor factorization is not needed for this exclusion and is not disturbed by this work.

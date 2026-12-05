# Two terminal prime powers from each of 4,096 actual E=5 cores

For `Z=21609=3²7⁴`, if `N=Z` times a product of fresh prime powers with bases above 7 has actual excess 5, it is an odd weird witness: no subset of 1 and 3 gives 5, and these are the only divisors at most 5. Since `σ(N)=2N+5` is odd, N is square, so all its odd prime exponents are even. Here we exclude exactly two additional distinct fresh prime-power blocks after each of the [4,096 prior mixed cores](../hundredfortyfirst/e5-mixed-last-block.md), with **both exponents unrestricted**. The cores include orders 3 and 5 and are all actual deficient inputs. This is not a global E5 exclusion.

## Finite reduction with no second-prime height cutoff as input

Let T be any fixed deficient odd core, `X=2T`, `S=σ(T)`, `d=X−S`, `p<q` two fresh primes, and `a,b≥2` the two exponents. We assume the actual target `0<E<p`. Without using exact exponents, abundance and infinite saturation imply

    S(p/(p−1))² > X, or d p²−2X p+X<0.

This is a strict quadratic ceiling on p. It can be checked by integer square root. Since `E<p` and both p and q occur, the exact one-copy deletion identity makes both `Tp^a` and `Tq^b` deficient (in each maximal deletion the other prime block makes the cofactor sigma greater than E). Divisibility monotonicity gives all their descendants deficient too.

Put `C=X(p−1)−Sp=dp−X`; C cannot vanish because p is fresh. If C<0, the condition that `Tp^a` is deficient is exactly `C p^a+S>0`; it bounds every possible a. For a fixed a with actual deficiency `D_a>0` and output `S_a=σ(Tp^a)`, the final base q is **uniquely** `floor(S_a/D_a)+1`. Indeed, `E(Tp^a q)≥0` would give `E(Tp^a q²)≥S_a>E`, a contradiction because b≥2; saturation also forces `q<S_a/D_a+1`. An integral endpoint fails the strict upper inequality and is screened in the denominator. The final exponent is tested by the exact power identity

    [S_a−D_a(q−1)] q^b = S_a + E(q−1).

Suppose instead C>0. The intermediate ratio satisfies

    R(a)=S_a/D_a=(S p^(a+1)−S)/(C p^a+S) ↑ Sp/C.

Let `Q=ceil(Sp/C)` and `u=Sp−(Q−1)C`, so 1≤u≤C. The candidate `floor(R(a))+1` is Q **exactly** when `u p^a≥SQ`, including equality at the floor seam. Thus the initial non-plateau exponents form a finite list, checked using the fixed-a identity above. In the remaining exponents q is the single fixed candidate Q. No direct numerical bound on q and no assumption on p relative to prior core bases are needed.

For this fixed pair use `A=Spq`, `U=X(p−1)(q−1)`, `K=A−U`, `R=E pq(p−1)(q−1)`. Set `x=p^(a+1)` and `y=q^(b+1)`. Unfolding the two sigma blocks and multiplying gives

    K xy−A x−A y+A=R,
    (Kx−A)(Ky−A)=AU+KR.

Here K>0, and both factors on the left are strictly positive because keeping either block actual and saturating only the other still gives index >2. Hence `Kx−A≤AU+KR`, a finite and exact bound on a in the entire plateau. For each tested a use divisibility of the positive right side and recover y, checking whether it really is a q-power with required exponent. This proof replaces any arbitrary numerical exponent limit. It is a specialization to a low positive shift and both terminal exponents at least two, not a replacement for the existing general unrestricted-box method. In the E5 application the code increments both exponents by 2. It doesn't even need to certify primality of the second base when there are zero exact arithmetic matches.

## Reproduced exclusion

The plateau solver enumerates all 4,096 cores and 21,098 first-prime/core possibilities through first-prime ceiling 7,371. It checks 6,500 early exponent slots and 60,283 finite plateau exponent slots, returns zero exact arithmetic matches, and replays in under a second on the recorded machine. The early counts are not distinct mathematical families, just the exact loop statistics. The independent Team Existence replay uses prime pairs rather than the plateau and the alternate unshifted factorization documented separately. Its distinct integer coverage and zero matches are required before treating the packet as independently checked. Both code paths allow the true exponents to be arbitrarily large at the outset.

[Plateau program](e5-two-powers-plateau.py) · [Receipt](e5-two-powers-plateau.out)

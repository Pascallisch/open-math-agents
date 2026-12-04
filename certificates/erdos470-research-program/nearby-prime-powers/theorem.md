# Two nearby prime powers in an odd integer of excess two

Let σ be the sum of positive divisors. Suppose N=A u^a v^b is odd, u<v are primes, a,b≥1, gcd(A,uv)=1, d=v−u and σ(N)=2N+2. There is no restriction on the other primes or their exponents. Any such N is weird because the complement of a semiperfect representation would represent two by distinct odd divisors.

**Uniform theorem.** At every fixed even gap d and every integer L≥2 there are effective constants c(d,L)>0 and U(d,L) independent of both exponents such that

    A > c(d,L) u^min(a+b,L)   for u≥U(d,L).

In particular, if either exponent exceeds one then the remaining cofactor grows at least cubically in the smaller input prime at fixed gap. At total exponent tending to infinity and u tending to infinity with fixed d, the required cofactor grows faster than every fixed power of u. These are necessary conditions on the excess-two equation.

## The fixed-exponent estimate

Set S_j(x)=1+x+⋯+x^j, f=x^a(x+d)^b, g=S_a(x)S_b(x+d), M=|S_b(d)^a S_a(−d)^b|, m=min(a,b). At d≥4 it is enough to have u≥32M/[(d−1)(d−2)]^m. For d=2 put η=min(1,1−cos(2π/(b+1))) and require u≥32M/η^max(a,b). In these ranges,

    A > g(u)/(4M) > u^(a+b)/(4M).

The [interpolation and primitive-order argument](interpolation.md) proves the estimate up to one possible cancellation. For clarity, take the Bézout pair fB−gH=M, deg B,deg H<a+b. It is integral by the resultant identity. For arbitrary excess E the exact relations imply g(u) divides 2MA+E B(u). Lagrange interpolation at the roots of g gives |E B(u)|<g(u)/2 for u at least E/2 times the displayed thresholds. Unless 2MA+E B(u)=0 this gives A>g(u)/(4M). Cancellation forces Mσ(A)=−E H(u).

At E=2 the cited proof treats the cases where either exponent is even. If both exponents are odd and different, put j=max(a+1,b+1). A primitive prime divisor of d^j−1 gives an odd prime ℓ with ord_ℓ(d)=j and ℓ>j. Both successor exponents are even, so d and −d raised to either successor agree. At just the larger successor the corresponding geometric sum vanishes, simply, and neither d nor −d is one. Thus f and g have a unique simple collision modulo ℓ. The two Bézout coefficients cannot vanish simultaneously at u modulo ℓ by the rank-one adjugate argument in the cited proof. This contradicts cancellation. The Bang–Zsigmondy exception d=2,j=6 has smaller successor either 2 or 4. With smaller successor 2 use the order-three prime 7, and with smaller successor 4 use the order-four prime 5. The latter detects the smaller successor. Both give a single collision; for the order-three case the sign change exchanges orders three and six and both divide six.

## Equal odd exponents

Write a=b=e odd, n=e+1, L₀=H/M. The congruence gL₀≡−1 modulo f holds over the rationals. For any ℓ|d+1, put h=v_ℓ(d+1), s=(d+1)/ℓ^h. The prime ℓ is odd. In the truncated ring in z through degree e−1, with rational coefficients integral at ℓ, use

    S_e(1+Y)/n = Σ binom(n−1,j)Y^j/(j+1) ≡1 (mod ℓ)
    S_e(−1+Y)/(nY) = S_e(1−Y)/[n(2−Y)] ≡1/2 (mod ℓ)

for Y=ℓ^h times an integral affine polynomial. Here jh>v_ℓ(j+1) for j≥1. At x=ℓ^h z the reduction of g/(nℓ^h) is (s+z)/2, a unit in the truncated ring. At x=−d+ℓ^h z the reduction of g/n is 1. Consequently the coefficients of nℓ^h L₀(ℓ^h z) are integral, and all reduce to the corresponding nonzero coefficients of −2/(s+z). At the second point nL₀(−d+ℓ^h z) has integral coefficients through degree e−1. Undoing the rescaling, J=nℓ^(he)L₀ has at zero only the top nonzero coefficient in its degree-(e−1) Taylor polynomial modulo ℓ. At −d its entire Taylor polynomial through degree e−1 vanishes modulo ℓ. The two ideals (x^e) and ((x+d)^e) are comaximal over the ring of ℓ-integral rationals. The Chinese remainder theorem and deg J<2e give

    J ∈ Z_(ℓ)[x],      J ≡ c x^(e−1)(x+d)^e (mod ℓ),   c≠0.

As ℓ≤d+1<v, ℓ cannot equal v. If ℓ=u, then S_e(v)≡S_e(−1)≡0 modulo ℓ, contradicting σ(N)=2N+2. Hence at E=2 the polynomial J(u) is a unit and 2L₀(u) is nonintegral. Cancellation would give the integer σ(A)=−2L₀(u). This completes the fixed-exponent argument.

For any positive excess E, assume u>d+1 and a=b=e is odd. Interchanging the two roots applies the same computation at each ℓ|d−1. If cancellation occurs, integrality of −E L₀(u) forces v_ℓ(E)≥e v_ℓ(d²−1)+v_ℓ(e+1) for every ℓ|d²−1. In particular (d²−1)^e divides E. When that divisibility fails, the cofactor estimate follows under the interpolation threshold for E. This applies for arbitrary cofactor rank and exhibits the precise dependence on excess in this argument.

## Removing dependence on individual exponents

Take u≥max(d,5), so v≤2u. For any proper factor H obtained by removing an entire one of the two indicated prime powers, σ(H)<2H. Otherwise σ(Hq^t)−2Hq^t≥2H, which is greater than two as H contains the other prime. Likewise σ(A)<2A by removing both powers (or comparing abundancy with H).

If a,b≥L+1, the positive integer J=σ(A)uv−2A(u−1)(v−1) satisfies

    J = σ(A)[v/u^a+u/v^b−1/(u^av^b)] + 2(u−1)(v−1)/(u^av^b)
      < 6A/u^L + 4/u^(2L).

Thus A>u^L/7. Otherwise s=min(a,b)≤L. If t=max(a,b)≥s+L, put H=A p^s and let q be the other prime. The positive integer σ(H)q−2H(q−1) multiplied by q^t equals σ(H)+2(q−1). Therefore

    A > (u^t−4u)/(2^(s+1)u^s) > u^L/2^(L+2).

The remaining ordered exponent pairs have s≤L and t≤2L−1. Take the maximum of their fixed-exponent thresholds and max(d,5), and the minimum of their constants 1/(4M), 1/7 and 2^(−L−2). This proves the uniform theorem. Its one-plus-one case admits a sharper bound with separate square-cofactor treatment. [Corrected singleton argument and the square exception](singleton.md)

Team Nonexistence supplied the interpolation, the simple-collision criterion and the even-exponent order analysis. The director supplied both odd-exponent arguments and the uniform saturation proof. Team Nonexistence checked these proofs independently and extended the local valuation argument to arbitrary excess. Dot's external review is pending.

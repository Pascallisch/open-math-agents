# Signed normalized equation and physical gcd obstruction

7 December 2026. The normalized exact equation and the balanced-cluster coprimality result are prior project work, particularly `small-excess-heights.md` and `actual-excess-directive/height-bridge/result.md`. The following rank-free physical implication combines the full normalized core row with the actual E. It has been self-checked only; independent review is outstanding.

Let N=KT be odd and weird, with K deficient, gcd(K,T)=1 and D=2K−σ(K)|K. Set S=σ(K)/D and E=σ(N)−2N=De>0. Assume the full divisors of K have subset sums Dj for every integer 0≤j≤S. Write q=P⁻(T). No bound on the number of exterior primes, their spacing or their positive exponents is assumed.

## Physical-to-arithmetic lemma

We have e>S. Moreover, every divisor r of gcd(T,e) satisfying 1<r<T obeys

    r<e/S.                                                       (1)

In particular, T is composite and, for every exterior prime p dividing e, p<e/S. Therefore

    e≤qS  ⇒  gcd(T,e)=1  ⇒  gcd(T,Sσ(T))=1.                    (2)

Proof: the unit core row represents every positive multiple D through DS, so e≤S would represent the actual excess. If T were a single prime p, then e=S(p+1)−(S+1)p=S−p<S, impossible. For any divisor r|T with r<T, scaling any full core-divisor subset by r yields distinct proper divisors of N. If r|e and e/r≤S, the core subset of sum D(e/r) would represent E. This proves (1). Since T is composite, every prime p|T is a proper divisor. If e≤qS and p|gcd(T,e), then e/p≤S, a contradiction. Finally the exact equation e=Sσ(T)−(S+1)T gives gcd(T,e)=gcd(T,Sσ(T)).

A sharper corollary describes the full common divisor g₀=gcd(T,e): if g₀<T, then g₀<e/S unless g₀=1; if g₀=T, then T/q<e/S. The latter uses the proper divisor T/q, and also covers repeated powers. These are necessary conditions for an actual miss, not sufficient conditions for weirdness. With e<Sq the conclusion is robust to arbitrary sparse support and unbounded rank. The hypothesis e≤qS is substantive; it does not hold automatically.

## Signed local budgets and the one-sided integer

Let p_i^{a_i}||T and F_i=σ(p_i^{a_i}). Since p_i∤F_i, the actual normalized equation gives

    min(a_i, v_{p_i}(S)+Σ_{j≠i}v_{p_i}(F_j))
      =min(a_i,v_{p_i}(e)).                                     (3)

Thus every exterior base p∤e is absent from S and from all other output blocks F_j. More generally, if e<q^k for a positive integer k, at most k−1 exterior prime bases can occur in S or be targeted by any exterior output. Valuations at those targets are controlled by (3); when a_i≤v_{p_i}(e), (3) records only the truncated sum and does not bound further incoming valuations. This explicitly preserves the saturated-target branch. Under (2) all exterior target bases are absent, including in the head S, for arbitrary rank and spread.

Put Q=σ(T)−T>0. The same signed equation is

    SQ−T=e.                                                       (4)

Whenever e<Q, it gives the exact one-sided integer and actual residue

    S=ceil(T/Q),    e=(−T mod Q),    gcd(T,Q)=gcd(e,Q).          (5)

Here (−T mod Q) is the least nonnegative residue. Independently of e<Q, the regime e≤qS forces T, Q and e to be pairwise coprime: gcd(T,e)=1 and gcd(T,Q)=gcd(e,Q) divide it. Equivalently, with g=gcd(T,Q), the reduced rational (T/g)/(Q/g) has determinant e/g against the integer S, and gcd(e/g,Q/g)=1. This is a direct nearest-integer statement; unlike a generic rational separator it needs no second denominator and remains valid for arbitrary rank and prime gaps. It does not ensure that the integer S corresponds to any actual deficient core.

If N is also strictly primitive abundant (as a least weird N is), set M=max_i F_i. Deleting one occurrence of a largest-output exterior base gives e<Sσ(T)/M. From (4),

    e/Q < S²σ(T)/[M(T+e)] ≤ S(S+1)/M.                           (6)

Consequently M≥S(S+1) guarantees e<Q and hence (5), with no rank restriction. This is sufficient, not necessary. In the odd exact-excess-two case, D|E and D odd imply D=1 and e=2. The physical unit-row bound e>S then forces the odd integer S=1, so K=1. Thus no nontrivial complete normalized core can occur at E=2. For the remaining K=1 case T is composite and Q≥1+q≥4, so (5) applies even without the M condition and Q|T+2. This leaves the odd weird E=2 existence question open.

**Controls and scope.** The genuine even weird integer 70 with K=1 has D=S=1, T=70, e=4, q=2, gcd(T,e)=2 and e>qS. It satisfies (1) because 2<4; it shows that omitting the small-excess hypothesis cannot give universal coprimality. The odd primitive abundant 945 with K=1 has S=1, e=30 and gcd(T,e)=15, again with e>qS; it is semiperfect and only tests the arithmetic. In both cases (4)–(5) hold. These controls do not provide an odd weird example or verify the new implication in its positive range. The previous balanced-width theorem already derives gcd(T,e)=1 in its own scope; the new point here is the broad condition e≤qS and its direct literal-divisor proof, together with the truncated valuation and nearest-integer consequences.

## Unique normalized core from a tail and a small actual excess

The one-sided residue also gives an inverse reconstruction at arbitrary exterior rank. Fix any odd T>1 and a positive actual excess E with Q=σ(T)−T>E. Any odd abundant N=KT satisfying gcd(K,T)=1 and D=2K−σ(K)|K has e=E/D≤E<Q. Therefore the tail fixes

    S=ceil(T/Q),   e=(−T mod Q),   D=E/e,   K=D(S+1)/2.      (7)

If e=0, e∤E, D is even, S≢1 mod 4, K is not coprime to T, or σ(K)≠DS, no such normalized core exists. If all these tests pass, the resulting K is the **unique** possible normalized core for this particular (T,E), and its exact abundance equation holds. Completeness of its physical divisor row, primitive deletion and weirdness remain separate tests. This is an inverse reconstruction, not a claim that any candidate exists.

More generally, for a given (T,E), uniqueness holds whenever the unknown core is known to satisfy e<Q, for instance under the primitive condition M≥S(S+1) in (6). The direct input-only test Q>E is stronger but requires no unknown-core parameter. Its dependence on the exact E is essential: using merely a bound on E does not determine D. Unlike enumeration of exponent boxes, (7) is pointwise and makes no assumption on the number or spacing of prime factors of T. This gives a concrete bridge between the multiplicative exact-equality search and the physical miss track.

For the genuine controls, (7) recovers K=1: at (T,E)=(70,4), Q=74, and at (945,30), Q=975. The former is even weird; the latter is odd primitive abundant but semiperfect. Neither witnesses an odd weird number or a nontrivial normalized core.

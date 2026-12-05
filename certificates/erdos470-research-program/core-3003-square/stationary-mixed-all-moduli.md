# All finite moduli at a mixed stationary endpoint

Fix V=3003², γ=819, v=11011, X=22022, K=22021, and a=5453. Put J=a²−a+2−v=29718747 and n=(J−1)/2=349·42577. The k=0 branch of the second division gives the following expressions for B=z²:

    u=[vB+(a−1)/2]/n,      P=uJ+1−a=[XJB+a−1]/(J−1),
    Q=XJB−a(J−1)−1,         r=a(a²+1−v),          j=u+1−r.

Whenever u is an odd integer and B is sufficiently large, P and Q are odd positive integers with Q>PV, 1≤j≤u, P=XB+u, and the mixed endpoint identity

    (XB−1)(P²+P+1)(Q+1)−XB P²Q = Pv−j.

These are exact polynomial identities and size inequalities. The original stationary equation is XB−Kσ(B)=1. The already certified control uses z*=349952920235333, a prime above V. Its 34-digit P and 41-digit Q are prime and its actual stationary equation fails. [Mixed arithmetic and prime certificates](stationary-mixed-dichotomy.md)

For every finite modulus d, every prime and rank floor, and every 0<ε<2−I(V), choose B to be a product of squares of arbitrarily many distinct actual primes above both the requested floor and V. All the displayed integer endpoint requirements can hold together with

    XB−Kσ(B)≡1 modulo d,       gcd(PQ,d)=1,       B≡1 modulo K,
    2−ε < I(VB) < 2−ε/2.

The actual original sumset gap (s(V),V) persists. The true deficiency may be chosen larger than γ. As in the singleton construction, an infinite sequence can also satisfy 0<2−I(VB)<exp(−C sqrt(log(VB))) at any prescribed C>0. P and Q obey every primality obstruction from d; simultaneous primality of these particular outputs is a separate condition.

The two terminal primes in this theorem are selected after forming W=VB. Other prime bases in B may grow without bound. The stricter family with exactly two fresh primes above 18,034,354 forces every earlier absorbed prime into the fixed palette (V,18,034,354]. That restriction changes the real approximation problem. No index limit of this palette can equal X/K: at a limit with a saturated exponent the largest saturated prime divides the cleared numerator on the left but divides neither X nor the denominators on the right. With all exponents finite, equality would force K|B, although K=19²·61 is coprime to this palette. Compactness therefore gives a positive separation in the stricter family. Its true stationary equation I(B)=X/K−1/(KB) has only bounded candidates, for which the director is developing an effective search.

## The residue classes for the three initial prime squares

Work at every prime power dividing T=16 K n²d. At most six odd primes outside 349,42577 require special handling:

    XJ+a−1 = 2·37·8209·1077371,       XJ−a(J−1)−1 = 5·110543·890893.

All six listed odd divisors are prime. For every other prime power outside the two denominator primes, prescribe all three input primes congruent to −1. This gives B≡σ(B)≡1, satisfying the stationary congruence. P and Q are units, because multiplying P by J−1 gives the first displayed numerator at B=1. At 2, n is odd, a≡1 modulo four, and every odd square gives odd u,P,Q.

At each of the six exceptional primes require the first input to equal X and the other two to equal −1 modulo the corresponding power. Then B≡X² and σ(B)≡1+X+X². Stationarity is automatic because Xr²−K(1+r+r²)−1=(r+1)(r−X). The output residues are as follows.

| Prime | P | Q |
| --- | ---: | ---: |
| 5 | 3 | 2 |
| 37 | 26 | 31 |
| 8209 | 5610 | 6249 |
| 1077371 | 323337 | 926699 |
| 110543 | 21977 | 88713 |
| 890893 | 767001 | 455997 |

At the remaining primes ℓ=349 and 42577, enforce product z* for the three initial input primes, with their σ-product equal to (Xz*²−1)/K at the required precision. Fix t and write s=z*/(tr), S(x)=1+x+x². The table gives a solution of S(t)S(r)S(s)=(Xz*²−1)/K modulo ℓ. The last column is the derivative with respect to r after substituting for s.

| ℓ | t | r | s | target | derivative |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 349 | 2 | 54 | 67 | 281 | 299 |
| 42577 | 4 | 10017 | 21687 | 661 | 20537 |

Indeed the derivative is S(t)[(2r+1)S(s)−S(r)(2s+1)s/r]. All denominators are units. Hensel's lemma therefore lifts r at each prime and s=z*/(tr) continues to have the prescribed product at every precision. The extra powers from n² ensure ordinary divisibility of vB+(a−1)/2 by n and preserve the unit residue of P after division by n. At these primes P and Q agree with those of the certified z* control. All local choices are units and combine by CRT. Dirichlet's theorem produces three distinct actual primes in the chosen classes above any floor.

Each further input prime may be chosen congruent to −1 modulo T. Its square and σ of its square are both one, so it preserves the integrality, stationary congruence and unit outputs. For ℓ|K the generic construction retained B≡1. Since J−1>V, the ratio Q/P tends to J−1>V as B grows, and the fixed r is eventually at most u. The prefix below V is the true V divisor list because every fresh prime exceeds V. Finally the [neutral-prime index construction](stationary-all-moduli.md) gives the desired rank, index interval or stronger quantitative sequence while retaining every congruence. This treats the second of the two remaining endpoint patterns. [Independent Hensel and CRT replay](check-stationary-mixed-all-moduli.py) · [Receipt](stationary-mixed-all-moduli.txt)

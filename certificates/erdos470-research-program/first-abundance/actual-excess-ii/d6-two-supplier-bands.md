# Deficiency six: disjoint true-excess bands with two remaining bases

7 December 2026. This continues `first-failed-fold-deficiency.md` for the director's fixed sparse H. The proper center and old-height restrictions are due to Nonexistence I's prior audit; the gap-ten propagation was proposed by the director. The proper-divisor row folding is related to the earlier `nonexistence/sparse-tail-first-abundance.md` and `nonexistence/terminal-prime-power.md`; those sources do not imply the unconditional closure of this deficiency-six branch. No new range search or odd weird example is claimed.

Assume the conditional first-failure setting: N is a divisibility-minimal odd weird multiple of H, true E=σ(N)−2N≥954, and at the first failed *sufficient gap-ten test* the preceding proper prefix P has d=2P−σ(P)=6 and exactly two distinct fresh exterior bases q<r remaining, with arbitrary positive heights. The inherited proper subset center of P is

    [954,s(P)−954]=[954,P−960].                             (1)

Minimality makes Pq a proper deficient divisor. Put T=P/3. Since σ(P)=2P−6, deficiency of Pq gives q>T−1. Here T is an integer divisible by 3 and greater than 3, so prime q≠T and q>T. Saturating both exterior blocks and applying Bernoulli gives q<2T=2P/3. P is at least the enormous fixed H, so in particular

    q≤P−1913.                                                 (2)

## Literal disjoint-row bands

The fixed H-divisors 1,3,5,7,9,15,21,35,45,63,105 total 309. Their subset sums are exactly [0,309] with 2 and 307 missing; the companion checker verifies this small fixed set. They are proper divisors of P. For every attainable y from these coins, an independently chosen proper-P subset of sum x in (1), and v∈{0,1},

    x + qy + rv

is a sum of distinct proper divisors of N. The unit-P, q-P and r-unit rows have distinct exterior valuations; the r term is a single physical divisor, and no singleton-exponent assumption is used. Thus each y and v supplies

    [qy+rv+954, qy+rv+P−960].                              (3)

Taking v=0 and y=0,1, the intervals meet by (2), giving a first band [954,P+q−960]. Taking y=3,…,306 gives a second band [3q+954,P+306q−960], since consecutive shifts also meet by (2). Taking v=1,y=0 supplies the separate r-band [r+954,P+r−960]. Every integer in any of these intervals is represented at the same physical N; if one equals the true E, N is semiperfect.

Consequently an actual weird N with E≥954 must satisfy

    E>P+q−960, and either E<3q+954 or E>P+306q−960.          (4)

If 2q≤P−1913, the first two bands meet and necessarily E>P+306q−960. Even when they do not meet, the physical r-band bridges that gap whenever

    3q−P+1913 ≤ r ≤ P+q−1913.                               (5)

Under (5), every E in [954,P+306q−960] is represented. These conditions eliminate wide actual-E ranges for this one deficiency alternative and any two-block heights; they do not eliminate the entire d=6 branch. Other attainable low y, or additional proper-P digits, can only enlarge the represented region.

## Same-prefix arithmetic restrictions

Since 9|P and σ(P)=2P−6, one has v₃σ(P)=1 and gcd(P,σ(P))=3. Thus no prime input base other than 3 divides σ(P). Write H_b=Vx^b, x=88494327859513, and P=Vx^b K where K is the product of the already folded exterior blocks. Direct fixed-core arithmetic gives v₂σ(V)=32, v₃σ(V)=1, V≡9 mod24, x≡1 mod24 and gcd(V/3,σ(V)/6)=gcd(x,σ(V)/6)=1. It follows that

    P≡3 (mod 2³¹),    P/3≡1 (mod 2³¹),    K≡3 (mod 8),
    (V/3)x^b K≡1 (mod σ(V)/6).                              (6)

The last congruence uses σ(V)|6(P/3−1) and has unit coefficient; it is a necessary input/output condition, not a contradiction. Also x≡3 mod5 and x≡2 mod7, so no-supplier forces b≠3 mod4 and b≠2 mod3. These restrictions refer to this exact P, not just to a formal cofactor with the same deficiency.

## Physical scope control

The d=6 sign and no-supplier facts alone cannot contradict two remaining bases. The genuine P=1155 has σ(P)=2304, d=6, gcd(P,σ(P))=3 and T=385. For q=389,r=397, N=178370115 is strictly primitive abundant with true E=886650. It is semiperfect, with the physical disjoint-row witness

    E=(105+11+3)+389·(σ(P)−1−3−21).

This control does not contain the fixed H and does not have the large radius-954 center, so it is not a counterexample to (3)–(6). It shows why the numerical deficiency, positive excess and supplier signs alone are insufficient. The companion `d6-two-supplier-bands.py` verifies the low digit set, fixed-core valuations and congruence prerequisites, and this literal control including all maximal deletions and distinct witness divisors. No actual fixed-H deficiency-six prefix is asserted.

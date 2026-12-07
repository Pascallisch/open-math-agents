# D=3 resonance: independent rank audit and exceptional suppliers

Terra Nonexistence I, 2026-12-07. The rank/divisibility alternative is the director's; the two-prime row certificates are credited in `actual-excess-directive/angular/order/resonant-two-prime-digits.md`. This note independently checks the bounds and develops the supplier consequence. It concerns the physical D=3 resonant class only, with no existence claim.

Let weird N=mp^3q^2 with fresh distinct odd primes p<q, m an odd square, g=gcd(σ(m),2m), h=m/g=(3p−1)/2, and σ(m)/g=3p−4. In this class p≥29, h≥43 and 3∤h. Hence I(m)=2−3/h>3/2. A single odd prime-power block has index strictly below 3/2, so m has at least two bases.

Assume rad(m)^2|h. Then 3∤m. If 5|m, also 7|m would give 175|h, and 11|m would give 3025|h; the cited physical row certificates make either case semiperfect. For the latter independently, at A=3p−4, q=3p²−4p−8 and C=72p³−p²−297p−228, the row digits (A−176,A−176,26,36,6,12) on (1,p,p²,p³,q,pq) sum to C identically. The required omitted/used divisor sums from 3025 are 176=55+121, 26=1+25, 36=11+25, 6=1+5, 12=1+11; each row is separate and its digits are literal divisors of the same m. Thus with 5 present the next base is at least 13 and h≥4225. Without 5 the first two bases are at least 7,11 and h≥5929.

For at most 14 bases the exact upper saturation bounds, with every exponent sent to infinity, are respectively

    (5,13,17,19,23,29,31,37,41,43,47,53,59,61):
    5855632691117327/2966529717043200 < 8447/4225 = 2−3/4225;
    (7,11,13,17,19,23,29,31,37,41,43,47,53,59):
    95993978542907/48157949952000 < 11855/5929 = 2−3/5929.

Each conflicts with I(m)≥the corresponding right side. Hence ω(m)≥15 and Ω(m)≥30, with Ω(N)≥35 and ω(N)≥17 since p,q are fresh and their heights are 3,2. Conversely, if rad(m)^2 does not divide h, some r^e||m has v_r(h)≤1; e is even and v_r(g)=e−v_r(h)≥e−1. This is precisely the alternative, with all boundary equalities accounted for. It does not assert the alternatives are disjoint.

## Exact consequences of an exceptional block

Let r^e||m be exceptional, e≥2 even, and put M=m/r^e. Then σ(r^e)≡1 mod r, so all r-adic divisibility in σ(m) comes from σ(M). More precisely:

* If v_r(h)=1, then v_r(g)=v_r(σ(M))=e−1.
* If v_r(h)=0, then v_r(g)=e and v_r(σ(M))≥e.

For any source s^(2a)||M with r|σ(s^(2a)), either s≡1 mod r and r|2a+1, or ord_r(s)>1 is an odd divisor of 2a+1. In both cases s is a quadratic residue modulo r. Exactly,

    v_r(σ(s^(2a))) = v_r(2a+1)  if s≡1 (mod r),
    v_r(s^d−1)+v_r((2a+1)/d)   if d=ord_r(s)>1 divides 2a+1,
    0                              otherwise.

Thus the required output multiplicity may come from one block: there is no general claim of distinct suppliers. Since I(M)<I(m)<2, σ(M)<2M, so the same divisibilities force M>r^(e−1)/2, improved to M>r^e/2 when r∤h. Also r^(e−1)|g|E, and in particular e≤1+v_r(E). This is a condition at the actual excess, not a normalized excess. If gcd(m,E)=1, the exceptional alternative is impossible.

A sharper ramified example is r=3. Since 3∤h, a block 3^e||m necessarily has 3^e|g. A source s^(2a)||M can supply 3 only when s≡1 mod 3, in which case its contribution is exactly v_3(2a+1). Therefore

    sum_{s^(2a)||M, s≡1 (mod 3)} v_3(2a+1) ≥ e.

As e≥2, either at least two different blocks supply 3, or a single source has 9|2a+1 and hence exponent 2a≥8. This is a conditional restriction, not a contradiction: a high block can supply the whole valuation. The physical resonance already has a large true excess, so substituting small excesses here should not be presented as a new exclusion of those excesses.

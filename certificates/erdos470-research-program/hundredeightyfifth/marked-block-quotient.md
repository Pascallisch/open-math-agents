# Every fresh block of the shared deficiency-eight core has a large cofactor

This concerns one constructive family, not every odd weird number. Fix

    B = 9·313·17047⁴·2159636974787²,
    C = B ∏ p_i^312,
    σ(C) = 2C−8,

with the p_i distinct fresh primes greater than 68. The two candidate witness routes on this exact core were previously published. Here no exterior prime forms are assumed, except in the optional comparative wheel audit. [Shared exact core and witness alternatives](../hundredeightyfourth/six-form-transfer.md)

For **any** marked fresh prime q, set U=C/q^312, F(x)=1+x+⋯+x^312 and write U=313 V². Then there is a positive integer h with

    U = h F(q)+4q,
    σ(U) = 2h q^312+8(q−1),
    2U−σ(U) = 8+2h(1+q+⋯+q^311),
    h ≡ 13 (mod 32).

The fractional cofactor condition on every marked block strengthens to

    h ≥ 397,   U > 397 q^312,   q^312 < sqrt(C/397).

Moreover, if h=397, the prime q is at least

    11230216601963183434644298410892077630707190789372179,

so the exact core C has at least 32,483 decimal digits **in this branch alone**. Neither conclusion supposes a bound on the number of fresh blocks.

## Exact inverse and the old-output constraint

Since σ(U)F(q)=2Uq^312−8 and q^313≡1 modulo F(q), multiplication by q gives F(q) | 2U−8q. F(q) is odd, so h=(U−4q)/F(q) is an integer. Its numerator is odd and F(q)>4q, hence U>0 forces h>0. Substitution gives both other identities. For the 2-adic calculation U≡B≡9 modulo 32. For odd q one has F(q)≡25,17,9,1 modulo 32 on q≡1,3,5,7 modulo 8, respectively. In all cases 13F(q)+4q≡9 modulo 32. This proves the claimed residue.

For any odd prime ℓ dividing σ(U), **not just the fixed seed's output**, the second identity forces the nonzero root

    h q^312 +4q−4 =0 (mod ℓ).

The root is nonzero because gcd(C,σ(C))=1. There is no need to assume ℓ∤F(q) or ℓ not congruent to one modulo 313. Since B is unitary in U, every odd prime of σ(B) is an available test. On a prefix containing a certified fresh input p≠q, every prime of F(p) can supply further tests. This is an exact relation between the cofactor and a marked block rather than independent local-solubility of the core at a prescribed modulus.

## Unconditional exclusion of the low marked band inside this family

The residue h≡13 mod 32 leaves twelve h<397. The following pairs `(h,ℓ)` fail by small-residue calculation:

    (13,7), (45,3), (77,17), (109,5), (141,3),
    (173,13), (205,37), (237,3), (269,5), (333,3).

At each prime, U must lie in B times a 312th power, and the right side of the σ(U) identity must vanish exactly when ℓ|σ(B). All fresh block sums F(p) are units at these primes, since none is 313 or 1 modulo 313. The possible q residues are all the units, so the displayed contradictions are direct finite calculations with no rank assumptions. The final two h are 301 and 365. Use respectively ℓ=84,453,435,623,223,761 and ℓ=48,854,911,779,665,276,071, both certified prime divisors of σ(B). In both instances

    gcd(X^ℓ−X, h X^312+4X−4) = 1 in F_ℓ[X].

A direct C++ coefficient reduction and an independent general polynomial-ring calculation in Python give the same results. The larger modulus requires more than 64 bits, so the C++ implementation splits one multiplier at 60 bits before the modular reduction. The original seed's [Lucas primality replay and hints](../sixtythird/check.py) verify the prime field hypotheses. This proves h≥397 and U>397q^312 from F(q)>q^312.

At h=397 the same two polynomial gcds both have degree one. Combine their roots with the unique root modulo 95467 and the independently forced small-prime residue classes. The replay gives a single residue class modulo 53,212,656,186,966,521,375,443,723,751,689,173,939,567,134,604,921,270. Its least positive representative is the 53-digit bound above. The digit claim follows exactly from C>397q^624. No primality of that particular representative or existence of a valid extension is asserted.

## Effective high-height reduction for each bounded marked ratio

The primary hyperelliptic bound used earlier at signed excess already implies effective finiteness for each bounded ratio U/q^312. Here is a short separate check of its squarefree hypothesis on this seed. For fixed h≥397 let P(X)=hF(X)+4X. Put R=(X−1)P=h(X^313−1)+4X(X−1). Any repeated root of P satisfies R=R'=0, hence

    X R'−313R = −1244 X² +1248 X+313h =0.

Both roots of that quadratic are real. But P(x)>0 at real x≥0. At x=−y with y>0, F(−y)=(y^313+1)/(y+1)≥y/2: for y≤1 use 1/(y+1)≥y/2, and for y≥1 use y^313/(y+1)≥y/2. Thus P(−y)≥(h/2−4)y>0. So P is squarefree. The equation P(q)=313V² is an integral point on a genus-155 curve. Theorem 2.2 of Bérczes–Evertse–Győry with a polynomial of degree 312 and multiplier b=313 bounds log q effectively in terms of h. For example the previously verified rational specialization gives (4·312)^(212·312⁴)·max(313,h+4)^(50·312⁴) as a coarse upper bound on log q. If U≤K q^312 then 0<h<K; finitely many h, an effective q bound for each, and the first identity determine finitely many C. This bound is not practical for direct enumeration and gives no uniform bound for unbounded h. [Primary theorem (2.6)](https://arxiv.org/pdf/1301.7168#page=4) · [Earlier signed excess and rational specialization](../literature/fixed-exponent-height.md)

## Scope and evidence

- [Independent small-band and exact CRT replay](independent-small-band.py) · [Output](independent-small-band.out).
- A second, broader fixed-prime wheel retains 3,712 of the 31,250 h≡13 mod 32 at h≤10⁶ before the two large old-output tests. Requiring the original two half-size forms to be prime gives 3,692 survivors of that wheel, and requiring the four new forms gives 2,922. These are only wheel survivors, unrelated to the count of actual cores. The unit local-pair group enumerator admits all possibilities if a fresh input equals a wheel modulus, rather than excluding them. [Wheel](check-block-quotients.py) · [Output](check-block-quotients.out).
- [Fast first old-output check](audit-output-polynomials.cpp) · [First results](audit-output-polynomials.out) · [Wide-integer second check](audit-second-output.cpp) · [Second results](audit-second-output.out). Rebuild with `c++ -std=c++17 -O3` and pass the marked h values, one per line on stdin.
- One optional new test on the already certified 101 prefix uses its 15-digit output prime 298865050741979 and the same first program with `-DOUTPUT_PRIME=298865050741979ULL`. This is a necessary test when q≠101. For h=397 it leaves two roots and does not exclude the branch. The sample output shows that some other marked h values are eliminated on that prefix. [Planted prefix and its certificate](../sixtyfifth/planting.md) · [Sample results](audit-planted-output.out).

The director derived the quotient, finite exclusion, CRT and prefix transfer. Team Nonexistence independently checked the quotient identities, mod-32 residue, hyperelliptic reduction and scope at arbitrary cofactor rank. Team Existence's original seed and proof of fixed output primality are prerequisites. The exhaustive arithmetic acts on h, not on a conjectured height or a bounded prime count. External referee review is outstanding. No witness or general nonexistence proof follows.

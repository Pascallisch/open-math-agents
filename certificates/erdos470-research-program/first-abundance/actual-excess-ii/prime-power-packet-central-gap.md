# A prime-power packet at the actual central-gap excess

Terra, 2026-12-07. This specializes the existing exact two-row/complement criterion, independently of the earlier small-deficiency theorem. The N=342225 primitive-square control and its central gaps were known in Team Nonexistence's `nonexistence/extreme-block-central-gap.md`; the specific two-row packet below is checked directly here. No complete normalized core or rank bound is assumed.

Let N=p^a h be odd abundant, a≥2, gcd(p,h)=1, h deficient, s=σ(h)−h and E=σ(N)−2N=s+t with 0<t<h−s. Suppose a prime power q^k divides h, q^k<h, and, for some 0≤j≤k,

    t = p σ(q^k) − σ(q^j).                                    (1)

Then N is semiperfect. Indeed all divisors of q^k are proper divisors of h; let B be those divisors and C the divisors of q^j. From the unit row take every proper divisor of h except the members of C, and from the p row take p times every member of B. These are disjoint physical rows, and the distinct divisor sum is exactly

    s−σ(q^j)+pσ(q^k)=s+t=E.

All chosen divisors are proper divisors of N; complementing them within the proper-divisor sum σ(N)−N=N+E gives a representation of N. The hypotheses are sufficient; no assertion is made that (1) is forced. This is the b=σ(q^k), c=σ(q^j) case of E∈P+pP iff some b,c∈P have pb−c=t, where P is the actual proper-divisor subset-sum set of h.

At the previously known strictly primitive square N=342225=3⁴·5²·13², take p=3, h=4225=5²·13². Then σ(h)=5673, s=1448, d=h−s=2777, and the true E=1983=s+535. With q=13, k=2, j=1,

    535=3(1+13+169)−(1+13).

The exact physical witness is

    1983=(5+25+65+169+325+845)+(3+39+507).

All nine coins are distinct proper divisors of N. The prime-deletion deficiencies at 3,5,13 are respectively 1230,4032,136, so strict primitivity is checked. This example is outside the previous small-deficiency condition d≤(p+1)/2, and also outside the rigid a=2 branch: a=4 and t=535>p.

A simpler sufficient condition applies when t<p. The actual deletion identity gives h−t≡0 mod p; therefore c=p−t is the least positive residue of −h modulo p. If c belongs to P, taking b=1 represents E as the unit-row complement of a c-subset plus the single physical coin p. But the tempting unconditional strengthening that c must always lie in P is false even for a true strictly primitive input: N=1575, p=3, h=175, s=73, E=74, t=1 and c=2. The proper divisors of h are 1,5,7,25,35, so 2∉P. That actual E still has a two-row witness 74=1+5+7+25+15+21, corresponding to b=12 and c=35. Thus the counterexample defeats the one-p-coin assertion, not the possibility of a more general two-row lift.

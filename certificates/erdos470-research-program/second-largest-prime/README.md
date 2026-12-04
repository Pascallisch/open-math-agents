# A restriction on the second-largest prime of a primitive odd weird number

Let N be odd and primitive abundant, so every proper divisor is deficient. Write r for its smallest prime, q for its largest, q^a for the exact power of q, h=N/q^a, and t for the largest prime of h. Suppose

    r ≥ 2^48,      t ≤ r^floor(r/3),      E(N)=σ(N)−2N ≥ 5t³.

If 2h−σ(h)≥2, **N is a sum of distinct proper divisors at its actual exponents**, with no upper bound on q or a. The only possible exceptional case has 2h−σ(h)=1, h an odd square and a=1. In that case a weird N must have h−5t³/2 ≤ q < h+5t³. The proof gives a narrower interval and an exact subset-sum test on each side. These conditions allow numbers with more than one very large prime, smaller excess, or smaller least prime to escape. Every least odd weird example, if one exists, is primitive, since semiperfect multiples remain semiperfect.

The director supplied the explicit elementary cutoff, the completion of all proper divisor layers of the deficient predecessor, and the extension with a completely unrestricted largest prime. Team Nonexistence developed the dense-shell bootstrap to an actual first abundance, checked the effective constants independently and sharpened the odd almost-perfect exception. The ingredients include the team's dense divisor-interval theorem and Claude Duet's earlier subset-sum gap and cofactor argument. [Dense divisor theorem](../proper-divisors/dense-dyadic-divisors.md) · [Terminal prime power](terminal-prime-power.md)

## A central interval in a rough, nearly abundant cofactor

Write s(n)=σ(n)−n and I(n)=σ(n)/n. More generally let h have all prime factors in [r,t] with t≤T=r^floor(r/3) and I(h)>2(1−1/r). We prove its proper-divisor subset sums contain the entire integer interval [g,s(h)−g] for some g≤5t³ with h≥64g². The required index inequality for our h follows from N abundant and σ(q^a)/q^a<q/(q−1).

The sum of reciprocals of distinct primes dividing h is greater than 0.49. Indeed ∏(1−1/p)≥1−Σ1/p and the inverse of that product bounds I(h) from above. Partition primes into half-open shells [Y,2Y) with Y=2^j r. A shell is dense when it contains at least 100Y^(3/4) distinct bases of h. Entirely sparse shells of lower endpoints at least a dyadic threshold V contribute in aggregate at most 700V^(−1/4), by the geometric series. Thus at least one shell is dense since 700r^(−1/4)<0.18. For a dense shell take H to be the product of the full powers of its primes in h, and put L=h/H, g=5Y³. The established shell theorem supplies every sum in [g,s(H)−g] using its proper divisors. We have H≥Y^(100Y^(3/4)), s(H)/H≥1/(2Y), and H≥64g².

Let U be the first dyadic shell threshold at least r^ceil(r^(3/4)). Then U≤r^(r/2048) because r^(1/4)≥4096. For every dense H we have s(H)/g≥Y^(100Y^(3/4)−4)/10>4U. If a dense shell has Y≥U, use that H. The same estimate now gives s(H)/g>4T since U>r². Every outside prime power can be folded into the subset sums of the proper divisors of H, keeping the lower margin g. If the current independent collection has total W and represents [g,W−g] as well as its endpoints, its maximum gap is ≤g. The translates needed for the next prime p therefore join whenever pg≤W−2g+1, and the same comparison holds at successive layers p^j after scaling. Distinct prime supports ensure that every divisor used in a new layer is distinct.

If no dense shell has Y≥U, the reciprocal mass in those shells is at most 700U^(−1/4)<0.01. More than 0.48r bases then lie below U. Choose any dense shell, which now lies entirely below U. First fold all other primes below U with their full exponents; the estimate s(H)>4Ug allows this. The resulting subset total W is at least the squarefree product of all the low bases multiplied by s(H)/H. Consequently W≥r^(0.48r)/(2U). Since g≤5U³ and U≤r^(r/2048), this is more than (T+2)g. Fold every remaining prime power into the collection as well. In either case the result represents [g,W−g] where now W=s(H)σ(L).

## Adding every omitted proper divisor

The omitted proper divisors of h are precisely Hd with d a proper divisor of L. Append these in increasing order. Each append preserves the asserted central interval if

    H(d−Σ_{b|L, b<d} b) ≤ W−2g+1.

If L=1 there is nothing to add. If s(H)/H≥2/r then every proper d≤L/r, while (W−2g+1)/h≥W/(2h)≥s(H)/(2H), so all joins work. Otherwise I(L)>2(1−1/r)/(1+2/r)>1.9. In particular the reciprocal mass of the distinct primes of L exceeds 0.45.

Put M=floor(2r/5). Write d=L/k with k≥r. For r^(j−1)≤k<r^j, 2≤j≤M−2, every product of j distinct prime divisors of L is strictly above k. After i distinct bases have been chosen, at most i/r of reciprocal mass has been taken. Summing over all ordered selections and dividing by j! shows the reciprocal mass of these products strictly exceeds binom(M,j)/r^j≥1/r^(j−1)≥1/k. Here binom(M,2)≥r. Thus d−Σ_{b|L,b<d} b≤0 at these k. For k≥r^(M−2) the weight itself is at most L/r^(M−2). The resulting normalized maximum is ≤r^(−(M−2))<1/(4T). But (W−2g+1)/h≥s(H)/(2H)≥1/(4Y)≥1/(4T), proving every required join. At completion the total weight is s(h).

## Applying the interval at the original integer

If d=2h−σ(h)≥2, the unrestricted terminal-prime-power theorem applies because h≥64g², E≥g, and N is primitive abundant. Hence N itself is semiperfect. If d=1, h is a square by the parity of σ. Eventual abundance requires q<2h. At q=2h−1 the first extension is perfect; for q<2h−1 it is already abundant. Primitivity therefore forces a=1.

For q<g the elementary fold works at the first prime since qg≤s(h)−2g+1. For g≤q≤h−g−1, the integer q is a proper-divisor sum of h, so adding q times every proper divisor of h represents qh. For q≥h+g with E≥g the same representation uses q from the upper interval [h+g,2h−1−g] in the full divisor sums of h. Only the following cases remain (q=h is impossible).

* For q>h, a representation of hq must take unscaled divisors of h summing to q; their positive sum is a multiple of q at most σ(h)<2q. It must include h. Hence hq is weird exactly when q−h is missing from the proper subset sums of h. This forces 0<q−h<g.
* For q<h in the remaining interval write u=h−q, so 0<u≤g. Here 3q>σ(h). The only possible positive unscaled sums are q and 2q. Their scaled complements are possible by taking all proper h divisors or omitting 1. The corresponding tests in P(h) are u−1 and 2u−1, by complement symmetry and 2q>h. Weirdness requires both missing, in particular 2u−1<g. Thus q≥h−floor(g/2).

A prime h+v with even 2≤v<r, or h−u with even 4≤u and 2u−1<r, would give a witness from an actual odd almost-perfect h having least prime r (and sufficiently large h compared with the offsets). Only 1 is available as a divisor below r. The existence of such odd almost-perfect inputs remains open. For r>3 the tempting offset +2 is automatically composite because h is a square coprime to 3.

The estimates and two transfers are explicit. A complementary [asymptotic argument](rough-axis-independent-review.md) of Team Nonexistence uses the prime number theorem and treats first abundance when *all* primes are bounded by exp(Cr²), for any fixed C<1 and sufficiently large r. The elementary theorem above only bounds the second-largest prime and gives a numerical threshold in r.

Run `python interval_controls.py` to check the row-and-column decomposition against direct subset sums, including 2,300 examples with nonempty omitted columns. The proof above supplies the all-rank argument. A separate [constructive method at excess two](forced-mersenne.md) forces the next binary prime and tests complete prescribed families independently.

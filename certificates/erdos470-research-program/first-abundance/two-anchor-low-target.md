# Exact two-anchor test at a small actual excess

Let N=Hpq be odd strictly primitive abundant, with distinct odd primes p,q not dividing H, each occurring once in N. Write E=σ(N)−2N>0. The predecessors Hp and Hq are deficient. All sums below are distinct-divisor subset sums and include 0.

If E<pq and E<Hp, then

    N semiperfect  ⇔  E ∈ ⋃_{z∈S(H), qz≤E} (qz+S*(Hp)).     (1)

This is an exact test of the actual target, using translates of the proper-divisor sumset of the deficient predecessor Hp. Indeed, every proper divisor of Hpq lies in one of the disjoint rows 1,p,q,pq over the divisors of H. The pq row is unavailable below E. The 1 and p rows together are precisely the divisors of Hp; since E<Hp, their subset sums through E coincide with S*(Hp). The q row contributes qS(H), with qH proper in N. Splitting any resulting representation by p gives A_p∩B_p≠∅. Interchanging p and q gives the symmetric test whenever E<Hq. Neither test assumes a centered interval or a positive count margin.

There is a particularly compact two-anchor alternative. An odd product pq is deficient, so H>1 and H≥3. If

    E < 3 min(p,q),                                           (2)

then E<pq, E<Hp and E<Hq. Since every divisor of H is odd, a scaled p-row sum below 3p is either 0 or p, and likewise for q. Therefore

    N semiperfect ⇔ E∈S(H)+{0,p}+{0,q}.                       (3)

Equivalently, one of E,E−p,E−q,E−p−q is a nonnegative subset sum of divisors of H. In prefix form, (1) becomes exactly

    E∈S*(Hp)  or  E−q∈S*(Hp),

and symmetrically with p,q interchanged. This is a necessary-and-sufficient target test within the stated range, not a proof that one of the four translates must always hit. In particular, if E<p+q, any hit uses at most one of the two fresh layers; if E=p+q, the two prime divisors themselves give a representation.

## Actual countercontrol to omitting either anchor

Take

    N=351351=3³·7·11·13²,   H=4563=3³·13²,   p=7, q=11.

Its divisor sum is 702720, so E=18=p+q<3p. The prime-direction predecessor deficiencies at 3,7,11,13 are respectively 5850,12546,5322,294, hence N is strictly primitive abundant. The only divisors of H at most 18 are 1,3,9,13. Their subset sums through 18 contain neither 7, 11 nor 18. Consequently the first three translates in (3) all miss the actual target: neither anchor may be omitted. The fourth hits because E−p−q=0.

The two exact layer overlaps are t=1 for p=7, since E−7=11∈S(H·11), and t=1 for p=11, since E−11=7∈S(H·7). This gives an explicit semiperfect control and refutes the precise stronger proposal that, for every such fresh-singleton pair, one can always discard one anchor and represent E using the core plus only the other layer. Here 7 and 11 are the only singleton-exponent bases, so there is no alternative fresh-singleton pair in this N. It does not exclude a different p-layer method or assert a weird candidate.

Run `python3 first-abundance/two-anchor-low-control.py` to replay the exact divisor sums, four translates and predecessor deficiencies.

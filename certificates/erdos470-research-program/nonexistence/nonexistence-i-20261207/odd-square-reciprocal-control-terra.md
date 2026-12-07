# Odd-square actual excess and reciprocal-divisor symmetry

Terra Nonexistence I, 7 December 2026. This is an arbitrary-rank examination of one natural physical subset-sum mechanism for odd square primitive abundant N. The square control and its actual-E witness were supplied by the director; its strict deletions and witness were independently checked in `all-odd-block-successor-terra.md`. No nonexistence claim is made. Independent review pending.

Let N=z²>1 be odd and abundant, and let E=σ(N)−2N. Its divisor sum and E are odd. The proper divisors split into isolated divisors 1 and z and disjoint reciprocal pairs {d,N/d} for each divisor 1<d<z. In each pair both members are proper. A **reciprocal-symmetric** subset selects either both or neither member of each pair, independently of its choices of 1 and z. Its pair sums are even, so such a subset represents odd E exactly when one of

    (E−1)/2,       (E−z)/2

is a subset sum of the integer weights (d+N/d)/2, 1<d<z, with the respective left-hand side nonnegative. This is an exact sufficient mechanism, not an equivalence to unrestricted semiperfection: a physical subset may select only one member of a reciprocal pair. No rank or height bound is involved.

By AM–GM every pair sum exceeds 2z (strictly, since d≠z). Thus if 1<E<2z and E≠z, **no** reciprocal-symmetric subset represents E. This does not make N weird: asymmetric selections remain available. If E=z or E=1, E is itself a proper divisor, making N semiperfect. Consequently a hypothetical odd weird square in the small-excess range would automatically evade the symmetric-pair mechanism; the argument neither establishes nor excludes such a square.

## A strictly primitive physical control beyond the small band

The director's N=342225=3⁴·5²·13² has z=585, σ(N)=686433 and actual E=1983>2z. Its one-prime deletion deficiencies at 3,5,13 are 1230,4032,136, so it is strictly primitive abundant. It is semiperfect: the distinct proper divisors

    5,9,15,25,27,39,45,65,75,81,117,135,169,195,225,351,405

sum to E. Yet no reciprocal-symmetric subset represents that same E. Every eligible reciprocal pair has sum >1170, so at most one pair can occur. The pairs with sum at most 1983 are exactly

    (195,1755):1950,  (225,1521):1746,
    (325,1053):1378,  (351,975):1326,
    (405,845):1250,   (507,675):1182.

To make an odd E from one pair, exactly one of 1 or z must be selected. None of these six pair sums is E−1=1982 or E−z=1398; neither isolated divisor equals E. Therefore this physical E is hit only by a construction that breaks reciprocal-pair symmetry. This control rules out forcing a reciprocal-symmetric hit from oddness, squarehood, strict primitivity and actual abundance alone; it is not an odd weird candidate and does not rule out a stronger argument using weirdness-specific information.

`check-odd-square-reciprocal-terra.py` independently checks the exact divisor sums, deletions, supplied witness and the complete list of affordable reciprocal pairs. The general equivalence and lower bound are proved above; there is no fixed-rank assumption in them.

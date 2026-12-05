# Independent complete two-block replay for all 4096 mixed E5 cores

For every subset of the twelve prime-power blocks in e5-mixed-last-block.md, let T=21609 times those blocks and S=sigma(T). This note independently excludes an exact E5 completion T p^a r^b with p<r fresh primes above 7 and positive even exponents a,b. It does not bound extensions with three or more fresh bases. The project rejoin-nearperfect/unrestricted_boxes.py was inspected; this checker uses a two-variable exact factor identity rather than its exponent-box recursion or the director's plateau implementation.

All 4096 cores are deficient. A putative completion requires Tp² deficient: if that prefix were perfect or abundant, adjoining the remaining prime-power factors would yield excess greater than 5. The fully saturated product must also exceed 2. Since r>p, this implies

    S p² > 2T(p−1)²,                                      (1)

which bounds p explicitly and strictly. For each fresh prime p in that bound, write C=2T(p−1)−Sp. C cannot vanish because that would make p divide 2T, contrary to freshness.

## Case C<0: saturation crossing

The index of Tp^a increases to a limit above 2. Enumerate even a starting at 2 only while Tp^a is deficient; this is finite. For each such a, put U=Tp^a, W=sigma(U), d=2U−W>0. The unique possible r is floor(W/d)+1: the first r predecessor must be deficient (otherwise its successor excess is at least W>5), while saturation requires r<2U/d=W/d+1. The replay checks r>p, freshness, primality and the strict saturation inequality, then evaluates the exact recurrence E_0=−d, E_(j+1)=rE_j+W through its first nonnegative term. Since W>5, an equality E=5 at a positive even exponent can occur only there. The run visits 69 first-base/core crossings, 71 even first exponents, and 14 eligible fresh terminal primes; it finds no equality.

## Case C>0: deficient saturation

Let U2=Tp², W2=sigma(U2), d2=2U2−W2>0. Any valid r obeys

    r > max(p, W2/d2),       r < (Sp+C)/C = Sp/C+1.                    (2)

The first inequality follows from the deficient first-r predecessor and monotonic growth of the normalized index as the p exponent grows; the second follows from saturation in both p and r. The checker enumerates the primes in this exact finite interval, skipping bases already in T.

For fixed p,r define x=p^a, y=r^b, h=Spr−2T(p−1)(r−1)>0. The exact equality rearranges to

    (h x−Sr)(h y−Sp) = (p−1)(r−1)(2TS+5h) = K > 0.   (3)

Both left factors are strictly positive in a solution. For example, if U=Tp^a and d_U=2U−sigma(U), the exact terminal equation implies r<2U/d_U, and h x−Sr=(p−1)(2U−r d_U)>0; the other factor follows by interchanging p and r. Hence h p^a−Sr is a positive divisor of K, at most K. The checker enumerates even a from 2 until that quantity exceeds K, skips nonpositive values, tests exact divisibility, and reconstructs y and its prime-power exponent for every divisible case. There is no a or b cutoff.

## Receipt

Replay: python3 e5-two-block-full-independent.py (SymPy). Output:

    cores 4096; eligible first-prime/core pairs 14251
    crossing bases 69; crossing exponents 71; eligible terminal primes 14
    noncrossing integer r slots 1706647; fresh prime pairs 167792
    positive factor power tests 3421653; divisibilities 0; matches 0

The slot count is after the r>p and p²-deficiency narrowing, and counts integer slots before primality or already-used-base filtering. All arithmetic used in the exclusion is integer arithmetic. This reproduces the director's zero-result conclusion by a separate exact factor route and leaves different cores, odd terminal exponents, and larger numbers of fresh bases open.

## Upper-bound correction

The first replay mistakenly used r<Sp/C, omitting the top integer in each applicable interval. The director identified the error: h>0 gives C r<2T(p−1)=Sp+C, so the correct strict bound is r<(Sp+C)/C. The implementation now uses high=(Sp+C−1)//C. The corrected run above adds 13704 integer slots, 2475 fresh prime pairs and 43220 positive factor tests; none gives a divisible factor. The earlier reported counts were incomplete and are superseded.

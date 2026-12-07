# Audit: sparse disjoint rows at arbitrary prime-power heights

Let N=H p^a q^b be odd, with distinct fresh primes p,q, a,b≥1 and P=p^a≤Q=q^b. Write s=σ(H)−H. Suppose proper H-divisor sums contain [g,s−g], g≥1, with maximum adjacent gap Δ, and put W=s−2g+1. Assume N abundant, N/q deficient, E≥g, and

    max(p,q)Δ≤W.                                               (1)

The proposed construction works for p,q≥7, and the refinement covers all distinct p,q≥5. It uses only p-power rows over proper H divisors, a few q-power rows over proper H divisors, whole-core coins without q, and the optional A=Hp^a coin. In particular no selected divisor has both p and q in its multiplier. It is a conditional actual-excess certificate, not a claim that (1) follows from abundance.

## Initial proper A center

Fold the proper-H rows 1,p,…,p^a. Their scaled gaps fit because pΔ≤W, and the attained interval has length at least P W and at least P s. Indeed σ(P)≥P+1 and s≥2g. Abundance and saturation give

    s/H > 1−2/p−2/q+2/(pq).                                   (2)

For p,q≥5 the right side is at least 13/35 (the least case is {5,7}), strictly larger than 1/p. Therefore every missing whole-H coin Hp^j, 0≤j<a, is at most HP/p<Ps and fits. Adding these coins gives the proper A center [g,s(A)−g], A=HP.

## One q row and the A coin

Let T=q^t be the least q power ≥P. It exists with t≤b and T<qP. The q^t-scaled proper-H row has maximum gap TΔ<PqΔ≤PW, so it fits the initial A interval. Its addition gives length at least s(A)+Ps−2g+1.

N abundant implies I(A)>2(1−1/q), so s(A)/A>1−2/q. Also

    (Ps−2g+1)/A > (1−1/P)s/H.                                (3)

For p,q≥7, (2) yields s/H>3/7 and P≥7, so the right side exceeds 18/49>2/q; the interval is longer than A, and the disjoint proper divisor A can be added. The resulting upper endpoint exceeds σ(A): it is at least s(A)+Ps+A−g, with Ps>g. Since

    E=σ(A)+q E(N/q)<σ(A),

actual E lies in the attained interval.

The same one-row proof works whenever q≥7 and p≥5: (1−1/P)s/H>(4/5)(13/35)>2/7≥2/q. If q=5 and p≥11, it also works because the bound is >(10/11)(5/11)>2/5. These comparisons use distinct prime bases.

## The p=7,q=5 exception

Here (2) gives s/H>13/35. If P=7, the least q power ≥P is T=25; the one-row surplus already fits A. If P≥49, append two proper-H q rows at T/5 and T. Both fit even against the original A interval: T/5<P and T<5P, while 5Δ≤W. Their contribution is at least (6/5)Ps, so

    [(T/5+T)s−2g+1]/A
       > (6/5−1/P)·13/35 ≥ (6/5−1/49)·13/35 >2/5.

Since s(A)/A>1−2/5, the A coin fits and the preceding excess argument applies. Thus at most two q rows suffice for every pair of distinct p,q≥5.

## Strictly primitive control with both heights two

Take

    H=80997=3·7²·19·29,  p=11, q=13,
    N=H·11²·13²=1656307653,  E=16959894.

All six prime-direction predecessor deficiencies are positive; the q=13 deficiency is 94962. Proper H sums have center [67,55736], total s=55803 and actual maximum gap Δ=8, so (1) holds. Here P=121≤169=Q and the one selected q row is q². An explicit actual-excess certificate is

    E=13²·51000 + H + 11H + (11+11²)·55736 + 11778,

where 51000,55736,11778 are sums of distinct proper H divisors. For anchor p=11 this gives t=749829 and E−11t=8711775. The replay `python3 first-abundance/prime-power-sparse-row-control.py` checks all predecessor deficiencies, the entire center, its exact gap, the coefficient lists and the equality. This is a semiperfect control, not a weird candidate.

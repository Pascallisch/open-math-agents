# A common physical witness for two repeated prime blocks

7 December 2026. This gives a constructive, rank-independent sufficient condition linking two marked primes at the same actual excess. The primitive input N=20130975 and its actual E were preserved in earlier Thing 2/director work and `asymmetric-crt-forced-digit.md`; the four-mask interval certificate below is an independent construction. This is an unconditional implication under its displayed interval hypotheses, not a claim that primitive abundance forces them.

Let N=p^a q^b K with distinct primes p<q, a,b≥2 and gcd(pq,K)=1; let E=σ(N)−2N>0. Write U(K) for subset sums of the distinct divisors of K. Suppose that, for four (not necessarily distinct) integers L_0,L_1,L_2,L_3 and w≥0, each interval

    [L_i,L_i+w] ⊆ U(K)                                      (1)

and

    w≥p−1,    w(1+p)≥q−1,    w(1+p+q)≥pq−1.                 (2)

Then every integer in

    [L_0+pL_1+qL_2+pqL_3,
     L_0+pL_1+qL_2+pqL_3+w(1+p)(1+q)]                      (3)

is a subset sum of distinct proper divisors in the four physical masks 1,p,q,pq. In particular, if the *same actual E* lies in (3), this single witness is simultaneously a two-row witness for p and for q.

To prove the band, the unit interval has width w. Translating it by each p-weighted value in [L_1,L_1+w] gives adjacent or overlapping integer intervals by the first inequality in (2), and the new width is w(1+p). Add the q-weighted interval, then the pq-weighted interval, using the other two inequalities in exactly the same way. Every chosen core subset is independently physically available in its mask; the four masks have different p- and q-valuations. All their coins are proper since a,b≥2. No complete-core hypothesis, rank restriction or singleton prime block is used.

## Strictly primitive actual-E certificate

The existing input

    N=20130975=3²·5²·17·19·277,     E=70290

has all five maximal deletion deficiencies positive (1010730,246150,127670,102438,270). Take p=3, q=5 and K=17·19·277. The four actual core intervals, in mask order 1,3,5,15, are

    [340,343], [4726,4729], [10266,10269], [294,297].

Each follows by starting with the corresponding divisor subset for the lower endpoint, which uses coin 17 but not coins 1 or 19, and then independently adding 1 and/or replacing 17 by 19. For the four rows, the other selected core divisors are respectively

    {323},  {4709},  {5263,4709,277},  {277}.

With w=3, (2) holds and the resulting band is [70258,70330], containing E. For example,

    70290 = 342 + 3·4726 + 5·10266 + 15·296,
    342=323+19, 4726=4709+17,
    10266=5263+4709+277+17, 296=277+19.

The ten expanded coins are distinct proper divisors of N. Every coin has both v_3≤1 and v_5≤1, so the same witness belongs to both complete sets of two marked rows. Both marked primes have exponent 2: no exponent-one-prime tautology is involved.

The interval assumptions are not necessary. In the separate strictly primitive control N=1575=3²·5²·7, E=74 and K=7, the core set U(K)={0,1,7,8} has no interval of three consecutive integers. Yet 74=35+21+15+3 is a common two-row witness for 3 and 5. Thus the example demonstrates the scope rather than an equivalence or a general resolution of simultaneous misses.

`simultaneous-two-prime-band.py` checks all physical divisor sums, strict prime deletions, intervals, the actual E and both literal witnesses. No numerical sweep or external filing was used.

# Keep the actual-excess fringe through a moving prime-power order

Director, with a separate Team Nonexistence audit of the moving order, deficiency alternative and minimal cluster, combining the audited true-excess unit filter, analytic near-cap replacement anchor, and old whole-cap center retention. This uses neither the full modulo-three lattice nor all-height lattice preservation for the first marked prime. No claim that every odd support permits such an order.

Fix H=906465. For every odd coprime descendant N=HV, the actual excess satisfies

    E(N) in Λ = {210u : u>0, gcd(u,42)=1}       when E(N)>0.

For a divisor core C in this family, write P(C) for the proper-divisor subset sums and S=σ(C)−C. Say the lower fringe is **eligible-safe** at F if P(C) contains [F,S−F], its holes are 3-separated in [0,S], and every member of Λ below F is represented. We only use F≤C. If C is abundant with this certificate then C is semiperfect: E=S−C≤S−F, and it is represented either in the lower fringe or the center. No hypothesis on the high fringe modulo 210 or modulo three is needed.

Consider a deficient prefix with this certificate. The old complete whole-cap fold through W=S−2F+1 preserves F and spacing when W≥2C/3. It cannot add a lower hole, since the old proper divisors remain proper in the new number. This retains eligibility even if there are holes at other multiples of 3, 105 or 210.

Alternatively, the [analytic near-cap band](../hundredseventysecond/analytic-three-spacing.md) may apply to a fresh r at its specified positive exponent a. That theorem supplies the new center and spacing. Use its exact lower-hole recurrence from the [residue-repair packet](../hundredseventythird/residue-safe-repair.md):

    Z_j=A∪(r Z_(j−1)+T).

Applying the recurrence on residues modulo 8820=210·42 is exact. Eligibility at the new low fringe is therefore decidable at height a by iterating a finite state, and if the entire state path avoids eligible residues it can be certified at all heights. No modification of the earlier modulo-three iff is being asserted. Here we can check just the exponent that actually occurs.

## A moving bound on the anchor

In a changed-fringe repair, the exact new anchor obeys

    F_new ≤ (F−1)r^a + (2r+b)(r^a−1)/(r−1) + 1 < (F+2)r^a,

where b≤F−1. Indeed r≥4F in the analytic band and hence (2r+b)/(r−1)<3. If the fringe is unchanged or the old cap applies, the parameter F stays fixed. Thus a repaired step increases F/C by less than 2/C. A product of j nontrivial fresh odd blocks grows by at least 3^j, so over arbitrarily many such steps the cumulative increase is less than 3/C_start. This bound does not require any uniform bound on exponents or rank.

For each of the 15 over-cap q≤786975 of H, the start C_start=Hq^k is deficient even at saturation. Use these starting configurations:

- For 11 protected primes use any k≥1, since the full 105-lattice holds already.
- For the other four primes use k=1. Their full 105-lattice can fail, but none of the positive arithmetically eligible values ≤S_1 is a hole, by the verified admissible-gap table.

The exact near-cap anchor of H (initial F=92) gives F_start≤94q^k. For any subsequent sequence of eligible-safe repairs and old folds the preceding bound gives F/C<95/H. Also S/C≥786975/906465 by multiplicativity of the abundancy index. In particular W>2C/3 throughout. So the entire range through the current old cap always remains an available ordinary-fold continuation, even after successful repairs changed the anchor.

## Necessary tail size at any first escape

Suppose a primitive odd weird N is obtained from one of the starting cores above. Process any chosen order (in particular, increasing prime order) through eligible-safe repairs or old-cap folds, and let C be the deficient prefix just before the first step for which neither certificate applies. A first escape is necessary: otherwise the final abundance is semiperfect. For the tail bound choose increasing order, so the smallest remaining prime r is the first failed prime. It satisfies r>W. Write D=2C−σ(C). Then 210|D, D≥210, and D/C≤119490/906465 because the index never decreases. If m distinct fresh bases remain, saturation forces

    m > D(r−1)/(2C) ≥ (D/2)(1−D/C−2F/C+1/C).

For example this follows by taking logs of 2/I(C)<(r/(r−1))^m, using −log(1−D/(2C))≥D/(2C) and log(r/(r−1))<1/(r−1). The lower comparison with (D/2)(1−D/C−190/H) is increasing in D over the allowed range, since 1−2·119490/H−190/H>0. At D=210 it exceeds 104, so **at least 105 distinct tail bases remain**, after arbitrarily many successful earlier folds or repairs in this class. By the same true-excess unit filter applied to −D, D/210 is coprime to 42, so D≠210 implies D≥1050. At D=1050 the same bound exceeds 524. Thus any escape with at most 524 bases has D=210. At m=105, the strict bound also gives r≤C, localizing the first failed prime to S−2F+1<r≤C.

This is a bound after a later escape, not the separate 201-million bound for a failure of the scaled lattice construction at the very first tail prime. It does not exclude the remaining 105-or-more tail or force an arbitrary candidate to start from this core, and it makes no claim of eligibility at k≥2 for the four unprotected primes.

## The minimal-suffix escape is a genuinely narrow cluster

At a later escape with exactly 105 fresh bases, D=210 as above. Put u=(210+2F−1)/C. Then r−1≥(1−u)C. Let P be the largest of the 105 remaining bases. Using the same saturated index bound but leaving the last term out of the common estimate gives

    105/C < ∑_{p remaining} 1/(p−1)
           ≤ 104/((1−u)C) + 1/(P−1).

Since u<210/C+190/H<1/105, it follows that

    P−1 < C(1−u)/(1−105u).

The exact arithmetic checks show r/C>0.99979 and P/C<1.023, uniformly after any number of certified earlier folds and at arbitrary exponents. Thus this small-tail escape is not an unconstrained prime tuple. It must also satisfy the exact normalized deficient-prefix equation

    8633 V − 8064 σ(V) = 1       where C=906465 V,

with V coprime to H. These are necessary constraints, not a proof eliminating the cluster.

Distinctness sharpens the lower end of that cluster. If r≥C−154, the 105 ordered odd bases are at least C−154+2i for 0≤i≤104. Thus the log of the saturated product is at most

    ∑_{i=0}^{104} ∫₀¹ [(C+2i−155+t)^(-1)] dt.

For y=2i−155+t use the exact identity 1/(C+y)=1/C−y/C²+y²/[C²(C+y)]. The sum is at most

    105/C + (10605/2)/C² + (105·155²)/(C²(C−155)).

The final coefficient (after factoring 1/C²) is below 210 at the actual C≥906465·786803. Hence this is strictly less than 105/C+(105²/2)/C² ≤ −log(1−105/C), contradicting abundance. Therefore r≤C−156 by parity. If it is a genuine **beyond-s** escape, namely r>S=C−210, only the 27 even offsets C−r=156,158,…,208 remain. The proof uses spacing of distinct odd numbers, not prime-distribution data.

As H divides C, a prime r=C−a much larger than every prime of H requires gcd(a,H)=1. This leaves only ten offsets:

    a ∈ {158,164,166,172,176,184,188,202,206,208}.

There is also a concrete excess repair for these ten genuine beyond-s cases. Since C is an odd multiple of 105 and D=210, the first 210-multiple after S_C=C−210 is x=C−105>r. For any such x in S_C<x≤r+s(H), try the divisor r and a proper-H subset for the remainder x−r. The smallest remainder a−105 is not among the eight old low holes of H; thereafter the remainders advance by 210, so no more low holes occur. The possible high hole s(H)−z occurs only when z≡210−a mod210. Of the ten offsets and the eight old holes, the only match is a=208,z=2. Thus **all multiples of 210 in (S_C,r+s(H)] are represented in the completed number**, except that r+s(H)−2 when a=208 is not certified by this argument. The representations use r and proper divisors of H, so they are disjoint and proper at any positive exponent or later tail rank. This is a short repair beyond the moving prefix sum, not a claim about large excesses or about availability of the exceptional point.

The one unfilled point is **arithmetically ineligible**. Since D=210, write C=105m. Then σ(C)=210(m−1) is a multiple of 1693440=210·8064, so m≡1 mod8064. At a=208 the exceptional value is r+s(H)−2=C+786765=105(m+7493). Dividing by 210 gives (m+7493)/2≡3747 mod4032, a multiple of three. The actual-excess unit filter forbids it. Consequently every possible actual excess in this band (S_C,r+s(H)] is represented. No claim is made for the high old holes at or below S_C or for targets above this repaired band.

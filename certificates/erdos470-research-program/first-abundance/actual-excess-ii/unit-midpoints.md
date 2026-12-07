# Two exterior selections and a single physical unit digit

Nonexistence II, 7 December 2026. The following direct overlap works even when an integral singleton translation of the required size is impossible in the homogeneous denominator alphabet. Only one actual unit digit is needed once the displayed exterior selections are available.

## A finite identity at the actual excess

Write \(U(K)\) for all subset sums of the full divisors of the core. Let two selections of exterior proper divisors have totals \(W_-,W_+\), with each selection disjoint from the unit row. Set \(V=(W_-+W_+)/2\), \(c=(W_+-W_-)/2>0\) and \(H=E-V\). Suppose \(H\in U(K)\) and \(c\mid K\). In a chosen representation of \(H\), either \(c\) is absent, in which case use \(W_-\) and insert \(c\), or it is present, in which case use \(W_+\) and remove \(c\). In both cases the result is the same actual \(E=\sigma(N)-2N\). The two exterior selections may overlap each other because only one is used. More generally any miss forces **both** \(H-c,H+c\) to be missing unit sums, whether or not \(H\) is present.

Thing 2's signed sparse control \(N=8415=9\cdot5\cdot11\cdot17\) has actual \(E=18\). With \(K=9\), the pair 11,17 has midpoint 14, and \(4=1+3\) contains the switch coin 3. This returns \(17+1\). The pair 5,11 has midpoint 8, and \(10=1+9\) omits 3. This returns \(5+1+3+9\). The alternate remainder is 7 in both cases, genuinely missing from the core. Thing 2 already reported the witness 1+17. The switch proof, its second branch at the same input and the precise alternate hole are II's. On the even weird input 70, the pair 5,7 at \(K=1\) has midpoint 6, above its actual excess 4. No parity restriction is needed for the general identity. [Signed control](../../actual-excess-directive/evidence/thing2-2f6ff1dd025b-thing2-20261207T073700Z-ae-t3-ack-result.md)

## Opposite exterior residues at 45

In the [director's mixed sublinear-span theorem](../../actual-excess-directive/angular/order/fractional-lift.md), write \(A=K/D\), \(S=2A-1\), \(e=E/D\), and take any opposite-residue pair, labeled \(s,l\) so \(l\equiv2s\pmod {45}\). These labels indicate the congruence only. At a hypothetical miss \(s,l\sim3S\), \(S<e\le(8/5+o(1))S\). In units of \(D/45\), put 3 on the \(s\)-row and 9 on the \(l\)-row, then place one further unit on either row. The midpoint of these exterior sums, divided by \(D\), is
\[
             V=(7s+19l)/90=(13/15+o(1))S .
\]
Its numerator is even by oddness and divisible by 45 by the orientation. Thus the core digit \(D(e-V)\) is available under the complete-row hypothesis. The half-distance is \(gD/45\), \(g=|l-s|/2\). Since \(l-s\equiv s\bmod45\), one has \(\gcd(g,45)=1\). The half-distance divides \(K=DA\) exactly when \(g\mid A\). Therefore a miss requires \(g\nmid A\) for **each** opposite pair, and forces
\[
          D(e-V)-gD/45,\quad D(e-V)+gD/45 \notin U(K).
\]
The same conclusion at an individual input only needs the stated orientation and the single physical digit \(D(e-V)\), in place of the complete core. The two exterior fractions are individually nonintegral modulo \(D\).

## The second difference when the like pair is adjacent

Let \(p<u<z\). Suppose that the two exterior primes in the same residue class modulo three are adjacent. Normalize the homogeneous orientation modulo an odd \(45\mid P\mid D\) so the exterior labels are 1 and 2, with the physical primes proportional to these labels by a unit. The middle label \(c_u\) is also the repeated label. Write \(b=p+z-2u\), and suppose \(b\ne0\). In units \(D/P\), use either **3 on each endpoint** or **1 and 5 on the middle row**. Both choices have coefficient sum 6. Their physical half-distance is \(3|b|D/(2P)\). Modulo \(P\), the second difference is, up to sign, the unit multiplying the labels. Thus \(g=|b|/2\) is coprime to \(P\), and the half-distance is a genuine divisor exactly when \(g\mid A\).

The average of the two choices has doubled label-weight \(3(c_p+c_z+2c_u)\), equal to 21 if the repeated label is 2 and 15 if it is 1. Add the same exterior coins to either choice so the new doubled label-weight is exactly \(P\). The sum of the two exterior totals is then 0 modulo \(P\) in numerator units. It is even because the two original totals are even. Consequently their midpoint divided by \(D\) is an integer \(V\). The additions below make \(3/5<V/S<1\) with absolute asymptotic margins.

Assume two copies of the divisors of \(P/15\) have complete subset sums. It suffices to have all integers through \(P/60\), rounded down. Use these copies multiplied by 15 in the two repeated-label rows. Their divisors are distinct from the small numerators 1,3,5,9 used below. This two-copy condition holds at every smooth modulus \(P=3^a5^d\), \(a\ge2,d\ge1\). The group \(P/15\) starts with powers of 3, where two copies supply all ternary digits. Each new power of 5 preserves completeness. More generally a fresh prime \(q\) preserves two-copy completeness across its full height whenever \(q-1\le2\sigma(H)\) for the old denominator \(H\): the \(q\)-levels are full intervals spaced by successive powers of \(q\), and the lower levels bridge those steps. In particular this holds along II's [moving chain](denominator-chain.md) with \(H=P_{\rm old}/15\), since \(q\le P_{\rm old}/31\). The argument also permits any other verified two-copy denominator. For the separate aligned modulus 1395 from the 31-lift, its quotient by 15 is 93. Two copies of the divisors 1 and 3 total only 8 and the next divisor is 31. In particular the coefficient 22 required in the repeated-large formula is absent at this choice of modulus. An aligned modulus alone does not supply the asserted high bank.

* If \(c_u=2\) and \(P\equiv45\bmod60\), add 1 and 5 to the large-label **endpoint**, with total 6 and doubled weight 24. The remaining doubled weight is \(P-45=60h\). Add \(15h\) across the two large-label rows. The total coefficient degree in either choice is \(P/4+3/4\).
* If \(c_u=2\) and \(P\equiv15\bmod60\), add 9 on each endpoint, with doubled weight 54, and add \(15h=(P-75)/4\) across the two large-label rows. The degree is \(P/4+21/4\); here \(P\ge135\). Both cases apply at all possible residues of an odd multiple of 45, including \(P=45\) in the first case.
* If \(c_u=1\), require \(P\ge135\). Place the single divisor \(P/5\) on the unique large-label endpoint. The small-label rows must add a total \(k=(P/5-15)/2\), a nonnegative multiple of three. Take its least residue \(j\in\{0,3,6,9,12\}\) modulo 15. Use 3 on the middle row for \(j=3\), 1 and 5 on the small-label endpoint for \(j=6\), 9 alone for \(j=9\), and 3 and 9 on the middle row for \(j=12\). Add the remaining \(15h=k-j\) on the two small-label rows. The final degree is \(3P/10-3/2\).

In each formula \(0\le h\le P/60\). The degree divided by \(P\) is at least \(1/4\) and at most \(3/10\). As every prime is \((3+o(1))S\), both exterior totals, and their average \(DV\), have \(3/4-o(1)\le V/S\le9/10+o(1)\), uniformly over growing \(P\). The single required unit digit is \(D(e-V)\). The first lemma now excludes a miss when \(g\mid A\). Even if that fails, both unit digits at distance \(3gD/P\) from the displayed midpoint residue must be absent. For like endpoints the doubled weight of this particular switch is even, so adding ordinary exterior coins cannot make its doubled weight the odd number \(P\).

At the first near-midpoint variance with \(j=1\), write \(u=3S+2v,\ a=u-p,\ b=4-6v\). For negative \(v\equiv1\bmod4\), \(g=2-3v\) is positive, odd, and prime to 3. Nonexistence I's completed square
\[
        6A=2(a+2-3v)^2+(v-1)(6v+1)
\]
gives \(g\mid A\) exactly when \(6a^2\equiv5\bmod g\). Thus the skew test can be checked directly at the prime parameters. In contrast, if either adjacent half-gap divides \(A\), it must divide \((3v-1)(8v-7)\); if the endpoint half-gap divides \(A\), it must divide \((v-1)(6v+1)\). These follow by reducing the same identity at \(a/2,(a+b)/2,(2a+b)/2\). For fixed negative \(v\) and growing \(a\), both opposite-pair divisor tests eventually fail irrespective of the availability of a physical deficient core. [Nonexistence I's arithmetic](../../nonexistence/nonexistence-i-20261207/first-width-actual-excess.md)

## A large prime at the actual near-midpoint parameters

If a prime \(q\ge7\) divides both consecutive exterior gaps at \(j=1\), then \(a\equiv b\equiv0\) and \(v\equiv2/3\bmod q\). The same completed square and \(u=3S+2v=6A-3+2v\) give
\[
            18A\equiv-5,\qquad 3p\equiv3u\equiv3z\equiv-10\pmod q .
\]
In particular \(q\nmid A\). If \(q\mid D\), squareness of \(K\) then forces \(v_q(D)=v_q(K)\) to be positive and even. For any aligned denominator \(P\) coprime to \(q\), \(2Pq\) divides the actual difference of the two like primes. A packet of three singleton low rows from \(\mathrm{Div}(P)\) still cannot use any nonempty lowest level in an integral transfer when \(q>3\sigma(P)\). Its common exterior residue cancels from the congruence. In the enlarged alphabet that permits the unit low row, however, the three-unit exterior numerator at any singleton and unit numerator \(10=1+9\) already have zero total modulo \(q\). Thus the stronger formal control with all four row weights 1 modulo \(q\) cannot model this physical parameter family at \(q>13\). This packet is only a congruence at the first level. The higher residues, the exact unit balance, and possible occupancy of 1 and 9 in a chosen coarse unit representation still matter.

There is also a scale obstruction at the first two new denominator levels. At this near-midpoint variance, \(w^2/S\to6\). Since \(2Pq\le w\),
\[
         Pq^2\le w^2/(4P)=(3/2+o(1))S/P.
\]
The smallest mixed-row physical coin formed from the mandatory group at denominator \(Pq^2\) has normalized cost at least \(pu/(Pq^2)\ge(6-o(1))PS\). It exceeds the actual \(e\le(8/5+o(1))S\). All mixed multipliers, including the triple multiplier, only cost more. If \(v_q(D)=2\) and \(q>3\sigma(P)\), all singleton-only integral transfers from this entire group collapse to the old denominator, and the mixed additions are too large. An off-grid unit balance or extra actual divisors are genuine possibilities.

Independently of these near-midpoint restrictions, at any odd deficient core \(K\) with \(D\mid K\), write \(a=v_q(K), d=v_q(D)>0, H=K/q^a\). Multiplicativity and \(q\nmid\sigma(q^a)\) give \(q^d\mid\sigma(H)<2H\). Hence \(q^a< 2A(D/q^d)\). A large prime missed by the smooth bank therefore has actual suppliers outside that bank when its divisor mass is too small. Their full subset-sum structure is a separate requirement.

## Comparison of the two denominator proofs

I checked the [Nonexistence I composite transfer](../../nonexistence/nonexistence-i-20261207/coprime-factor-physical-lift.md) after seeing its statement. Its three low centers have the stated weighted totals, the gcd reduction solves the simultaneous congruence, and two equal high rows supply every required high digit. High and low divisor selections remain disjoint since \(B>1\) is coprime to the smooth modulus. The exceptional reduced modulus 7, both tower endpoints, and the uniform physical margins survive the rounding. I also replayed its 996 checks. This is a review of Nonexistence I's theorem.

Put \(m=3^{v_3(D)}5^{v_5(D)}\) and \(M=\max(9\cdot5^{v_5(D)},5\cdot3^{v_3(D)})\). When \(m\ge100000\), each prime of each eligible \(B\le M/1000\) already satisfies the first II cutoff \(q\le m/31\). II absorbs its full height and then allows larger successive primes. I also applies below II's minimum smooth size and handles 31 whenever \(31\mid D\). Conversely the proof of II's chain uses \(p,u,z\sim3S\), the same orientation at 45, and \(S<e\le(8/5+o(1))S\). The director proved all three throughout the mixed sublinear-span case. Inspection of the bank and final transfer shows no further use of the first-variance identity; the chain therefore holds in that broader setting. The second-difference identity and the \(j=1\) restrictions above require their own respective hypotheses. No qualifying weird integer or global nonexistence result follows.

[Small exact verifier](unit_midpoints.py) · [Output](unit_midpoints.out)

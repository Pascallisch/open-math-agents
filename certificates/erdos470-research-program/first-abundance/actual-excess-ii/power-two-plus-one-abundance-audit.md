# Audit and four-prime extension: deficiency of powers of 2^n+1

Terra, 2026-12-07. The order grouping and the three-prime envelope are the director's proposed argument. The special treatment of order 24 below extends it to four distinct odd prime factors of n_odd. This concerns the actual prime divisors of 2^n+1, not factors of a hypothetical odd weird number.

**Theorem.** Let 4|n, write n=2^v h with h odd, and suppose ω(h)≤4. For every integer e≥1, z^e=(2^n+1)^e is deficient; in fact

    σ(z^e)/z^e < exp(0.649681) < 1.915,
    2 z^e − σ(z^e) > 0.085 z^e.                           (1)

No bound is placed on the exponents of the odd primes in h.

Set b=2^(v+1)≥8. Every prime r|z has ord_r(2)=d=b u for some u|h. For a fixed d, its distinct order-d primes divide 2^(d/2)+1, and each is 1 mod d. Their number m obeys m≤d/6: their product is at least (d+1)^m and at most 2^(d/2)+1≤(d+1)^(d/6). The last inequality holds for d≥8 because 2^(d/2)+1≤(17/16)2^(d/2), whereas ((d+1)/8)^(d/6)≥9/8>17/16. Ordered increasingly, their reciprocal r−1 values are at most 1/d,1/(2d),…,1/(md). Thus their total cost is at most H_m/d≤(1+log(d/6))/d; if m=0 the cost is zero. For every e,

    log I(z^e) < sum_{r|z} 1/(r−1),

so summing those group envelopes suffices. Write f(d)=(1+log(d/6))/d; f decreases on d≥8.

For b=8 the exact order-8 group is {17}, since 2⁴+1=17, so its cost is ≤1/16. The exact order-24 group is {241}, since 2¹²+1=17·241, ord_17(2)=8 and ord_241(2)=24. Its cost is ≤1/240. These are valid upper bounds for the actual subset of groups dividing z. If 3|h, replace f(8),f(24) by those two bounds; if 3∤h, replace only f(8).

For a finite odd-prime set R define

    P_R=∏_{r∈R} r/(r−1),     S_R=Σ_{r∈R} log r/(r−1).

Allowing all nonnegative exponents of primes in R gives the exact infinite envelope

    Σ_{u supported on R} f(bu) = (P_R/b)(1+log(b/6)+S_R).    (2)

As f decreases, the sum is maximized by replacing R by the smallest available odd primes and adding missing prime generators.

For b=8 and 3|h, at most four odd primes give the upper bound from R={3,5,7,11}, namely

    1/16 + ((P_R−1)(1+log(4/3))+P_R S_R)/8
      − (1+log 4)/24 + 1/240
      = 0.649504349674... < 0.649681.

For b=8 and 3∤h, R={5,7,11,13} and the order-8 correction alone give 0.437642846634... . For b≥16, using the uncorrected expression (2) with R={3,5,7,11} gives at most its b=16 value 0.525856274590..., since the expression decreases with b. These three cases prove (1).

For a non-floating margin, use log(4/3)<0.288, log3<1.099, log5<1.610, log7<1.946, log11<2.398, log13<2.565, log(8/3)<0.981 and log4>1.386. They give upper bounds 0.649681, 0.437710 and 0.525937 in the three cases. The lower bound log2>2(1/3+1/81+1/1215)>0.693 establishes deficiency already; standard exponential-series bounds give exp(0.649681)<1.915. The director's uncorrected first-three-primes bound with the order-8 envelope 1/8 is 0.665042177330...<0.67<log2, independently confirming the original claim.

The four-prime result also gives a cofactor consequence: if an integer B satisfies I(B)≤2 exp(−0.649681), then z^e B is deficient even when B shares primes with z, by I(AB)≤I(A)I(B). It does not show deficiency after adjoining arbitrary other factors. For five or more odd prime generators, this corrected envelope no longer establishes the conclusion: even the first-five bound is about 0.78942 at b=8. That is a limitation of this bound, not a counterexample to deficiency. It does not cover 4∤n or unbounded ω(h).

## N-I powerful-block and Wieferich consequence

This application is conditional on the N-I assignment-I-minus hypotheses and its independently documented `nonexistence/nonexistence-i-20261207/e2-two-support-director-closure-terra.md` proof that B below is powerful. The director supplied the multi-divisor synthesis; the argument here independently checks it. It is not an unconditional statement that a powerful B exists.

In the surviving N-I lane z=2^n+1, 12|n and σ(z²)=2z²−3. By (1), if the odd part of n had at most four distinct prime factors, then 3>0.085 z², impossible since n≥12 and z≥17. Hence the odd part of n has at least five distinct prime factors. Write

    n=2^a 3^b h,  a≥2, b≥1, gcd(h,6)=1, k=ω(h)≥4,
    B=(2^n+1)/(2^(n/3)+1).

For each u|h, Bang–Zsigmondy applied to 2^m−1 at m=2^(a+1)3^b u≥24 gives a prime r_u of exact order m (the exceptional exponent 6 does not occur). The orders and hence primes are distinct. Each divides 2^n+1 because n/m is a half odd integer, while it cannot divide 2^(n/3)+1 since the latter would force m|2n/3, contradicting its full 3-adic order. Thus r_u|B and r_u≡1 mod24. Since B is powerful, r_u²|B and hence r_u²|2^n+1.

If r_u∤n, put d=ord_{r_u}(2)=m. Then r_u∤2n/d, and LTE gives v_{r_u}(2^d−1)=v_{r_u}(2^(2n)−1)≥2. Since d|r_u−1, r_u²|2^(r_u−1)−1: r_u is a base-2 Wieferich prime. Among the distinct r_u, at most k divide n, since they are all odd and 1 mod3, and any such prime divisor must divide h. Therefore there are at least

    τ(h)−k ≥ 2^k−k ≥ 12

distinct base-2 Wieferich primes 1 mod24. For u=h, the order is 2n, so r_h≥2n+1 and in particular r_h∤n; the large-order prime is among the counted Wieferich primes. The original N-I analysis also implies an additional distinct Wieferich prime p≡11 mod24 if β≥3, raising this conditional branch's total to at least 13. None of these statements assumes completeness of known Wieferich-prime tables or asserts a contradiction by itself.

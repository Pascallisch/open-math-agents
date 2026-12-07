# Director's two-support assignment-I reduction: independent audit

7 December 2026. The director supplied the assignment-I closure and Zsigmondy prime-exponent observation. This independently reconstructs them and adds the same-E physical square-factor consequences. It is a continuation of `e2-two-prime-support-terra.md`, not a global E2 solution. No census or long computation was run; independent review pending.

Assume the D=3 singleton square-cofactor E2 precursor, with m=oddpart(q+1)=p^β, p≠3. Earlier work proves β odd and reduces assignment I to

    2^s=3p^β+ε,   z=2^(s+1)−ε,
    q=8p^β·2^s−1,  ε∈{+1,−1}, s≥1.

The actual equality σ(z²)=2z²−3 and q-primality are still required. The earlier residue analysis requires s even ≥4 for ε=+1, and s odd ≥3 for ε=−1.

If ε=+1, put X=2^(s/2)≥4. Then 3p^β=(X−1)(X+1), and the factors are coprime odd integers separated by 2. The unique factor 3 must be one entire factor; because X−1≥3, it equals 3 and X+1=5. Consequently s=4,p^β=5, but q=8·5·16−1=639 is composite. This eliminates the whole + branch.

If ε=−1, 2^s+1=3p^β. LTE gives v₃(2^s+1)=1+v₃(s), so 3∤s. For every divisor d>1 of s, Bang–Zsigmondy supplies a primitive prime of 2^(2d)−1, with order exactly 2d; it divides 2^d+1 and hence 2^s+1. The only 2^(2d)−1 exception for d>1 is 2d=6, but d=3 cannot divide s. Each such primitive prime is p, because it cannot be 3 (order 2). Distinct d would give distinct orders, so s has only one divisor >1 and is prime. The same argument gives ord_p(2)=2s.

Earlier physical conditions give s≡3 mod4, and q-primality forces p^β≡2 mod3. Since p^β=(2^s+1)/3 and 3∤s, reduction modulo 9 gives s≡5 mod6. Thus

    s is prime,  s≡11 mod12,  s≥11,
    n=s+1≡0 mod12,  z=2^n+1,
    (2^s+1)/3=p^β,  ord_p(2)=2s.                        (1)

For every r|z, ord_r(2) has 2-adic valuation v₂(n)+1≥3, so r≡1 mod8. Since n is even, z≡2 mod3. Hence some input r≡17 mod24 has odd exponent in z, and the deficiency-three cross-block nonresidue donor condition is genuinely active. Also, with X=2^(n/3), z=(X+1)(X²−X+1); these factors are coprime because their gcd divides 3 while 3∤z. Thus z has at least two distinct prime bases.

The earlier physical σ(H)=2H−3 argument forces an input R≡1 mod24 with

    ν_R(z)≡2 or 11 mod12,   R²|z,   R≥73.                (2)

Let d=ord_R(2)/2. Then d|n and n/d is odd, while d|(R−1)/2 so R∤d. LTE yields

    ν_R(2^n+1)=ν_R(2^d+1)+ν_R(n).

If R is not a base-2 Wieferich prime, ν_R(2^d+1)=1; (2) then forces ν_R(n)≡1 or10 mod12. In particular R|n and, since 12|n and gcd(R,12)=1, n≥12R≥876. Otherwise R is a base-2 Wieferich prime congruent to 1 mod24. This dichotomy does not assert that either class is empty, or that a known Wieferich-prime list is exhaustive.

The unsolved physical obligation is simultaneous satisfaction of (1), (2), q prime, and σ(z²)=2z²−3. The donor constraints do not require distinct donors, and none of the reductions supplies a general contradiction.

## A necessary Wieferich divisor of the Φ₆ factor

The same-E deficiency-three equation yields a stronger conclusion than the preceding either/or statement: the remaining assignment-I-minus lane requires at least one base-2 Wieferich prime congruent to 1 mod24.

Write n=s+1=12t, x=2^(n/3)=16^t, and B=x²−x+1. Then z=(x+1)B and gcd(x+1,B)=1, since the gcd divides 3 and z≡2 mod3. For every prime r|B, the congruence x²−x+1≡0 gives ord_r(x)=6 (r≠3), hence r≡1 mod3. Every r|z also satisfies r≡1 mod8 by (1), so r≡1 mod24.

Put u=ν_r(B)=ν_r(z). Since 3∤σ(H) and H=z², the complete block σ(r^{2u}) is nonzero mod3. With r≡1 mod3 it equals 2u+1 mod3, so u≠1 mod3. In particular u≥2: **B is powerful**.

If such r is not a base-2 Wieferich prime, the LTE identity above gives u=1+ν_r(n). Since u≥2, r|n. Consequently the full product B_non of prime powers in B with non-Wieferich bases divides n·rad(n), and is at most n². But x=16^t≥16t and

    B=x²−x+1 ≥ (16t)²−16t+1 > (12t)²=n².

Therefore B has at least one Wieferich prime divisor r≡1 mod24, with r²|B. In fact the product B_W of the full r-powers in B with Wieferich bases satisfies B_W≥B/n². No list of known Wieferich primes is treated as complete, so this remains a necessary condition rather than a contradiction.

If β≥3, then p is another base-2 Wieferich prime: ord_p(2)=2s and p²|2^s+1 imply p²|2^{p−1}−1. The previous residue classification gives p≡11 mod24, whereas the forced Wieferich divisor of B is 1 mod24. They are distinct; equivalently p|m while gcd(m,H)=1. Hence β≥3 requires at least two distinct Wieferich primes in these different residue classes. At β=1 the B-divisor is still required.

## Director's many-Wieferich synthesis: independent audit

The director supplied this further counting synthesis. Write n=2^a3^b h with gcd(h,6)=1, a≥2 and b≥1. For every u|h, let L_u=2^(a+1)3^b u. Bang–Zsigmondy supplies r_u with ord_{r_u}(2)=L_u: L_u≥24, so neither the exponent-2 nor the exponent-6 exception occurs. Distinct u give distinct orders and primes. Since

    gcd(L_u,n/3)=2^a3^(b−1)u,

one has ord_{r_u}(2^(n/3))=6; hence r_u|B. The powerfulness result above makes r_u²|B. Each r_u≡1 mod24, so only primes dividing h can be among the r_u that divide n. At most ω(h) do so; every other r_u is Wieferich by LTE. Consequently this lane has at least

    τ(h)−ω(h)                                           (3)

distinct base-2 Wieferich prime inputs, all 1 mod24. In particular the u=h prime has order 2n and is >n, so it is automatically one of these Wieferich primes.

If the director's separate strengthened abundancy bound supplies at least five distinct odd prime factors of n, then k=ω(h)≥4 and (3) is at least 2^k−k≥12. This last numerical consequence is conditional on that separately established bound; its index proof is not reproduced here. Under the same condition n≥12·5·7·11·13=60060. No numerical list of Wieferich primes is assumed complete.

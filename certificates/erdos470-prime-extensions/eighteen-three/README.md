# A finite search for an odd weird number of excess 18

Consider the seven-prime family

    N = 3ᵃ 7ᵇ 13² 19² r p q,    a≥4, b≥2,    19<r<p<q prime.

**Any solution of σ(N)=2N+18 in this family is an odd weird number.** Its divisors at most 18 are 1, 3, 7, 9 and 13. None of the 32 subsets sums to 18. The proper divisors sum to N+18, so taking complements exchanges a representation of N with one of 18.

**Completed December 4, 2026.** No member of the displayed seven-prime family has excess 18. The two independent searches completed all 48 disjoint outstanding exponent cases. A separate audit matched both raw reports for every case and reproduced the prime-prefix limits. In the one differing count, at b=9 and r=133087 the exact upper bound on p equals r, while the looser native bound retained the row. Since p>r, that row contributes no solution. The native program made 68383673429 exact prime trials, and the prime-first program made 3778503658 penultimate-prime visits. These are counts of different operations. [Paired receipts](all-48-receipts.json) · [Coverage checker](audit_finished_eighteen.py) · [Audit output](all-48-check.txt)

After the preliminary exclusions below, every possible witness belongs to exactly one of 48 finite searches. They allow arbitrary prime sizes and both seed exponents are accounted for. The existence question remains open. [Exponent cases](remaining-plan.json) · [Recorded checks](results.txt)

## Necessary residues

Write B=13²·19²=61009, V=183·381 and T=rpq. Since 9∥2N+18 and V=9·61·127, the successors of all three new primes are coprime to 3. Thus r,p,q are 1 modulo 3. Also 13 divides σ(3ᵃ) whenever 3 divides a+1, which would make 13 divide 18. Hence a≢2 modulo 3. For each new prime t, gcd(2·3969·B·t,V(t+1)) divides 18.

More generally, with ℓ distinct primes exceeding 19, each to exponent one, division of the original equation by 9 and reduction modulo 3 gives (b+1)2^ℓ≡2 modulo 3. In the present case b≡0 modulo 3. Reducing further modulo 9 gives **rpq≡b+4 modulo 9**. Indeed σ(3ᵃ)≡4, 61·127≡7 and σ(7ᵇ)≡b+1. The product of the three successors is congruent to rpq+7, as follows by writing each prime as 1+3x. Therefore (b+1)(rpq+7)≡2 and b(rpq+7)≡−b modulo 9.

## Where the limiting abundancy index first exceeds two

Replacing the two seed powers by their limiting indices gives

    I∞ = (A / D₀) · (r+1)(p+1)(q+1)/(rpq),
    A = 488061,    D₀ = 244036.

A solution has I∞>2. Over the relaxed triples satisfying the individual necessary prime conditions above, the **least positive value of I∞−2** is

    G/H = 13366 / 186781843512518952080620236386423101.

It occurs at (44371,1082812153,63721855426280503). This triple certifies the limiting extremum. Finding a witness still requires finite exponents satisfying the original divisor-sum equation.

The cube inequality A(r+1)³>2D₀r³ gives r≤133108. Write n=A(r+1), d=D₀r and g=2d−n. Exact equality at any limiting prefix is impossible because its numerator is divisible by 7 and twice its denominator is coprime to 7. If the first or second prime already gives an index above two, the reciprocal surplus is at most d or dp, respectively. In the second case p<n/g. Both bounds are checked against H/G, with no upper bound needed on the unused primes.

If crossing first occurs at q, then g>0, p>n/g and the condition at p,p gives p≤⌊(n+√(2dn))/g⌋. Now q<n(p+1)/(gp−n). The reciprocal surplus dpq/[n(p+1)−(gp−n)q] increases with q and is at most dpq. The resulting relaxation dn·p(p+1)/(gp−n) is convex in p on this interval, since p(p+1)/(p−c)=p+c+1+c(c+1)/(p−c) for c=n/g. The first calculation bounds intervals of p using both endpoints, and for the survivors examines the largest eligible q below the pole. A compositeness witness can safely discard a number. Treating an undecided number as eligible gives an upper bound. [First computation](crossing.py)

The independent calculation uses P=⌊3n/g⌋, which bounds p because (1+1/p)²≤1+3/p. A competitor must satisfy H/G≤dPq. Substituting q<n(p+1)/(gp−n) gives p≤(Hn+GdPn)/(Hg−GdPn) if the denominator is positive. With e=gp−n, n₂=n(p+1), d₂=dp, its possible q are confined to

    max(p+1, ⌈Hn₂/(He+Gd₂)⌉) ≤ q ≤ ⌊(n₂−1)/e⌋.

Only eight (r,p) intervals and 44 individual q tests survive the necessary filters. Exact compositeness witnesses eliminate every competing triple. Recursive Lucas certificates prove all three primes of the extremizer. [Independent verifier](audit_crossing.py) · [Prime certificates](prime-cert.json)

## Bounding the exponents

Put X=3^(a+1), Y=7^(b+1). Multiplying the exact finite index by the missing geometric factors gives

    I∞−2 = [2(X+Y−1) + 378/(BT)] / [(X−1)(Y−1)].

The right side decreases in X and Y. Even replacing T by 1, its value at X=3⁶⁷, Y=7⁴⁰ is strictly less than G/H by integer cross multiplication. Hence a≤65 or b≤38. The residue conditions sharpen this to **a≤64 or b≤36**.

Two exhaustive computations eliminate fixed a=4,6,7,9 at every b≥2, and fixed b=3 at every a≥4. They also check the redundant b=4 case. Combining those results with the residues leaves 37 fixed-a searches (10≤a≤64, a≢2 mod 3, b≥6 divisible by 3), and 11 fixed-b searches (b=6,9,…,36, a≥66 and a≢2 mod 3). The orders of r,p,q and the disjoint restrictions on a avoid double counting.

## Exhausting one case

Fix one exponent. Let u be the remaining seed prime, z=uʲ its power and h,s the fixed portion of the prefix and its divisor sum. Each prefix before the final prime must be deficient because an additional fresh prime would otherwise give excess at least the divisor sum of the prefix, which exceeds 18. Put D=us−2(u−1)h. This is nonzero modulo u. If D<0, the index of the deficient prefix is bounded by us/((u−1)h). If D>0, use the largest power z for which Dz<s. This gives a rational bound U<2. Apply U(r+1)³>2r³ and then U′(p+1)²>2p² to obtain finite bounds on r and p. The primed bound includes r.

After adjoining r and p to h,s the last-prime equation reads

    q = [us z−s−(u−1)18]/[s−Dz].

The positive denominator divides F=(u−1)(2hs−18D). For D>0 we already have z≤(s−1)/D. For D<0 this gives z≤(F−s)/(−D). The first program tests powers within these bounds. In some D<0 cases it instead checks q between its value at the minimum z₀ and its strict limit us/(−D). The quotient increases there because F>0. The congruence s(q+1)≡−(u−1)18 modulo z₀ gives a short arithmetic progression. Exact division then recovers and checks the power of u. [Prime-first search](search.py)

The other program bounds the free exponent before choosing p. Given r and its conservative penultimate cap P, put hmax=hᵣP and smax=sᵣ(P+1). Both signs of D admit the common bound z≤(u−1)[2hmax·smax+18(usmax+2(u−1)hmax)]+smax. For each permitted exponent it forms the actual prefix m with divisor sum S, checks g=gcd(2m,S) divides 18, and sets d=(2m−S)/g and v=S/g. Then

    (dp−v)(dq−v) = (2m/g)v−d(18/g).

Both factors are positive because the prefix ending at p is deficient, and q>p. Testing the smaller factor below the square root recovers every integral q. Both programs raise an alert at an integral candidate so that primality and the original statement can be verified separately. Each includes the positive arithmetic control 31815=3²·5·7·101 at excess 18. [Exponent-first search](audit.cpp)

## Reproduction

Run these commands from this directory with Python 3 and a C++17 compiler with GMP. Assertions must be enabled.

    python -BI finite_axes.py
    python -BI crossing.py
    python -BI audit_crossing.py
    python -BI check_residues.py
    g++ -O3 -std=c++17 -Wall -Wextra -Werror audit.cpp -lgmpxx -lgmp -o audit
    python -BI search.py 3,4 3,6 3,7 7,3 7,4 3,9
    ./audit 3 4 3 6 3 7 7 3 7 4 3 9

For a remaining case choose the fixed base and exponent from the plan. For example, these two commands exhaust all a≥66 with b=6.

    python -BI search.py --remaining 7,6
    ./audit --remaining 7 6

Codex derived the reduction and performed the computations for Pascal Wallisch. The team’s earlier divisor-interval work identified 18 among the missing seed sums. [Earlier seed analysis](../two-power-window/README.md)

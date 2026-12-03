# Squares in the seven-prime semiperfectness test

Let N=3ᵃ7ᵇ∏pᵢ^dᵢ be odd with a≥4, b≥2 and p₁<⋯<pₖ distinct and coprime to 21. Suppose all the dᵢ are 1 or 2. **Every abundant N in these two cases is semiperfect.**

* k≤4, with any selection of the cofactor primes squared.
* k=5, with at most one of the first four cofactor primes squared. The fifth may also be squared.

The primes and both seed exponents have no size cutoff. In particular, in a seven-prime weird multiple of 3969 with these cofactor multiplicities, at least **two of the four smaller cofactor primes** must occur squared. An earlier exclusion covers arbitrary exponents on the largest cofactor prime when all smaller cofactor primes occur once. [Earlier repeated-terminal theorem](../repeated-terminal/README.md)

## Reducing semiperfectness to signed excesses

Write M=3ᵃ7ᵇ, T=σ(M)−M and E(h)=σ(h)−2h. A multiple of 5 contains the semiperfect divisor 945. Otherwise every new prime is at least 11. Stop at the first nondeficient prefix H obtained by adjoining the prime powers in increasing order. If the original integer were weird, H would also be weird. The seed supplies all subset sums in [136,T−136], and has a divisor ordering in which no divisor exceeds the sum of its predecessors by more than three. When its interval extends through H, E(H)≥136 is represented and H is semiperfect. The upper end suffices because the cofactor H/M is deficient. [Seed interval and upper margin](../two-power-window/rank.md)

At a first failed interval step the preceding deficient prefix h with j new prime bases would have 0<2h−σ(h)<9(5−j). The seed itself is too deficient. Thus for j=1,2,3,4 we test all integer deficiencies in that open interval. For positive E(H)<136 we test the thirteen missing seed sums 2,5,6,14,15,18,23,26,42,45,54,126,135 along with their established individual prime restrictions. This includes odd excesses when every exponent is even. The family above contains all its earlier prefixes. [Failed-step inequality](../signed-excess/README.md) · [Exact missing sums and permitted small primes](../two-power-window/README.md)

## Exhausting the prime bases and seed powers

For chosen cofactor product B with V=σ(B), the two earlier independent seed-exponent bounds apply unchanged. They bound the index of every deficient 3ᵃ7ᵇB by a rational U<2. The proof only uses the actual integers B and V and their coprimality to the seed bases where applicable. An intermediate nondeficient prefix followed by a fresh prime power would have excess at least σ(3969)>135.

If r bases remain starting at p, the index is bounded above by U(1+1/p+1/p²)ʳ. The completed number is at least 3969 B pʳ. These bounds apply also to the negative tested excesses by inserting the largest allowed deficiency divided by that lower bound. The first program finds the last possible p by bisection. The other fixes the complete exponent pattern first, uses Bernoulli's inequality to get a coarse prime cap, then applies the tighter product for those particular exponents. It constructs positive gaps by subset sums and filters finished supports modulo 81 and 49 using the exact seed residue periods.

For a complete cofactor set X=3ᵃ,Y=7ᵇ and C=21V−24B. The equation is CXY=3VX+7VY−V+12E. Both C and the factors CX−7V, CY−3V are positive in these ranges because X≥81,Y≥49,V≥12,E≥−35. The first calculation bounds Y from the product of the two factors and recovers X by division. The second enumerates the smaller factor in either order. [Two-seed algebra](../signed-excess/README.md)

Some penultimate prefixes allow very large final prime q, of exponent c=1 or 2. For 7V>8B the earlier deficiency argument fixes one seed power in finitely many ways. For 7V<8B, q has an explicit finite cap Q. In the full equation replace V by Vσ(qᶜ) and B by Bqᶜ. The new leading integer C cannot vanish because 7 does not divide Bq. Dividing by XY shows that min(X,Y)≤10Vσ(Q²)+12 max|E|. For an independent split with Vmax=V(c+1)Qᶜ, either X≤21(Vmax+max|E|) or Y≤9(Vmax+max|E|). If both were larger, each of the two linear terms and the remainder, after division by XY, would have absolute upper bound less than one third for the purpose of bounding C above.

With one seed power fixed, write h,s for the fixed part and its divisor sum, t for the free seed prime and z for its power. Put D=ts−2(t−1)h. If D>0 deficiency gives z≤(s−1)/D. Otherwise D<0, and

    [Dqᶜ+ts(1+⋯+qᶜ⁻¹)]z = s(1+⋯+qᶜ)+(t−1)E.

The right side is positive in the numerical ranges. Thus q−1<ts/(−D). With q bounded the same identity bounds z because its integer coefficient is at least one. The independent program also bounds q using the limiting index ts/((t−1)h) and the maximum permitted deficiency.

Finally write P,S for the known prefix and divisor sum, and δ=2P−S>0. For c=1 solve δq=S−E. For c=2 the first program uses δ+E=(2P−δq)(q+1). If q>|E| then the right factor forces 0<2P−δq<δ, or there is no solution. Indeed a negative left side has magnitude below q+1, and a zero left side would make the fresh odd prime q divide 2P. This leaves only q=⌊2P/δ⌋ outside the small interval. The other program tests the discriminant S²+4δ(S−E) of the quadratic in q. Both reconstruct the actual integer and divisor sum before reporting any hit.

Both calculations returned zero positive candidates and zero indicated deficient prefixes. At five cofactor primes the first tested 5,533,113 ordinary terminal supports and used separate large-prime calculations. The independent computation checked 3,703,402 supports after its extra congruence and pattern filters, with 161,881 terminal calls using slices of the seed exponents. [Full per-rank counts](results.txt)

    python -BI search.py
    python -BI audit.py

Codex performed the two computations for Pascal Wallisch using Claude Duet's divisor-interval method and the team's earlier seed proof.

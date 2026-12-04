# Odd abundant numbers with exact factor 675 and at most six other primes

**Theorem.** If N=3³5²m is abundant, gcd(m,15)=1, and m has at most six distinct prime divisors, then N is semiperfect. The other exponents and the size of N are unrestricted.

For any integer V let σ(V) be its divisor sum, s(V)=σ(V)−V, and write Y(V) and Y*(V) for all subset sums of divisors and of proper divisors, respectively. A number of excess E=σ(V)−2V>0 is semiperfect precisely when E is a subset sum of its proper divisors. Complementation of the chosen set proves this equivalence. A multiple of a semiperfect number is semiperfect by scaling its representation.

## Exact divisor sums at all powers of 3 and 5 in the indicated range

For U=3^a5^b, a≥3 and b≥2, the integers missing from Y*(U) in [0,s(U)] are precisely the four numbers H={2,7,11,22} and the four numbers s(U)−H. The base U=675 has s(U)=565 and 11 proper divisors. Direct subset enumeration gives the asserted four missing numbers below the midpoint. The only divisors at most 22 throughout this family are 1,3,5,9,15, so the four low holes persist. Taking complements gives the four high holes. Birch gave 22 as the last missing integer for the unrestricted two-prime grid. This finite proper-divisor identity controls both ends of each rectangle. [Birch, p. 370](https://doi.org/10.1017/S0305004100034150)

For the interior, if [23,s−23] is present then appending a new coin d≤s−45 fills [23,s+d−23] by overlapping the original interval with its translate. Initially s(U)/U≥565/675 and s(U)−45≥(520/675)U throughout, since abundancy increases on raising exponents. For 3U, first append every new proper divisor from the added 3-row; all are at most 3U/5. The largest alone raises the permitted bound above U. Append U last. For 5U, first append every new proper divisor at most 5U/9. That largest term raises the permitted bound above U, allowing U to be appended. The resulting bound exceeds 5U/3, the one remaining coin. In both steps the final proper-divisor set is exact. Induction proves the identity.

## What the first large prime forces

Consider original N in the theorem. Order the prime powers of m by increasing prime. If any prefix is perfect it already supplies a representation for N. Otherwise let V be the first abundant prefix, taking the smallest exponent at its last base r that gives abundance. The earlier prefixes are deficient. Also V/r is deficient, and

    σ(V)/V = [σ(V/r)/(V/r)] (1+1/(r+⋯+r^e)),

where r^e exactly divides V. Hence E(V)<2V/r≤2V/7.

For U=675 take B=542=s(U)−23. We have [0,B] except possibly H in its divisor subset sums. If at a current prefix P the extra prime r satisfies 2r≤B−22, adjoining r^e preserves every value in [23,B′] with B′=B(1+r+⋯+r^e). Indeed the allowed digits in [0,B] have successive differences at most two and include both endpoints. At the next disjoint r-row take the translates by z r^j for every such digit z. Consecutive translates meet when 2r^j≤V₀−22, where [23,V₀] is already filled. For j=1 this is the test, and at subsequent rows it follows from V₀≥B r^(j−1). The digits below 23 remain available. In particular throughout these steps B=(542/1240)σ(P) and B/P≥542/675.

If every step to V passes, E(V)<B. It must be a multiple of ten since V is an odd multiple of 675, 675 is a unitary divisor, and 10 divides both 2V and σ(V). No multiple of ten is in H. Thus E(V) is represented and is less than V, so that all selected divisors are proper. This would prove the theorem already.

Suppose instead the first prime that fails the test is r, the preceding prefix P has deficiency D=2P−σ(P)>0, and there are ℓ distinct primes from r through V. Abundance and multiplicativity give

    D/(2P) < 1−∏_(t in tail)(1−1/t) ≤ ∑_(t in tail) 1/t ≤ ℓ/r.

Also r>(B−22)/2≥52P/135, whence ℓ>26D/135. Every such D is a multiple of ten. For D=10 there is an additional strict bound: (B−22)/P=(542/1240)(2−10/P)−22/P>4/5 since P≥675. This yields ℓ>2. Consequently ℓ≥3 in all cases, and if ℓ=3 then D=10.

If P has no fresh prime its deficiency is 110. If it has one, p must be at least 13 since 675·7 and 675·11 are abundant. Its deficiency is at least 190: at p¹ it is 110p−1240, and each increase of the exponent adds p^j(110(p−1)−1240)>0. Both cases require more than six tail primes. With at least two earlier fresh primes, at most four tail primes remain. Because P is five times an odd integer and 40 divides σ(P), D is 10 modulo 20. The inequality ℓ>26D/135 now leaves only D=10. This requires at least three tail primes. Thus the only remaining possibility is a prefix consisting of 675 times two or three fresh prime powers, with deficiency exactly ten. It suffices to take bases at least 13: the presence of 7 or 11 already gives a semiperfect divisor (945 or 7425) of N.

Both deficiency-ten equations have no solutions. The resulting theorem applies to every abundant N of the stated form: the representation obtained for a first nondeficient divisor scales to N. No minimality assumption on N was used.

## A finite check with no cutoff on the two exponents

The limiting index is I=(1240/675)pq/((p−1)(q−1)). If p≥29 or q≥311, even using respectively (29,29) or (13,311) as the smallest two inputs gives (2−I)(675·13·17)>10. Thus there are just 222 possible prime pairs, with p≤23 and q≤310. I cannot equal 2, since q would then divide 2·675·(p−1)(q−1). For I>2, there is a height at which raising both exponents already makes P abundant. For I<2, there is a height at which even the limiting index times the minimum product gives deficiency greater than ten. The script computes these thresholds with exact fractions. When one exponent is thus fixed, write w for 675 times that prime power and t for the other prime. Then

    [(2w−σ(w))(t−1)−σ(w)] t^f = 10(t−1)−σ(w).

The coefficient on t^f is nonzero because t is odd and does not divide w. Testing the resulting quotient for a positive power of t finishes all 222 pairs. Only 58 fixed-exponent equations survive the first comparisons. A planted positive-deficiency case tests the same signs and recovery logic.

For three fresh prime powers the director and Team Nonexistence supplied independent algorithms. The director's general verifier also handles the two-prime problem. Its state specifies the already selected primes in increasing order, a minimum or fixed exponent for each, and the number of primes still to be chosen. The smallest current product is m₀ and the lower index at those exponents is L. The upper index I on these selected primes uses p/(p−1) for each free exponent. If L≥2 there is no candidate with positive deficiency. For I<2 and t still unchosen primes, every completion whose next prime is u has index at most I(u/(u−1))^t and size at least m₀u^t. Once (2−I(u/(u−1))^t)m₀u^t>10, this inequality persists at every larger u, and those primes can all be discarded. For t=0 the corresponding product bound uses m₀ alone.

If I>2 before all primes have been chosen, split a free exponent into its current minimum or a strictly larger value. Choose the free p with least p^(e+1). On a branch which keeps raising lower bounds, every free exponent eventually grows arbitrarily large. Its lower index then exceeds two. Fixing any exponent reduces the number of free exponents. The same splitting strategy works after all bases are chosen: when I<2, the growing size eventually exceeds 10/(2−I). The limit I cannot equal two when some exponent is free. Its largest free prime would divide twice the fixed part times the product of the other free-prime denominators p−1, which is impossible. If no exponent is free, I=L. With one free exponent on the last base the verifier directly iterates the monotone deficiency recurrence d_(e+1)=p d_e−σ(w). Its first difference is nonzero because p is fresh and odd; it multiplies by p at each step.

The director's run traverses 21,216 states for the three-prime problem and recovers a genuine three-prime positive control at deficiency 1,170. Team Nonexistence's separate code first bounds the largest prime, then recovers final exponents by exact division. Its 7,454 prime triples and 35,006 terminal equations yield zero hits. The two methods use different initial bounds and different rules for finishing a branch. Its two-prime modular verifier also kills every possible exponent pair using periodic residues.

## What remains outside the theorem

The four low holes also restrict the original question when a≥3, b≥2 and the other prime powers satisfy the same successive interval condition with initial B=s(3^a5^b)−23. A primitive odd weird number of that form must have E equal to 2, 7, 11 or 22. Every odd weird multiple of 675 is coprime to 7 and 11: the divisors 945 or 7425 otherwise occur and each has excess 30=3+27, proving it semiperfect. Thus gcd(N,σ(N))=1 on this branch. This forces b even and a not congruent to 3 modulo 4, since 3 divides σ(5^b) for odd b and 5 divides σ(3^a) in the other forbidden case. For a primitive candidate failing the interval test, the inequality D/(2P)<ℓ/r still applies at the first failed prime, irrespective of rank.

The director proved the finite proper-divisor identity, the tail bound and the exact-675 theorem. The literature scout checked the induction and located Birch's prior result. Team Nonexistence independently verified the interval proof, excluded the two-prime case by periodic residues, and first closed the three-prime case with a separate arithmetic computation. The director independently verified the latter and the resulting eight-prime conclusion. Team Existence supplied the separate 36 genuine abundance equalities checked by the director in the examples. External review by Dot is pending.

    python3 -BI deficiency_ten.py
    python3 -BI verify_deficiency_modular.py
    python3 -BI verify_three_powers.py
    python3 -BI deficiency_boxes.py
    python3 -BI verify.py

The [canonical interval criterion](canonical.md) applies without fixing either the excess or the number of primes. The [constructive search controls](existence.md) give actual abundant candidates and their explicit divisor certificates.

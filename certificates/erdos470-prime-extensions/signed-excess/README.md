# An all-excess exclusion for two repeated primes and a squarefree cofactor

Let N=3ᵃ7ᵇt be odd, where a≥4, b≥2 and t is squarefree and coprime to 21. **If N is weird, t has at least six distinct prime divisors.** Equivalently every abundant member with at most seven distinct prime divisors in total is semiperfect. Both exponents and all primes are unbounded.

More generally, even if the largest prime in t can repeat, a weird number with at most five primes in t would have to contain a first nondeficient prefix with excess in {2,6,14,18,26,42,54,126}. The complete exclusion below treats a squarefree t.

## Reduction to positive and negative excesses

Write M=3ᵃ7ᵇ, T=σ(M)−M and E(n)=σ(n)−2n. The seed M is deficient, T−271≥2M/3, and its proper-divisor subset sums include [136,T−136]. The exact low gaps are known. If 5 divides N, then 945 divides N. Its excess is 30=27+3, so 945 is semiperfect, and multiplying its divisor representation makes N semiperfect. We may assume every prime of t is at least 11. [Exact seed gaps and prime compatibility](../two-power-window/README.md)

Append the prime powers of t in increasing order of their base. If N is weird, the first nondeficient prefix H must itself be weird. A perfect or semiperfect divisor gives a representation for every multiple. If all spacing tests through H pass, E(H)≥136 gives a representation of E(H), equivalent by complementation to a representation of H. The upper margin follows because H/M is deficient. For the latter, the prefix before the last factor is deficient, the last prime-power index is less than 11/10 and σ(M)/M>4/3. [Interval proof and spacing tests](../two-power-window/rank.md)

If a spacing test fails for the first time at a fresh prime p, let h be the preceding prefix, let j count the primes in h/M and let r count those still to be appended through H, including p. The same spacing proof gives

    0 < δ(T−271) < 6Mr,       δ=2h−σ(h).

Thus δ<9r≤9(5−j). At j=0 the deficiency of M exceeds M/4 since its index is less than 7/4. At j≥1, if the preceding new primes occur to exponent one, σ(h) is even. It suffices to exclude negative excesses −δ with δ even and 0<δ<9(5−j) for j=1,2,3,4. This step applies even if the last prime of H occurs to an arbitrary power. [Lean check of the width implication](SignedExcess.lean)

It remains to treat 0<E(H)<136. With squarefree t, the divisor sum of H is even. The eight even low gaps appear in the table below. In each row, a prime divisor p≤E of the cofactor is permitted only when it belongs to the indicated set. The independent search also calculates this condition directly by enumerating small divisors. If only the largest cofactor prime is allowed to repeat, H must still have at least two new prime divisors, since (7/4)(11/10)<2. At least one new prime therefore occurs to exponent one, so E(H) is even in this extension too.

| E | Permitted p≤E |
|---:|---|
| 2, 6, 14 | none |
| 18 | 13 |
| 26 | 11 |
| 42 | 19, 37 |
| 54 | 31 |
| 126 | 103 |

## Exhausting the finite searches without exponent or prime cutoffs

For a specified rank k from 1 through 5, the programs search for all eight positive rows and, at k<5, the indicated negative excesses. Let B be a squarefree product of already chosen primes and V=σ(B). For any proposed completed cofactor, gcd(2·3969B,V) divides its excess. Every intermediate prefix must be deficient. Otherwise appending a fresh prime q changes E(h) to qE(h)+σ(h)>126 and the later excesses can only increase. The smallest allowed seed has σ(3969)=6897.

For a deficient prefix with cofactor B choose a uniform upper bound U<2 for its index. When 7V<8B the bound 7V/(4B) follows by taking the two exponent limits. Equality 7V=8B is impossible because 7 does not divide B. When C=21V−24B>0, write X=3ᵃ and Y=7ᵇ. Deficiency implies CXY<3VX+7VY, so either X<14V/C or Y<6V/C. The primary program fixes each power in this finite disjunction. With fixed factor h and sum s, the other free power z of prime t has limiting index ts/((t−1)h). Equality to two is impossible since t does not divide 2h. A limit below two bounds the index directly. Above two, select the largest power z satisfying (ts−2(t−1)h)z<s. The independent program finds a diagonal crossing with a=b, then fixes all smaller exponents on either coordinate. Both methods bound every deficient exponent pair.

If r ordered primes remain and p is the next one, the completed index is at most U(1+1/p)ʳ. Its integer is at least 3969Bpʳ. Let d be the maximum possible deficiency among the target excesses, or zero with only positive targets. Therefore a permissible p must satisfy

    U(p+1)ʳ + d/(3969B) ≥ 2pʳ.

Dividing by pʳ gives a decreasing left side. The primary program uses integer bisection. The independent program bounds p using (1+1/p)ʳ≤1+(2ʳ−1)/p and then tests the exact inequality in ascending order. Both explicitly check their sieve coverage before using it.

For a full cofactor B with S=σ(B), an excess E requires

    CXY = 3SX+7SY−S+12E,       C=21S−24B,
    (CX−7S)(CY−3S) = 21S²−C(S−12E).

Here C and both factors are positive, since S≥12, X≥81, Y≥49 and E≥−34. The primary calculation enumerates powers of 7 using the product as an upper bound and recovers X by exact division. The other bounds the smaller factor by the integer square root and tries powers of both bases on the corresponding smaller side. [Lean identity](SignedExcess.lean)

For the last prime q, if the two-exponent limiting index already exceeds two, the programs use the preceding disjunction or diagonal directly. Fix one exponent in this prefix. Write h,s for the fixed part and its divisor sum, t for the free prime base, z for its power, and D=ts−2(t−1)h. Deficiency gives s−Dz>0. The last-prime equation becomes

    z(Dq+ts)=s(q+1)+(t−1)E.

The right side is positive since the fixed factors supply s≥57, q≥11 and E≥−34. When D>0, z≤(s−1)/D. When D<0, the primary calculation bounds q by (ts−1)/(−D) and then z by the right side of the equation. It solves q=(σ(hz)−E)/(2hz−σ(hz)). The independent calculation instead uses

    (s−Dz)(Dq+ts)=(t−1)(2hs−DE).

Both left factors are positive, so their integer product bounds s−Dz and hence z when D<0. It recovers q by division in the preceding displayed equation. There is no preset cap on the final prime or either exponent.

## Checks and result

    python -BI last.py
    python -BI independent.py
    lean -DwarningAsError=true SignedExcess.lean

Both standard-library programs found zero compatible positive solutions and zero indicated deficient prefixes, at each rank from one through five. At rank five they visited 13,880 prefix nodes. The primary program used its final-prime elimination at 11,598 prefixes. The independent program tried 11,648 diagonal terminal cases because it invokes this test before discarding a prefix whose last-prime bound is too small. Its controls include explicit solutions for both kinds of terminal equation. Lean 4.33.1 with Std checks the signed factor identities and the last width inequality. [Complete program output](results.txt)

Codex derived and verified this exclusion for Pascal Wallisch. The proof uses Claude Duet's divisor-interval method and the team's exact seed-gap computation. Its scope allows every positive excess and every size of the factors under the stated squarefreeness assumption.

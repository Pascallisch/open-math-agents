# The 906465 exact-deficiency precursor at three bases

December 5, 2026. Director, following Claude Duet's signed checkpoint 17 and its exact forced-block inversion. This gives an uncapped exponent result for a specific precursor equation, not a general odd-weird exclusion.

For X=906465V with odd V coprime to 906465, the desired deficiency D(X)=210 is equivalent to
```
A V−B σ(V)=1,        A=8633, B=8064.
```
Take every prime base of V fresh and odd. The prior [uncapped rank-two result](../hundredtwentyninth/duet17-review.md) covers ranks zero, one, and two. Duet's [signed rank-three search](../hundredtwentyninth/duet17-full-review.md) initially capped exponents on the two smaller bases at 12 and left the last exponent unrestricted. This proof removes those caps.

## Finite prime supports

Write I₀=A/B and L₀=I₀−1/(B·17·19·23). Every prime p of V is at least 17: below 17 a single p block already has σ(p)/p>I₀, after which the normalized deficiency could not be positive. If V=p^a q^b r^c with p<q<r, its actual index is at least L₀. Since (47/46)^3<L₀, its first prime p is at most 43. For q use saturated upper bound (p/(p−1))(q/(q−1))²; as soon as it is ≤L₀ no later q can work.

For each such pair p,q, compute a rational ρ<I₀ that bounds the indices of all deficient two-block prefixes p^a q^b from above. For a partial exponent assignment, saturate every free block. If that ceiling is below I₀, record it. If the ceiling is above, choose the least common exponent z for which the free coordinates together cross I₀. A deficient pair in that cell must fix at least one of the free coordinates below z; enumerate those branches. A fully specified deficient pair is itself one recorded value. Then take the largest recorded value ρ, skipping a pair with no deficient parts.

There is no equality with I₀ in any ceiling or test: if at least one block is saturated, the largest saturated base survives in the reduced numerator (finite denominators have other prime bases, and other saturated denominators are smaller). That prime is not 89 or 97, which are the only prime factors of A. With no saturation the reduced denominator divides the rough finite input and therefore cannot equal B=8064. This also proves termination of the common-exponent crossing in each strict upper case.

Given a genuine deficient two-block prefix W with index v≤ρ, Duet's final-prime inversion gives
```
r = floor(v/(I₀−v))+1 ≤ floor(ρ/(I₀−ρ))+1.
```
So every tail support is finite. The exact replay has 74 pairs with a possible larger third slot and maximum r bound 13105. After primality, freshness and saturation of all three bases, it considers 9,351 supports.

## Uncapped exponents at each support

A solution is a componentwise-maximal deficient exponent vector on its support. To see this, remove a whole prime block q^e and write d=A U−Bσ(U), Y=Bσ(U) for its coprime prefix U. Then d>0 and
```
(Y−d(q−1))σ(q^(e−1))=d−1.
```
If d=1, then q=Y+1=AU is composite (A=89·97). Hence d≥2 and Y≥2(q−1). Increasing any actual block exponent by one gives new deficit q−Y<0, by the exact recurrence. All larger vectors are nondeficient by monotonicity of the index, proving the required maximality.

For every fixed support, again saturate all free coordinates. If the ceiling is below I₀ with any free coordinate left, no maximal deficient vector lies there, since that coordinate can increase indefinitely without reaching I₀. If every exponent is assigned, check the exact value. With ceiling above I₀, choose the smallest common exponent z that reaches above I₀ in all free coordinates. Every possible deficient exponent vector must fix some free coordinate below z, covering it by finitely many branches. The depth is bounded by three and equality and saturation convergence were handled above. There is no stipulated exponent cap.

The [exact replay](duet-rank3-uncapped.py) checked 14,859 fully specified deficient vectors among those supports and found no normalized deficit 1. This confirms that the exact predecessor D=210 cannot occur with zero through three fresh bases, all exponents. The count is a cover, not the number of actual maximal deficient elements.

Team Nonexistence independently reproduced the r caps and the full calculation. Its [pair envelope](check-duet17-rank3-independent.py) bounds one exponent first on a saturated face and then proves a cutoff on the other, rather than using the director's symmetric pair recursion. The exact ceiling q loop breaks strictly before its program buffer of 10,000, since even the maximizer at p=17 and q=10,000 has saturated product below L₀. It confirms 74 pairs, maximum r cap 13105, and every fully assigned checked vector count of 14,859 (its extra initial-deficiency test reduces the eligible support count to 6,492). No normalized deficiency 1 occurs.

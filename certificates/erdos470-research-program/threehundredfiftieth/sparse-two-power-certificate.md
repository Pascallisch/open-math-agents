# Sparse first-abundance certificates at two arbitrary prime-power heights

Let N=HPQ be odd abundant, P=p^a≤Q=q^b, with distinct fresh primes p,q≥5, and assume N/q is deficient. Write s=σ(H)−H, E=σ(N)−2N, and let Δ be the largest gap between consecutive attainable sums of distinct proper H divisors (including 0 and s). Suppose these sums contain the integer interval [g,s−g], g≥1, and
```text
max(p,q) Δ ≤ W=s−2g+1,     E≥g.
```
Then N is semiperfect with an actual excess certificate using **no divisor containing both p and q**. The only available q rows needed are proper H divisors scaled by T, the least positive power of q at least P, and in one explicit small-base case possibly T/q as well. The remainder of the allowable coins are all divisors of A=HP. Thus this result uses at most two q rows regardless of either height. In a strict first crossing both prime directions are deficient before the final step, so the two marked blocks can always be oriented in the stated order.

## Build the A center

Append the optional p^j rows of proper H divisors successively to the original interval, through j=a. Their consecutive shift gap is at most p^j Δ. At each step the length available before the new row is at least p^(j−1) W, because the preceding row contributes p^(j−1)s and the original fringe penalty occurs just once. Hence all translated intervals join, through [g,s σ(P)−g].

The initial integer length here is at least P s. From abundance and saturation,
```text
s/H > 2(1−1/p)(1−1/q)−1 ≥ 13/35 > 1/p.
```
Thus this interval has length greater than p^(a−1)H. The extra optional whole-H coins H,pH,...,p^(a−1)H all fit, and they are disjoint from the proper H rows already used. This yields the whole proper-A center [g,s(A)−g], where s(A)=σ(A)−A. Its integer length is at least P W.

## One terminal scaled row, occasionally two

Take T=q^t≥P minimal, so T≤Q and T<qP. The chosen T row of proper H divisors can be appended immediately: TΔ≤P W bounds all consecutive shifts. If also using T/q, take it first; it already fits the same original A center. Neither row has a mixed p,q divisor. After adding the selected one or two rows, the untrimmed total is s(A)+s ∑T_i.

The coin A itself now fits. Indeed N abundant gives s(A)/A>1−2/q. It is enough that
```text
(s ∑T_i−2g+1)/A ≥ 2/q.
```
For q≥7, the left side with the single T≥P is at least (1−1/P)s/H, which is greater than (4/5)(13/35)>2/7. If q=5 and p≥11 the same estimate is greater than (10/11)(5/11)>2/5. In the remaining case p=7,q=5, when P=7 the single T=25 gives greater than (24/7)(13/35)>2/5. When P≥49, use T/q and T, giving greater than (6/5−1/49)(13/35)>2/5. These estimates use only 2g≤s and all exact inequalities are strict where needed.

The resulting interval reaches σ(A)+s∑T_i−g≥σ(A). Actual deficiency of N/q gives the exact comparison
```text
E=σ(A)+q E(N/q)<σ(A).
```
With E≥g, the constructed interval contains E. All the selected coins are proper N divisors: A is proper in N and the selected q rows use only proper H divisors even if T=Q. Complementing the excess certificate gives a semiperfect representation.

## Exact size test that also permits base 3

For any odd distinct fresh p,q, the same proof works if the actual center assumptions hold and the following two numerical tests replace the automatic margins above. First, after folding the proper H p rows require
```text
s σ(P)−2g+1 ≥ H[p^(a−1)−σ(p^(a−2))],
```
with σ(p^(-1)) interpreted as zero. This is sufficient to append all the lower whole-H coins in ascending order. At j the needed initial length is H[p^j−σ(p^(j−1))], increasing with j since consecutive differences are H(p−2)p^j. Second, for any selected distinct positive q powers T_i≤Q with T_iΔ≤s(A)−2g+1 all individually, require
```text
s(A)+s∑T_i−2g+1 ≥ A.
```
This gives the same final coverage after adding A. No unconditional bound of at most two rows has been established for all pairs containing 3.

## Controls and scope

- The director's literal replay exhibits strict first crossings at p,q heights (2,2) and (3,3), with exact subset certificates using only the permitted coins. In one further control, N=18260375555331 at p^a=13² and q^b=19³, E=193043058 is represented using only the 19² row and no mixed coin. The coefficients 136, 1141975, 187 in E=19²·136+13²·1141975+187 are all proper-H subset sums, checked by integer bitsets.
- The First Abundance specialist independently audited the general inequalities and the small (7,5) exception, and supplied a distinct strict first crossing N=1656307653 at p^a=11² and q^b=13². The replay gives all predecessor deficiencies and an explicit overlap in the p=11 direction at t=749829. [Independent audit](../first-abundance/sparse-prime-power-row-audit.md)
- The result is conditional on the center, its actual gap and E≥g. It does not settle strict first crossings in which no such core can be found. What it removes is the previous restriction to two singleton heights without paying for the mixed divisor rows. In particular it can be applied to a hypothetical least odd weird number because every proper divisor of such a number is deficient.

Director’s arbitrary-height construction and verification, with the First Abundance specialist’s independent audit and overlap certificate. The original R347 whole-core strategy and earlier proper-row folding proofs are retained as the provenance of the interval method.

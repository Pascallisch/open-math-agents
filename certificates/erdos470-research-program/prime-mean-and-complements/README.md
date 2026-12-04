# Restrictions on the prime factors in the 815,634,435 construction

Write B=271,878,144. A positive integer Q with every prime factor larger than 6(B+1)=1,631,268,870 satisfying Bσ(Q)=(B+1)(Q+1) would give an odd weird number 815,634,435·Q. The [preceding theorem](../four-primes-315/all-rank.md) proves the implication. Here we derive necessary conditions for such a Q, writing Q=∏pᵢ^{aᵢ} with k distinct primes in increasing order. No exponent or prime-size cap is imposed.

* At least seven distinct prime factors are needed. At every possible rank the largest and smallest differ by **more than 32,975**.
* Let r count the exponents at least two. Then **Σpᵢ−r>k²B+k(k−1)/2**, with no assumption on the spread of the primes. If the two sides have the same parity, the minimum spread exceeds **46,634**.
* At k=7 the respective spread bounds improve to **33,317** and **47,117**. The latter applies when r is even. Here the sum of the primes exceeds 13,322,029,077+r.

The director proved the mixed-exponent, unrestricted-rank estimates by extending the literature scout’s comparison to consecutive denominators. The scout independently checked the majorization at matched mean. Team Existence independently derived the seven-prime thresholds by expanding the logarithm of the divisor-sum index; its calculation includes prime squares and higher powers. The [slope-independent version](mean-all-slopes.md) proves the mean inequality for every positive integer B and k≥3. The numerical width thresholds are filters for the indicated construction. Widely spaced primes satisfying the inequalities remain candidates.

## The exact mean comparison

For k≤6, telescoping at the consecutive integers 6(B+1)+1,…,6(B+1)+k bounds the product of the saturated prime indices by 1+k/[6(B+1)]<1+1/B. The equation instead requires σ(Q)/Q=(1+1/B)(1+1/Q), proving k≥7.

Use f(x)=log(1+1/x). Write xᵢ=pᵢ−1 if aᵢ≥2, and xᵢ=pᵢ otherwise. For all exponents, the logarithm of each index factor lies between f₂(xᵢ) and f(xᵢ), where

    f₂(x) = log(1+1/(x+1)+1/(x+1)²) = f(x)+log(1−(x+1)⁻³).

The upper bound comes from the infinite geometric series for repeated primes. The lower bound comes from exponent two or from the singleton factor. Both f and f₂ are decreasing and convex for positive x. For f₂ one can use the logarithm of a sum of exponentials of the convex functions 0, −log(x+1), −2log(x+1).

Let yᵢ=kB+i−1 for i=1,…,k. Then Σf(yᵢ)=log(1+1/B) exactly, by telescoping. Write m=kB+(k−1)/2 for their mean. Suppose the mean of the xᵢ is at most m. Translate all xᵢ upwards by the same nonnegative amount so the new numbers zᵢ have mean m. This can only decrease Σf₂. The zᵢ majorize the comparison grid

    vᵢ=m+(2−2/k)(i−(k+1)/2).

Indeed, at every cut into a lower and upper block, the difference of the two block means of the odd primes is at least k, by their spacing of at least two. Subtracting indicators in {0,1} can decrease this difference by at most one. The grid v has difference exactly k−1 at the same cut. Equal total sums now give all the requisite upper partial-sum inequalities. The vᵢ also majorize the unit-spaced yᵢ.

Take M=m+k. For 0<x≤M we have f″(x)≥2/(M+1)³, so f(x)−x²/(M+1)³ is convex there. The convex sum inequality applied first to f₂ at z versus v and then to this modified f at v versus y yields

    log(σ(Q)/Q) − log(1+1/B)
      ≥ V/(M+1)³ − k/((min vᵢ+1)³−1),
    V = [(2−2/k)²−1] k(k²−1)/12.

Here V is the difference of the two sums of squares. The error uses −log(1−t)≤t/(1−t). This lower bound is strictly greater than 1/Q. To see it entirely with rational checks, V>4k at k≥7, min vᵢ>k(B−1), and M+1<k(B+2). The ratio (M+1)³/((min vᵢ+1)³−1) is less than two since (B+2)³<2[(B−1)³−1]. Also (M+1)³/Q<1 because [k(B+2)]³/[6(B+1)+1]^k decreases at k≥7 and is less than one at seven. The actual required difference is log(1+1/Q)<1/Q. This contradiction proves the strict mean filter even for widely separated primes.

## Turning the integer mean into a width bound

The adjusted sum exceeds its integer reference by at least Δ=1, or Δ=2 if they have the same parity. Let u=min xᵢ, μ their mean, and W=pₖ−p₁. Their range is at most D=W+1. The convexity of f gives Σf(yᵢ)≥k f(m). The derivative satisfies −f′(x)=1/[x(x+1)], so k(f(μ)−f(m))≤−Δ/[μ(μ+1)]. Taylor's upper bound f″(x)<2/u³ and Σ(xᵢ−μ)=0 give

    Σf(xᵢ)−Σf(yᵢ) ≤ −Δ/[μ(μ+1)] + floor(k²/4)D²/(k u³).

For the variance bound, the sum of squared deviations is separately convex in each coordinate. Its maximum in a box occurs at endpoints, maximized by splitting the observations as evenly as possible. Since μ≤u+D and u>m−D, the expression is strictly negative whenever

    [floor(k²/4)/k] D² m(m+1) < Δ(m−D)³,

using that (u+D)(u+D+1)/u³ decreases. A negative difference already contradicts the target. For a uniform check use floor(k²/4)/k≤k/4 and m≥kB≥7B. The ratio of the left to right sides is at most

    [D²/(4BΔ)] [1+1/(7B)]/[1−D/(7B)]³.

The included integer checker evaluates these inequalities at every listed threshold. At k=7 the adjusted sum and reference have the same parity exactly when r is even. No floating-point or primality assumptions enter the tolerance estimates.

## Reproduction and links

Run `python -BI width.py` and compare [the receipt](width.txt). The director’s independent audit of Team Existence’s billion-core prime-power-complement theorem is in [the companion review](notes.md). Both results arose while trying to construct a witness. [Amato, Hasler, Melfi and Parton, sections 4–5](https://arxiv.org/abs/1803.00324)

# The sum of the prime bases at every positive integer slope

Let B be a positive integer and Q an odd integer satisfying Bσ(Q)=(B+1)(Q+1). If Q has k≥3 distinct prime factors, r of them with exponent at least two, then

    Σ_{p|Q} p − r > k²B + k(k−1)/2.

The sum uses each distinct prime once. The condition k≥3 matters: B=2, Q=15 satisfies the equation and violates the inequality. This extends the director's [mean test at the 815,634,435 core](README.md). All calculations below use rational arithmetic. The proof covers unbounded primes, exponents and B.

For k≥2, every p|Q is greater than B. Otherwise, using another prime q|Q, the index is at least (1+1/B)(1+1/q)>(1+1/B)(1+1/Q). Let p₁<⋯<pₖ. In particular pᵢ≥max(B+i,2i+1). For an exponent profile εᵢ equal to 1 at a repeated prime and 0 otherwise, a usable lower bound for Q is Q₀=∏max(B+i,2i+1)^(1+εᵢ).

## At least four primes

Argue by contradiction with the adjusted mean at most m=kB+(k−1)/2. The comparison with the grid vᵢ=m+(2−2/k)(i−(k+1)/2) in the linked proof applies verbatim. Set M=max vᵢ, so M+1<k(B+3/2) and min vᵢ+1>k(B−1/2)+1. Write V=[(2−2/k)²−1]k(k²−1)/12. It suffices that

    V > k(M+1)³/((min vᵢ+1)³−1) + (M+1)³/Q.

For B≥100, the first ratio without k is <6/5, using (B+2)³/((B−1)³−1), decreasing on this range. The last term is <1, since [k(B+2)]³/(B+1)^k decreases in both B and k≥4 and is <1 at (100,4). Now V/k≥25/16 for k≥4, and 4(25/16−6/5)>1.

For k≥24 and B≥1, the first ratio is <[(B+3/2)/(B−1/2)]³≤125. Since Q≥max(3,B+1)^k, the last term is at most 8k³/3^(k−3)<1 at k≥24. Here V/k>126, so the bound holds again.

For 4≤k≤23, 1≤B≤99 the checker compares the rational product ∏(1+1/(vᵢ+1)+1/(vᵢ+1)²) to (1+1/B)(1+1/Q₀), taking the smallest all-singleton Q₀. That test gives a strict contradiction at 1,966 of the 1,980 parameter pairs. Each of the remaining 14 has k=4 and 4≤B≤17.

For those cases keep the exponent profile. Write wᵢ=m+r/k+2(i−(k+1)/2), and let Hᵢ(t)=log(1+1/t+εᵢ/t²). If the adjusted mean is at most m, translate all actual primes upward to mean m+r/k, obtaining tᵢ. Since their gaps are at least two, t majorizes w. The Hᵢ are individually decreasing and convex. Their derivatives evaluated at the ordered wᵢ are increasing, including across different profiles. The derivatives are −1/[t(t+1)] and −(t+2)/[t(t²+t+1)] respectively, and even the former at t is less than the latter at t+2. The weighted sum ΣHᵢ′(wᵢ)(tᵢ−wᵢ) is nonnegative by the equal total and the upper partial sums. The tangent inequality now gives ΣHᵢ(tᵢ)≥ΣHᵢ(wᵢ). For all 14×16 profiles the rational product ∏(1+1/wᵢ+εᵢ/wᵢ²) already exceeds (1+1/B)(1+1/Q₀) at the true exponent-profile lower bound Q₀.

## Three primes

At k=3 with some repeated prime, apply that same profile comparison. For B=1,2 the seven rational comparisons in each case are strict. For B=t+3, t≥0, use Q₀=∏(B+i)^(1+εᵢ). Multiplying out

    B Q₀ ∏(wᵢ^(1+εᵢ)+wᵢ^εᵢ+εᵢ) − (B+1)(Q₀+1)∏wᵢ^(1+εᵢ)

gives polynomials with positive coefficients in t for each of the seven profiles. Their minimum coefficients in lexicographic order are 5,17,6,29,42,78,81.

For three singleton primes consider R(x,y,z)=(1+x)(1+y)(1+z)/(1+xyz), extended to real coordinates >1. It decreases in each coordinate. At fixed x+y and fixed z, R is proportional to (xy+x+y+1)/(zxy+1), which decreases as xy increases. Thus a mean-preserving averaging of two coordinates can only reduce R. Translating the odd prime coordinates upwards to the reference mean, and using that every gap is at least two, bounds R from below by its value on (3B−1,3B+1,3B+3), the step-two grid with the same mean. This uses the usual elementary pair-transfer characterization of majorization. At this grid, B∏(1+x)−(B+1)(1+∏x)=5B+2>0. Hence R already exceeds the required (B+1)/B, proving the final case.

Run `python -BI all_slopes.py` with SymPy. The [receipt](all-slopes.txt) gives the exact polynomial checks and finite parameter counts.

Team Nonexistence supplies an additional reduction at fixed actual primes. Among profiles with r repeated bases, the smallest possible normalized index σ(Q)/(Q+1) is obtained by assigning exponent two to the r largest bases and exponent one elsewhere. Raising an exponent increases the index and decreases the normalization factor 1+1/Q. To compare p<q with only one of them squared, let T be the starting product with p and q both singletons. Up to the same positive factor, repeating x multiplies the normalized index by

    [1+1/(x(x+1))]/[1+1/(Tx)] = 1+(T−x−1)/[(x+1)(Tx+1)].

This decreases for x=p,q because T>x+1. Repeated exchanges give the stated minimum. This lemma can reduce the number of exponent profiles tested on a fixed support.

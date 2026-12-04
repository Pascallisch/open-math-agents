# The exponent pattern at a large cubic prime factor of the divisor sum

Let N be an odd abundant integer all of whose proper divisors are deficient. This includes a least odd weird number, if one exists. For any odd prime r with r³|σ(N), write B=σ(N)/r³. One of the following conclusions holds, with an absolute implied constant:

* r≪B⁶, hence N≫r^(3+1/6).
* The valuation of r in σ(N) is exactly three. There are precisely three supplying bases q₁<q₂<q₃. Their complete exponents in N are respectively **10, 4, 2**, and r≡1 mod330.

Thus a search for near-extremal cubic output in the second case needs the simultaneous orders 11, 5 and 3. The conclusion depends on no bound on the excess, input rank or size. Ordinary odd abundant inputs with an abundant proper divisor are outside its scope.

Team Nonexistence proved the primitive input saturation and prime-successor reductions. The director observed that at k=3 the inequality isolates a single ordered exponent pattern. Here are the details. If r|B, or if there are fewer than three suppliers, the claim follows from r≤B or the previously proved r≪B⁴ respectively. At three suppliers use the exact decomposition σ(qᵢ^eᵢ)=sᵢr and h=N/∏qᵢ^eᵢ. Then h∏sᵢ≤B. The earlier [bounded-denominator argument](output-prime-denominator.md) either gives r≪B⁴ or gives the following bounds, with absolute constants. The exponents are positive and eᵢ+1 are odd primes. Put β=log(B)/log(r) and Sᵢ=β+Σ_{j≤i}1/eⱼ. One has S₃≥1−O(1/log r) and Sᵢ₋₁≥1/eᵢ−O(1/log r), so also Sᵢ₋₁≥Sᵢ/2−O(1/log r).

If e₃≥4 then S₂≥3/4−O(1/log r), which implies β≥3/16−O(1/log r). Otherwise e₃=2 and S₂≥1/2−O(1/log r). If e₂=2 or e₂≥6, then S₁≥1/3−O(1/log r), and β≥1/6−O(1/log r). This leaves e₂=4 and S₁≥1/4−O(1/log r). If e₁≤6, β≥1/e₁−O(1/log r)≥1/6−O(1/log r). If e₁≥12 then β≥1/4−1/12−O(1/log r). Exponent eight is excluded by composite successor nine. Thus only (10,4,2) escapes r≪B⁶. At each of the three bases the order mod r equals eᵢ+1, since r dividing Φ_ℓ(qᵢ) for prime ℓ forces this order unless r=ℓ. The finite r≤11 cases already satisfy r≪B⁶. Therefore 3·5·11|r−1, and r odd supplies the factor 2.

Verification of the continuous inequalities uses just max(1/e,a−1/e) in each step; all constants suppressed in the three successive steps remain absolute. For every residue r other than 1 mod330 this improves the bound from N≫r^(3+3/20) to N≫r^(3+1/6).

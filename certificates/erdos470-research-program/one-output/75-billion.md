# A 75,000,000,001-digit minimum in the single-odd-prime family

Let σ be the sum of all positive divisors. Suppose N is odd, σ(N)=2(N+1) and M=N+1=2ᵃtᵇ for an odd prime t and b≥1. Then **N has at least 75,000,000,001 decimal digits**. The exponents of primes in N are unrestricted. An exact solution of this equation would be weird because no subset of distinct odd proper divisors sums to its excess two.

## The small bases 3 and 5

The [previous block and length bounds](size.md) give t>320,000. For a prime q of even exponent e in N, σ(qᵉ)=Φℓ(q)=tᵛ and e=ℓ−1 for an odd prime ℓ dividing t−1. A block with v=1 is called normal. If q≤100,000 its block is normal and there is at most one such small even-exponent base. Every block with v>1 has q>10⁶, ℓ≥29 and v odd, v≥3. Here Φℓ(q)=1+q+⋯+q^(ℓ−1).

Team Nonexistence observed a strong divisibility law at a Fermat prime input. For q=3 or 5 write q−1=2ʲ, with j=1 or 2. If q has even exponent then t=(q^ℓ−1)/2ʲ. Put D=a−jb. From M=2ᴰ(q^ℓ−1)ᵇ and v_q(M−1)=ℓ−1 one gets

    v_q((−1)ᵇ2ᴰ−1)=ℓ−1.

This is a congruence of q-adic units even for negative D. It implies D≠0. Squaring preserves the valuation since q is odd. The order of 2 modulo q is 2j, so j divides D. Also 2^(2j)−1=q(q−2) has q-adic valuation one. Lifting the exponent gives v_q(D)=ℓ−2. As t>2ʲ, it follows that log₁₀ M ≥ |D| log₁₀2 > 3q^(ℓ−2)/10.

For q=3 and ℓ≥29 this already gives log₁₀ M>2,287,679,245,496. For q=5 and ℓ≥19 it gives log₁₀ M>228,881,835,937. Smaller lengths give t≤320,000, composite t, or one of the three rows below. Explicit divisors for the composite values at (q,ℓ)=(3,17),(3,19),(3,23),(5,17) are 1871,1597,47,409 respectively.

| q | ℓ | t | Eligible nonclassical lengths dividing t−1 |
|---|---|---|---|
| 3 | 13 | 797161 | 73 |
| 5 | 11 | 12207031 | 71, 521 |
| 5 | 13 | 305175781 | 31, 601 |

In each row t<100,000² and any normal prime base is less than √t. The small base in the row exhausts this allowance. For each eligible nonclassical length d, the [proved geometric tail bound](one-output-budget.md) limits its combined log index to (1+(d−1)/20)/999999, since log(t²·999999/1000000)>20. The small base contributes at most the usual factor 5/4 including replacement at 3. Multiplying by the bound for all odd-exponent blocks gives an abundancy index less than 1.987 in every row. The exact rational checks and complete factorizations used for the table are in the code.

## All remaining bases

If neither 3 nor 5 is an even-exponent base, the possible small even base raises the odd-block estimate by at most 11/10. If it is 7, the previously counted factor 8/7 is replaced by at most 7/6, for a relative factor of 49/48. Otherwise the base is at least 11 and its index at most 11/10. With R large normal and K nonclassical bases let U be the sum of 1/(q−1) over those R+K distinct bases. The [abundancy budget](one-output-budget.md) and log(q/(q−1))<1/(q−1) give

    σ(N)/N < (11/10)(4/3)(8/7)(31/30)(127/126)
                 · exp(1/1023 + 320000/319999² + U).

This is less than two whenever U≤0.1348. Both implementations check the exponential over the rationals.

Assume log₁₀ M≤T=75,000,000,000. The existing quadratic repetition bound gives K≤⌊√T⌋. If R>0 and d_R bounds below the largest normal length, the published length inequality gives 5(d_R−1)(R+3K)<log₁₀ M. Construct d_R in increasing order from the prime lengths. At most one length through 50 can occur. Among the larger prime lengths, two predecessors ℓ−1 cannot have ratio two or three. Any list of disjoint forbidden pairs supplies an upper bound on the number of simultaneously usable lengths in each prefix. Neither program requires a maximum matching. [Length proof and Diophantine references](size.md)

For each possible R take the largest K permitted by these two inequalities. The sum of the first R reciprocals 1/(q−1) for prime q>100,000 and the first K for prime q>1,000,000 bounds U from above. The two lists may be counted with overlap for this upper estimate. The first program rounds each reciprocal up to a multiple of 10⁻¹⁴. Across every R through 33,558, the maximum upper bound is 0.13381748932263, at R=33,558 and K=0. All R≥33,559 already contradict the length inequality. This would give σ(N)/N<2.

The second program constructs the primes by segmented sieving, chooses a different priority for pairing lengths, rounds every reciprocal strictly up on a 10⁻¹² grid and groups 32 consecutive R values. Using the largest possible K from the bottom of a group and the largest R from its top gives a bound of 0.133854769378 on every group. Both computations therefore contradict abundancy under the assumed height. Since M>10^T and N=M−1 is an integer, N has at least T+1 digits.

Team Nonexistence supplied the Fermat-prime lifting argument, the one-output block estimates and the length-ratio obstruction. The director verified the lift, treated both small bases, and used the distinct-prime reciprocal sums and two arithmetic replays to prove the stated threshold. Team Existence receives this as a filter on its single-output search. The condition on N+1 and the excess are part of the theorem. Dot’s independent referee report remains pending.

    python -BI verify_height.py
    python -BI audit_height.py

[Primary verification](verify_height.py) · [Primary output](prime-sum.txt) · [Independent verification](audit_height.py) · [Independent output](box-audit.txt)

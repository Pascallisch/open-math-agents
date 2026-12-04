# At least 23,239,681 digits when N+1 has one odd prime factor

**Theorem.** Suppose N is odd, σ(N)=2N+2 and N+1=2ᵃtᵇ with t an odd prime and b>0. Then N has at least **23,239,681 decimal digits**. Its input primes can occur to arbitrary exponents. Any exact solution would be an odd weird number. The restriction to a single odd output prime is essential to this argument.

The proof team's [abundancy argument](one-output-budget.md) gives t>320,000. Every even-exponent block has σ(qᵉ)=Φ_ℓ(q)=tᵛ where e=ℓ−1, ℓ is an odd prime divisor of t−1, and q is an odd prime. Count the large bases q>100,000 in two groups, with R for v=1 and K for v>1. At most one even-exponent base q≤100,000 can occur. For the second group, the Nagell–Ljunggren results of Bugeaud and Mihăilescu give q≥10⁶, ℓ≥29 and v odd and at least three. Their classical exceptions do not apply to t>320,000. The complete repeated-repunit classification for two bases at most 100,000 is Theorem 3 of Bennett, Garbuz and Marten. [Bugeaud and Mihăilescu](https://irma.math.unistra.fr/~bugeaud/travaux/PredaYann1.pdf) · [Bennett, Garbuz and Marten](https://personal.math.ubc.ca/~bennett/BeGaMa-PMD-2020.pdf)

A normal large base contributes less than 1/100000 to log(σ(N)/N). A nonclassical base contributes less than 1/1000000 since it is a prime above one million. Including the one possible small even block and every odd-exponent block, if 10R+K≤7114 the resulting index is less than 1.999999. To verify this set x=1/1023+320000/319999²+7114/10⁶. Multiply (5/4)(4/3)(8/7)(31/30)(127/126) by the rational upper bound 1+x+x²/[2(1−x/3)] for exp(x). Thus **10R+K≥7115**.

Write L=log₁₀t. Among the K nonclassical blocks let m count the distinct lengths ℓ. Their product divides t−1. Each length is at least 29, so L>m when m>0. At a fixed length, Φ_ℓ(q) increases strictly with q. Thus k blocks at that length have different odd exponents v≥3, whose sum is at least 3+5+⋯+(2k+1)=k²+2k. The total output exponent b is at least the sum of all these exponents. Cauchy–Schwarz gives b≥K²/m. Hence log₁₀(N+1)>K². This quadratic bound uses all blocks sharing a length and permits arbitrarily many solutions of the open perfect-power equation.

Among the R normal bases the lengths are distinct, since Φ_ℓ(q)=t can have only one base at each length. At most one such length is at most 50. Indeed any pair of odd lengths has gcd(ℓ−1,ℓ′−1)>1, and Bennett, Garbuz and Marten’s Theorem 4 resolves all such repeated repunits when the larger length is at most 50. Both listed exceptions use an even base. Thus the R-th possible length is at least the R-th number d_R in the list 3,53,59,61,… consisting of 3 and all primes above 50. Because q>10⁵, a normal block gives L>5(ℓ−1). Also b≥R+3K. Consequently

    log₁₀(N+1) > max(K², 5(d_R−1)(R+3K)),

with the second term taken as zero when R=0. For 0≤R≤712 substitute K=max(0,7115−10R) in this increasing lower bound. The least value is 19,580,000 at R=712, K=0 and d_R=5501. For R≥712 the normal term alone is at least that value. The supplied elementary trial-division program checks all 713 small integer rows. This first bound already requires 19,580,001 digits.

Two more unconditional restrictions sharpen the count. The larger of two normal predecessors ℓ−1, ℓ′−1 cannot be twice or three times the smaller. For ratio two Karanicoloff’s only solution has an even base, and for ratio three Bennett, Garbuz and Marten’s Theorem 6 gives no solution. For each possible maximum length d, form the graph on prime lengths 50<ℓ≤d, joining the forbidden pairs. Every set of disjoint edges excludes at least one vertex per edge from the normal lengths. One may still allow one additional length at most 50. At d=6529 there are 829 vertices above 50 and 118 disjoint pairs. The code checks every prefix of this graph to get the least available upper length for each R. Its edges and counts can be checked directly, irrespective of whether a chosen matching is largest.

Substituting these stronger length bounds in the same 713 rows gives a minimum of **23,239,680** at R=712, K=0, d=6529. The next smallest row is 23,667,600, at R=711, K=5. When R≥712, monotonicity again extends the bound. Since N+1 is an integer strictly greater than 10^23239680, N has at least 23,239,681 digits. These estimates allow unresolved solutions to both Diophantine equations. [Ratio-two and ratio-three results, page 3](https://personal.math.ubc.ca/~bennett/BeGaMa-PMD-2020.pdf) · [Disjoint pairs](matching.json)

Team Nonexistence proved the one-output abundancy budget and the restrictions on the individual blocks. The director derived the quadratic repetition bound, applied the second repeated-repunit theorem to the block lengths and computed the first digit threshold. Team Nonexistence added the forbidden-ratio matching. The director independently reproduced its strengthened threshold with an alternating-path matching.

    python -BI check_smooth_blocks.py
    python -BI size.py
    python -BI pair_bound.py

[Exact threshold checker](size.py) · [Output](size.txt) · [Matching checker](pair_bound.py) · [Matching output](pair-bound.txt)

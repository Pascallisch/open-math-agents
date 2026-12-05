# A deleted prime row and signed sums of the other divisors

Let F(X) be the set of subset sums of all positive divisors of X, including X as a coin. Let N=Mqᵇ be odd, with b≥1, q prime, q∤M, and P=N/q deficient. Write d=2P−σ(P)>0 and E=σ(N)−2N>0. The identity E=σ(M)−qd gives E<N, since I(M)≤I(P)<2 and 2M<N. The full proper divisors of N consist of all divisors of M and q times the proper divisors of P. The scaled full coin qP=N cannot contribute to E. Complementing a choice in the M row gives the director's exact test

    E is represented  ⇔  d ∈ Gq(M)−F(P),       Gq(M)={z : qz∈F(M)}.

In particular every q-row shift E−qy with y∈F(P), 0≤y≤E/q must miss F(M) for N to be weird. If F(M) misses at most h intervals of diameter less than q on [0,E], then cardinality |F(P)∩[0,E/q]|≤h is necessary. More generally an interval of integer diameter J has at most 1+floor(J/q) members of any given residue class modulo q.

## Transfer through any coprime factorization

Suppose M=CR with gcd(C,R)=1. Set K=Gq(C)−F(C). For each divisor r|R the whole row of divisors r times divisors of C lies both in the full divisors of M and those of P. In the test above, the first and second choice come from different divisor rows of N, so may both use the same divisor before scaling. Across two different r the C rows are disjoint. Thus

    { Σ_{r|R} r kᵣ : all kᵣ∈K } ⊂ Gq(M)−F(P).

If K contains all the consecutive integers −s,…,t, order the divisors of R increasingly. Starting with the divisor 1 gives [−s,t]. Provided each new divisor r≤1+(s+t)T, where T is the sum of previous divisors, the translates by jr, −s≤j≤t, overlap or touch. The new interval is [−s(T+r), t(T+r)]. At the first failure the accumulated T gives a genuine lower bound d>tT for any weird completion. If every divisor passes, T=σ(R).

A particularly elementary sufficient condition is that q,2q,…,tq all belong to F(C). Then K contains [−1,t] because 1 and 0 belong to F(C). With t=floor(σ(C)/q), completion through R would force

    E≤(σ(C) mod q)σ(R)−q

in an odd weird N. In particular if q|σ(C), all abundant completions with P deficient are semiperfect. If a whole sequence of exponents b is considered, start at its first nondeficient exponent. A perfect or semiperfect smaller divisor represents every multiple.

For example C=25 and q=31 work because 31=1+5+25. For every odd R coprime to 155 that admits complete sums of its divisors with coefficients −1,0,1, the criterion applies at any b for which P is deficient. A sufficient check is to arrange the prime powers of R in increasing base order and demand that each fresh p≤1+2σ(previous product). The signed digits of an accepted entire prime-power row range over the old interval scaled by 1,p,…,pᵅ; p≤1+2σ(previous product) lets them touch at every exponent. To claim semiperfection at the first crossing in b, either 25R is deficient or it must itself already be known semiperfect. In the latter case every completion follows by divisibility. The transfer does not assert that a given abundant 25R is semiperfect solely from the q row.

The actual primitive integer 272025=25·351·31 has d=190 and E=11470. The ordinary R=351 divisor sums omit 190, but 190=351−117−27−13−3−1. The packet 31·351 is represented by 351,1755,8775 among the unscaled M divisors. Their complement has sum 6479. Adding 31(117+27+13+3+1)=4991 gives the claimed excess without a repeated divisor.

## Limitation of a short list of reserves

Already at the primitive 945 with q=3, M=35, P=315, d=6 and E=30, the least successful y is 6. Indeed G₃(35)={0,2,4,12,14,16}. The admissible successful y are 6,8,10. At the primitive 1,984,905 with q=3 the number is M·3⁴ for M=24,505 and P=661,635. The excess is 15,930. The first successful y is 2,500, leaving the representable unscaled value 8,430. Thus even small primitive odd examples can require much larger reserves than the eight small coefficients used for the stationary family. The exact difference-set criterion continues to apply. [Replay](check-single-row-deficiency.py) · [Receipt](single-row-deficiency.txt)

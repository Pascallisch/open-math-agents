# Audit: exact marked-block saturation prefixes

Let odd abundant N have full blocks A_i=p_i^{a_i}, and choose any marked set S. With P=∏_{i∈S}A_i, H=N/P, D=∏_{i∈S}(p_i−1), C=∏_{i∈S}p_i, w_i=A_i/(p_i−1), and z_i=(1−1/(p_iA_i))⁻¹, put W=∏w_i and Z=∏z_i. Then

    F_S=σ(H)C−2HD=(D/P)(σ(N)Z−2N)>0.

It is an integer. For g>0, F_S≥g is equivalent to gW−σ(N)Z≤−2N. To maximize the left side over unrestricted marked subsets, set θ=W/Z at a maximizer. Adding any omitted j cannot improve the objective, giving gθ≤σ(N)r_j, where r_j=(z_j−1)/(w_j−1). Removing any included i cannot improve it, giving

    gθ≥σ(N)r_i w_i/z_i>σ(N)r_i.

The strict inequality holds even for singleton blocks because w_i/z_i=σ(A_i)/p_i>1. Thus included r-values are strictly less than omitted ones; the maximizer is a sorted prefix and never splits a tie. Moreover

    r_i⁻¹=σ(A_i)(A_i−p_i+1).

This holds on any fixed filtered allowed list. In particular g=1 needs only its k+1 prefixes. If a full odd-height anchor remains unmarked, σ(H) is even and every F_S in the filtered list is positive even, so g=2 is valid.

For a general reserve H₀, the exact needed hypothesis is σ(H₀)|σ(H), or at least g|σ(H), in addition to g|σ(H₀) and p_i≡1 mod g for all marked blocks. A full unitary reserve H₀ guarantees this; mere coprimality of H₀ to the marked blocks does not if H₀ shares primes with the unmarked remainder. Under the compatibility hypothesis, nonempty S have g|F_S because both σ(H)C and 2HD are divisible by g. The empty value is F_∅=E and need not be divisible by g.

For nonempty-only optimization, the remove-one exchange proof applies whenever |S|≥2, so such a maximizer is a sorted prefix. A singleton maximizer need not be covered by that removal argument; evaluating all singletons as well as all nonempty prefixes is an unconditional O(k) resolution. Alternatively, in the divisibility application, if E<g every nonempty positive multiple of g automatically passes; if E≥g, the empty set also passes and unrestricted prefix optimization applies. Neither route silently imposes E≥g.

The singleton caveat is real even for an abundant N: take N=3⁴·5·7·101, reserve H₀=35 and g=2, and mark only 3⁴ and 101. Here σ(N)=592416, and the K-keys are 9559 for 3⁴ and 102 for 101. The nonempty objective values are −594783 for {3⁴}, −29623603/50 for {101}, and −59484051/100 for both. Thus {101} uniquely maximizes over nonempty sets despite not being a sorted prefix. The empty set has value −592414 and wins unrestricted, exactly as the separate handling above allows.

Final companion check: if \(s=\max_S(2N+gW_S)/Z_S\), a maximizing set has \(gW_S-sZ_S=-2N\), and all other sets have at most that value. Thus the same sorted-prefix or prefix-plus-singletons rule gives the quotient optimum. Dot's \(B>2E\) bound and the mixed-height exponent \(k+1-\sum_i 1/a_i+1/a_{\max}\) check, including \(19/6\) for heights \((2,3,3)\). With an applicable lower bound \(g\) for the positive gap, putting \(x_i=1/(p_iA_i)\) and \(U=(D/C)Z=\prod I(A_i)^{-1}\le1\) gives \(F_SB=EU+2NU(1-\prod_i(1-x_i))\le E+2N\sum_i x_i\), so the same argument applies with \(gB\). Team Nonexistence follow-up check, 16:21 UTC.

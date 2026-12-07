# Audit: Nielsen-style saturation crossing for all heights

Terra, 2026-12-07. The director supplied both the binary-factor extension and the stronger heterogeneous-height convex ordering. Nielsen's reciprocal-product crossing lemma is the prior ingredient: see Pace P. Nielsen, *Odd Perfect Numbers, Diophantine Equations, and Upper Bounds*, [Lemma 1.4](https://mathdept.byu.edu/~pace/BestBound_web.pdf), which explicitly credits the earlier Lemma 1 in his 2003 paper. The heterogeneous convex-reference argument below is the director's proposed extension; the note does not assert Nielsen stated this exact stronger lemma.

Let N=p^aM be strictly primitive odd abundant, with p odd and gcd(p,M)=1. Then

    p^a < (p+1)^τ(M).                                         (1)

No restriction on E, rank, the other prime heights, or the sizes of their bases is needed. The initial saturation threshold for I(R) is 2(p−1)/p; equivalently the remaining required index 2/I(R) crosses below p/(p−1).

## Physical crossing and heterogeneous-height lemma

Each complete prime-power block of M is an actual divisor block. Order them as below and let R be a running product. The initial index is 1<2(p−1)/p, and the p-saturated final index exceeds 2 because N is abundant. Equality at any prefix is impossible: 2(p−1)R−pσ(R)≡−2R mod p, with p odd and p∤R. Thus there is a first strict crossing R*. Strict deficiency of N/p gives

    p^(a−1) < σ(R*)/[pσ(R*)−2(p−1)R*] ≤ σ(R*),
    p^a < pσ(R*).                                             (2)

For an integer b≥1 let S_b(r)=1+⋯+r^b and define u=log S_b(r), f_b(u)=log(S_b(r)/r^b). If z=log r and H_b(z)=log Σ_(j=0)^b e^(jz), then

    f'_b(u)=1−b/H'_b(z)<0,    f''_b(u)=b H''_b(z)/(H'_b(z))³>0.

Thus every f_b is decreasing and convex, including when the b_i differ. Order the actual complementary blocks by nondecreasing f'_(b_i)(u_i), and stop at their first saturation crossing. Every prefix remains a product of whole physical blocks.

For this crossing prefix write α=p and β=2(p−1), so β>α and α∏ I(r_i^b_i)>β, while every proper prefix is strictly below. For a current subproblem with positive integers β>α define the reference bases

    z₁=α+1,       z_(i+1)=z_i^(b_i+1).

Their geometric factors telescope:

    ∏ I(z_i^b_i) = (1−1/z_(n+1))/(1−1/(α+1))
                   < (α+1)/α ≤ β/α.                            (3)

The reference integers need not be prime or physical; they are comparison points only. Write u_i=log S_bi(r_i), v_i=log S_bi(z_i), and w_i=f'_bi(u_i). If every prefix sum of u_i−v_i were nonnegative, Abel summation with nondecreasing negative w_i would give Σw_i(u_i−v_i)≤0. Convexity gives Σ(f_i(u_i)−f_i(v_i))≤Σw_i(u_i−v_i)≤0, contradicting (3) and the actual crossing. Thus some prefix j has Σ_(i≤j)(u_i−v_i)<0. Its reference numerator product telescopes as well, so

    α' + 1 ≤ (α+1)^(∏_(i≤j)(b_i+1)),
    α'=α∏_(i≤j)S_bi(r_i),  β'=β∏_(i≤j)r_i^b_i.              (4)

If j is the full crossing prefix, stop. Otherwise α'<β' because it is a proper physical prefix; the same slope ordering holds on the suffix, and the same comparison applies there. Repeating (4) proves

    pσ(R*) < (p+1)^τ(R*) ≤ (p+1)^τ(M).

Together with (2) this proves (1). The updated α',β' need not be reduced, and the proof only uses their integrality and strict inequality. Stopping at the *first actual* crossing is essential for the suffix condition.

## Binary odd-part freeze

Write each b_i+1=u_i2^v_i with u_i odd and R₀=∏r_i^(u_i−1). Its remaining true index factors are 1+r_i^(−u_i2^j), j<v_i. Sorting 1+r_i^(u_i2^j) preserves the consecutive levels within each prime, so every factor-prefix is physical. If R₀ is below the same threshold, Nielsen's reciprocal-product lemma applied from α₀=pσ(R₀) gives

    p^a < (pσ(R₀)+1)^[τ(M)/τ(R₀)].                           (5)

If R₀ already lies above threshold, the same deletion estimate gives p^a<pσ(R₀), which also implies (5); equality is again impossible. When every b_i+1 is a power of two, R₀=1 and (5) becomes (1). The all-height convex argument proves (1) without that restriction; the frozen form can nevertheless be useful when τ(M)/τ(R₀) is small.

The explicit crossing prefix yields the stronger p^a<(p+1)^τ(R*) in each instance. This is an exponent restriction, not a same-E subset-sum certificate or an E-independent rank bound. `nielsen-all-height-check.py` checks the actual strict-primitive input 342225 for distinguished p=3 and p=13, including heterogeneous other heights, the slope ordering, each reference-prefix restart and the strict bound. These finite controls do not replace the proof or claim an odd weird example.

## Director's p≥5 sharpening and the p=3 edge

The director's sharper conclusion also checks: under the same hypotheses, if p≥5 then

    a ≤ τ(M)−1.                                               (6)

Use the same actual-slope ordering and first-crossing prefix, but compare its reference with z₁=p. Let D_j=∏_(i≤j)(b_i+1). Suppose contrary to the desired small prefix that p∏_(i≤j)S_bi(r_i)≥p^D_j for every j. The reference numerator product is (p^D_j−1)/(p−1), so every prefix sum of log numerator differences is strictly greater than −c, c=log(p/(p−1)). Since the slopes w_i=f'_bi(u_i) are nondecreasing and lie in (−1,0), Abel summation gives

    Σ w_i(u_i−v_i) < −c w₁ < c.

Here f'>−1 follows because H'_b(log r), the weighted mean of 0,…,b with weights r^j, is strictly greater than b/2. Convexity bounds the log-index discrepancy by the same quantity. The reference index is strictly less than p/(p−1), so the actual crossing-prefix index is strictly less than (p/(p−1))². For every p≥5 this is below 2(p−1)/p (at p=5, 125<128), contradicting the crossing. Hence a prefix satisfies p∏S_i<p^D_j, i.e. α'+1≤p^D_j. If it is not the full first-crossing prefix, apply the preceding z₁=α'+1 argument to its suffix; this gives pσ(R*)<p^τ(R*)≤p^τ(M). The deletion inequality (2) then gives p^a<p^τ(M), proving (6). The argument does not rely on equal block heights.

At p=3 the numerical comparison fails: (3/2)²>4/3. The genuine strictly primitive N=945=3³·35 has a=3=τ(35)−1, showing that a p=3 analogue, if true, would be sharp. But its first saturation-crossing prefix is R=35 and pσ(R)=144>3^τ(R)=81, so the above *numerator* strengthening is false for p=3 even in a real primitive input. The deletion denominator rescues this example: 3σ(R)−4R=4, and 3³<3σ(R)/4=36<81.

For any odd R coprime to 3 after a strict p=3 saturation crossing, 3σ(R)−4R cannot equal 1: that equality would make σ(R) odd, hence R a square and R≡1 mod3, but reduction modulo 3 gives 3σ(R)−4R≡−1 mod3. Thus this denominator is at least 2. This necessary improvement alone is not a proof of a≤τ(M)−1 at p=3. The updated script verifies the strict-primitive N=945 control and the numerator/denominator distinction.

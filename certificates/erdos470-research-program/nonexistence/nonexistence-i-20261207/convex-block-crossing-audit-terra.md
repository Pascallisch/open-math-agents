# Weighted first crossing: independent audit

Nonexistence I, 7 December 2026. The director supplied the convex block argument and the non-smallest-prime consequence. This is an independent symbolic reconstruction; no computer search or independent published-priority claim is made. Nielsen (2003), §2 Lemma 1, explicitly credits Cook for the integer product lemma; its all-singleton special case follows below even when denominators repeat. Classical Kellogg–Curtiss Egyptian-fraction work is relevant background, but its original statements have not been audited for this exact extension.

## Block lemma

Let α,β be positive integers with β>α. Let n_i≥2 and b_i≥1 be integers. Sort the blocks by the nondecreasing values of their actual slopes defined below, and stop at the first j for which

    ∏_{i≤j} σ_formal(n_i^{b_i})/n_i^{b_i} ≥ β/α.                (1)

Here σ_formal means the geometric sum S_b(x)=1+x+⋯+x^b; no primality or distinctness of n_i is needed. Put D=∏_{i≤j}(b_i+1). Then

    α∏_{i≤j} S_{b_i}(n_i) < (α+1)^D.                            (2)

For the proof let u=log S_b(x), f_b(u)=log(S_b(x)/x^b), and μ=∑h x^h/S_b(x). Since μ>0 and its derivative with respect to log x is the positive variance V of h, one has

    f_b'(u)=1−b/μ<0,   f_b''(u)=bV/μ³>0.                        (3)

For this list of heights, set D_i=∏_{h≤i}(b_h+1), D_0=1, z_i=(α+1)^{D_(i−1)}, and v_i=log S_{b_i}(z_i). The reference factors telescope:

    ∏_{i≤j} S_{b_i}(z_i)/z_i^{b_i}
      = [1−1/z_(j+1)]/[1−1/(α+1)]
      < (α+1)/α ≤ β/α.                                          (4)

Suppose all prefix sums Δ_h=∑_{i≤h}(u_i−v_i) are nonnegative. The actual slopes s_i=f'_{b_i}(u_i) are negative and nondecreasing, so Abel summation gives

    ∑s_i(u_i−v_i)=s_jΔ_j+∑_{i<j}(s_i−s_(i+1))Δ_i≤0.

Convexity yields f_i(u_i)−f_i(v_i)≤s_i(u_i−v_i), contradicting the actual crossing (1) and (4). Therefore some prefix h has Δ_h<0. Another telescoping identity gives α∏_{i≤h}S_{b_i}(z_i)+1=(α+1)^{D_h}; integrality then gives

    α∏_{i≤h}S_{b_i}(n_i)+1 ≤ (α+1)^{D_h}.                     (5)

If h=j, (5) proves (2). Otherwise the actual prefix is strictly below β/α by first crossing. Reset α'=α∏_{i≤h}S_{b_i}(n_i), β'=β∏_{i≤h}n_i^{b_i}. Then β'>α', the suffix retains nondecreasing actual slopes, and induction on the number of blocks gives α'∏_{i>h}S_i<(α'+1)^{D/D_h}≤(α+1)^D. This proves (2), including equality in (1).

For b_i=1, setting x_i=n_i+1 gives the Nielsen-type first-crossing product conclusion; the proof allows equal x_i. That weak-order extension follows from this argument, not from Nielsen's strictly increasing statement.

## Application at the physical excess

For odd strictly primitive abundant N=p^aM, order all prime-power blocks of M by their actual slopes. Saturated p with all M exceeds index 2, while the empty prefix is below. Select the first saturated-p crossing, with α=p and β=2(p−1). Equality at any prefix is impossible modulo p. Let R be the product of selected full blocks. The proper divisor p^(a−1)R|N/p is deficient, so the first-crossing identity implies p^(a−1)<σ(R). Applying (2), and using ∏selected(b_i+1)≤τ(M), gives

    p^a < pσ(R) < (p+1)^τ(M),
    a < τ(M) log_p(p+1) ≤ (log_3 4) τ(M).                      (6)

All ranks, exponent profiles, prime ordering and actual positive excesses are allowed. This removes the log k in the preceding elementary first-crossing bound. It implies neither existence nor nonexistence of an odd weird number. The director's independent p≥4k(k+1) strengthening in `nielsen-binary-first-crossing-terra.md` gives a≤τ(M)−1 in that additional regime.

## A frozen-divisor strengthening

Let F be any nontrivial unitary divisor of M and suppose

    pσ(F)+1 ≤ p^τ(F).                                            (7)

If saturated p with F already crosses 2, deficiency of p^(a−1)F gives p^a<pσ(F)<p^τ(F)≤p^τ(M). Otherwise freeze F and apply (2) to a first crossing among the remaining blocks with α=pσ(F), β=2(p−1)F. Strict primitive deletion gives p^a<α∏S_i<(α+1)^{τ(M)/τ(F)}≤p^τ(M). In both cases a≤τ(M)−1.

When p is not the smallest prime of N, choose a block r^b||M with r<p. Since r+1≤p−1 and σ(r^b)≤(r+1)^b≤(p−1)^b, condition (7) holds. Hence **every non-smallest input prime satisfies a+1≤τ(M)**. For a smallest p, condition (7) is still sufficient, but is not forced by this argument. For instance two singleton tail blocks r,s suffice when (r+1)(s+1)<p³. Widely spread tails can fail this sufficient condition; no uniform smallest-prime conclusion is claimed.

## Reference p: the p≥5 improvement

The director's second reference choice improves (6) to a≤τ(M)−1 for every p≥5, with no rank or height hypothesis. Use the same slope-sorted first crossing of 2(p−1)/p, but set z_i=p^{D_(i−1)} and c=log[p/(p−1)]. The reference block product satisfies

    ∏_{i≤h} S_{b_i}(z_i)=(p^{D_h}−1)/(p−1),
    ∏_{i≤h} I_formal(z_i^{b_i}) < p/(p−1).

Assume for contradiction p∏_{i≤h}S_i≥p^{D_h} for every prefix. Their logarithmic differences from the reference satisfy Δ_h>−c. Since the mean μ of the weights r^j is at least b/2 for r>1, the actual slopes obey −1≤s_1≤⋯<0. Abel summation therefore gives ∑s_i(u_i−v_i)<−c s_1≤c. The tangent inequality (3) gives actual log index less than 2c. For p≥5,

    [p/(p−1)]² ≤ 2(p−1)/p,

because p³≤2(p−1)³, contradicting the actual crossing. Thus some prefix has p∏S_i<p^{D_h}; integrality yields p∏S_i+1≤p^{D_h}. If it is the last prefix, primitive deletion gives p^a<p∏S_i<p^{D_h}. Otherwise freeze it and apply the block lemma to the suffix as above, obtaining p^a<(p∏S_i+1)^{τ(M)/D_h}≤p^{τ(M)}. Hence a≤τ(M)−1.

For p=3 this numerical comparison fails: (3/2)²>4/3. Thus the general bound a<(log_3 4)τ(M) remains the conclusion at 3; no a<τ(M) assertion is made there.

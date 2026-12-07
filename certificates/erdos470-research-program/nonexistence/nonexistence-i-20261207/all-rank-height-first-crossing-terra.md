# Marked height from the first saturated-prefix crossing

Nonexistence I independent audit, 7 December 2026. The director supplied the saturated-prefix method and the general marked-height inequality. The constants, first-step refinement and seed-uniform prime bound below are independently derived here. Dickson §§5–6 already used saturated prime powers to prove fixed-rank finiteness of odd primitive nondeficient numbers; Nielsen's 2003 Theorem 1 gives a stronger absolute-size bound for exact odd rational abundancy (see `literature/rational-shift-terminals.md`). These are substantive antecedents. The conditional marked-height formulation below concerns arbitrary actual positive excess; no claim of priority over the classical bounds is made.

## General primitive input

Let odd strictly primitive abundant N=p^a M, p∤M, k=ω(M)≥1. List M's blocks in increasing base order r_i^{b_i}. Write R_i=∏_{j≤i}r_j^{b_j}, U_i=σ(R_i), V_i=2R_i and

    L_i=(p−1)V_i−pU_i=t(V_i−U_i)−V_i with t=p.

L_0=p−2>0, L_i≠0 because L_i≡−V_i mod p, and L_k<0 because abundance of N and saturation of p imply pU_k>(p−1)V_k. Let j be the first negative index. The strict deficiency of the actual proper divisor p^(a−1)R_j, including the j=k case, gives

    p^(a−1) < U_j/|L_j| ≤ U_j.                                  (1)

Before j, at prefix i, let m=k−i. Saturating p and all remaining powers shows their combined factor must exceed 1+L_i/(pU_i). If x=r_(i+1)−1>m then the combined saturation is less than 1/(1−m/x); if x≤m the same final inequality is automatic. Thus

    r_(i+1)−1 < m(1+pU_i/L_i).                                 (2)

With C=(4k+2)/3, (2), L_i≥1 and pU_i≥3 give r_(i+1)+1<CpU_i. Since σ(r^b)≤(r+1)^b,

    Cp U_(i+1) < (CpU_i)^(b_(i+1)+1).                           (3)

Iterate from U_0=1 through j, then use (1), to obtain the director's theorem with a smaller constant:

    p^a < (Cp)^τ(M)/C.                                          (4)

All heights b_i and the actual excess are unrestricted. For singleton M, use its exact factors 1+1/r in place of their saturation; then r_(i+1)<m(1+pU_i/L_i), and C=(4k+1)/3 suffices in (4). These constants are not asserted optimal.

For singleton M the first step is substantially sharper: L_0=p−2 gives r_1<k(1+p/(p−2))≤4k, so U_1=r_1+1<4k+1. Hence

    p^a < [Cp(4k+1)]^(2^(k−1))/C, C=(4k+1)/3.                  (5)

For k≥2 and p>2k+2, (2) with singleton factors gives r_1<2k+1, hence U_1≤2k. For all subsequent steps at most k−1 blocks remain, so C'=(4k−3)/3 suffices. Put s=2^(k−1); then

    p^a < [C'p(2k)]^s/C'.                                       (6)

Consequently either a≤s or p<C'^(s−1)(2k)^s. The latter bound exceeds 2k+2 for every k≥2, so the dichotomy holds also when p≤2k+2. For k=2, a≥3 forces p<80/3, hence p≤23. For k=3, a≥5 forces p<34992. These are necessary bounds for this particular prime-power/singleton shape; the fixed-rank classical theory covers stronger aspects and no general odd-weird existence is claimed.

## Fixed seed and any fixed singleton count

The preceding separate construction problem has A=104σ(H), B=105H, d=B−A>0, A>157, a fresh prime t∤B and k≥1 fresh singletons, with

    A σ(t^a)∏(r_i+1)=B t^a∏r_i+157,  t≥y=floor(A/d)+2.

Put U_i=A∏_{h≤i}(r_h+1), V_i=B∏_{h≤i}r_h, L_i=(t−1)V_i−tU_i. The exact equation gives (V_k−U_k)t^a=U_kσ(t^(a−1))−157>0; since adding singleton factors increases U/V, every V_i>U_i. L_0>0, L_k<0, and L_i≠0 mod t. For positive L_i,

    r_(i+1)<(k−i)(1+tU_i/L_i),
    r_1<k(1+yA/(dy−B)),

where the first follows from finite t saturation and singleton factors, the second from monotonicity in t. For negative L_i, every i<k is strictly deficient at this construction target (the exact one-prime deletion formula has A>157), giving t^a<U_i/|L_i|; at i=k the equality gives t^a≤U_k+157(t−1).

This can be made entirely independent of t for fixed k. Define

    R=ceil(k(1+yA/(dy−B))), W_1=A(R+1), W_(i+1)=(2k+1)W_i²,
    T_0=ceil(2BW_k/A).

If t≥T_0, track the positive stages up to the first negative L_j. U_1<W_1; if U_i<W_i and L_i>0, then V_i<(B/A)U_i≤(B/A)W_k and t≥2V_i. Since V_i−U_i≥1, tU_i/L_i≤2U_i, giving U_(i+1)<(2k+1)U_i²<W_(i+1). At the supposed first negative, t≥2V_j similarly implies L_j=t(V_j−U_j)−V_j>0, a contradiction. Hence t<T_0 for every exponent a.

Finally set W'_1=W_1, W'_(i+1)=(2k+1)T_0(W'_i)². The director's unrestricted positive-stage bound gives U_k<W'_k as long as the first negative occurs at k. If it occurs at j<k, t^a<U_j<W'_j≤W'_k; in either case

    t^a < W'_k+157T_0.

For every i<k, strict deficiency of the actual prefix gives the positive integer δ_i=V_i t^a−U_iσ(t^a). Applying the same singleton-tail argument to this finite prefix yields r_(i+1)<(k−i)(1+U_iσ(t^a)/δ_i)≤k(1+U_iσ(t^a)). The established t^a bound then recursively bounds every remaining singleton, including those after the first negative L. Thus the repeated base, its height and every singleton base are effectively bounded at each fixed k, with wildly growing constants. This is a derived structural certificate, not a new finite search; the earlier general bounded-rank effective spectrum gap already implies finite size for this equation, and the director's current proof gives the finer marked-prefix mechanism.

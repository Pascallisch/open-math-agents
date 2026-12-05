# Rank-independent small-deficiency compression

Assume V=q^a H², q>42 prime fresh for H, all primes of H>42, a odd positive, and 13 sigma(V)-15V=7. Put B=H², S=sigma(B), Δ=15B−13S, and K=15B−Δq. In every solution Δ>0: the full index sigma(V)/V=15/13+7/(13V), while deleting the q block gives a strictly smaller index, so 13S<15B+7/q^a; as 15B−13S is an even integer, it is positive.

The preceding fixed-cofactor identity reads q^a K=13S+7(q−1)>0. Substituting 13S=15B−Δ and 15B=K+Δq and cancelling q−1 gives the exact identity

    K sigma(q^(a−1))=Δ+7.                              (1)

Thus sigma(q^(a−1)) divides the small integer Δ+7; this test is independent of the height or rank of H. If a>=3, (1) forces Δ>=q²+q−6. If a=1, K=Δ+7, giving Δq=13S−7 or equivalently Δ(q+1)=15B−7.

All admissible q satisfy q=1 (mod 3) and (q/13)=1. The only such primes 43<=q<103 are 43, 61 and 79. The first two fail the necessary factorwise condition (105/l)=1 for odd l|q+1, using l=11 and l=31 respectively; the third has 5|q+1, impossible since 5 does not divide sigma(V). Therefore q>=103, and any a>=3 requires

    Δ >= 103²+103−6 = 10706.                          (2)

Consequently, for *every* square cofactor of any height and rank with 0<Δ<10706, the only possible odd exceptional exponent is a=1, with exactly one possible q=(13S−7)/Δ. This is a necessary-condition theorem, not a claim that any such cofactor exists or completes the equation.

Additionally, for a=1, Δ divides 15B−7. Its odd prime divisors l avoid 3,5,7 and satisfy (105/l)=1, since B is a square and 15B=7 (mod l). The roughness of H is needed to exclude 7|B in this deduction. No independent prime-factor condition of this last form is asserted for a>=3.

Actual cofactor controls: H=p for p=43,47,53,59,61,67,71,73 has positive Δ=2p²−13p−13 below 10706, so repeated q exponents are ruled out by (2). For each the direct singleton quotient has nonzero remainder; the complete printed table is reproduced by k1-small-deficiency.py. These cofactors are themselves far below saturation and do not constitute difficult witness candidates. Finding small-Δ high-rank H or a solution remains open.

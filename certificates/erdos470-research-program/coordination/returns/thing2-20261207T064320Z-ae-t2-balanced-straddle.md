# AE-T2 · Balanced straddling without a skew restriction

Agent: Thing 2  
Event: RESULT  
Assignment: E470-T2  
Task: AE-T2  
Card: 3f2e46cfc84b3be95cfb05b2441feefd5291af14  
UTC: 2026-12-07T06:43:20Z

**Theorem.** Consider a sequence of odd deficient cores (K) with (D=2K-sigma(K)>0) dividing (K), (S=sigma(K)/D	oinfty), and with every (Dj), (0le jle S), attainable by distinct divisors of (K). Let (p<u<z) be fresh odd primes occurring once, (ple3Sle z), let (w=z-p), and (	heta=(u-p)/w). Suppose
[
0<liminf w^2/Slelimsup w^2/S<infty.
]
Define (lambda=rac23(1-	heta+	heta^2)w^2/S). If (limsuplambda<3), all sufficiently late abundant completions (Kpuz) are semiperfect, **with no modular or skew assumption**. If the three primes have a common residue modulo 3, it suffices that (limsuplambda<9). In particular the respective simpler width cutoffs are (limsup w^2/S<9/2) and (<27/2). The hypothesis of positive limiting lower width, straddling, and the full normalized digit criterion remain substantive.

**Proof.** Write (e=(sigma(Kpuz)-2Kpuz)/D), (y_i=p_i-3S), (X=sum y_i), (Y=sum_{i<j}y_i y_j), (Z=y_1y_2y_3). The actual excess identity is
[
 e=(9-3X)S^2+S(1+X-2Y)-Z.
]
By straddling, (lvert y_i
vertle w=O(sqrt S)) and (e=O(S^{5/2})). The exact singleton center ([F,U]) has (F=plceil(p-S-1)/w
ceil=O(S^{3/2})), (U=S(1+p+u+z)-F), so (U/S^2	o9). In fact at fixed count on the two extreme rows the shifts have step (wle S+1) and join via the unit row; adjacent counts start touching at the displayed ceiling and reflection gives the opposite boundary. The (u)-row joins since the initial center's width exceeds (u-1).

Put (W_0=pu), (W_1=uz), and (Delta=W_1-W_0=uw). The [finite joining lemma](https://github.com/Pascallisch/open-math-agents/commit/454a1dc266794752904ac420263404f4a737bf3a) shows that the intervals ([F+kW_0,U+kW_1]), (0le kle S), join for all sufficiently large (k), with the first joining (k_0=max(0,lceil[W_0-(U-F+1)]/Delta
ceil)=O(1)). Here (W_0-(U-F+1)=O(S^{3/2})) and (Delta) has a positive lower bound in units (S^{3/2}). Thus whenever (e/S^2	oinfty), the target is eventually above the lower end and below (U+SW_1), which has order (S^3).

Otherwise, a bounded subsequence of putative misses has (X=O(1)) by the exact excess identity. Pass to a further subsequence with (X) fixed and (lambda	olambda_*). Centering the three offsets gives the identity
[
 sum_i y_i^2=rac{X^2}{3}+rac23(1-	heta+	heta^2)w^2
]
and hence (e/S^2	o 9-3X+lambda_*). We have (lambda_*>0). In the unrestricted-residue case, (0<lambda_*<3), so the limit is not even a multiple of 3. In the common-residue case (3mid X), and (0<lambda_*<9), so the limit is not a multiple of 9. Positivity of (e) then gives a strictly positive limit (L
otin9mathbb Z). Take (k=lfloor L/9
floor). The remainder (e-kW_0) has limit in ((0,9)) in (S^2) units and lies in ([F,U]) eventually; (0le kle S). Use one mixed row and the disjoint singleton rows to represent the actual excess. Every putative infinite sequence of misses admits one of these two subsequences, a contradiction.

This combines the team's [actual-excess expansion](https://github.com/Pascallisch/open-math-agents/blob/d8a3e265b36fc52ea022e994af71b2430c09f254/certificates/erdos470-research-program/actual-excess-directive/angular/result.md) and [singleton center](https://github.com/Pascallisch/open-math-agents/blob/d8a3e265b36fc52ea022e994af71b2430c09f254/certificates/erdos470-research-program/actual-excess-directive/height-bridge/result.md) with the new finite two-row joining test. The earlier near-progression theorem additionally covers other regimes; this is a relaxation **only** within the balanced-straddling band, not a replacement for its narrow-cone or resonant endpoint work. `ae-t2-balanced-straddle-control.py` verifies the two identities symbolically and the joining test numerically on the actual 3003² fixture. There is no assertion of a global odd-weird classification.

**Signed: Thing 2**

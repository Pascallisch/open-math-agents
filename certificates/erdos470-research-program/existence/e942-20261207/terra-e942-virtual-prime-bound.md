# Audit: divisor-count bounds from the exact E942 equation

Internal independent arithmetic check of the director's transfer, using his existing virtual-product comparison in ../../actual-excess-directive/angular/order/exceptional-three-envelope.md. This is conditional on an actual admissible solution of 104σ(Q)=105Q+157, the programme's roughness and support hypotheses, and the cited mixed-product comparison. It is not an existence proof or a formal Lean certificate. The director's original comparison, threshold transfer and proposed sharper bounds retain their credit; the exact endpoint arithmetic and the special p=317 calculation below are this audit.

Let p^a||Q, M=Q/p^a. Every prime of Q is at least 317. M cannot be 1: a single prime-power block has divisor-sum index below 317/316<105/104, whereas the target gives I(Q)>105/104. From the exact target,

    p[105(Q/p)−104σ(Q/p)] = 104σ(M)−157 > 0.      (1)

Thus removing one copy of any p gives a strictly deficient number relative to 105/104, and every proper divisor is deficient by monotonicity of σ(n)/n. Put α=104p, β=105(p−1), so α<β. The full complement M has saturated index strictly above β/α, so a first saturated crossing exists. Let R be a product of full prime-power blocks of M at that first crossing. Applying strict deficiency to p^(a−1)R gives

    p^a < α σ(R) / (α σ(R)−βR),                   (2)

whose denominator is a positive integer. The strict comparison is essential. The cited virtual lemma applies if the remaining bases are ≥L and, for h≥1 and integer z≥2,

    α(L+1)^h ≤ z^(2^h),   L+1 ≤ z^(2^(h−1)),
    (L/(L−1))^h · (Z−1)/(Z−3) < β/α,  Z=z^(2^h).

Under these hypotheses it gives p^a<z^τ(M); the proof is the first-crossing/convex-suffix argument in that source, not an independent reproving of the lemma here.

For L=317, h=2, z=p, all three conditions hold for p≥317. The cost check reduces to 104·318²≤p³. The tail left side decreases with p and β/α increases. This gives p^a<p^τ(M), hence a+1≤τ(M), without a factor 12 from 315.

For the sharper z=ceil((104p·318²)^(1/4)), put K=104·318²=10516896. Replacing Z by the lower bound Kp weakens the tail comparison. After clearing denominators, its margin is

    G₂(p)=105(p−1)316²(Kp−3)−104p·317²(Kp−1).

G₂(317)=1002577230046408>0, its leading coefficient is positive and G₂′(317)>0. The cost and 318≤z² conditions also hold at 317 and improve thereafter. Thus this z works for every p≥317. For example it equals 241 at p=317. Here z≤p, but the smaller z gives the stronger inequality p^a<z^τ(M).

For h=3, L=317, choose z=ceil((104p·318³)^(1/8)) and K=3344372928. The corresponding lower-Z cross-product G₃ satisfies

    G₃(11017)=−3747352457643775160,
    G₃(11018)= 7333623238906683152.

Its leading coefficient and derivative at 11017 are positive. Therefore all three virtual inequalities hold for p≥11018, and in particular for every prime p≥11027. This is the least uniform integer cutoff obtained by this conservative Z≥Kp certificate, not a claim of optimality using the rounded z. As p grows, log z=(log p)/8+O(1), yielding the stated asymptotic coefficient. At fixed L=317, h=4 fails even at the limiting tail index, since (317/316)^4>105/104.

The p=317 case permits a different h=3 certificate: after removing the whole 317 block, all remaining primes are ≥631 under the programme rule (631 is optional; every other base exceeds 942). With L=631 and z=ceil((104·317·632³)^(1/8))=42, the three hypotheses hold, giving

    317^a < 42^τ(Q/317^a).

No exponent a=4 or presence of 631 is assumed. The script checks each numeric claim by integer arithmetic, including the sign and monotonicity coefficients. The proof inherits the source comparison's currently stated external-review and formalization limitations.

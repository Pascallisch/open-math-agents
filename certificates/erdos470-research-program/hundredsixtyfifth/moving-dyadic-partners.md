# Moving-kernel local constraints at excess 14

Work with 2σ(H)=3H+7, H odd, H=K U², K squarefree and the prescribed fixed bases 5,7,89,97 in H. As before 3∤Hσ(H), gcd(H,σ(H))=7. Every odd prime r|σ(H) other than 7 has (−21K/r)=1. Below q≠7 is an odd-exponent input, hence q≡1 mod3. These are necessary conditions.

## A checked two-odd-kernel special case

Let K=7q and c=v₇(H)≥3 odd. The nonsquare dyadic result gives H≡3 mod8, so q≡5 mod8. If q≠−1 mod7, the odd part M=(q+1)/2 is prime to 21, equals 1 mod3 and 3 mod4, and every prime factor splits for 3. Indeed q≡−1 at each such output and the equation then gives 21K/q=147, with squarefree character 3. But (3/M)=−1, a contradiction. Therefore q≡13 mod168 and q supplies the sole factor of 7, with v₇(q+1)=1. Each prime factor of (q+1)/14 splits for 3.

If 4 divides its odd exponent's successor a+1, W=(q²+1)/2 divides σ(H). It is 1 mod3 and 4, prime to 21q, and the splitting character for −3q must be positive on W. Reciprocity gives (−3q/W)=(W/3)(W/q)=(2/q)=−1. Hence a≡1 mod4. The 5-input collision excludes c≡3 mod4 since 7 has order 4 modulo 5, and c≠2 mod3 from 3∤σ(H). Thus c≥9 and c≡1 mod4. Now the exact 2-adic contributions from the two odd blocks are 3 and 1, so H≡51 mod64. If N=3H is weird, 13∤N since 1+13=14, and q≥181. If q were the only fresh base, full saturation gives I(H) ≤ 10938011/7299072 < 3/2, contradiction. In particular if c≥3 odd and there is just one exterior prime it must be odd-exponent (K=7 would give H≡7 mod8), so the one-exterior branch is closed at every height. Additional even exterior blocks are not excluded. Independent check by Team Nonexistence in [the moving kernel audit](e14-moving-kernel-audit.md).

## Checked seventh-layer companion

If q≡1 mod7 itself supplies 7, F=Φ₇(q)/7 is an odd divisor of σ(H). It is 1 mod3 and 7, is congruent to q mod4, and F≡1/7 modq. Reciprocity gives (−21q/F)=(−1/q); the true character is (−21K/F)=1. For q≡3 mod4 a partner in K/q must therefore have negative sign at F. A genuine local q=211,t=3889 control satisfies three partner requirements with the same prime t, so do not conclude that three conditions require three partners. That control is not an E14 solution.

## General dyadic rows and cycle products

Whenever 2^j|(a+1), j≥2, set W_j=(q^(2^(j−1))+1)/2. It is an odd divisor of σ(H), congruent to 1 mod3 and 4, with W_j≡1/2 modq. It is coprime to 7 because −1 is not a square modulo 7. Since gcd(H,σ(H))=7, W_j avoids every input prime. The factorwise split law and reciprocity then yield
\[
(K/q\,/\,W_j)=(W_j/7)(2/q).
\]
The sign (W_j/7) is +1 for q≡±1 mod7 and −1 otherwise, independently of j. If 7 lies in K, its contribution is exactly (W_j/7) because W_j≡1 mod4. It cancels, giving (K/(7q)\,/\,W_j)=(2/q) at each layer. For q≡3 or 5 mod8 this needs a negative odd-exponent partner other than both q and 7.

Think of the signs as sequences over j. Beyond the two-primary part of the order of q modulo a partner r, the odd component m of that order controls the period ord_m(2). If m>1, the sign (W_j/r) telescopes over a full squaring cycle to (2/r) raised to the cycle length, using W_j=(q^(2^j)−1)/(2(q^(2^(j−1))−1)) modulo r. If m=1 the tail sign is +1 instead. A fully covered odd common period thus permits only certain partner-sign products. Likewise if the common lengths reach inversion after L steps, the product over L observed rows includes the numerator-to-denominator sign (−1/r) from each active partner r, in addition to (2/r)^L. Thus (c·∏(2/r))^L=∏(−1/r), with c the required sign after pulling out the 7 contribution if present. Stable order-one partners contribute +1 and are omitted. If the first stable row is J, the actual dyadic depth need only reach J+L−1: the algebraic endpoint is used but need not itself be a row of σ(H). A full cycle has the analogous row count. Independent check and exact endpoint in [Team Nonexistence’s audit](e14-dyadic-cycle-audit.md). Distinct-partner claims are falsified by the [same-partner replay](e14-moving-control.py), not by the cycle identities. This is a conditional local test, not a uniform partner-bound argument.

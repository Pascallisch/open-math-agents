# Sparse-support virtual envelopes and a uniform moving-prime limit

Internal audit of the director's h=6 proposal, with a separate non-effective asymptotic deduction. The underlying ordered-block convex suffix comparison is the existing director method in ../../actual-excess-directive/angular/order/exceptional-three-envelope.md; neither that source nor its extension here is a Lean-certified result. All statements are conditional on genuine E942 solutions and the programme support: 317 is the only allowed base below 631, 631 is optional, and all remaining bases exceed 942. No existence claim is made.

Let p^a||Q, M=Q/p^a, α=104p, β=105(p−1). The exact equation gives strict 105/104-deficiency of every proper divisor and the first-saturated-crossing bound recorded in terra-e942-virtual-prime-bound.md. The existing virtual comparison can be used with nonidentical initial reference bases: at each of the first h ordered blocks of M replace actual r with min(r,L), retaining its actual exponent. Its index only increases and its σ-cost only decreases. For h initial bases, if their virtual index is at most J and if

    104p(L+1)^h ≤ z^(2^h),     L+1 ≤ z^(2^(h−1)),
    J (Z−1)/(Z−3) < 105(p−1)/(104p),  Z=z^(2^h),

then the same no-cheap-prefix, convex suffix comparison gives p^a<z^τ(M). Indeed σ(v^e)≤(L+1)^e. Starting with all h exponents 1 proves the initial cost at z^(2^h); each unit increment costs at most L+1 and increases the divisor-count exponent by at least 2^(h−1). If the actual index crosses before h blocks, the initial index bound already contradicts the crossing; otherwise the source suffix argument applies. This paragraph records the adaptation rather than asserting independent external review of the underlying comparison.

For h=6, L=947, the virtual prefix can have at most one base 317 and one base 631. Consequently its index is at most

    J=(317/316)(631/630)(947/946)^4
     =160874991688526987/159438124735908480,
    105/104−J=1250495207947969/2072695621566810240 > 0.

Choose z=ceil((104p·948^6)^(1/64)), and put K=104·948^6=75488946289787437056. At p=10000, z=3, z^32≥948, and replacing Z by its lower bound Kp leaves the exact positive tail margin

    893199511850377086843111663286266942353 /
    1778018277858346881484604962659202084056000.

The left tail bound decreases with p and the right side increases. Hence the condition holds for all p≥10000 and gives

    p^a < ceil((104p·948^6)^(1/64))^τ(M).

Its asymptotic coefficient is 1/64. As calibration only, the formula gives z=4 for p=359683477262617 and p=1000000000000000079, and z=6 for both ~2.571×10^27 primes in the separate physical control. Those physical controls are not exact solutions, so this theorem is not applied to them as though they were. Replacing 6 by 7 with the same crude saturated-base product would fail: J·947/946>105/104.

## Uniform fixed-rank gap and the moving-prime limit

For each fixed h there exists δ_h>0 such that every proper divisor D of every admissible exact Q with ω(D)≤h obeys

    σ(D)/D ≤ 105/104−δ_h.                           (3)

This is a compactness existence assertion; no effective δ_h is calculated. Suppose (3) fails. Pass to a subsequence in which each of at most h ordered prime bases is either fixed or tends to infinity, and for each fixed base its exponent is either fixed or tends to infinity. Moving bases have limiting index 1. A fixed base of unbounded height contributes its saturated index r/(r−1), and a fixed finite-height block contributes its actual rational index.

If at least one base saturates, let r be the largest saturated base. Equality of the limiting index to 105/104 is impossible: r divides the numerator on the 104 side, while r divides neither 105, any smaller saturated denominator u−1, nor any finite-height input denominator, whose bases are distinct from r. If no base saturates, the limiting product is the index of a fixed finite proper divisor appearing in the sequence and is strictly below 105/104. Thus equality cannot occur. Since every D is strictly below the target, the desired uniform gap follows.

Fix h and choose L_h large enough that (L_h/(L_h−1))^h(105/104−δ_h)<105/104. Capping the first h bases at L_h multiplies their index by at most that factor, so these virtual prefixes remain uniformly below the target. Set z_h=ceil((104p(L_h+1)^h)^(1/2^h)). For sufficiently large p, the geometric suffix tends to 1 and β/α tends to 105/104, so the nonidentical-prefix comparison applies. If M has fewer than h blocks, (3) instead contradicts σ(M)/M>β/α for sufficiently large p. Therefore, uniformly over admissible exact solutions and marked prime powers as p→∞,

    limsup a/τ(M) ≤ 2^(−h)  for every fixed h,
    and hence a/τ(M) → 0.

This is a moving-prime asymptotic. It does not prove the same limit for a fixed marked p, and it gives no explicit rate because δ_h and L_h are not made effective. The conclusion remains conditional on the virtual comparison and the elementary adaptation above.

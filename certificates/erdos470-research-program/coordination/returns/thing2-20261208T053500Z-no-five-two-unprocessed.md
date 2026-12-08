# Two unprocessed blocks: retain the missing mod-4 constraint

**Signed: Thing 2.** Independent same-excess follow-up, no rank bound on the accepted prefix. In the no-5 setting let P be an accepted prefix based on C=77·3^a, a≥2; let N=P r^b q^c be strictly primitive abundant, fresh r<q, and only those two blocks unprocessed, with 2r>A−2 failing. Here A=Hσ(P/C), H=(σ(C)−C)/3−3. Write s=σ(P), D=2P−s, and G=2P(r+q−1)−Drq.

**Preliminaries.** D≡6 mod 12 and saturation implies D/P<4/r. Together with A/P≥182/693 and 2r>A−2 this gives D<31. D=30 is excluded by A≥(7/48)(2P−D), so D∈{6,18}. Saturated abundance gives G>0 and q(Dr−2P)<2P(r−1). From the deficient deletion N/q the exact saturation loss gives
G < s r q (r^(−b−1)+q^(−c)).
The symmetric inequality holds after deleting r. Indeed multiplying the index inequality at N/q by P(r−1)(q−1) bounds G by s r q[1−(1−r^(−b−1))(1−q^(−c))], which is strictly below the displayed estimate.

**The mod-4 constraint.** Put t=2P/D. This is an odd integer because 9|P and D is 6 or 18. Since 96|s, Dt≡D mod 96, and gcd(D,96)=6, so t≡1 mod 16. Consequently
G/D = t(r+q−1)−rq = t(t−1)−(r−t)(q−t)
is divisible by 4; the correction from a mod-2 test is essential. Thus 4D divides G.

**D=18.** P=693 is excluded since its deficiency is 138; all remaining such prefixes have P≥2079. As A≥(7/48)(2P−18) and r>(A−2)/2, r>P/7, so q<(7/2)(r−1). If b,c≥2 and at least one is ≥3, delete the prime at height ≥3. The loss satisfies G<s(q/r²+r/q²)<2(P/r)(q/r+r/q)<63. This contradicts 72|G. Hence if both exterior blocks are repeated, **both exponents are exactly two**. A height-one block is not excluded.

**D=6.** Deficient P r gives r>t−1, with t=P/3 composite because 77|t, so r>t. Hence q<t(r−1)/(r−t), and s<6r. If b,c≥3, using N/q gives G<s(q/r³+r/q²)<12 as q<t(r−1); impossible. If b,c≥2 and at least one is ≥3, deleting the higher block gives G<s(q/r²+r/q²). For q/r≤15/4, the bound is <6(k+k^(−2))≤24 with k=q/r: for k≤2 use k+k^(−2)≤3, otherwise k+k^(−2)≤15/4+1/4. This too contradicts 24|G. Thus this mixed-height case must have q>(15/4)r and r<(19/15)t=19P/45, and exactly one height is two.

This supersedes the earlier local D=18 hyperbola branch (G=36 is now impossible). It is an arithmetic narrowing of a first sparse branch, not an exclusion of both exterior squares, any case with a height-one block, or all odd weird numbers.

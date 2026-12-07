# One moving non-Fermat output: parity and local escape barriers

7 December 2026. This continues the director's `one-moving-output.md`. Throughout N is odd abundant with 4|E=σ(N)−2N, and all repeated-block outputs have exactly one non-Fermat odd prime L in their combined support. A singleton output is unrestricted. The director's structural theorem gives one singleton q≡1 mod4, all other heights d−1 for odd primes d|L−1, and every repeated output

    Φ_d(r)=d^ε L^j,   j≥1, ε∈{0,1}.                           (1)

If ε=1 then d≠L is itself an output, so d must be a Fermat prime, and r≡1 mod d. This extra restriction is necessary; it does not follow that every eligible d is actually used. The prior proof, the square-repunit theorem of Ljunggren and Nagell's ternary repunit result retain their credited sources; see `literature/two-output-cyclotomic-source-audit.md`. The fixed-L finiteness theorem remains an input, not a uniform moving-L bound. Independent review is outstanding.

## L=11 is impossible without a rank bound

Here d=5 is the only possible repeated height label. For every odd r, Φ₅(r)≡1 mod4, so in (1) j is even. If ε=0, Ljunggren's theorem on square repunits gives only Φ₅(3)=11². If ε=1, the equation is Φ₅(r)=5·11^{2m}; reduction mod 8 gives r≡1 mod4, while the ramified factor 5 requires r≡1 mod5. Hence r≥41. Since

    Φ₅(41)=14076605 > 5·11⁶,

we have m≥4. For each m there is at most one base, because Φ₅ is strictly increasing. Also Φ₅(r)<(5/4)r⁴ for r≥5, so r>11^{m/2}. The total log-index of all ramified blocks is strictly less than

    Σ_{m≥4}1/(11^{m/2}−1)
       ≤ (121/120)·11^{-2}/(1−1/√11) < 1/80.

The singleton contributes at most 6/5; the only possible unramified block contributes 121/81. Thus

    I(N)<(6/5)(121/81)exp(1/80)
         <(6/5)(121/81)(80/79)<2,

contrary to abundance. Neither primitive abundance nor a rank or exponent cutoff is used.

## Varying L≡3 mod4

At any such L, if 3|N then 3 cannot be the 1-mod-4 singleton. Its repeated output is σ(3^{even})=L^j, since it is 1 mod 3. It is also 1 mod 4, so j is even. Ljunggren forces the just-excluded L=11. Therefore every remaining input with L≡3 mod4 is 3-free.

More generally, any repeated base r≡3 mod4 has Φ_d(r)≡1 mod4. If ε=0, j is even and Ljunggren again forces L=11. If ε=1, d is Fermat and d·L^j≡1 mod4. For d≡1 mod4, j is even and r≡1 mod d; this is not ruled out by the square-repunit theorem because the output is d times a square. For d≡3 mod4, Fermat forces d=3 and j is odd. Nagell's theorem excludes j>2 in r²+r+1=3L^j, so in this subcase j=1 and r≡7 mod12, with 3L=r²+r+1. At most one base can have that particular form for a given L, by monotonicity. For d=5, reduction modulo 8 rules out r≡3 mod4 even in that ramified branch; for larger Fermat labels d≡1 mod8 this argument no longer does so. The general d≡1 mod4 ramified branch remains open; in particular one cannot assert there is at most one repeated 3-mod-4 base in full generality.

There is a clean unlimited-height exclusion for a further predecessor class: if L≡3 mod4 and EVERY odd prime d|L−1 is 1 mod4 and non-Fermat, no repeated block is possible. Indeed ε=1 would introduce d as another non-Fermat output, while ε=0 forces even j for every odd r (Φ_d(r)≡1 mod4) and Ljunggren leaves only the Fermat-d exception d=5,L=11. Abundance cannot be supplied by the one singleton. Primes L=59,83,107 illustrate the class; no infinitude of such primes L is asserted.

More generally, with L≡3 mod4, all odd d|L−1 congruent to 1 mod4, and L≠11, every actual height label must be a Fermat d and every block is ramified with even j. Such labels may themselves grow; this does not solve the moving-L problem.

## A genuine moving-height local control

The prime block 3¹² has actual divisor sum Φ₁₃(3)=797161, which is prime. Taking the allowed 1-mod-4 singleton 5 gives the genuine odd integer N=3¹²·5 with E=−531444, divisible by 4, and exactly one non-Fermat prime in its repeated-block output. It is deficient, not an abundant counterexample; the director's inequality is comfortably met because 797161<7¹². This demonstrates that the local prime-power shape survives beyond d=3 and that the condition L<(4k+3)^(D−1) alone does not bound a moving height.

Infinitely many prime values Φ_d(3), or even an unbounded family of one-non-Fermat-output abundant inputs, are not established. Additional non-Fermat outputs in Φ_d(3) would invalidate the single-L hypothesis. For fixed L, the existing fixed-output theorem gives finiteness under primitivity; neither that theorem nor the inequality supplies a uniform bound as d and L vary.

## An explicit moving-height case with D=7: L=127

Here L−1=2·3²·7, so the only height labels are d=3 or 7. We can exclude L=127 at arbitrary rank without the Bugeaud–Mihăilescu 10⁶ lower bound on nonclassical repunits.

For d=3, the unramified equation Φ₃(r)=127^j has no prime-base solution: j≥2 is excluded by Nagell's ternary square/power theorem (its only integer-base exception is r=18, L=7), and j=1 fails its discriminant test. In the ramified equation Φ₃(r)=3·127^j, Nagell excludes j>2; the two remaining discriminants leave exactly r=19 at j=1. Thus at most the block 19² can occur at d=3.

For d=7, ramification is impossible because 7 is itself non-Fermat. If r≡3 mod4 then Φ₇(r)≡1 mod4, so j is even and Ljunggren gives no solution at d=7. Thus r≡1 mod4 and j is odd. The case j=1 is impossible since Φ₇(3)=1093>127. For j=3,5,…,17, the eight integers

    11, 56, 284, 1431, 7193, 36160, 181764, 913644

are respectively the unique floors n with Φ₇(n)<127^j<Φ₇(n+1). The [small exact checker](check-l127-small-outputs-terra.py) verifies those eight brackets and the d=3 discriminants; it is a fixed exponent test, not a rank sweep.

For j≥19 odd, Φ₇(r)<(3/2)r⁶ gives r−1>127^{j/6}/3. At most one r corresponds to each j. The combined log-index is strictly less than

    3·127^(−19/6)/(1−127^(−1/3)) < 2/127³ < 1/10,

using 127^{1/6}>2 and 127^{1/3}>4. Even with 19² and a singleton at their maximal indices,

    I(N)<(6/5)(381/361)exp(1/10)
         <(6/5)(381/361)(10/9)<2.

Thus L=127 is impossible for this class at unrestricted rank and heights. The director's D=3-only theorem does not by itself cover the allowed d=7 label. This specific closure does not give a bound on general moving L or growing d.

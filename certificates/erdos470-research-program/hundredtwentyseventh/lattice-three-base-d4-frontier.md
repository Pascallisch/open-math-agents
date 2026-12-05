# A low-excess repair for the d=4 three-base branch

Let M be an odd deficient G=3 lattice-complete precursor with normalized m=M/3 odd, d=4 and three fresh bases beginning at a failed soft fold p<q<r. Assume m>=11 and sigma(M) is even. Then p>=m-2 and ordered three-base saturation gives 4(p+2)<6m, so p<3m/2-2<2m-4=S, where S=sigma(M)/3. The compressed full old row contains Y0=[0,m-4] union [m,2m-4]. If the normalized actual excess e=E/3 is positive and e<p, all values in Y0 are represented using unscaled M divisors, all proper in the completion. The only possible holes are m-3,m-2,m-1; e is even because G is odd and sigma(M) is even, so a missing e must be m-3 or m-1.

If in addition proper-M sums contain [F,s(M)-F] with F<=m-11, both remaining low values are represented: the independent fresh divisor p can be used once, and E-p=3e-p belongs to [F,3m-12-F]. The lower bound uses e>=m-3 and p<3m/2-2; the upper uses e<=m-1 and p>=m-2. Therefore no missing actual excess satisfies e<p.

In the earlier certified family descended from M0=5*3^a with its fixed original radius F, any nontrivial first fresh/grouped block has multiplier at least 7, while F<M0/3. Hence the resulting normalized m is at least seven times the starting normalized m; in the nonvacuous initial-fold range it is much larger than F and satisfies F<=m-11. Thus the repair applies there. It does not handle e>=p, prove the inherited center outside this certified family, or constitute a full d=4 three-base exclusion.

## General seam-repair row and repeated final base

Let M be G-lattice complete with proper center [F,G(m-d)-F], and let fresh r satisfy
G(d-1)+F <= r <= G(m-d+1)-F.
The full old-M lattice row covers [0,m-d] and [m,2m-d] in compressed units. For every seam index x between them, Gx-r lies in the proper center, so an independent r coin repairs it. Apply this in each p^i q^j row for X=Mp^a q^b. The repair of a seam point uses r times that row weight and only proper-M divisors; thus even in the top p^a q^b row it never uses the full Xr coin. If p<=S+1 and q<=S sigma(p^a)+1, where S=2m-d, these complete lattice rows fold to cover every multiple of G through sigma(X) using proper divisors of Xr.

If X is deficient and Xr^b is abundant, take the first nondeficient crossing. A perfect crossing is already semiperfect; otherwise E_c=r E_(c-1)+sigma(X) lies in (0,sigma(X)]. The Xr divisor packets are all proper in Xr^c, so they represent E_c, and every higher extension is semiperfect. The last r exponent need not be 1.

For the d=4 three-base first-failure branch, p<3m/2-2. Using the maximal first saturated factor p=m-2 and r>=q+2, abundance forces (m-4)q²-2(m-2)²q-m(m-3)<0. At q=2m+1+8/(m-4) the polynomial is (m-2)²>0, so q is below that value. For m>=13, the p,q folding inequalities hold with wide margin. Thus every such completion with r in the repair band and deficient X is semiperfect for arbitrary final r exponent. Outside the band, or without a deficient/semiperfect earlier X, this lemma alone gives no conclusion.

## Reordering the middle prime

Under the same d=4, three-fresh-base hypotheses, suppose m>=17 and the proper center has F<=m-10. Designate the middle prime q as repair coin and put X=Mp^a r^c. Every two-fresh-base subproduct is strictly deficient even at saturation, so X is deficient for all a,c. The established bound q<2m+1+8/(m-4) and oddness give q<=2m+1; freshness and p>=m-2 give q>=m+2. Hence
9+F <= q <= 3m-9-F,
so q lies in the G=3 seam-repair band.

The p-fold condition p<=S+1 follows from the earlier saturation bound, S=2m-4. For r, the largest possible two-base saturation gives
r < m(m-3)(m+1)/(m-8) <= (2m-4)(m-1)+1 <= S sigma(p^a)+1.
The middle inequality clears to m^3-20m²+56m-40, equal to 45+243t+31t²+t³ for t=m-17>=0. Thus the p and r full rows fold, and the independent q repair coin works in every row. At the first nondeficient q-power crossing, the preceding argument makes that crossing and every higher extension semiperfect, for arbitrary positive exponents.

After a nontrivial certified fold from 5*3^a, the inherited fixed radius satisfies F<=m-10 with wide margin. Therefore this reordering closes the d=4 three-fresh-base first-failure branch within that certified subclass. It does not assert the required center for arbitrary lattice-complete precursors.

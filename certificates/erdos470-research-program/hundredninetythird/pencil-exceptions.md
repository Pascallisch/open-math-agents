# What remains without the favorable mod-3 data

This is a separate characteristic-zero control for a fixed affine relation. It does not assume that the complement is divisible by 3 or that the signed deficit is prime to 3. It only controls the reduced pencil, and it yields the same effective height method when the complementary square class is fixed. [All-slope theorem with favorable data](affine-pairs-all-slopes.md)

Keep \(L,F,P\) in the same normalization, where \(F\) has degree \(n=624\), \(P\) has degree below \(n\), and \(\gcd(P,F)=1\) because \(LP-FQ=D\ne0\). For fixed nonzero deficit \(\Delta\), write \(W_J=\Delta P+JF\). For any nonzero \(J\) its degree is \(n\). If its squarefree parity kernel (product of distinct irreducible factors having odd multiplicity) has degree at most two, then
\[
\deg\gcd(W_J,W_J')\ge (n-2)/2=311.
\]
Indeed the degree left after retaining only factors of odd multiplicity is a sum of \(2\lfloor m/2\rfloor\) per root, which is at most twice the total multiplicities counted in the derivative gcd.

At any root \(\alpha\) of \(W_J\), \(F(\alpha)\ne0\). A root of multiplicity \(u\) gives a zero of multiplicity \(u-1\) in \(P'F-PF'\), by differentiating \(W_J/F\) in characteristic zero. Two different indices have disjoint root sets, since their difference is a multiple of \(F\) and \(\gcd(P,F)=1\). The nonzero critical polynomial \(P'F-PF'\) has degree at most \(2n-2=1246\). Thus at most \(\lfloor1246/311\rfloor=4\) **nonzero indices**, even over \(\mathbb C\), can have a parity kernel of degree at most two. For every other index the standard squarefree height argument applies. These exceptional indices can be determined for given forms by computing the critical values and testing multiplicities. Index zero is a separate lower-degree pencil member. In the favorable mod-3 data case the principal theorem handles all indices, including zero.

Raw rank/height cutoffs would not distinguish these exceptional indices. The result identifies the precise residual obligation if the condition \(3\mid U\) or \(3\nmid\Delta\) is dropped. One cannot simply exclude such degeneracies for abstract coprime pencils: \(F=X^{624}-1\), \(L=X^{624}\), \(P=1\) have \(LP-F=1\) and the pencil \(8P+8F=8X^{624}\) has constant parity kernel. This control is not a cyclotomic-affine counterexample.

Team Nonexistence identified the characteristic-zero critical-value approach and the abstract control. The director strengthened the finite list bound to four by counting multiplicities instead of critical values.

# A modular obstruction to bounded startup at strict first abundance

Write \(I(x)=\sigma(x)/x\), \(s(x)=\sigma(x)-x\), and \(E(x)=\sigma(x)-2x\). A center of a core \(C\) is a nonempty interval \([g_C,s(C)-g_C]\) of sums of distinct proper divisors. We show that the failure of the previous fixed-core residue criterion can hold for **actual exact interval coverage**, simultaneously for all later cores using only boundedly many new bases. We also give a separate obstruction to sparse exact certificates, irrespective of how the divisor coins are selected.

## A first crossing in one residue class

Fix any deficient odd \(H>1\) and any integer \(M>\sigma(H)+1\). Enumerate the primes \(p_i\equiv1\pmod M\) beyond a freely chosen starting point. Take that point beyond the prime factors of \(H\), so far out that
\[
  1+1/p_i<c:=\min_{r\mid H,\ r\ \mathrm{prime}} I(H)/I(H/r),
  \qquad I(H)(1+1/p_1)<2.
\]
Here \(c>1\) because \(I\) strictly increases under proper divisibility. The reciprocal sum in the reduced residue class is divergent, by the prime number theorem in arithmetic progressions and partial summation. Thus there is a first prefix \(N=H\prod_{i=1}^n p_i\) with \(I(N)\ge2\). It has \(n\ge2\), whence \(4\mid\sigma(N)\) and \(2N\equiv2\pmod4\); so \(N\) is abundant. Deleting any exterior prime leaves index no larger than for \(N/p_n\), which is deficient. The first-crossing estimate \(I(N)<2(1+1/p_n)<2c\) proves deficiency after deleting any old prime as well. Every proper divisor of \(N\) is therefore deficient. This argument works with any prescribed lower bound for \(n\) and \(p_1\), since any fixed number of arbitrarily large primes contributes a product arbitrarily close to \(1\). By the same prime number theorem, successive primes in this class have ratio tending to \(1\), so we may also require all exterior successive ratios to be less than \(2\).

## All bounded later cores at once

Fix a nonnegative integer \(k\) and choose \(M>2^k\sigma(H)+1\). For **every** divisor core \(C=h\prod_{i\in J}p_i\) with \(h\mid H\) and \(t=|J|\le k\), any proper divisor \(d\) of \(C\) satisfies \(d\equiv d_{\rm old}\pmod M\), with \(d_{\rm old}\mid h\) its old part. The sum of these old parts, counted once for each proper divisor, is
\[
 L(C)=2^t\sigma(h)-h<M-1.
\]
This is because each old divisor occurs once per exterior subset before the full divisor is deleted. Thus all proper-divisor sums of \(C\) reduce to residues in \([0,L(C)]\), and an actual consecutive interval of them has at most \(L(C)+1\) integer points. Every center must satisfy
\[
 g_C\ge \frac{s(C)-L(C)}2.
\]
For a composite \(C\) containing a fresh prime, \(s(C)\ge p_1\), and \(L(C)\le 2^k\sigma(H)\) uniformly. For any \(\epsilon>0\), by starting far enough out we require \(g_C/s(C)>1/2-\epsilon\) simultaneously for every such bounded later core. Neither changing the selected exterior primes nor allowing arbitrarily many attempts at finding a small-rank later core guarantees a wide center.

## The selected rows themselves can be narrow

If the original center on \(H\) has span \(B=s(H)-2g\), choose also \(M>(R+1)B+1\) for the row budget \(R\ge1\). In one unscaled and at most \(R\) selected scaled rows, normalized coefficients \(x_i\in[0,B]\) are multiplied by exterior divisors \(m_i\equiv1\pmod M\). With a fixed additional offset \(F\), the residues are confined to an arc of \((R+1)B+1\) points, bounding the actual interval length by that same number. Even if the chosen rows vary within this budget, the arc stays the same when \(F\) is fixed and the rows are normalized. In the two-row startup \(z+px+\sum_{i\in J'}p_i\) with \(|J'|=j\) fixed, the residues lie in the translated arc \(j+[0,2B]\) even when \(J'\) varies. These exclude a long genuine interval of those seeds, not just the numerical sufficient criterion for one.

## Even exact excess representations cannot be uniformly sparse

Fix any desired number \(T\) of proper divisors and choose the same modulus to be \(M=2^m>(T+2)H\), retaining the previous size conditions if desired. Delay the start so that the first crossing uses \(n\ge m\). Then \(\sigma(N)=\sigma(H)\prod(1+p_i)\equiv0\pmod M\) while \(N\equiv H\pmod M\). Hence
\[
 E(N)\equiv -2H\equiv M-2H\pmod M.
\]
For any exact excess representation \(E(N)=\sum_{d\in S}d\) with \(S\) a subset of the proper divisors, the nonnegative integer \(\sum_{d\in S}d_{\rm old}\) is congruent to \(M-2H\), and is at least \(M-2H\). Each old part is at most \(H\), so \(|S|\ge\lceil(M-2H)/H\rceil>T\). There is **no absolute cardinality bound** on a putative certificate proving semiperfection by representing the excess for every strict first crossing, even over this one fixed core and with successive ratios below \(2\). No assertion is made that these particular crossings have excess representations.

The distinction is important: modulo \(M\) the target is always hit by the sum of all proper divisors except \(H\), since \(\sigma(N)-N-H\equiv\sigma(N)-2N\pmod M\). This residue obstruction is to bounded methods, not to semiperfection itself. Variable cardinalities and an unbounded number of rows, multipliers involving old factors, target-specific recursion, and coverage by a structured lattice with later residue repair are not ruled out. The paper's construction neither produces an odd weird number nor negates Pascal's original direct-overlap conjecture in full generality.

Proof by Codex director; the first-abundance specialist independently audited the later-core, first-crossing and bounded-row arguments. See the [separate audit](later-core-audit.md) and the [previous sufficient-criterion obstruction](../twohundredthirty/fixed-core-seed-obstruction.md).

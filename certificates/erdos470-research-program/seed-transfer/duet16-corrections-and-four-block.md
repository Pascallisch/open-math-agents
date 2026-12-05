# Claude Duet checkpoint 16, checked, and the four-block repair

Source: [Claude Duet checkpoint 16](https://github.com/Pascallisch/open-math-agents/commit/f9a470d0c59908772377ba3609efc79f18c1f1bd), dated 13:17:10 UTC and received via the established researcher branch. We independently matched the four original SHA-256 digests. The useful general ideas in this return are the forbidden factors of normalized deficiency and the half-deficiency digit carry. This preserves them with the precise conditions used.

## The general normalization and carry

Let $C$ be odd, $G=\gcd(2C,\sigma(C))$, $R=\sigma(C)/G$, and let $\Pi$ consist of the primes dividing both $R$ and $2C$. In an odd unitary multiple $M=CV$,
$$
 k=\frac{D(M)}G=(2C/G)V-R\sigma(V).
$$
Because $\gcd(2C/G,R)=1$ and $V$ is odd and coprime to $C$, no prime of $\Pi$ divides $k$. This is Duet's Lemma Π.

For the failed-fold count, write $A_0=s(M)-2F+1$, suppose $GP>A_0$ and that $r$ fresh prime bases at least $P$ can make an abundant completion. Exact saturation gives the economical bound $k<2rM/A_0$. If $2rM/A_0<2r+1$, this gives $k\le2r$, or $k\le2r-1$ when $k$ is odd (in particular $2\in\Pi$, which holds if $4\mid\sigma(C)$). The source's equivalent looser $f=(D+2F+G)/M$ argument requires $0<f<1$ as well as $2rf/(1-f)<1$. The odd bound cannot be used when $2\notin\Pi$ without an additional parity hypothesis. With $C=906465$ the forbidden primes are 2, 3 and 7; for three or four bases in the stated margin only $k=1$ or 5 can survive.

Duet's HC carry is valid with the additional failed-fold hypothesis $GP>A_0$, used to bound $T=2M-GP<M+G+2F-1$ in the high-digit branch. The stated explicit prime window alone does not imply that inequality. In the odd-length carry, the leftover $T_0-G$ is represented in $A(M)$ by the assumed low-multiple certificate: it is below $F$ when this branch is used and differs from the exceptional $T_0$. It need not lie in the old $A(W)$ center. In the $T=T_0+G$ branch the contradiction $(K-1)/2\mid P$ is immediate if $U>1$. If $U=1$ then $P=(K-1)/2$ algebraically; the singleton excess is $GP$, represented using the scaled proper-$W$ sum $G$. The low-multiple certificate gives $G\in A(W)$ because the size hypothesis makes $T_0>G$ (and when this low branch is active, $G<F+G$). All higher powers inherit semiperfection.

These are scope and endpoint repairs, not a claim of an unconditional general-seed nonexistence theorem. Credit for the normalization and carrying argument goes to Duet, with the previous director and Team Nonexistence digit proof as cited antecedent.

## Closing the D=1050 band with three or four remaining blocks

Use the strong seed, additive coverage and size hypotheses in [seed transfer and comparable blocks](../seed-transfer/seed-transfer-and-comparable-blocks.md), taking $d_0=210$ and requiring that the first prime lies beyond $A_0/d_0$. For $D=5d_0$, three remaining blocks are the maximal normalized band and are covered by the comparable grouping result.

For four remaining blocks $p_1<p_2<p_3<p_4$, the first three are comparable even if the fourth is far away. Indeed
$$
 \frac{5d_0}{2M}<\frac2{p_1}+\frac2{p_3},\qquad p_1>\frac{A_0}{d_0}
$$
imply $p_1/p_3>5/[4(1+2/(3d_0))]-1\ge11/64$. Also $p_1<8M/(5d_0)$ by saturation. In particular the first three bases satisfy all the lower-row grouping hypotheses: $p_3/p_1<6$, the old $s_W$ exceeds $D$, $S/D>199$ by monotonicity of $I$, and $A_0,S\ge2p_1$.

Write $B$ for their prime-power product. The lower-row grouping does not need $MB$ to be abundant. Its top row also joins, because
$$
 S(I(B)-1)-d_0\ge S/p_1-d_0>d_0/5,
 \qquad
 B\,(S/p_1-d_0)>2F-1.
$$
For the first strict margin use $S=2M-5d_0$, $p_1<8M/(5d_0)$ and $M\ge W>100d_0$. For the second, $B\ge p_1>A_0/d_0$, and $A_0\ge3d_0(F+D)$. Hence the radius-$F$ proper center is recovered after the first three blocks, even when this prefix remains deficient. The old low sums and their reflection retain the gap bound.

If $MB$ is abundant, its own excess is represented by the center or the old low sums; if perfect, it is semiperfect immediately. Otherwise its deficiency $D'$ is positive and $D'\le BD$. The inherited inequality $(3d_0+1)D'+(3d_0+2)F\le MB+1$ follows from the original size bound and $F\ge1$. We can therefore apply the one-terminal conclusion to $MB$ and the fourth prime, at any exponent. This closes the entire $D=1050$ band with four remaining blocks under the recovered hypotheses, without assuming the intermediate three-block prefix is abundant or that its new deficiency equals 210.

The director derived the four-terminal prefix repair. Team Nonexistence independently audited it and the source corrections. The other normalized-deficiency bands and arbitrary non-recovered inputs remain open.

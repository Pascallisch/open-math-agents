# Bridging separated divisor rows by circular coverage

Let \(N=HV\), \(H>1\), \(\gcd(H,V)=1\), and suppose the proper-divisor subset sums of \(H\) contain the full integer interval \([g,g+B]\). Select mutually distinct divisors \(u,w_1,\ldots,w_s>1\) of \(V\). The unscaled proper-\(H\) row and the \(u,w_i\) scaled rows are disjoint lists of proper divisors of \(N\). An additional represented sum \(F\) can be used whenever its coins avoid these rows. The findings are about this choice of rows and center, not all of the divisor sums of \(N\).

The first-abundance specialist derived the [exact target recursion and three-row floor test](target-multirow-induction.md), without a hypothesis on prime separations. The following supplies a sufficient condition for an entire interval within those exact feasible targets. It can work when the first scaled row is larger than the length of the center and consecutive selected multipliers are far apart.

## Circular coverage criterion

Choose integers \(0\le k_i\le B\), set \(L=\sum_i w_i k_i\), and form the residues

\[
\mathcal R=\big\{\sum_i w_i y_i\bmod u:0\le y_i\le k_i\big\}.
\]

Require that the maximum circular gap between successive distinct residues of \(\mathcal R\) modulo \(u\) (including the wrap-around gap) be at most \(B+1\). Write \(M=(u+1)B-L+1\) and assume \(M>0\). Then the normalized rows cover \([L,(u+1)B]\). For every \(G\) in that interval the differences \(G-\sum_i w_i y_i\) all belong to \([0,(u+1)B]\). If \(B<u\), circular coverage gives a choice for which this difference has remainder at most \(B\) modulo \(u\); it therefore has the form \(ux+z\) with \(x,z\) integers in \([0,B]\). If \(B\ge u\), every integer in \([0,(u+1)B]\) has that form, by adjoining the overlapping length-\(B+1\) intervals \(ux+[0,B]\).

More generally each translated window, indexed by \(0\le a_i\le B-k_i\), covers

\[
\big[L+\textstyle\sum_i w_i a_i,\ (u+1)B+\textstyle\sum_i w_i a_i\big].
\]

This just changes each selected coefficient window to \([a_i,a_i+k_i]\), using the same residue coverage after translation. One can now adjoin any remaining shift dimension with \(w_i\le M\), updating \(M\) to \(M+w_i(B-k_i)\) each time. Indeed its consecutive translates start \(w_i\) apart and so overlap or touch. It is enough for every dimension with \(k_i<B\) to pass at its turn. On including them all, the covered normalized interval becomes

\[
\big[L,\ (1+u+\textstyle\sum_i w_i)B-L\big].
\]

For just three rows \(1,u,v\) and budget \(k\), all these conditions reduce to a circular gap bound for \(\{0,v,\ldots,kv\}\bmod u\) and, if \(k<B\), \((u+1)B-vk+1\ge v\). The conclusion becomes \([vk,(1+u+v)B-vk]\). To recover the actual proper-divisor sums add \(F+(1+u+\sum_i w_i)g\). In an abundant \(N\), if the exact excess \(E=\sigma(N)-2N\) lands in the shifted interval, it is represented, and the complementary proper-divisor subset sums to \(N\).

## An explicit rational-grid test

In the three-row case, let \(m\in[1,B+1]\), \(A\in\mathbb Z\), \(\gcd(A,m)=1\), and \(\Delta=|mv-Au|\). Set \(k=m-1\). The circular gap is at most \(u/m+\Delta\). Indeed the residues of \(jAu/m\) for \(0\le j<m\) give an equally spaced circular grid. The corresponding residue of \(jv\) differs before reduction by \(j(mv-Au)/m\), so all the displacements have the same sign and magnitude at most \(\Delta\). Any arc longer than \(u/m+\Delta\) contains a grid point at least \(\Delta\) from its forward end in that direction, and the moved point remains in the arc. Thus \(u/m+\Delta\le B+1\) certifies the residue bound directly. This is a sufficient test, not a necessary condition. For example \(u=101,v=251,B=55\) pass with \(m=2,A=5\), even though \(u\) and \(v-u\) both exceed \(B+1\).

The multirow condition is not just a repetition of the three-row one. With \(B=6,\ u=17,\ w_1=19,\ w_2=43,\ k_1=k_2=1\), the residues \(0,2,9,11\bmod17\) have maximum gap 7 and the initial interval \([62,108]\) has length 47. It joins both shift dimensions and yields \([62,418]\). No pair among the scaled multipliers \(17,19,43\) passes this three-row criterion at \(B=6\), as the finite replay checks by exhausting each possible single budget \(0\le k\le6\). This is a control on the normalized sums alone.

## Verified first-crossing control with widely separated rows

For \(N=13{,}626{,}795=105\cdot13\cdot67\cdot149\), the excess is \(164{,}010\). In the prime directions \(3,5,7,13,67,149\) the predecessor deficiencies are \(2{,}230{,}130, 881{,}118, 466{,}170, 138{,}030, 3{,}570, 126\), respectively, so this is a strictly primitive abundant odd integer. The excess is not the sum of two distinct proper divisors.

Take \(H=105\), \(g=18\), \(B=51\) with full center \([18,69]\), \(u=67\), \(v=149\), and \(k=1\). Both \(u=67\) and \(v-u=82\) exceed 52. The residues \(0,15\bmod67\) have maximum circular gap 52, exactly at the permitted endpoint. The gap theorem covers normalized \([149,10918]\). The proper divisor \(F=15\cdot67\cdot149=149745\) lies outside all three selected rows. Here \(E-F-217g=10359\), so the theorem gives the excess. An explicit instance is

\[
164010=149745+67\cdot59+149\cdot69+31
\]

with \(59=3+21+35\), \(69=1+5+7+21+35\), \(31=3+7+21\) in the respective disjoint proper-\(105\) rows. This number is semiperfect, not a witness. The specialist's separate \(N=15015\) control is in the companion note.

The [specialist's independent audit](cyclic-gap-audit.md) supplied another odd first crossing with no auxiliary coin at all: \(N=108465176643285=1155\cdot439\cdot3221\cdot66413\), \(E=807510\), \(H=1155\), \(g=3\), \(B=1143\), \(u=3221\), \(v=66413\), \(k=4\). The maximum gap of the five residues is 765, and the excess lies in the shifted interval with \(F=0\). Directly \(807510=3221\cdot168+66413\cdot4+730\), with all three coefficients in the \(H\) center. The [literal checks](check-cyclic.py) verify the examples and all predicted intervals for bounded small two- and three-scale row parameters independently of the proof.

The first-abundance specialist gave the exact target recursion, the floor/ceiling criterion and the \(15015\) control, and audited the circular-gap argument. The director derived the circular covering, shifted windows, rational grid and \(13626795\) example. The remaining universal obstacle is selecting a center, rows, and disjoint \(F\) for every relevant first crossing. These criteria do not force such a selection; failure of a particular selection does not certify weirdness.

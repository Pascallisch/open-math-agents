# A finite test for the middle of all proper-divisor sums

Let \(P\) be a fixed finite set of at least two primes, \(M=\{\prod_{p\in P}p^{j_p}:j_p\ge0\}\), \(J=\prod_{p\in P}p/(p-1)\), \(H=\prod p^{a_p}\), and \(s(H)=\sigma(H)-H\). Write \(Y^*(H)\) for its sums of distinct proper divisors, including zero.

**Theorem.** A constant \(g=g(P)\) exists for which \([g,s(H)-g]\cap\mathbb Z\subseteq Y^*(H)\) whenever every \(a_p\) is sufficiently large if and only if
\[
        T(p)=J-\sum_{\substack{m\in M\\m\le p}}1/m>1/p
             \qquad(p\in P).
\]
These are finite rational tests. In the positive case the exact missing integers in \([0,s(H)]\) are eventually \(F\cup(s(H)-F)\), where \(F\) is the finite set of nonnegative integers missing from the unrestricted distinct subset sums of \(M\). Both the fringe and the exponent threshold can depend on \(P\).

Birch supplies the one infinite additive input. For coprime integer bases \(u,v>1\), the distinct subset sums of \(u^iv^j\), \(i,j\ge0\), contain every sufficiently large integer. Bergelson and Simmons, Corollary 1.12, even permit a strip with consecutive \(v\)-exponents from zero to \(4u-5\) and unbounded \(u\)-exponent. Here Birch is applied to \(u=p_0^2,v=q_0\). The deduction for finite rectangles and their topmost divisor is below. [Birch, *Note on a problem of Erdős*, pp. 370–373](https://doi.org/10.1017/S0305004100034150) · [Bergelson and Simmons, p. 105](https://people.math.osu.edu/bergelson.1/BS_CompleteSets.pdf#page=5)

## Necessity and reduction to primes

For \(1<d\in M\) the proper divisor \(H/d\) eventually occurs. The sum of all divisors strictly smaller than it is \(H\sum_{d<t\mid H}1/t\). If \(T(d)=\sum_{t\in M,t>d}1/t<1/d\), there is an open gap of length at least \(H(1/d-T(d))\) immediately below \(H/d\). If \(T(d)=1/d\), the length still tends to infinity. Indeed \(p^{a_p+1}>d\) is an omitted denominator, so the length is at least \(H/p^{a_p+1}\), which tends to infinity because another prime has increasing exponent. The gap is away from either endpoint of \([0,s(H)]\) for all sufficiently large exponents. Its lower endpoint grows as it contains, for example, \(H/t\) for a fixed \(t>d\) in \(M\). The difference \(s(H)-H/d\) includes \(H/t'\) for any fixed \(t'>1\) different from \(d\).

If the strict tests hold at primes, take \(p\mid d\) and scale every \(t>p\) by \(d/p\). This injects its denominator tail into that above \(d\), proving \(T(d)\ge(p/d)T(p)>1/d\). Thus the finite tests capture every top-side obstruction.

## Sufficiency

For a full divisor \(x\mid H\), let \(S(x)\) be the sum of all divisors strictly below \(x\). We will use this only for \(x<H\). There are constants \(B,\epsilon>0\), depending only on \(P\), such that \(S(x)\ge(1+\epsilon)x\) for every \(B<x<H\) once all exponents are large enough.

To see this, choose an integer \(K\) large enough that for every ordered pair of distinct primes \(p,q\in P\) and every \(1\le j\le2p\), we have \(j\le K\) and \(\lfloor\log_p(q^j)\rfloor+1\le K\). Put \(B=\prod_{p\in P}p^K\) and assume \(a_p\ge2K\). When \(x>B\) and \(H/x>B\), the sets of coordinates with exponent at least \(K\) in \(x\) and in \(H/x\) are each nonempty. Their union is all of \(P\). There are therefore distinct coordinates \(p,q\) with \(p^K\mid x\) and \(q^K\mid H/x\). For \(1\le j\le2p\), the divisors
\[
       xq^j/p^{\lfloor\log_p(q^j)\rfloor+1}
\]
are distinct, strictly below \(x\), and greater than \(x/p\). This gives \(S(x)>2x\). If \(1<d=H/x\le B\), choose finitely many \(t>d\) in \(M\) with reciprocal sum greater than \((1+\epsilon)/d\). One positive \(\epsilon\le1\) works for all these finitely many \(d\), and all chosen \(t\) eventually divide \(H\). The divisors \(H/t<x\) give the required inequality.

A disjoint supply of small integers converts this excess of preceding weight into an interval. Fix distinct \(p_0,q_0\in P\). Reserve the stripe \(p_0(p_0^2)^i q_0^j\), with \(i,j\ge0\). For \(x>W=p_0q_0^{2p_0^2}\), each of the \(2p_0^2\) columns \(0\le j<2p_0^2\) supplies a largest reserved term strictly below \(x\), of size at least \(x/p_0^2\). Hence their sum is at least \(2x\) in the unrestricted stripe.

In the disjoint stripe \((p_0^2)^i q_0^j\), Birch gives a finite set \(D\) whose sums contain an integer interval \([b,b+W]\). Select representations of its finitely many members and take the union of their summands. Write \(S_D=\sum_{d\in D}d\). All members of \(D\) eventually divide \(H\) properly. Remove them from the proper divisor list. Every remaining coin \(x>\max(B,S_D/\epsilon)\) has preceding weight at least \(x\) after the deletion. At the finitely many other values \(x>W\), the reserved column predecessors eventually fit inside \(H\) and also give preceding weight at least \(x\). For \(x\le W\), a preceding weight of zero already gives \(x\) minus preceding weight at most \(W\).

The remaining subset sums have maximum adjacent spacing at most \(W\). Indeed, starting with artificial interval \([0,W]\), each successive coin \(x\) is at most the preceding weight plus \(W\). The interval and its translate meet, and induction gives the whole interval through the total remaining weight plus \(W\). Adding the actual interval from \(D\) gives \([b,b+s(H)-S_D+W]\). A fixed \(g\ge\max(b,S_D-b-W)\) supplies the desired middle. Enlarge \(g\) past the conductor of \(M\). Below \(g\) the terms of \(M\) that could enter a representation eventually all divide \(H\) properly. Reflection in \(s(H)\) gives the exact upper fringe.

All choices in this proof admit terminating searches. For example enumerate a seed interval and its finite witnesses in increasing bounds, and enumerate denominator tails until their strict rational inequalities hold. No common exponent threshold over varying \(P\) is asserted.

## A sufficient condition in terms of the abundancy index

Write \(p_2\) for the second smallest prime of \(P\). If \(J>2-1/p_2\), the tests hold. For \(p\in P\) choose one of the two smallest primes \(q\ne p\). Above \(p\) the multiples \(pt\), \(1<t\in M\), already contribute \((J-1)/p\). The least power \(q^j>p\) is at most \(pq\). It is distinct from all those multiples, so \(pT(p)\ge J-1+1/q\ge J-1+1/p_2>1\). In particular every support with \(J\ge2\) passes.

Proof by the literature scout. The cited Birch and Bergelson–Simmons results concern unrestricted sums. The finite centered interval follows from the argument above.

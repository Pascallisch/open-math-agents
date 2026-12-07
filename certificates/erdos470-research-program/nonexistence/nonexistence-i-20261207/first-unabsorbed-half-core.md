# The first unabsorbed prime cannot exceed the actual normalized half-core

Use the odd, strictly primitive, complete normalized core \(N=Kpuz\) and mixed-residue sublinear span of the [first-unabsorbed theorem](first-unabsorbed.md). Thus \(D=2K-\sigma(K)\mid K\), \(A=K/D=(S+1)/2\), \(45\mid D\), \(m=3^{v_3(D)}5^{v_5(D)}\ge100000\), \(p,u,z\sim3S\), \(w=z-p=o(S)\), and the missed physical excess would satisfy \(S<e=E/D\le(8/5+o(1))S\). Process the other primes of \(D\) in increasing order, inserting their whole deficiency powers as long as their base is at most \(4P/25\) at the current denominator \(P\), starting at \(m\). If the process stops, let \(q\) be the first unabsorbed prime. Then every sufficiently late miss satisfies
\[
                           q\le A=(S+1)/2 .
\]
This applies with unbounded multiplicative span among core primes and any tail rank. The earlier upper bound of square-root order in \(U=\sigma(N)/E\asymp S^3\) used only primitivity and the tail spread. The new bound uses the particular core block that supplies a large prime to the true divisor sum. Monotone pure chains are specified here so that the raw numerator intervals for all their prefixes are available.

## Supplying the first missing prime physically

At the last \(P\) a missed input has the labeled common orientation and \(2P\le w\), by the preceding chain proof. Its coefficient bank for the final two-row transfer satisfies \(c_0L/P<0.331,\ c_0 R/P>0.48878\), with \(c_0=3\) or \(5\). If \(q\)-free divisors of \(AP\) have subset sums representing all residues modulo \(q\) with amounts at most \(C_0\), then
\[
                         C_0/(Pq)\le 1/100
\]
suffices for a one-step extension at this fresh \(q\), once \(q\to\infty\). Indeed the available interval at \(Pq\) is \([qL+C_0,qR]\) from the low digit and the previous top digit. The reserved \(Pq/9\) when \(c_0=5\) stays disjoint by its top \(q\)-valuation and the previously reserved \(P/9\). The lower margin from the old center \(9/(20c_0)\) is still greater than \((0.45-0.331)/5-0.01>1/200\); the upper margin is greater than \((0.48878-0.45)/5>1/200\). The earlier congruence rounding and actual shift then work unchanged. This proves the homogeneous orientation modulo \(Pq\) at a miss, and forces \(2Pq\le w\). Thus when \(q>A\) and \(w=o(S)\), any of the residue suppliers below is already a contradiction.

Every prime \(s\ge q\) dividing the divisor sum of a full physical block \(r^h\parallel K\) with \(r\mid P\) furnishes such a supplier. At \(r=3,5\), the full physical 3,5-part has size at least \(6(q+2)\) eventually. For \(r=3\), multiply \(3^h>(2/3)q\) by at least \(5^2\); for \(r=5\), multiply \(5^h>(4/5)q\) by at least \(3^2\). The earlier smooth seed then supplies \(C_0\le19q\).

For \(r\ge7\) let \(P_0\) be the denominator just before \(r\) entered. Its wider interval \([l,u]\) in sums of actual divisors of \(P_0\) has integer width \(W=u-l>4P_0/25\ge r\), \(u<0.489P_0\), and \(P\ge rP_0\). Since all of the deficiency height of \(r\) entered, \(P_0 r^h\mid AP\). Set \(V_i=1+r+\cdots+r^i\). The distinct \(r\)-levels supply every integer in \([lV_i,uV_i]\): the \(i+1\) independent digits in \([0,W]\), after subtracting \(l\) in each level, cover \([0,WV_i]\) since \(W\ge r-1\). Take the least \(i\) with \(WV_i\ge q-1\); it exists by \(q\le s\le V_h\). At \(i=0\), \(C_0=u\) suffices and \(C_0/(Pq)\le1/q\). At \(i>0\), \(WV_i=rWV_{i-1}+W<(r+1)q\). Hence we may take
\[
 C_0=uV_i<(0.489/0.16)(r+1)q<4rq,\qquad C_0/(Pq)<4/P_0 .
\]
These literal numerator divisors are \(q\)-free, and \(P_0\ge m\). This proves the claim independently of the height and of the size of \(s\). The factor \(r\) arising from passing the target interval is paid for by the actual absorbed prime in \(P\).

## The remaining factor of A

Assume for contradiction that \(q>A\) along a sequence of late misses. All of \(A\) then lies below \(q\). Write \(H=AP\), \(R=K/H\). Its reduced abundancy denominator \(B=R/\gcd(R,\sigma(R))\) satisfies \(1<B\le\sigma(H)<Aw=o(q^2)\), is \(q\)-rough and hence is a prime at least \(q\). Also \(q^4\ge U\) eventually, since \(U\asymp S^3\) at the actual \(E\). Every tail height is exactly two by strict primitivity. Every tail base is \(1\bmod3\), since a prime \(2\bmod3\) would lose its entire square in the denominator; and no tail square supplies 5. These are the earlier exact index and deletion conclusions.

Some physical prime block \(r^h\parallel H\) supplies \(B\) to \(\sigma(H)\). The previous section excludes \(r\mid P\). Thus \(r^h\parallel A\), with \(h\) even because \(K\) is square. Since
\[
                   A<q\le B\le\sigma(r^h)<(3/2)r^h ,
\]
the positive integer cofactor \(A/r^h\) equals one. Also \(B=\sigma(r^h)\), because this sum is \(<2B\). Now \(A=r^h\), \(r\notin P\), and \(P\) is itself a square. The full tail rank \(t\) satisfies \(t\le v_3(DS)=v_3(P)\le\log_3 P\): \(r\ne3\) and \(h\) even give \(S=2r^h-1\equiv1\bmod3\), while every tail block supplies exactly one 3. Further \(5\nmid S\) because \(r^{h}\bmod5\) is \(1\) or \(4\). The equation \(\sigma(K)=DS=PRS\), the prime \(\sigma(r^h)=B>5\), and the absence of a tail 5 give
\[
            v_5(\sigma(P))=v_5(P)\ge2,\qquad
            25\mid d(P),\quad d(P)=2P-\sigma(P)>0 .
\]

Take the wider interval \([l,u]\) now at \(P\) itself, with \(W>0.16P\), \(u<0.489P\). If \(r/P\to0\), then \(W\ge r\). The same least-\(i\) construction inside \(Pr^h\mid AP\) supplies \(C_0/(Pq)\le\max(1/q,4r/P)\to0\), contradicting the miss. It remains to treat a subsequence with \(r/P\) bounded below by a positive constant. If \(r\) stays bounded, fix \(r,P\) on a subsequence. Then \(h\to\infty\), \(I(R)\to1\) because \(q\to\infty\) and \(t\le\log_3P\). Since \(I(K)=2-1/A\), this would imply \(r\sigma(P)=2P(r-1)\), contrary to the odd prime \(r\nmid P\).

We may now assume \(r\to\infty,\ P=O(r)\). Since \(q>A=r^h\ge r^2\), \(t=O(\log r)\) gives \(I(R)=1+O(\log r/r^2)\). Uniformly in the even \(h\ge2\), \(I(r^h)=1+1/r+O(r^{-2})\). Consequently
\[
 \frac{\sigma(P)}P=\frac{2-1/A}{I(r^h)I(R)}
    =2-2/r+O(\log r/r^2),\qquad
 \frac rP=\frac{2+o(1)}{d(P)}\le\frac{2+o(1)}{25}.
\]
So \(W\ge r\) again. Use only levels through \(r^{h-1}\). They give a full interval whose width is at least \(r V_{h-1}=V_h-1=B-1\ge q-1\). Its upper endpoint satisfies
\[
 \frac{u V_{h-1}}{Pq} < \frac{0.489}{r-1},
\]
because \(q>r^h\). This is a physical one-step residue supplier with vanishing cost, the final contradiction.

The proof uses strict primitivity, an odd square core, the forced factor 5 in the actual divisor sum, the complete normalized digit row, and the specific first-prime ordering. Its large-\(q\) shift alone need not exist with only the old bare denominator. At exact square carrier \(A=17^4,\ D=(9\cdot5^6)17^2 q^2,\ q=\sigma(17^6)=25646167\), the new low digits are available physically even though \(q>4P/25,\ P=(9\cdot5^6)17^2\). The carrier checks divisor membership and congruence only; its prescribed \(D\) is not asserted to equal its deficiency. The known square tail \((3\cdot13\cdot61)^2\) has prime reduced denominator 61, so a purely abstract prohibition on such tails would be false. A remaining prime \(q\le A\) can be part of \(A\), or have a different physical supplier. This result does not settle those cases.

Nonexistence I derived this supplier comparison. The two-row transfer and original chain are due to Nonexistence II, the mixed actual-excess and homogeneous prime-power input to the director, and the preceding wider prefix and reduced-tail constraints to Nonexistence I. [Small exact supplier and valuation controls](check-half-core-cap.py) · [Output](check-half-core-cap.out)

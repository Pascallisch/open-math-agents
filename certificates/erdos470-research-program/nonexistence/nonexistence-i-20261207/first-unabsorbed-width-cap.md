# A width-dependent power bound for the first unabsorbed prime

Under the [same strictly primitive mixed-sublinear hypotheses](first-unabsorbed-half-core.md), write \(A=(S+1)/2\), \(w=z-p\). Uniformly over core rank and the spacing of its primes, at a miss
\[
                        q\ll \sqrt{A(w+\sqrt A)\log(2S)} .
\]
In particular at \(w=O(\sqrt S)\) the first unabsorbed deficiency prime is \(O(S^{3/4}\sqrt{\log S})\). The separate [five-row and actual-excess proof](first-unabsorbed-sublinear.md) gives \(q=o(S)\) even at larger sublinear widths where this quantitative bound can exceed \(S\).

Suppose to the contrary that \(q/\sqrt{A(w+\sqrt A)\log(2S)}\to\infty\). Then \(q^2>Aw,\ q^4>\sigma(N)/E\asymp S^3,\ q/P\to\infty\), where \(2P\le w\). The strict deletion and tail index identities give the same square tail \(R\), all its prime bases \(1\bmod3\), and prime reduced denominator \(B\ge q\). Its rank is \(t\le v_3(DS)=O(\log S)\) and \(I(R)-1=O(\log(2S)/q)\). Write \(L=\log(2S)\).

If the \(q\)-rough part of \(A\) equals \(B\), then \(a=A/B\le A/q\), \(H=aP\), and as before
\[
                 B\,d(H)=B(I(R)-1)\sigma(H)+P\ll B\,aP L/q+P .
\]
Since \(q\gg P\) and \(d(H)\ge1\), this gives \(q^2\ll AP L\), a contradiction.

Otherwise the \(q\)-rough part of \(A\) equals one and \(B\mid\sigma(AP)\). The [whole physical supplier transfer](first-unabsorbed-half-core.md) excludes any donor with base in \(P\), since \(2Pq>w\) under our hypothesis. Thus \(A=a r^h\) with \(r\nmid aP,\ h\ge2\) even, and \(q\le B\le\sigma(r^h)<(3/2)r^h\). Put \(H_0=aP\), an odd square. The exact equation is
\[
 I(H_0)=(2-1/A)\frac{1-1/r}{(1-r^{-(h+1)}) I(R)}
        =2(1-1/r)+O(L/q).
\]
All constants here are absolute; \(q<(3/2)r^h\le(3/2)A\). Since \(r\nmid2H_0\), the integer \(r d(H_0)-2H_0\) is nonzero, implying
\[
      P\gg \frac{q}{a r L},\qquad
 \frac P{\sqrt a}\gg \frac{q^2}{A^{3/2}L}\ \longrightarrow\infty .
\]
For the second comparison, \(a^{3/2}r=a^{3/2-1/h}A^{1/h}\ll A^{3/2}/q^{3/2-1/h}\le O(A^{3/2}/q)\).

This last growth is sufficient to build the wider physical interval at \(H_0\). As in the [macroscopic donor proof](first-unabsorbed-macroscopic.md), start with its full 3,5-part and append whole \(H_0\)-heights on the pure chain of \(P\). All other prime bases of \(a\) have even height in the square \(H_0\) and are absent from \(P\), so every one is at most \(\sqrt a=o(P)\). They all fit the growing cutoff after the original chain ends, with arbitrary number and heights. This gives an interval \([l,u]\) of physical subset sums of \(H_0\) with width \(W>0.16H_0,\ u<0.489H_0\).

If \(r/P\le1/1000\), then \(W\ge r\) and the least-level argument at \(H_0 r^h\) supplies all \(q\) residues for normalized cost at most \(\max(0.489a/q,4r/P)<1/100\) eventually, because \(a/q\ll A/q^2=o(1)\). This forces \(2Pq\le w\), impossible. On the other branch \(P\le1000r\). The preceding nonzero-integer bound gives
\[
                  q\ll a r^2 L\ll A q^{2/h-1} L .
\]
For \(h\ge4\) this implies \(q\ll(AL)^{2/3}\), already too small. Thus \(h=2\). Now \(r\le\sqrt A\), \(rL/q=o(1)\), and the exact expansion gives \(r d(H_0)/H_0=2+o(1)\). All blocks outside \(H_0\) in \(K\) are squares of primes, so \(5^{v_5(P)}\mid d(H_0)\), as in the preceding proof.

If \(v_3(K)=2\), then \(v_5(P)\ge6\) and \(W>r\). Levels 0 and 1 supply all \(q\) residues because \(W(1+r)\ge r(1+r)\ge q-1\). Their normalized cost is \(u(1+r)/(Pq)\ll a r/q\ll A/q^{3/2}=o(1)\), using \(r^2\ge(2/3)q\). If \(v_3(K)\ge4\), instead build the full proper fringe at \(H_0\): the pure chain fits as before and every remaining \(a\)-prime is at most \(\sqrt a=o(P)\). Since \(d(H_0)\ge5,\ r/H_0\le0.4+o(1)\) and \(d(H_0)/H_0=(2+o(1))/r=o(1)\), the full \(r^2\) folds. The resulting \(q\)-free fringe at \(H_0r^2\mid AP\) has proper mass much larger than \(q\). This supplies the same physical contradiction and completes the proof.

The improvement uses the square-height bound on the additional prime bases of \(a\), together with the nonzero saturation integer at the *same* exact core. The existing formal donor and deficit controls apply. No explicit value for the absolute implied constant is claimed. [Exact donor controls](check-half-core-cap.py)

# A necessary inequality for every odd abundant number

4 December 2026. Let \(N\) be odd with \(E=\sigma(N)-2N>0\). Let \(G\) be its cubefree part (exponents reduced modulo 3), and \(s\) the squarefree part of \(2\sigma(N)\) (exponents reduced modulo 2). Then
\[
 \boxed{E\,G^2 s^3>20\,000\,000}.
\]
This is an application of the complete Bennett–Ghadermarzi integral Mordell tables and a new exact multiplicative check. It applies whether \(N\) is semiperfect or weird. The positive control \(N=7875,\ E=474,\ G=63,\ s=3\) gives \(E G^2 s^3/2=25\,397\,631\), outside the tested curve-parameter range.

Write \(N=G u^3\) and \(2\sigma(N)=s v^2\) with \(u,v>0\). Then
\[
 X=sG u,\qquad Y=s^2Gv/2,\qquad
 Y^2-X^3=E\,G^2s^3/2=:k .
\]
The integer \(Y\) is positive because \(s v^2\) is even: either \(s\) or \(v\) is even. In particular \(k\) is integral even if \(E\) is odd. In a putative counterexample \(1\le k\le10^7\). Bennett and Ghadermarzi classified all integral points on every curve \(Y^2=X^3+k\) in this range. Their own site supplies ten PDFs for the positive sign. [Published completeness theorem](https://doi.org/10.1112/S1461157015000182) · [Authors' complete data and sign convention](https://personal.math.ubc.ca/~bennett/BeGa-data.html)

For each positive tabulated point, the integer \(h=\gcd(X,2k)\) is known. The proper \(s,G\) must satisfy \(sG\mid h\), since \(sG\mid X\) and \(s^3G^2\mid 2k\). Enumerate each prime valuation of \(h\) with \(v_p(s)\in\{0,1\}\), \(v_p(G)\in\{0,1,2\}\), \(v_2(G)=0\), and \(v_p(s)+v_p(G)\le v_p(h)\). Retain \(s^3G^2\mid2k\) and odd \(u=X/(sG)\). Evaluate \(\sigma(G u^3)\) by adding prime exponents, with no coprimality assumption between \(G\) and \(u\). An exact hit requires \((\sigma(G u^3)-2G u^3)s^3G^2=2k\). No such assignment exists.

The [replay](mordell-output.py) checks all 1,336,138 nonempty curve rows and all 3,433,314 signed points. For every row it checks the advertised point count, distinctness, the sign partners, the exact curve equation, and that no listed row text went unparsed. Of 921,888 odd assignments, 19,660 have a positive recomputed excess; none equal their required positive excess. Of the 2,113 assignments giving \(N\ge10^{21}\), 55 have positive recomputed excess. The classification itself is independent of any earlier height-only weird-number search. The [receipt](mordell-output.txt) includes the SHA-256 of each author-provided PDF. A replay uses Python, SymPy and pdftotext. Pass a cache filename prefix to the script to reuse or download the tables. The original integral-point classification is prior work.

At excess two \(s=\operatorname{sf}(N+1)\), so \(\operatorname{cf}_3(N)^2\operatorname{sf}(N+1)^3>10^7\). A true cube \(N\) then requires \(\operatorname{sf}(N+1)>215\). At odd excess \(N\) is automatically a square, but the same normalized formula still applies.

# Only 15 and 1155 have signed deficiency six in the squarefree 3-divisible family

**Theorem.** Let \(K\) be odd and squarefree with \(3\mid K\) and with \(\sigma(K)\) supported on \(\{2,3\}\). If \(2K-\sigma(K)=6\), then \(K=15\) or \(1155\). Both actually have deficiency six. There is no bound on input rank or height in this classification.

Combined with the existing [late first-failure theorem](../twohundredth/sole-three-nine-large-primes.md) and [signed shift exclusions](../twohundredfirst/excess-six-closed-by-41.md), it strengthens the sole-3 conclusion: an odd weird \(N\) whose only odd divisor-sum prime is \(3\) would satisfy
\[
 N>5.8\cdot10^{335}\quad\text{and}\quad \omega(N)\ge23.
\]
If 5 divides \(N\), then \(N>10^{391}\) with at least 18 distinct primes above \(5000\). If 5 is absent, at least 14 distinct primes exceed \(5000\) and at least 24 divide \(N\) in total. These are bounds in this output-support family alone.

## Proof of the signed-six classification

The [five-free impossibility](../twohundredfirst/excess-six-closed-by-41.md) already shows that \(5\mid K\). To recall the large-\(K\) reason, at \(K>150\) the exact input index \(I(K)>49/25\) forces 7 and 17 if 5 is missing. For \(U=K/3\), the deficiency-six equation gives \(U-1=2^\alpha3^\beta\); modulo 7, where it is \(-1\), the exponent \(\beta\) must be odd, but modulo 17, where it is also \(-1\), \(\beta\) is even. At \(K\le150\) an exact trial calculation of all the admissible squarefree \(3\)-multiples gives only 15.

So assume \(K>150\), \(5\mid U\). Reducing \(U-1=2^\alpha3^\beta\) modulo 5 gives \(\alpha+3\beta\equiv2\bmod4\). The two exponents have the same parity. In the even case \(U=1+W^2\), so every odd prime of \(U\) is \(1\bmod4\); the certified index bound for that palette plus input 3 is below \(1.74\), impossible.

In the odd case \(U=1+6W^2\). For every prime \(p\mid U\), the quadratic character \((-6/p)\) equals \(1\). Thus \(p\bmod24\) belongs to \(\{1,5,7,11\}\). This palette, allowing the distinguished input 3, has index below \(1.88\) if 7 is omitted and below \(49/25\) if 11 is omitted. Therefore \(1155=3\cdot5\cdot7\cdot11\) divides \(K\). Since \(\sigma(1155)=2304\), an extra prime \(p<384\) would make \(1155p\) abundant, impossible inside a deficient \(K\). When every extra prime exceeds 384 the certified index bound drops below \(999/500\); deficiency six then forces \(K<3000\). An extension of \(1155\) by even one prime larger than 384 exceeds this, leaving \(K=1155\).

The comparisons are exact, using a finite exponent rectangle for \(p+1=2^a3^b\), base-2 Fermat screening, and an exact rejection of multiples of 23 other than 23. The latter removes the composite \(2047=23\cdot89\), which matters at two thresholds. The geometric complement over all shifts supplies an unrestricted tail upper bound. [Certificate](signed-six-classification.py) · [Independent reconstruction](../literature/signed6-sole3-independent.py) · [Separate short series proof](../nonexistence/sole-three-deficiency-six-closed.md)

## Consequences at the first failed fold

The previous center proof applies to every sole-3 candidate and its whole starter part at primes up to 5000. No excess-six odd weird subcore remains. At the first failed fold let \(K\) be the preceding deficient prefix and \(q\) the failed prime. At least seven exterior primes are already in \(K\), by the prior no-early-failure tests. We have \(q>499K/(500\Delta)\); the maximum spacing \(\Delta\) is 2 when 5 is in the starter, and at most 3 otherwise. The first-failure core is far larger than 1155, so \(\delta(K)=6\) is now excluded. Deficiency 30 was already excluded beyond 51. Because \(\delta(K)\equiv6,30\bmod36\), necessarily \(\delta(K)\ge42\). Final abundance implies
\[
 \sum_{p\text{ in suffix starting at }q}\frac qp
 >\frac{\delta(K)q}{2K}
 >\begin{cases}
 10479/1000,&5\mid K,\\
 3493/500,&5\nmid K.
 \end{cases}
\]
Each term is at most one. So at least 11 or 7 suffix primes, respectively, are required on top of the seven preceding exterior primes.

The exact small-mask catalogue gives at least five small primes and \(H\ge55335\) with 5, and at least ten small primes and \(H\ge169184762814837\) without 5. Write \(V_7=6143\cdot6911\cdot8191\cdot8747\cdot13121\cdot15551\cdot23327\), the product of the seven smallest allowable exterior primes. The respective predecessor floors are \(K_5=55335 V_7\) and \(K_{\neg5}=169184762814837 V_7\). Taking respectively 11 or 7 suffix primes each at least \(q\) gives the exact size comparisons
\[
 N>K_5(499K_5/1000)^{11}>10^{391},\qquad
 N>K_{\neg5}(499K_{\neg5}/1500)^7>5.8\cdot10^{335}.
\]
The certificate verifies the finite mask minima and both strict numerical bounds. The conditional cluster restriction for the case of exactly seven suffix primes remains as in the prior proof. This does not eliminate arbitrary later failures.

Director proof and exact tail integration, independently rebuilt by Literature and Nonexistence. Existence independently obtained the exact \(1155\)-extension equation \(385T-384\sigma(T)=1\) and checked the two-exterior case, including a separate allowed mathematical control \(815634435\) outside sole-output-3. First Abundance obtained a different conditional two-row bridge, not needed for the signed-six classification. Exact final Erdős 470(i) remains open.

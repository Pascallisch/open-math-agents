# An exact power obstruction from output primes missing all repeated blocks

Let \(r,q_1,\ldots,q_k\) be distinct odd primes, \(k\ge1\), with
\[
 R=rQ,\qquad Q=\prod_i q_i^{b_i},\qquad K=\sigma(R),\qquad
 tR-sK=c,
\]
where \(b_i\) are positive even integers and \(t,s,c\) are integers. Write \(L_i=b_i+1\) and \(G=\gcd_i b_i\). For a prime \(\ell\) satisfying
\[
 \gcd(\ell-1,L_i)=1\quad\text{for each }i
\]
put
\[
 V_\ell=\sum_i v_\ell(L_i),\qquad
 w_\ell=\max(0,v_\ell(K)-V_\ell).
\]
Then
\[
 \ell^{w_\ell}\mid r+1,\qquad
 -t\,\Big(\prod_i q_i^{b_i/G}\Big)^G\equiv c\pmod{\ell^{w_\ell}}.
\]
In particular, if \(c=1\), then \(-t\) is a \(G\)-th power of a unit modulo every \(\ell^{w_\ell}\). More generally if \(\ell\nmid tc\), then \(-c/t\) is a \(G\)-th power of a unit modulo \(\ell^{w_\ell}\). The test is an exact condition on the output of an integer equation. It applies at unrestricted repeated-block rank and heights; it does not assert that a singleton or the indicated order conditions must arise in a general candidate.

**Proof.** A base divisible by \(\ell\) produces an Euler factor congruent to 1 there. For odd \(\ell\) and \(q_i\not\equiv0,1\bmod\ell\), the order of \(q_i\bmod\ell\) cannot divide \(L_i\) under the coprimality hypothesis. Its Euler factor again has zero valuation. For \(q_i\equiv1\bmod\ell\), LTE gives \(v_\ell(\sigma(q_i^{b_i}))=v_\ell(L_i)\). At 2 the output of an even-height odd prime power is odd, so the same upper bound holds with \(V_2=0\). Hence the repeated blocks together supply at most \(V_\ell\), and the residual power in \(K\) must divide the singleton output \(r+1\). Reducing \(tR-sK=c\) modulo that power gives the assertion. When \(c=1\) it implies \(t\) and \(Q\) are units and \(-t\equiv Q^{-1}\). The product of the eligible moduli is also allowed by CRT.

Equivalently, when \(c=1\) the cap on \(v_\ell(K)\) is \(V_\ell+h_\ell\), where \(h_\ell\) is the largest local precision at which \(-t\) admits a unit \(G\)-th root (infinity is allowed). This translates an order constraint on the repeated blocks into a valuation or prime-support constraint on \(K\), without factoring the bases.

## A shared cubic order and the rank-13 residual pair

If \(b_i=3^{j_i}-1\) with \(j_i\ge1\), every odd \(\ell\equiv2\bmod3\) has \(V_\ell=0\). In the normalized equation with \(c=1\), no such prime \(\ell\) with \(-t\) a quadratic nonresidue modulo \(\ell\) may divide \(K\). The prime 3 has \(V_3=\sum_i j_i\); if \(-t\) is not a square modulo 3, at most that much of the output can be supplied. When \(t\) is divisible by 3, the exact equation already makes \(K\) a 3-unit. At 2, the singleton gives \(v_2(K)\ge1\) and the equation forces \(t\) odd. Since \(G\) is even, \(t\equiv1\bmod4\) forces \(v_2(K)=1\), and \(t\equiv3\bmod8\) forces \(v_2(K)\le2\). These dyadic caps use only the square condition; for general \(G\) full power conditions may be stricter.

For fixed positive \(t\), this forbids a positive-density set of odd primes from the exact output \(K\). Outside the primes dividing \(6t\), the conditions are \(\chi_{-3}(\ell)=\chi_{-t}(\ell)=-1\), using the quadratic characters of the indicated rational square classes. If \(t=3u^2\) they are the same nontrivial character, so half of the reduced classes in a common conductor are forbidden. Otherwise the two distinct nontrivial characters give a surjection from the reduced residues onto the two sign coordinates, so one-quarter of the classes are forbidden. Dirichlet prime distribution in the fixed reduced classes gives the same prime densities. This is a statement for fixed \(t\), with no estimate uniform in \(t\) and no assertion that every eligible output has a forbidden factor.

For Thing 2's selected terminal square/singleton window, \(R=rq^2\), \(K=(r+1)(q^2+q+1)\) and \(tR-sK=1\). The conclusions apply in both size orientations. An eligible odd prime with \(\ell\equiv2\bmod3\) and \(-t\) a nonresidue forbids the class where \(K\) is divisible by \(\ell\), even when \(\ell\) is outside the precomputed residue-mask list. To use this cheaply when \(K\) is scanned along an arithmetic progression, impose this sieve before trying a factorization or an inverse. No computational candidate exclusion is claimed here.

The restrictions on \(\ell\) and the 3 valuation allowance are essential. For \(r=5, q=11, b=2\), take \(t\) the inverse of \(R=605\) modulo \(K=798\), and \(s=(tR-1)/K\). Then \(19\mid K\) and \(-t\equiv13\bmod19\) is a nonsquare, because 19 has cubic order supply and does not satisfy the hypothesis. For \(r=31,q=7,b=2\), \(v_3(K)=1\) but \(-t\) is a nonsquare modulo 3. The one factor comes from the square block.

Director derivation, motivated by [Thing 2's exact paired-product and divisor-sum masks](incoming/thing2/original-height.md). [Independent exact controls](check-unsupported-output.py) test the new bound beyond the literal square/singleton shape.

Independent mathematical review by Team Nonexistence confirmed the LTE cap, the unit and order cases at 2 and 3, and the extension to general right side \(c\) (the two inverse units have the same power status).

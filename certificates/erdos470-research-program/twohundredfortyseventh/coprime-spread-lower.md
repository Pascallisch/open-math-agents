# Missing shifted-prime neighbors force larger prime spread

Let \(N\) be odd abundant with \(\gcd(N,\sigma(N))=1\), and assume **every positive exponent in the prime factorization is odd** (in particular, squarefree is allowed). Let \(E=\sigma(N)-2N\), \(p\) its least prime and \(q_*\) its greatest. If \(3\mid E\), then along any such family with \(p\to\infty\),
\[
 \liminf \frac{\log q_*}{\log p}\ \ge\ 4\exp\left(\frac{\log^2 2}{12}+\frac{\log^2(3/2)}{24}\right)>4.19 .
\]
The estimate holds without a hypothesis of primitive abundance, without a rank bound and without an upper bound on the odd exponent heights. In particular it applies to the squarefree, coprime exact excess-six target. Mertens alone gives only the baseline four. This does not exclude larger spread.

## Admissible classes and the omitted-prime budget

Choose any fixed finite set \(\mathcal L\) of odd primes containing three and dividing the excess of all numbers under consideration. Let \(W=\prod_{\ell\in\mathcal L}\ell\) and let \(\mathcal C\) be the classes modulo \(W\) excluding \(0,-1\) modulo every \(\ell\in\mathcal L\). Their prime density among all primes is
\[
 \rho=\prod_{\ell\in\mathcal L}\frac{\ell-2}{\ell-1}\le\tfrac12.
\]
Indeed \(\gcd(N,E)=1\), so no \(\ell\in\mathcal L\) divides \(N\). Also \(\sigma(N)\equiv2N\not\equiv0\pmod\ell\); a selected prime \(r\equiv-1\pmod\ell\) with odd exponent would make \(\sigma(r^a)\equiv0\). This proves the support restriction. For any selected prime \(s\) of odd exponent, \(s+1\mid\sigma(s^a)\) by pairing the terms of the geometric sum. Consequently no two selected distinct primes can be joined by a shifted-prime edge \(r<s,\ r\mid s+1\).

Use \(x=p\) and the complete admissible prime pool. Its early part is \([x,x^2)\), its later part \([x^2,x^4)\). Make a finite exponent partition of \([2,4]\) which includes 3. For a cell \([u,v]\) with \(j\le u<v\le j+1\), \(j=2\) or \(3\), count edges from selected early \(r\le x^{u/2-\varepsilon}\) to any admissible \(s\in[x^u,x^v)\). Here \(\varepsilon>0\) and the partition are fixed before letting \(x\to\infty\). Every counted right endpoint is omitted from the actual support. It is charged at most \(j\) times: \(j+1\) distinct early primes have product at least \(x^{j+1}\), which cannot divide \((s+1)/2<x^{j+1}\). Thus the late omitted reciprocal mass in this cell is at least the reciprocal edge weight divided by \(j\).

For a fixed early \(r\) the right endpoint lies in exactly \(|\mathcal C|\) distinct reduced classes modulo \(Wr\), by combining the admissible class with \(s\equiv-1\pmod r\). These moduli lie below the Bombieri–Vinogradov cutoff throughout the cell, since \(r\le x^{u/2-\varepsilon}\), \(W\) is fixed and \(y\ge x^u\). At each upper endpoint \(y\) the sum of prime-count errors over any subset of these moduli and admissible classes is \(O_W(y/\log^A y)\) for any fixed suitable \(A\). Partial summation on the cell therefore gives the weighted edge estimate, **uniformly in the chosen support**,
\[
  \rho\log(v/u)\sum_{r\ \text{selected early},\ r\le x^{u/2-\varepsilon}}\frac1{r-1}+o(1).
\]
Replacing \(1/(r-1)\) by \(1/r\) costs \(o(1)\). This argument uses ordinary fixed-exponent ranges and not a lower-bound sieve for individual pairs.

After division by \(j\) and summation over the disjoint late cells, each early prime has coefficient bounded by \(\rho\log2<1\) when charging its edge to a forced late omission. An unselected early prime is already omitted at its full weight. Therefore the sum of **actual early omissions and forced late omissions** is at least the sum of these coefficients over the *entire* early pool, up to \(o(1)\). For each cell, the latter pool has reciprocal mass \(\rho\,(\log(u/2-\varepsilon))_++o(1)\) below its early cutoff. Let \(x\to\infty\) with fixed partition and slack, then let the slack go to zero and refine the partition. The uniform limiting lower bound on omitted mass in the full pool through \(x^4\) is
\[
 \rho^2 J,\qquad J=\int_2^4 \frac{\log(t/2)}{t\lfloor t\rfloor}\,dt
    =\frac{\log^2 2}{6}+\frac{\log^2(3/2)}{12} .
\]
All omitted primes are literal primes not dividing \(N\); if \(q_*<x^4\), the primes above \(q_*\) in this calculation are automatically omitted and still count.

## Conversion to a greatest-prime restriction

Write \(b=\log q_*/\log x\). On any subsequence with bounded \(b\), the available admissible mass up to \(x^{\max(b,4)}\) is \(\rho\log\max(b,4)+o(1)\) by Mertens in the fixed classes, uniformly for bounded \(b\). Subtract the omitted mass. Since \(I(N)\le\prod_{r\mid N}(1-1/r)^{-1}\) and \(\sum_{r\ge x}r^{-2}=o(1)\), abundance forces
\[
 \log 2\le \rho\log\max(b,4)-\rho^2J+o(1).
\]
In particular \(b<4\) cannot occur arbitrarily far out. Taking the lower limit gives \(b\ge 2^{1/\rho}\exp(\rho J)-o(1)\), which also holds if the spread is unbounded (any violating subsequence would have bounded \(b\)). At \(\mathcal L=\{3\}\) this is the displayed constant. With additional fixed odd prime factors of the excess the same statement uses their smaller \(\rho\), for example \(\rho=3/8\) if \(15\mid E\).

## Mixed exponent heights force positive mass of even heights

For unrestricted positive exponent heights, run the same proof on just the set of bases of odd height. Every one of those bases still lies in the allowed classes, and no pair of them gives a shifted-prime edge. An even-height prime in the admissible progression is simply part of the complement of this selected set; this is an omitted-prime budget for the **odd-height set only**, not for the full prime support. If \(B\ge2\) is fixed and \(q_*\le p^B\), stop the partition at \(c=\min(B,4)\), and write \(J(c)=\int_2^c\log(t/2)/(t\lfloor t\rfloor)\,dt\). Then the reciprocal mass of odd-height primes is at most \(\rho\log B-\rho^2J(c)+o(1)\). Using the same abundance inequality but accounting for the even-height primes gives the all-height estimate
\[
 \sum_{r\mid N :\ v_r(N)\ \mathrm{even}}\frac1r\ \ge\ \log 2-\rho\log B+\rho^2J(\min(B,4))-o(1).
\]
In particular if \(3\mid E\), \(\gcd(N,\sigma(N))=1\), and \(q_*\le p^4\), then at least \((\Gamma-o(1))p\) distinct primes have **positive even** exponents, with \(\Gamma=\log^2(2)/24+\log^2(3/2)/48\approx0.02344\). This follows because each such reciprocal is at most \(1/p\). No bound on their heights is used. Their contribution is a real alternative rather than an exclusion. No exact excess or weirdness follows from these restrictions.

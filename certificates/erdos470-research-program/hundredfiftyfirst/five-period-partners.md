# A persistent quadratic partner must carry a five-cycle

Director proof, independently audited by Team Nonexistence. This extends the [arbitrary-kernel residue constraint](../hundredfiftieth/dyadic-successor-signatures.md) for the exact \(8633V-8064\sigma(V)=1\) precursor. It does not bound the number of primes in \(V\) or in its squarefree kernel \(K\).

Fix an odd-exponent block \(r^a\parallel V\), let \(K_0=K/r\), and let \(s=v_2(a+1)\). Put
\[
 J=\max\big(\{6\}\cup\{1+v_2(t-1):t\mid K_0,\ t\text{ prime}\}\big).
\]
For each such t let \(d_t\) be the odd part of \(\operatorname{ord}_t(r)\), and \(h_t\) the least positive h with \(2^h\equiv\pm1\bmod d_t\), using \(h_t=1\) at \(d_t=1\). Set \(L=\operatorname{lcm}_t h_t\), or 1 for the empty list.

For every \(j\ge J\), the value \(z=r^{2^{j-1}}\bmod t\) has the odd order \(d_t\). Its sign \(\chi_t((1+z)/2)\) is periodic in j with period dividing \(h_t\). In particular it is unchanged under inversion: \(1+z^{-1}=(1+z)/z\) and odd-order z is a square. Thus the product of all partner signs is periodic with period \(L\).

Now suppose
\[
s\ge J+L+3\qquad\text{and}\qquad r\not\equiv1\pmod{89}.
\]
The nontrivial 89 orbit forced by the earlier signature has minimal sign period five, with cycle \(-+++ -\), and the 97 factors are positive throughout. The exact identity forces that five-cycle to agree with the constant \((2/r)\) times the product of partner signs on each mandatory level through s. Compare positions \(j\) and \(j+L\) at each of \(J,J+1,J+2,J+3\). Agreement at these four consecutive positions forces agreement also at the fifth, because any five-block of the 89 cycle has exactly three plus signs. Therefore 5 divides L. In particular some partner t has \(5\mid h_t\). This also implies one of the following conditions on that partner:
- \(25\mid d_t\), and therefore \(t\equiv1\pmod{25}\).
- \(d_t\) has a prime divisor \(\ell\equiv1\pmod5\), and therefore \(t\equiv1\pmod\ell\).

Indeed \(h_t\) divides the multiplicative order of 2 modulo \(d_t\). Factoring this odd modulus gives the stated possibilities for a factor 5 in its unit group order. In addition, \(d_t\nmid a+1\) for this partner: the full two-part of the order already divides \(2^{J-1}\), and if the odd part also divided the successor, then \(t\mid\sigma(r^a)\), contrary to \(\gcd(V,\sigma(V))=1\).

The result is an order restriction on a partner at **arbitrary kernel rank** when the selected exponent is deep relative to the partner periods. It is not a uniform valuation cutoff independent of the other primes.

## A period-five companion can still fail

For a sole companion \(t=23\), the nontrivial partner cycle is \(+--+-\). No rotation or global sign of it matches the 89 cycle. The latter has a cyclic run of three like signs; the former and its negative do not. A trivial partner is constant and also cannot match. Thus \(s\ge10\) rules out \(r\not\equiv1\bmod89\) when the only other odd-exponent prime is 23, even though 23 can furnish a period-five order.

The [exact small-companion replay](check-small-partner.py) performs the same comparison for every possible sole companion \(t\le47\). The previous precursor bound gives \(t\ge17\), since \(1+1/t\ge14/13>8633/8064\) for any smaller prime. With two kernel primes the known \(K\equiv1\bmod8\) gives \((2/r)=(2/t)\), so the global sign is fixed for each companion. The largest surviving initial agreement has length 8 (at 43); consequently \(s\ge14\) forces \(r\equiv1\pmod{89}\) across this subfamily, independently of the number and sizes of the even-exponent blocks. This does not exclude the exact precursor with a compatible larger companion, with several matching cycles, or with smaller dyadic depth.

A remaining structural goal is to understand how cycles can cancel across several primes when no used prime is allowed in the divisor-sum output, or to find a true low-depth solution of the exact precursor independently of those signatures.

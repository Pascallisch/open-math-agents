# Equal odd exponents when the input prime divides the spacing constant

Let \(v=u+d\) be distinct odd primes and let \(e\ge1\) be odd. Write \(m=e+1\), \(f=x^e(x+d)^e\), \(g=S_e(x)S_e(x+d)\), and

\[
f\,C-g\,L=1,\qquad C=B/M,\quad L=H/M,\qquad \deg C,\deg L<2e .
\]

If the prime \(\ell=u\) divides \(d^2-1\), put \(h=v_\ell(d^2-1)\). Then

\[
v_\ell(C(\ell))=-eh.
\]

Consequently exact cancellation in \(N=A u^e v^e\), with \(\gcd(A,uv)=1\), forces **\(v_u(E)=e\,v_u(d^2-1)\)** at this exceptional input. At all other prime divisors \(\ell\mid d^2-1\) the existing result gives \(v_\ell(E)\ge eh+v_\ell(m)\). Together these imply \((d^2-1)^e\mid E\) for **every** prime input at arbitrary positive excess. The stronger \(+v_\ell(m)\) part belongs to the unit-input assertion. [Earlier unit-input theorem](../nearby-prime-powers/positive.md)

## Proof

Let \(J=m\ell^{he}L\), whose coefficients are integral at \(\ell\) by the matched-root calculation and Chinese remainder interpolation at \(0,-d\). Below, reduction is coefficientwise modulo \(\ell\). Write \(J_i=[x^i]J\) and \(\alpha=v_\ell(m)\).

If \(d\equiv-1\bmod\ell\), set \(s=(d+1)/\ell^h\). The first \(e\) coefficients of \(m\ell^hL(\ell^h z)\) reduce to those of \(-2/(s+z)\). The coefficients of degree \(i\ge e\) in that scaled polynomial are \(\ell^{h(i-e+1)}J_i\), so they all vanish. Also \(g(\ell^h z)/(m\ell^h)\equiv(s+z)/2\). In particular,

\[
v_\ell(J_i)=h(e-1-i)\quad(0\le i<e).
\]

If \(d\equiv1\bmod\ell\), the first \(e\) coefficients of \(mL(\ell^h z)\) reduce to the constant \(-1\). This is the regular node of the reflected matched-root calculation. Its global interpolation gives \(J\equiv c x^e(x+d)^{e-1}\) for a nonzero \(c\). Hence \(J_e\) is a unit, \(v_\ell(J_0)=he\), and \(v_\ell(J_i)\ge h(e-i)+1\) for \(1\le i<e\). All coefficients above degree \(e\) in \(mL(\ell^h z)\) vanish on reduction. Also \(g(\ell^h z)/m\equiv1\).

For \(h=1\), first take \(d\equiv-1\). The full polynomial \(1+g(\ell z)L(\ell z)\) reduces to

\[
1-(1+z/s)\sum_{i=0}^{e-1}(-z/s)^i=(-z/s)^e.
\]

For \(d\equiv1\) it instead reduces to \(J_e z^e\), by the regular-node identities just given. At \(z=1\) both are units, whereas \(v_\ell(f(\ell))=e\). Thus \(v_\ell(C(\ell))=-e\).

Now suppose \(h>1\). If \(d\equiv-1\bmod\ell\), the unique term of least valuation in \(J(\ell)=\sum_i J_i\ell^i\) is at degree \(e-1\) and has valuation \(e-1\). If \(d\equiv1\bmod\ell\), the unique least term is at degree \(e\) and has valuation \(e\). The preceding coefficient bounds establish both assertions. In the first case \(d+\ell+1\) has valuation one, and the geometric sum at \(d+\ell\) has valuation \(\alpha+1\). In the second case \(d+\ell\equiv1\bmod\ell\), and its geometric sum has valuation \(\alpha\). The other factor \(S_e(\ell)\) is a unit. Thus in both cases

\[
v_\ell(g(\ell)L(\ell))=e-he<0 .
\]

Adding one preserves this valuation. Dividing by \(f(\ell)\), of valuation \(e\), proves \(v_\ell(C(\ell))=-he\). Finally \(2A=-E C(\ell)\), and both \(A\) and 2 are \(\ell\)-units, proving the claimed exact valuation for \(E\).

The independent rational inversion tests 40 combinations of both signs, \(h=1,2,3\), and \(e=1,3,5,7,9\), including \(\ell\mid m\). [Verifier](scout-cancellation.py) · [Exact output](scout-cancellation.txt)

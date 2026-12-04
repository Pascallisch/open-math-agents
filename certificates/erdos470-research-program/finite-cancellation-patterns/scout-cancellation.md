# Two-prime cancellation at all positive excesses through 30

Let \(N=A u^a v^b\) be odd, with \(u<v=u+d\) prime, \(a,b\ge1,\ \gcd(A,uv)=1\), and \(\sigma(N)=2N+E,\ 1\le E\le30\). Write \(f=x^a(x+d)^b,\ g=S_a(x)S_b(x+d)\), with \(S_i(z)=1+\cdots+z^i\). Let \(fB-gH=M\) be the degree-reduced integral polynomial identity at any positive common multiplier \(M\). **Exact cancellation** means \(2MA=-E B(u)\) and \(M\sigma(A)=-EH(u)\). The only remaining possibilities are

| \(E\) | \(d\) | \(a,b\) | \(A\) | Required \(\sigma(A)\) | \(2A-\sigma(A)\) |
|---:|---:|:---:|:---|:---|---:|
|18|2|1,1|\(6u+15\)|\(12u+6\)|24|
|30|4|1,1|\(2u+7\)|\(4u+6\)|8|

This table holds for **every odd input prime** \(u\). The interpolation threshold in the cofactor theorem is still needed to deduce its quantitative inequality from noncancellation. The two displayed divisor-sum equations are necessary and sufficient for cancellation given the prime, exponent and coprimality hypotheses. Their actual solvability is unresolved here. [Original large-order reduction](patterns.md) · [Independent result saved before comparison](scout-first-result.md)

## Finite screen for unequal odd exponents and the other unmatched cases

The director’s primitive-order argument gives \(\varphi(j)\le10,\ j\le30,\ \max(a+1,b+1)\le60\), and \(d\le10\) for unmatched exponents at this range of \(E\). This part holds at any input \(u\). A unique simple gcd of \(f,g\) modulo the primitive prime prevents both Bézout numerators from vanishing at any residue, including a root of \(f\). I tested all 261075 even-target boxes on the five gaps. At odd \(E\), \(\sigma(N)\) is odd and \(N\) must be a square. I included every positive even \(a,b\le58\) and all nine even \(d\le18\), giving another 113535 boxes.

For an independent elimination, put \(G_0=S_b(d)\), \(G_1=|S_a(-d)|\). Both are odd and coprime to \(d\). Strip from \(G_0\) every prime dividing \(EG_1\), and also the primes of \(b+1\) when \(a>1\), by repeated gcd. Any remainder greater than one supplies a simple common factor \(x\) of \(f,g\) modulo a prime outside \(E\). Strip symmetrically at \(-d\), exchanging \(a,b\) and \(G_0,G_1\). If the input-root multiplicity in \(f\) is one, it already bounds the multiplicity of that gcd. Otherwise excluding primes of the successor ensures the geometric root is simple. The Sylvester adjugate gives two nonzero scalar multiples of \(g/(x-r)\) and \(f/(x-r)\) at a simple common root \(r\), so the two required vanishings are impossible. This calculation can certify an obstruction without factoring a large geometric value.

For each survivor, direct rational inversion of \(f\) modulo \(g\) gives the least positive \(M\), then \(H=(fB-M)/g\). The multiplier is odd because the resultant is odd. A positive multiple of four for \(E\) would force \(A\) even. For every prime power \(\ell^t\parallel M/\gcd(M,E)\), the program tests simultaneous divisibility of \(B(u),H(u)\) using root lifting. Residues with \(\ell\mid u(u+d)\) can only occur at the prime pairs \(u=\ell\) or \(u=\ell-d\). Direct substitution into both rational cofactor expressions checks all 36 such even-target cards and three redundant odd-target cards. They cover \((3,5),(3,7),(5,7),(7,11),(11,13),(13,17),(29,31)\); none has a positive integral odd cofactor coprime to both inputs and an integral required divisor sum. Every discarded positive-leading \(B\) has all coefficients of \(B(x+1)\) positive, so each sign exclusion holds for \(u\ge1\).

The odd-target simple-collision screen leaves only \((d,a,b)=(2,2,2)\) at \(E=7,21\). Its \(B=2x^3+19x^2+68x+66\) is positive. The even-target screen before the final Euler parity test leaves exactly six rows. Four of them, \((E,d,a,b)=(6,2,1,1),(14,2,1,2),(30,2,1,1),(30,2,1,3)\), force \(A\equiv3\bmod4\) and \(v_2(\sigma(A))=1\). For odd \(A\) the latter requires exactly one prime to have odd exponent, and both that prime and its exponent are 1 modulo four. Hence \(A\equiv1\bmod4\). The remaining two rows give the displayed formulas by substitution.

## Equal odd exponents, including the small input

For \(a=b=1\) the exact elementary identity gives \((d^2-1)(2A-\sigma(A))=4E\); in particular \(d^2-1\mid E\) at all inputs. Now suppose \(a=b=e\ge3\) is odd. Only even \(E\) is possible. For a sign \(s\in\{-1,1\}\), if no input prime divides \(d+s\), the director’s matched-root valuation at all its prime divisors gives \((d+s)^e\mid E\). Since \(v=u+d>d+1\) and \(\gcd(d-1,d+1)=1\), at least one entire signed factor always avoids both inputs. At \(d\ge4\) both factors are at least three, so this would put an odd divisor at least \(27\) into \(E\), whose odd part is at most 15. At \(d=2\), the same test at \(3\) works unless \((u,v)=(3,5)\). [Matched-root valuation proof and independent checks](../nearby-prime-powers/theorem.md)

At \((3,5)\), set \(m=e+1\), \(L=H/M\). The prior Taylor calculation gives \(J=m3^eL\in\mathbb Z_{(3)}[x]\). The degree-\((e-1)\) Taylor polynomial of \(3mL(3z)\) reduces to \(-2\sum_{i=0}^{e-1}(-z)^i\). Every coefficient of degree \(i\ge e\) contains \(3^{i-e+1}\) times the corresponding integral coefficient of \(J\). Thus the congruence holds for the **entire** polynomial. The geometric expansion also gives \(g(3z)/(3m)\equiv(1+z)/2\bmod3\) as a polynomial. Because \(e\) is odd,

\[
1+g(3z)L(3z)
\equiv 1-(1+z)\sum_{i=0}^{e-1}(-z)^i
=-z^e\pmod3.
\]

At \(z=1\) the expression is a 3-adic unit. Since \(fB/M=1+gL\) and \(f(3)=3^e5^e\), \(v_3(B(3)/M)=-e\). Cancellation and \(3\nmid A\) would actually require \(v_3(E)=e\). For even \(E\le30\) this valuation is at most two. This removes the last small-input proviso. Exact polynomial inverses independently return the predicted valuation at \(e=1,3,5,7,9,11,17\).

Run this command in the review directory with SymPy available.

~~~sh
python scout-cancellation.py
~~~

[Independent verifier](scout-cancellation.py) · [All 30 rows and numerical controls](scout-cancellation.txt)

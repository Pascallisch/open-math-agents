# Rational points on the eleventh-power curve

4 December 2026. Put \(F(x)=1-x+x^2+\cdots+x^{11}\). The smooth projective curve \(2m^2=F(x)\) has exactly three rational points, infinity and \((-1,\pm1)\). Thus no positive prime supports the dominant eleventh-power block in the excess-two multiplier-one family, regardless of the cofactor rank. Its genus-five Jacobian has rational rank exactly two.

## Certified upper bound via 2-descent

On the monic model \(Y^2=G(X)=2^{11}F(X/2)\) the original coordinates give \(X=2x,\ Y=64m\). Write \(K=\mathbb Q(T)\) with \(F(T)=0\). The polynomial is irreducible, its integral power-basis index is one and its discriminant is \(-2^{10}\cdot31\cdot239\cdot71699\), with the three odd factors prime. The signature is \((1,5)\), and PARI's unconditional class-group certificate verifies class number one. The discriminant of \(G\) differs from that of \(F\) by a power of two. The two primes above 2 have \((e,f)=(3,1),(4,2)\). All polynomial/field certificates and the explicit sign, fundamental unit and principal prime-ideal generators in bit order are in the arithmetic replay. [Descent program](descent.gp) · [Complete raw output](descent.txt)

For a rational 2-Selmer class the explicit odd-degree descent map gives a square-norm class in \(K^\times/K^{\times2}\). At every odd prime of good reduction its valuations are even. At the remaining three odd primes the polynomial discriminant has valuation one; Stoll's Proposition 4.6 and Corollary 4.7 again impose even valuations. With class number one, every remaining candidate belongs to the group generated modulo squares by the sign, the five fundamental units, and the generators of both principal dyadic primes. The square-norm condition leaves 64 masks; in particular the valuation at the first dyadic prime is necessarily even. Stoll's descent identifies the pointed Jacobian's rational Kummer image as a subgroup of this Selmer group. Irreducibility in odd degree implies \(J(\mathbb Q)[2]=0\). [Stoll, *Implementing 2-descent for Jacobians of hyperelliptic curves*, §4](https://doi.org/10.4064/aa98-3-4)

Each local Kummer class pairs trivially with any other local Kummer class under the product Hilbert-symbol pairing in the two dyadic completions. Evaluating at a rational local point over original coordinate \(r\) gives \(2(r-T)\). If \(w\) has monic minimal polynomial \(q\) of degree \(d\) over \(\mathbb Q_2\) and \(2F(w)\) is a local square, trace down a point above \(w\) and subtract \(d\infty\); its class is \((-2)^d q(T)\). The two degree-two extensions in the table have a unique dyadic place and are locally fields of degree two. [Creutz–Viray, *Two torsion in the Brauer group of a hyperelliptic curve*, Theorem 1.7 and Proposition 2.3](https://arxiv.org/pdf/1403.2924)

| Local parameter | Verified local square | Global candidates left |
|---|---|---:|
| \(r=-29\) | \(2F(-29)\) | 32 |
| \(r=-29/2\) | \(2F(-29/2)\) | 16 |
| \(w^2-2w-2=0\) | \(57638w+42198\) in the ramified quadratic extension | 8 |
| \(w^2+3w+1=0\) | \(25628w+9792\) in the unramified quadratic extension | 4 |

The final four masks are \(0,51,149,166\). Each of the eight raw Hilbert signs per completion per cut is recorded. These four global candidates give Mordell–Weil rank at most two without any assumption on the Tate–Shafarevich group.

## Two independent formal logarithms

Let \(P=(-2,64)\) on the monic model and let \(Q\) denote the rational Mumford class with \(u=X^2-2X+4,\ v=32X-64\), so that \(u\mid G-v^2\). Points viewed as Jacobian classes are based at infinity. At 3 there is good reduction, \(\#C(\mathbb F_3)=3\) and \(\#J(\mathbb F_3)=242\). The three curve points are the reductions of the three asserted rational points. The formal classes \(242P\) and \(Q-2P\) reduce to zero. For the latter, \(u(t-2)=t^2-6t+12\equiv t^2\bmod3\) and \(v(-2)\equiv64\bmod3\). [Finite interpolation](chabauty.gp) · [Formal logarithm receipt](chabauty.txt)

To compute \(242P\) in \(\operatorname{Sym}^5C\), use \(t=X+2\) and osculate \(A(t)+B(t)Y\) at \(P\) to order at least \(247\) with sole pole at infinity of order at most \(252\). The degrees of \(A,B\) are at most \(126,120\). The matrix of the 247 jet conditions in 248 coefficients has one-dimensional kernel modulo 3. Its normalized kernel lifts modulo 9 by solving the unit maximal minor a second time. Divide \(A^2-G B^2\) by \(t^{247}\) and normalize the remaining factor to monic. Its five roots \(t_i\) have residual polynomial
\[
 t^5+6t+6\pmod 9.
\]
The involutes of the remaining five zeros of the function form a divisor \(S\), with \([S-5P]=242P\). It specializes to \(5P\): that divisor is nonspecial since a holomorphic differential would require a polynomial of degree at most four to vanish to order five at the non-Weierstrass point \(P\).

For the ordered differential basis \(X^{i}dX/(2Y)\), \(0\le i\le4\), let \(h_i(t)=(-2+t)^i/(2Y(-2+t))\) with \(Y(-2)=64\). Write \(s_j\) for the elementary symmetric functions of the five \(t_i\). The linear term of the normalized Abel integral is obtained by summing \((-1)^{j-1}[t^{j-1}]h_i(t)s_j\). This follows from Newton identities, or differentiation of the product \(\prod(1-t_i z)\). The integral invariant differential has integral coefficients in the \(s_j\), which are integral local coordinates at the nonspecial \(5P\). On specializing all \(s_j\) to \(3\mathbb Z_3\), radial formal integration assigns each term of degree \(k\ge2\) valuation at least \(k-v_3(k)\ge2\). Therefore the linear terms suffice modulo 9. This gives \(\log(242P)/3=(0,0,2,1,0)\bmod3\).

For \(Q-2P\) the two offsets are the roots of \(t^2-6t+12\), each of valuation \(1/2\). Their traces in powers \(1,2,3\) are exactly \(6,12,0\). For \(k\ge4\), \(\lceil k/2\rceil-v_3(k)\ge2\), so the trace of \(t^k/k\) vanishes modulo 9. It follows directly that \(\log(Q-2P)_i/3=2([t^0]h_i+[t^1]h_i)\bmod3\). This yields the second vector \((2,0,1,2,0)\), independent of the first. The Mordell–Weil rank is two.

## Three rational disks

The two normalized rows have full row rank modulo 3, hence any vector in their mod-3 kernel lifts to a 3-integral annihilator of the two exact rows by solving a unit \(2\times2\) minor. Since the two rational classes already exhaust the rank, this integral differential annihilates the rational Mordell–Weil group. Choose the reduction \((0,0,0,0,1)\). Its differential reduces to \(X^4dX/(2Y)\), nonzero at both affine points \(X=-2\bmod3\) and also at infinity, where the top coefficient is one. The integral based at the known rational point in each residue disk has a unit linear term. In a residue parameter of valuation at least one every higher integration term of degree \(k\ge2\) has strictly greater valuation than that linear term, since \(k-1-v_3(k)\ge1\). Thus the known point is the only rational zero in each of the three disks. [Coleman, *Effective Chabauty*, 1985](https://doi.org/10.1215/S0012-7094-85-05240-8)

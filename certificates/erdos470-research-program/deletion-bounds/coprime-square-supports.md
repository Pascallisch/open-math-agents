# Coprime square seeds on every fixed support with a sufficiently dense proper-divisor center

Fix a finite set \(P\) of at least two odd primes. Let \(p_2\) be its second smallest prime and
\[
             2-\frac1{p_2}<J=\prod_{p\in P}\frac p{p-1}<2.
\]
There is an effectively searchable integer \(c=c(P)\ge1\), independent of \(T\), with the following property. For every positive integer \(T\) one can prescribe simultaneous arithmetic progressions of even exponents \(e_p\), all sufficiently large, such that
\[
 H=\prod_{p\in P}p^{e_p},\qquad \sigma(H)\equiv1\bmod\prod_{p\in P}p .
\]
If an odd weird **square** \(N\) has these exact exponents on \(P\), it has more than \(T/(4c)\) distinct exterior primes exceeding \(H/(2c)\). The indices and prime thresholds concern these prescribed seed classes. No primitivity or coprimality condition on the completion is required. The constants controlling the proper-divisor center can depend on the fixed support.

## Simultaneous coprimality and two signed character obstructions

Set \(M=\operatorname{lcm}_{r\in P} r(r-1)\) and choose any one \(u\in P\). Let \(D\) be an odd squarefree multiple of every odd prime dividing \(M\) and every odd prime at most \(\max(c-1,T)\). Select distinct primes \(\ell_-,\ell_+>\max(P\cup\{c,T\})\) with
\[
 \ell_-\equiv3\bmod8,\qquad \ell_+\equiv7\bmod8,\qquad
 \ell_\pm\equiv-1\bmod D .
\]
Each class modulo \(8D\) is reduced, so Dirichlet's theorem supplies arbitrarily large choices by search. For each odd prime \(q\mid D\), reciprocity with \(\ell_\pm\equiv3\bmod4\) gives \((q/\ell_\pm)=(-\ell_\pm/q)=1\). In particular \(u\) is a square modulo both auxiliaries. Therefore each \(o_\pm=\operatorname{ord}_{\ell_\pm}(u)\) divides the odd integer \((\ell_\pm-1)/2\). Also an odd \(q\mid M\) cannot divide \(\ell_\pm-1\), since \(\ell_\pm-1\equiv-2\bmod q\). It follows that
\[
                  \gcd(\operatorname{lcm}(o_-,o_+),M)=1 .
\]
Impose \(e_u+1\equiv0\bmod\operatorname{lcm}(o_-,o_+)\), and \(e_p+1\equiv1\bmod M\) for **every** \(p\in P\), including \(u\). These congruences are compatible. They give even exponents because \(2\mid M\), and both auxiliary primes divide \(\sigma(u^{e_u})\) because they exceed \(u\).

For any \(r,p\in P\) write \(n=e_p+1\). If \(p=r\) the geometric sum is 1 modulo \(r\). If \(p\equiv1\bmod r\), it is \(n\equiv1\bmod r\). Otherwise \(p^n\equiv p\bmod r\), since \(n\equiv1\bmod(r-1)\), so \((p^n-1)/(p-1)\equiv1\bmod r\). Every Euler factor thus equals 1 modulo every seed prime. This proves the stated congruence for the full seed divisor sum.

Every full prime-block prefix \(W\) of such a completion starting at \(H\) is a square \(z^2\), and \(\sigma(H)\mid\sigma(W)\). Both its positive excess and its positive deficiency, when applicable, are odd. For every positive odd \(e<c\), \((-2e/\ell_+)=-1\), since all its prime divisors are quadratic residues at \(\ell_+\), while \((-1/\ell_+)=-1\) and \((2/\ell_+)=1\). Thus \(\sigma(W)=2z^2+e\) is impossible. For every positive odd \(d\le T\), \((2d/\ell_-)=-1\), since \((2/\ell_-)=-1\). Thus \(2z^2-\sigma(W)=d\) is impossible. These arguments control every prefix even if its new prime divisors introduce a common factor with its own divisor sum. [Dirichlet's primary theorem in translation](https://arxiv.org/abs/0808.1408)

## From the proper center to the rank

The earlier fixed-support rectangle criterion gives \(c=c(P)\) so that every sufficiently deep \(H\) has all integers in \([c,s(H)-c]\) as subset sums of distinct proper divisors, where \(s(H)=\sigma(H)-H\). Briefly its finite tests are \(p\sum_{n>p,\,n\in\langle P\rangle}1/n>1\) at the primes \(p\in P\). The multiples of \(p\) already contribute \(J-1\) in normalized weight, and the least power above \(p\) of a different one of the two smallest primes contributes at least \(1/p_2\). Thus the assumed lower bound on \(J\) implies every test. The finite centered result is a project deduction from Birch's completeness theorem. The maximum spacing between attainable sums is at most \(c\), by the center, symmetry, and the endpoint zero. The strict upper bound \(J<2\) makes every seed deficient. Choose the exponents deep enough that also \(s(H)/H\ge3/4\), \(H\ge4(2c-1)\), possible since \(J-1>1-1/p_2\). [Fixed-support criterion](rectangular-criterion.md) · [Birch, *Note on a problem of Erdős*](https://doi.org/10.1017/S0305004100034150)

Process exterior full prime powers in increasing order. The director's proper-divisor fold preserves the center and spacing when \(pc\le s(W)-2c+1\). For completeness, the new rows from the old proper divisors at powers \(p^j\) have offset gaps at most \(p^jc\); the existing center has length at least \(p^{j-1}(s(W)-2c+1)\). They join through the total weight of these rows minus \(c\). After all such rows, each omitted proper coin \(W,pW,\ldots,p^{e-1}W\) fits the resulting interval length. Indeed \(4s(W)-2c+1\ge W\) by \(s(W)/W\ge s(H)/H\) and \(W\ge H\), and \(1+p\ge4\). For exponent \(e\) the central length is at least \(p^{e-1}((1+p)s(W)-2c+1)\). Adding the coins yields the full proper center of \(Wp^e\). Previously attainable low values remain available and their high reflections persist, so the maximum gap is still at most \(c\). [Director's general fold and rank argument](common-divisor-gap.md) · [Two-fixed-powers construction](two-fixed-powers-exterior-gap.md)

Every successfully processed prefix is deficient. A square prefix cannot be perfect by parity, and the preceding character test excludes every positive excess below \(c\). A larger positive excess \(E\) lies in the certified middle because \(s(W)-E=W\ge c\). Its complementary proper divisors represent \(W\), making every multiple of \(W\) semiperfect. Therefore a weird \(N\) must have a first unprocessed prime. Its preceding prefix \(W\) is deficient with \(d=2W-\sigma(W)>T\). All remaining primes exceed
\[
      (s(W)-2c+1)/c\ \ge W/(2c)\ \ge H/(2c).
\]
If their number is \(n\), abundance at \(N\) gives
\[
    \frac d{2W}<1-\prod_{p\mid N/W}(1-1/p)
    \le\sum_{p\mid N/W}1/p<\frac{nc}{s(W)-2c+1}.
\]
Thus \(n>T/(4c)\).

Supports meeting the assumptions exist above every preassigned least-prime threshold. Choose two odd primes there. Starting with their saturated product, adjoin primes larger than \(2p_2\) until the product first exceeds two. Euler's divergent prime product guarantees a crossing. The product just before it is at least \(2-2/r>2-1/p_2\), where \(r\) is the crossing prime. Equality of a finite saturated product to two is impossible because the largest numerator prime divides no denominator factor. This gives the desired support, after which its edge \(c(P)\) is fixed. This argument for selecting rough centered supports is the director's.

## Exact controls

On \(P=\{3,5\}\), \(M=60,\ c=23,\ T=15\), the literal CRT construction uses \(D=4\,849\,845\). The two primes \(19\,399\,379,\ 38\,798\,759\) have orders of 3 equal to \(9\,699\,689,\ 19\,399\,379\), respectively. One permitted pair of exponents is \(e_3=5\,833\,206\,235\,887\,060,\ e_5=60\). The checker verifies the orders, all target symbols, and the exponents with modular arithmetic.

A smaller exact numerical control uses \(H=15^{60}\). Here \(\sigma(H)\equiv1\bmod15\) and \(603901\mid\sigma(3^{60})\), with order of 3 equal to 61. This prime is 5 modulo 8, so \(-1\) is a square and 2 is a nonsquare. The odd primes \(3,5,7,11,13\) are squares there. Consequently both actual odd fringe holes \(7,11\) and every positive odd deficiency through 15 are excluded by this single prime. The first allowed odd deficiency for its positive-sign test is 17. The sharp \(3,5\) fold gives at least nine exterior primes exceeding \(s(H)-45\). The two-prime theorem above does not rely on an auxiliary of this special type. [Exact checker](coprime-square-supports.py) · [Receipt, including the numerical threshold](coprime-square-supports.txt) · [Sharp \(3,5\) fold](two-fixed-exterior-audit.md)

[Director’s independent modular check](check-scout.py) · [Independent CRT output](scout-controls.txt)

# Large exterior primes forced by a seed coprime to its divisor sum

Let \(I(n)=\sigma(n)/n\), \(s(n)=\sigma(n)-n\) and \(d(n)=2n-\sigma(n)\). The squarefree kernel of \(n\) here is the squarefree part \(s\) such that \(n=s z^2\). The results are necessary conditions on a possible odd weird number. They require neither existence nor primitive abundance.

**Explicit classes.** For an odd weird square with \(v_3(N)=4,v_5(N)=2\), at least four other primes exceed 1,681. For an odd weird number of squarefree kernel 3 with \(v_3(N)=5,v_5(N)=2\), at least 17 other primes exceed 5,164. Raising the exact 5-adic valuation to 4 forces at least 158 other primes above 132,364. All three prescribed seeds have greatest common divisor one with their divisor sum. More generally the square result gives arbitrarily large forced ranks on computable exponent classes. The kernel-three result gives the same conclusion even when 3 divides \(\sigma(N)\).

## From a modulus to a prime count

Take \(H=3^a5^b\), \(a\ge3,b\ge2\), with the exact indicated valuations in \(N\). Start at \(H\) and append the remaining full prime powers in increasing order of base, as long as the next base \(p\) satisfies \(p\le s(W)-45\) at the current deficient prefix \(W\). Team Nonexistence derived the exterior-prime obstruction from the known \(3,5\) rectangle. The scout's full proper-divisor fold gives this stronger coefficient. The only possible low fringe holes are \(2,7,11,22\) and the whole interval from 23 through \(s(W)-23\) is attained. [Team Nonexistence's exterior theorem](two-fixed-powers-exterior-gap.md) · [Full fold and endpoint check](two-fixed-exterior-audit.md)

If every possible positive fringe excess is either parity-ineligible or excluded arithmetically, every successful prefix remains deficient: a perfect prefix, or an abundant prefix with a represented excess, would make \(N\) semiperfect. Thus a prime must fail to join. Write \(W\) for its preceding prefix and \(n\) for the number of remaining distinct bases. If \(d=d(W)\), then
\[
 \frac{d}{2W}<1-\prod_{p\mid N/W}(1-1/p)\le\sum_{p\mid N/W}\frac1p,
 \qquad n>\frac{d(W-d-45)}{2W}.
\]
Every remaining prime exceeds \(s(W)-45\ge s(H)-45\). Since \(d/W\le1-565/675\) and \(W\ge675\), \(x(W-x-45)\) increases on \([0,d]\). A uniform \(d\ge D>0\) therefore gives
\[
 n>\frac D2-\frac{D(D+45)}{2H}.
\]
This last step is the director's deficiency and reciprocal-budget argument. It uses no common divisor once an independent lower bound for \(d\) is available. [Director's general method](common-divisor-gap.md)

## Odd squares

Take \(a,b\) even, \(a\ge4,b\ge2\), with \(5\mid a+1\). Then \(H\) is deficient and \(\gcd(H,\sigma(H))=1\): neither \(3\mid\sigma(5^b)\) nor \(5\mid\sigma(3^a)\). Also \(121=\sigma(3^4)\mid\sigma(3^a)\). Each processed prefix of a square completion is a square, say \(W=z^2\), and \(\sigma(H)\mid\sigma(W)\). Its excess, if positive, is odd. The low value 7 would give \((2z)^2\equiv-14\bmod 11\), a nonresidue. The value 11 would give a square congruent to \(-22\bmod121\), impossible because this residue is divisible by 11 exactly once. This deals with every positive low hole.

At \(a=4,b=2\) we have \(H=2025,\ \sigma(H)=3751=121\cdot31\). A positive deficiency is odd and satisfies \(2d\equiv(2z)^2\bmod11\). Each of \(2,6,10\) is a nonsquare modulo 11, excluding \(d=1,3,5\); thus \(d\ge7\). The displayed rank bound gives four. The lower bound 7 itself is permitted by the entire seed modulus, as \(2(1807)^2\equiv7\bmod3751\). This is a modular control.

**Arbitrary rank.** Given an integer \(T\ge1\), let \(L\) be the product of all odd primes at most \(\max(T,3)\). By CRT and Dirichlet choose a prime \(\ell>\max(T,5)\) with
\[
                \ell\equiv3\bmod8,\qquad \ell\equiv-1\bmod L .
\]
The progression is reduced since \(L\) is odd and every specified residue is a unit. For every odd prime \(q\mid L\), reciprocity gives \((q/\ell)=(-\ell/q)=1\); hence \((d/\ell)=1\) for every positive odd \(d\le T\). On the other hand \((2/\ell)=-1\). Since \(3\mid L\), \((3/\ell)=1\), so \(o=\operatorname{ord}_{\ell}(3)\) divides the odd integer \((\ell-1)/2\). Take \(a+1\) any odd multiple of \(\operatorname{lcm}(5,o)\), with \(a\ge4\), and \(b\ge2\) any even integer. Then \(121\ell\) divides \(\sigma(H)\) if \(\ell\ne11\), and the separate divisibilities by 121 and \(\ell\) suffice in all cases. A positive odd \(d\le T\) is impossible since \((2d/\ell)=-1\) whereas \(2d\equiv(2z)^2\bmod\ell\). Take \(D=2\lfloor(T+1)/2\rfloor+1\), the least odd integer exceeding \(T\). On choosing \(H>D(D+45)\), the forced count is at least \((D+1)/2\). Exponents can be increased along the class, independently of the exterior primes. For \(T=7\), \(\ell=419,\ o=209,\ a=1044,b=2\) give at least five exterior primes above \(s(H)-45\). [Dirichlet's 1837 paper in translation](https://arxiv.org/abs/0808.1408)

## An explicit nonsquare with kernel 3

Let \(a\equiv5\bmod12,\ b\equiv4\bmod10\), and assume \(\operatorname{sf}(N)=3\). Then \(\gcd(H,\sigma(H))=1\). The minimal seed is \(H_0=3^55^4=151875\). Its divisor sum \(284284=4\cdot7\cdot11\cdot13\cdot71\) divides every such \(\sigma(H)\), since \(6\mid a+1\) and \(5\mid b+1\). For every prefix \(W=3z^2\), all exterior exponents are even. Because \(a+1\equiv2\bmod4\), \(v_2(\sigma(W))=v_2(\sigma(3^a))=2\). Consequently \(d(W)\equiv2\bmod8\). Excess 2 and 22 are excluded respectively by 11 and 13, since \(-2\) and \(-22\) are not \(6\) times a square at the respective prime. The odd holes are parity-ineligible.

We need \(d\equiv6z^2\) at each of \(7,11,13,71\). The first three positive \(d\equiv2\bmod8\) passing the four odd-modulus tests are \(98,154,314\). The full odd modulus permits \(98\), with \(6(8715)^2\equiv98\bmod71071\), \(71071=7\cdot11\cdot13\cdot71\). A genuine deficient prefix obeys a further inequality. For each \(\ell=7,11,13\), direct multiplication gives
\[
                 284284(\ell^2+\ell+1)>2(151875)\ell^2 .
\]
Thus \(\ell\) cannot divide \(W\), since it would occur at least squared and \(H_0\ell^2\) is abundant. Since each \(\ell\) divides \(\sigma(W)\), \(d\) is prime to \(7\cdot11\cdot13\). This excludes 98 and 154. The first remaining \(d\) is 314, with \(6(3851)^2\equiv314\bmod71071\). The rank bound is strictly greater than \(314(151875-314-45)/(2\cdot151875)>156\). All 157 primes exceed \(s(H)-45\), which equals 132,364 at \(H_0\). No restriction on divisibility of \(\sigma(N)\) by 3 was imposed.

In fact 157 remaining primes are insufficient. With \(d\ge315\) the preceding monotone bound already exceeds 157, so suppose \(d=314\). If there are exactly 157 primes, they all exceed \(W-359\). Let \(a_i\), \(0\le i<157\), be the first 157 positive offsets for integers coprime to 30 after \(W-359\). The \(i\)-th actual prime is at least \(W-359+a_i\). Each period of length 30 contains eight offsets, separated by at least two inside the period. Thus \(a_{8j+r}\ge30j+2r+1\) for \(0\le r<8\). Summing gives \(\sum a_i\ge45131\), and \(1\le a_i\le600\). The log saturation of the remaining primes is at most the sum of their \(1/(p-1)\). Since \(|a_i-360|\le359\) and \(359^2<W-359\),
\[
 \frac1{W+a_i-360}
 =\frac1W+\frac{360-a_i}{W^2}
 +\frac{(a_i-360)^2}{W^2(W+a_i-360)}
 <\frac1W+\frac{361-a_i}{W^2}.
\]
So the log saturation is less than \(157/W+11546/W^2\). The needed log increase \(\log(W/(W-157))\) exceeds \(157/W+(157^2/2)/W^2\). Since \(157^2/2=12324.5\), the actual support needs at least 158 remaining primes.

The same reasoning at \(H=3^55^2=6075\), \(\sigma(H)=11284=4\cdot7\cdot13\cdot31\), excludes excess 2 modulo 8 and 22 modulo 13. Among positive \(d\equiv2\bmod8\), the first value that is six times a square at the three odd prime divisors is 26. Here \(H7^2\) and \(H13^2\) are abundant, so \(7,13\nmid d\), and the least remaining \(d\) is 34. The resulting rank is at least 17 with threshold \(s(H)-45=5164\). These conclusions persist at \(a\equiv5\bmod12,\ b\equiv2\bmod6\) with the increasing threshold \(s(H)-45\).

One can force all \(d\le T\) to fail on subclasses of this same exponent family. Take a prime \(\ell>\max(T,5)\) with \(\ell\equiv3\bmod4\) and \(\ell\equiv1\) at every odd prime dividing 3 or at most \(T\). Require \(a+1\) to be a multiple of both 6 and \(\operatorname{ord}_\ell(3)\), with \(v_2(a+1)=1\). This is possible because \(v_2(\ell-1)=1\). For \(d=2t\equiv2\bmod8\) one has \(3t\equiv3\bmod4\). Hence
\[
       (6d/\ell)=(3t/\ell)=(-1/(3t))=-1,
\]
although \(6d\equiv(6z)^2\bmod\ell\) would be required. This proves arbitrarily large forced exterior ranks also on coprime kernel-three seeds.

## Two character extensions to other fixed kernels

Let a fixed finite support \(P\) have a proper-divisor middle \([c,s(H)-c]\) at all sufficiently deep exponent vectors, with maximum subset-sum spacing \(L\). Suppose \(2-1/p_2<J(P)<2\), as in the director's theorem, and fix a nonempty odd squarefree kernel \(s\) supported on \(P\). Choose exponents with the parity specified by \(s\) and take the remaining exterior exponents even. Every prefix \(W=s z^2\) then has the same kernel. Here and below all auxiliary primes are taken larger than the seed bases, the proposed upper bound \(T\), and the finite fringe bound \(c\).

The director's general construction excludes every \(0<E<c\) using a prime \(\ell_0\equiv7\bmod8\) that is \(-1\) at each odd prime dividing \(s\) or less than \(c\). Reciprocity gives \((-2sE/\ell_0)=-1\). To rule out all \(d\le T\) when \(u\nmid\sigma(N)\), let \(u\) be the largest prime dividing \(s\). Then \(u\nmid d(W)\), since \(u\mid W\) and \(\sigma(W)\mid\sigma(N)\). Choose \(\ell_1\equiv7\bmod8\), \(-1\) at each other odd prime dividing \(s\) or at most \(T\), and \(-w\bmod u\) for any nonresidue \(w\bmod u\). This gives \((2sd/\ell_1)=-1\). The choice \(1\bmod u\) works precisely for \(u\equiv3\bmod4\). Both specified progressions are reduced, so Dirichlet applies. Force both primes into \(\sigma(u^{a_u})\) by taking \(a_u+1\) an even multiple of their orders. Each \(p\ne u\) may have \(a_p+1\equiv1\) or \(2\bmod u(u-1)\) according as \(a_p\) must be even or odd. The contributions to \(\sigma(H)\bmod u\) are then 1 or \(p+1\); in the latter case \(p\mid s\) and \(p<u\), so none vanishes. The \(u\)-block contributes 1. This only ensures \(u\nmid\sigma(H)\); the director's general theorem assumes \(u\nmid\sigma(N)\) as well. The scalar small example at \(s=u=3,T=5\) uses \(\ell_0=1847,\ell_1=79\), orders \(923,78\), and \((a,b)=(5537,2)\).

The scout's further criterion removes that scalar assumption when \(v_2(\sigma(W))=\nu\in\{2,3\}\). It is constant over every prefix, since the exterior exponents are even. Write \(d=2t\) with \(t\) odd. For \(\nu=2\), \(t\equiv s-2\bmod4\), hence \(st\equiv3\bmod4\). For \(\nu=3\), \(t\equiv s-4\bmod8\), hence \(st\equiv5\bmod8\). Choose \(\ell_1\equiv3\bmod4\), with residue 1 at all odd primes dividing \(s\) or at most \(T\) for \(\nu=2\), and residue 2 there for \(\nu=3\). In the first case \((st/\ell_1)=(-1/(st))=-1\). In the second, \((st/\ell_1)=(2/(st))(-1/(st))=-1\). Either conflicts with \(2sd\equiv(2s z)^2\bmod\ell_1\). Both signs allow common prime divisors of \(s\) and \(d\).

The valuation can be prescribed whenever \(\sum_{p\mid s}v_2(p+1)\le3\). For odd \(a_p\), its contribution is \(v_2(p+1)+v_2(a_p+1)-1\); even exponents contribute zero. Select \(\nu\in\{2,3\}\) at least as large as the sum of the \(v_2(p+1)\), and allocate the required increase to any one odd-exponent base. For any odd-exponent donor \(u\), the required \(\ell_0,\ell_1\) have \(\ell_i-1\equiv2\bmod4\). Their multiplicative orders can therefore be included in \(a_u+1\) without increasing its prescribed 2-adic valuation. No condition \(u\nmid\sigma(N)\) is needed in this case. The director's general centered-prime fold and reciprocal argument now give \(>T/(4L)\) exterior bases beyond \(H/(2L)\) after taking a sufficiently deep seed. The gcd-one assertion for the explicit \(3,5\) seeds was checked separately; no such assertion is implicit for an arbitrary support \(P\).

Run \(\texttt{python coprime-seed-characters.py}\) for the exact residue, rank and CRT checks. [Program](coprime-seed-characters.py) · [Output](coprime-seed-characters.txt)

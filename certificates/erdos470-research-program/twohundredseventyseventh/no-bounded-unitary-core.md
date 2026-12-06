# First abundance need not produce any small-deficiency proper divisor

Fix an integer modulus \(K\ge1\), a deficiency cutoff \(D\ge1\) and a prime floor \(Y\). For every fixed height \(e=3^j-1\), \(j\ge1\), there exist odd **strictly primitive abundant semiperfect** numbers of arbitrarily large rank of the form
\[
 N=P\prod_{p\in S}p^e,
\]
satisfying
\[
 E(N)\equiv2\pmod K,\qquad \gcd(N,\sigma(N))=1,\qquad
 \frac{E(N)}N\asymp_{K,e,P} (\log N)^{-e}.
\]
Every prime base exceeds \(Y\). Every nontrivial proper divisor \(U\), **whether or not unitary**, has absolute deficiency greater than \(D\). More quantitatively all such divisors simultaneously satisfy
\[
 2U-\sigma(U)\gg_{K,e} \frac{U}{(\log(2U))^{C_{K,e}}}
\]
for an effective choice of the exponent \(C_{K,e}\), and an implicit constant depending only on the indicated parameters. The construction can take \(e=2\), or choose \(e\) in advance to make the relative excess smaller than any prescribed fixed inverse power of the logarithm. It does not give exact excess two, or relative excess on the stretched-exponential scale.

This gives counterexamples to extracting a small-deficiency proper core from first abundance, a coprime divisor sum and **any preassigned finite excess congruence** alone. Their real semiperfection and the fact that \(E(N)\to\infty\) are essential scope. The result is not a counterexample to a theorem that independently uses weirdness or exact small excess.

## Choose the progression and tune the actual crossing

Set \(h=\operatorname{lcm}(3,K)\). Fix an odd prime \(P>\max(Y,D+1)\) with \(P\equiv-1\pmod h\). Choose the other primes in the same reduced class, all above \(P+1\). Since \(e\) is even, each tail input block and its divisor sum are one modulo \(h\). The singleton is minus one and its divisor sum zero, giving \(E\equiv2\pmod K\). For distinct primes \(p,q\) in this support, if \(q\mid\sigma(p^e)\) then either \(p\equiv1\pmod q\) and \(q\mid e+1\), or the nontrivial order of \(p\bmod q\) divides \(e+1=3^j\). Both are impossible for \(q\equiv2\pmod3\). No base divides its own divisor sum. Tail bases exceed \(P+1\), so cannot divide the singleton's divisor sum either.

Apply the finite-difference tuning construction of the [prior strict primitive square theorem](../literature/rough-primitive-squares.md), with the single changed target \(\log(2/I(P))\) for the sum of the tail log factors, where \(I(U)=\sigma(U)/U\). Its choice of a fixed progression is unchanged, and the modulus contains the radical of \(e+1\). In detail it uses log weights
\[
 w(x)=\log(1+x^{-1}+\cdots+x^{-e})
\]
on fixed-proportion subintervals of \([R/2,3R/4]\). Disjoint matched arrays with \(j\) offsets give positive increments comparable to the product of their offsets times \(R^{-j-1}\). The finest tier has spacing \(o(R^{-e})\); its total range absorbs the smaller increments in the preceding tier, and so on. The fixed baseline is \(O(1/\log R)\). A shell \([R/6,R/5]\) then provides more total increments, and the tail of individually optional progression primes in \((R^\gamma,R^\beta)\), fixed \(0<\gamma<\beta<1\), provides limiting weight \(\log(\beta/\gamma)/\varphi(h)>\log2\). The value \(\gamma\) can be fixed in terms of \(h\) alone. The prior proof gives gap at most \(1/(10R^e)\) throughout this range. It thus passes through the new target interval, which for fixed \(P\) lies above the vanishing baseline and has the same width. The tail prime support can be selected so that
\[
 \frac1{4R^e}<\log(I(N)/2)<\frac1{2R^e}.
\]
Every tail prime exceeds \(R^\gamma\) and is at most \(R\). The order-one tier forces \(\gg R/\log R\) bases in \([R/2,3R/4]\) into the chosen support. The [cubic auxiliary-modulus variant](unitary-cubic-variant.md) includes an explicit two-tier description at height two and a stronger pure residue certificate for unitary divisors; the main argument here requires no rank class or auxiliary modulus.

Any one-occurrence tail deletion loses more than \(1/(p^e I(p^e))>2/(3R^e)\) from the log index, by \(\log(1+x)>x/(1+x)\) and \(I(p^e)<3/2\). Deleting \(P\) loses a fixed positive amount, likewise above \(2/(3R^e)\) for large \(R\). Every proper divisor is below a one-occurrence deletion in divisibility order, so
\[
 \log(I(U)/2)<-1/(6R^e),\qquad 2U-\sigma(U)\ge U/(6R^e).
\]
This proves actual strict primitivity and supplies a lower normalized-deficiency bound valid simultaneously for every proper divisor. The shell gives \(\log N\gg_{K,e}R\), and \(\log N\ll_e R+\log P\) follows from the ordinary Chebyshev bound on the sum of log primes up to \(R\). The tuned surplus is \(E/N\asymp R^{-e}\), as claimed.

## No escape through smaller or nonunitary divisors

Let \(c>0\) be a sufficiently small absolute constant. If \(\log U\le c\gamma R^\gamma\log R\), the number of distinct tail bases of \(U\) is at most \(cR^\gamma\), because every such base exceeds \(R^\gamma\). Saturation gives
\[
 \log I(U)\le \log I(P)+2c,
\]
so choose \(c\) with \((4/3)\exp(2c)<3/2\). This gives \(2U-\sigma(U)>U/2\). The argument does not require that tail blocks appear at full height.

If instead \(\log U>c\gamma R^\gamma\log R\), then \(R^e\ll_{K,e}(\log(2U))^{e/\gamma}\). The lower bound from a one-occurrence deletion consequently gives
\[
 2U-\sigma(U)\gg_{K,e} U/(\log(2U))^{e/\gamma}.
\]
Together these prove the asserted simultaneous lower bound. The only nontrivial proper divisor without a tail prime is \(P\), whose deficiency is \(P-1>D\). Every other proper divisor exceeds \(R^\gamma\), eventually making the displayed lower bound larger than \(D\). In particular for every fixed \(\alpha<1\), sufficiently large nontrivial proper divisors of these examples cannot have deficiency \(O(U^\alpha)\) with a uniform constant.

## Actual semiperfection

Let \(H\) be the complete marked blocks from the selected high-density order-one tier and \(A=N/H\). The [dense-shell theorem and proper fold](../nonexistence/dense-dyadic-divisors.md) give a proper-divisor interval for \(H\) with lower endpoint \(g=O(R^3)\), and its proper-divisor total greatly exceeds \((R+2)g\). All primes of \(A\) are at most \(R\), so the cofactor fold attains \([g,\sigma(A)s(H)-g]\), where \(s(H)=\sigma(H)-H\). As \(A\) is strictly deficient and \(H\ge g\), the exact identity
\[
 E=\sigma(A)s(H)-H(2A-\sigma(A))
\]
puts \(E\) no higher than the upper endpoint, and the tuned lower bound \(E>N/(2R^e)\) puts it above \(g\). Hence \(N\) is semiperfect by complementing an excess representation. Its actual excess tends to infinity.

The finite-difference and dense-shell machinery are credited to the prior Scout and Team Nonexistence work. The director's extraction countercontrol combines the fixed singleton and the two size scales. [First-Abundance independent audit](large-unitary-deficiency-audit.md). [Finite arithmetic controls](check-unitary-control.py) exercise the congruences and size split, not the analytic existence claim.

# Optional cubic-residue certificate for large unitary deficiency (height two)

For every deficiency cutoff \(D\ge1\), modulus \(K\ge1\) and prime floor \(Y\), there are odd **strictly primitive abundant, semiperfect** integers \(N\) of arbitrarily large rank satisfying all of the following:

- \(N=P\prod_{p\in S}p^2\) with \(P\) one singleton prime, every base larger than \(Y\), and \(\gcd(N,\sigma(N))=1\).
- \(E=\sigma(N)-2N\equiv2\pmod K\), and \(E/N\to0\) along the constructed sequence.
- Every **nontrivial proper unitary divisor** \(U\) (that is, \(1<U<N\) and \(\gcd(U,N/U)=1\)) satisfies \(2U-\sigma(U)>D\).

The actual excess grows in these examples. The result rules out deducing a bounded absolute deficiency from strict first abundance, a coprime divisor sum, and any preassigned finite congruence at excess two, even together. It does not rule out a theorem at the **exact** excess two or one using weirdness or nonunitary divisors.

## Congruence design

Choose a prime \(\ell\equiv1\pmod3\), coprime to \(3K\), and larger than \(D^2+2D+4\). Let \(\zeta\) be a nonidentity cube root of unity modulo \(\ell\). Choose an odd prime \(P>\max(Y,D+1)\) with \(P\equiv-1\pmod{\operatorname{lcm}(3,K,\ell)}\). The other primes will all exceed \(P+1\) and \(Y\), and occupy the single reduced progression
\[
p\equiv-1\pmod{\operatorname{lcm}(3,K)},\qquad p\equiv\zeta\pmod\ell.
\]
We will use a number of such primes divisible by three. These choices are possible by CRT and the prime number theorem in fixed progressions.

Every square block from the progression has input and divisor sum congruent to one modulo \(K\), and the singleton has input \(-1\) and divisor sum zero there. Thus \(E\equiv2\pmod K\). Modulo \(\ell\) the tail input is also one because its rank is divisible by three, and every square divisor sum is zero. So in fact \(E\equiv2\pmod{K\ell}\). The coprimality is exact, not just a test at those moduli: every base is \(2\bmod3\), while a prime factor \(q\ne3\) of \(1+p+p^2\) has \(q\equiv1\pmod3\) by multiplicative order. The square-block divisor-sum factors therefore contain none of the bases of \(N\). The only remaining factor to check is \(P+1\), not divisible by \(P\) or by any tail base larger than \(P+1\).

Once strict primitivity holds, every proper unitary \(U\) is deficient. The singleton alone has deficiency \(P-1>D\). Every other nontrivial unitary divisor has at least one tail block, so \(\sigma(U)\equiv0\pmod\ell\). Its deficiency \(d(U)\) satisfies
\[
 d(U)\equiv 2\zeta^j\pmod\ell\quad(P\nmid U),\qquad
 d(U)\equiv-2\zeta^j\pmod\ell\quad(P\mid U),
\]
for some \(j\). At \(j=0\), the positive residue \(-2\) is \(\ell-2>D\); the residue \(2\) cannot give a small positive deficiency because \(U\) is a square then, and its deficiency is odd. At \(j=1,2\), a value \(1\le d(U)\le D\) would force \(\ell\mid d(U)^2+2d(U)+4\) or \(\ell\mid d(U)^2-2d(U)+4\), both positive integers less than \(\ell\). This is impossible.

## Strict first crossing inside the prescribed progression

The tuning adapts the [earlier finite-difference construction](../literature/rough-primitive-squares.md), but uses only exponent two, a fixed singleton, and a rank class modulo three. Here are the details of the changes and the precise log gap. Fix \(P\) and the progression above. For a large scale \(R\), write \(L=\log R\) and
\[
w(x)=\log(1+x^{-1}+x^{-2}).
\]
On fixed proportion subintervals of \([R/2,3R/4]\), \(-w'(x)\asymp R^{-2}\) and \(w''(x)\asymp R^{-3}\). Each such interval has \(\asymp R/L\) progression primes. All big-O constants in this construction may depend on the fixed progression and \(P\).

* On a first subinterval group increasing primes into blocks of size \(2J_1\) with \(J_1=\lceil L^3\rceil\). Pair positions \(i\) and \(i+J_1\) inside each complete group. There are \(\gg R/L\) disjoint pairs, with gap at least \(J_1\). Their total gap is \(O(J_1 R)\), since any successive spacing is counted at most \(J_1\) times. Retain a positive fraction with gaps \(O(L^4)\). Choosing one prime per pair gives independent positive log increments of size at most \(O(L^4/R^2)\), with total at least \(\gg L^2/R\).
* On another such subinterval, pair consecutive primes disjointly and retain many pairs with gap \(O(L)\) by the same spacing budget. Some common gap \(h\) occurs in \(\gg R/L^2\) pairs. Sort their starts, group into blocks of size \(2J_2\) with \(J_2=\lceil L^8\rceil\), and match starts offset by \(J_2\) positions. Keep a positive fraction whose start separation \(k\) is \(O(L^{10})\); all are at least \(J_2\). These produce disjoint quadruples \(x,x+h,x+k,x+k+h\). Either diagonal selects two primes, and the increments of log weight are the positive second differences, \(\asymp hk/R^3\). Their maximum is \(O(L^{11}/R^3)=o(R^{-2})\), and their total is \(\gg L^6/R^2\).

Begin with the lighter choice on each pair and quadruple. This has rank fixed regardless of subsequent choices, and its total log weight is \(O(1/L)\). Add at most two fixed progression primes from a reserved subinterval between \(4R/5\) and \(9R/10\) to make that rank zero modulo three. Add the positive increments of the second tier first, then the first tier. The second tier yields subset sums with maximum consecutive spacing at most \(1/(10R^2)\) for large \(R\); the first tier's individual increments are smaller than the total height of the second tier, preserving that spacing by concatenating translated intervals padded by the allowed gap.

Adjoin individually optional **triples** of progression primes from \([R/6,R/5]\), taking all or none in each triple. Their individual weights are \(O(1/R)\), below the previous budget, and their total is \(\gg1/L\). Finally use optional disjoint triples from \((R^\gamma,R^\beta)\), where \(0<\gamma<\beta<1\) are fixed, chosen so that the progression's reciprocal sum on that band tends to a value strictly larger than \(\log(2/I(P))\). This is possible by Mertens in the fixed progression, as the limit is \(\log(\beta/\gamma)/\varphi(\operatorname{lcm}(3,K,\ell))\). The individual weights are \(O(R^{-\gamma})\), below the previous budget. Grouping into triples discards at most two primes per optional tier and does not change its mass order. All choices preserve rank zero modulo three, and all the intervals used are disjoint for sufficiently large \(R\).

The attainable log weights have gap at most \(1/(10R^2)\), and pass through the target interval
\[
\left(\log(2/I(P))+\frac1{4R^2},\ \log(2/I(P))+\frac1{2R^2}\right).
\]
Choose one actual weight there and form \(N=P\prod p^2\). Its excess is positive. Removing one occurrence of a tail prime decreases \(\log I\) by more than \(1/(2R^2)\), and removing the singleton decreases it by a fixed positive amount. Thus all proper divisors are strictly deficient. The selected shell at the first tier always includes \(\gg R/L\) distinct primes, so the rank is unbounded. Also \(E/N\asymp R^{-2}\).

## These controls are semiperfect

Take \(H\) to consist of the complete square blocks selected in the first dyadic tier and \(A=N/H\). The [dense-shell divisor-sum theorem](../nonexistence/dense-dyadic-divisors.md) supplies a proper-divisor center of \(H\) starting at \(g=O(R^3)\), since the shell contains \(\gg R/\log R\) bases between \(R/2\) and \(R\). Its proper-divisor total greatly exceeds \(g(R+2)\). As every base of \(A\) is at most \(R\), the existing cofactor fold gives the proper-divisor interval \([g,\sigma(A)s(H)-g]\) in \(N\), where \(s(H)=\sigma(H)-H\). The proper cofactor \(A\) is deficient, hence the exact identity
\[
 E=\sigma(A)s(H)-H(2A-\sigma(A))
\]
puts \(E\) below its upper endpoint. The tuned lower bound \(E>N/(2R^2)\) puts it above \(g\). Thus \(E\) has an omission certificate and \(N\) is semiperfect. In particular the controls do not have actual excess two; that exact value would not be a sum of distinct odd divisors.

The finite-difference and shell machinery is credited to the prior scout and Team Nonexistence work. The director's new ingredients are the cubic output residue, arbitrary prescribed supplied modulus, and rank-preserving construction for the bounded-unitary-deficiency obstruction. [Independent audit](large-unitary-deficiency-audit.md). [Finite arithmetic controls](check-unitary-control.py) do not replace the asymptotic proof.

# Strictly primitive abundant squares with growing least prime

**Theorem.** For every fixed even \(e\ge2\), take a positive integer \(h\) divisible by the radical of \(e+1\). Put \(\lambda=2^{\varphi(h)}\). For every \(\epsilon>0\) there are odd integers
\[
     N=\prod_{p\in S}p^e,\qquad p\equiv-1\bmod h,\qquad
     P^+(N)< P^-(N)^{\lambda+\epsilon},
\]
with \(P^-(N)\) arbitrarily large, such that \(N\) is strictly primitive abundant, semiperfect, and \(\gcd(N,\sigma(N))=1\). In fact \(N\equiv\sigma(N)\equiv1\bmod h\). For any sequence of abundant integers with all primes in this progression and least prime tending to infinity, arbitrary exponents allowed,
\[
                   \liminf\frac{\log P^+(N)}{\log P^-(N)}\ \ge\ \lambda.
\]
All prime factors of \(\sigma(N)\) are \(1\bmod3\) in the subclass \(e=3^j-1,\ h=3\).

Consequently there are strictly primitive abundant semiperfect squares with least prime tending to infinity, **every exponent tending to infinity**, coprime divisor sum and \(\log P^+/\log P^-\to4\). Every auxiliary \(2\bmod3\) is absent from the divisor sum of every full-prime-block seed of these examples. Given any fixed finite set of auxiliary primes one can instead include their product in \(h\), excluding them all. The canonical pair in the fixed-support square theorem is \(2\bmod3\) when \(T\ge3\). Thus the moving-support examples can escape all its canonical prime-output conditions even at high exponents. These are positive semiperfect controls; they do not construct odd weird squares. Four is sharp **within the progression \(2\bmod3\)**.

## Coprimality and the sharp exponent for a progression

Take all primes greater than \(h\). Each selected \(q\) has \(\gcd(q-1,e+1)=1\), since an odd prime \(r\mid e+1\) gives \(q-1\equiv-2\bmod r\). If \(q\mid\sigma(p^e)\) for another base \(p\), either \(p\equiv1\bmod q\) and \(q\mid e+1\), or the order of \(p\bmod q\) is a common factor of \(e+1\) and \(q-1\) greater than 1. The former also cannot occur because every \(q\) exceeds \(h\) and the prime divisors of \(e+1\) are in \(h\). Its own Euler factor is 1 modulo \(q\). This proves the gcd condition. Each \(p^e\) and each \(\sigma(p^e)\) is 1 modulo \(h\), using the alternating sum of \(e+1\) terms. If \(e+1\) is a power of 3, the same order argument for any prime divisor of \(\sigma(p^e)\) gives residue 1 modulo 3, with the prime 3 itself already excluded.

For fixed \(A>1\), Mertens' theorem for this one reduced progression gives
\[
 \sum_{\substack{Y<p\le Y^A\\p\equiv-1\bmod h}}-\log(1-1/p)
       =\frac{\log A}{\varphi(h)}+o(1).
\]
This follows by partial summation from the prime number theorem in the fixed progression; replacing \(1/p\) by its log factor costs \(O(1/Y)\). The same holds with the left endpoint included. The right side is smaller than \(\log 2\) in the limit for \(A<\lambda\), proving the lower bound on the limiting exponent. Germane published estimates include the standard PNT in progressions and its Mertens consequence. [Montgomery and Vaughan, *Multiplicative Number Theory I*, Chapter 11](https://doi.org/10.1017/CBO9780511618314)

## Strict first crossing at precision \(R^{-e}\)

The earlier scout construction for first nondeficient prefixes used matched prime pairs and quadruples for a saturated weight at precision \(R^{-2}\); its terminal prime there was a singleton and strict primitive abundance was not asserted. Here finite differences of orders \(1,\ldots,e\) give the precision needed for genuine one-exponent deletions. All implied constants below may depend on fixed \(e,h,\epsilon\). Earlier two-scale prime selection

Choose fixed \(0<\gamma<\beta<1\) with \(\beta/\gamma>\lambda\) and \(1/\gamma<\lambda+\epsilon\). Let \(R\) tend to infinity through even integers and set \(L=\log R\). Write
\[
                     w(x)=\log(1+x^{-1}+\cdots+x^{-e}).
\]
For every fixed \(j\ge1\), \(w^{(j)}(x)=(-1)^jj!x^{-j-1}+O_{e,j}(x^{-j-2})\). One derivation expands \(-\log(1-1/x)+\log(1-x^{-e-1})\) at infinity. On any fixed \([\alpha R,\beta'R]\) with \(0<\alpha<\beta'\), these derivatives have constant sign for large \(R\) and magnitude comparable to \(R^{-j-1}\).

We use \(e\) disjoint fixed-proportion subintervals in \([R/2,3R/4]\), one for each order \(j\). At each \(j\) and for any prescribed \(G>0\), disjoint groups of primes supply independent binary choices with the following bounds:
\[
 \text{largest individual weight increment}\ \ll L^{C_j}R^{-j-1},
 \qquad \text{sum of increments}\ \gg L^G R^{-j}.
\]
The exponent \(C_j\) is finite and may depend on \(G\). For \(j=1\), every available binary choice selects one prime, and there are \(\gg R/L\) such choices.

To prove these bounds start with the \(\gg R/L\) single prime points in the chosen interval and progression. Build shape-identical, pairwise disjoint sets of \(2^{j-1}\) primes of the form \(x+\sum_{i<j}\eta_i h_i\), \(\eta_i\in\{0,1\}\). At the initial dimension zero there are no offsets. If there are \(n\gg R/L^b\) disjoint sets of the current shape, pair consecutive starting points. The sum of the gaps in these disjoint pairs is \(O(R)\), so \(\gg n\) gaps are \(O(L^b)\). By pigeonholing their integer values, one gap \(h\ll L^b\) occurs in \(\gg R/L^{2b}\) pairs. Merging those pairs yields the next common shape. Their prime entries remain distinct. This finite induction gives \(n\gg R/L^b\) sets at dimension \(j-1\), with all offsets bounded by fixed powers of \(L\).

For the last offset put \(k=\lceil L^{b+G}\rceil\). Sort the \(n\) starts into full groups of \(2k\), discarding fewer than \(2k=o(n)\). In each group pair the first \(k\) starts with the starts \(k\) places later. Each difference \(h_j\ge k\), and the sum of all differences is \(O(kR)\), since no gap between consecutive starting points occurs in more than \(k\) of these intervals. Keep \(\gg n\) pairs with \(h_j\ll kL^b\). In each resulting \(j\)-dimensional set, choose either the vertices with an even or the vertices with an odd number of offsets. The absolute difference of the two weight sums is the integral of \(\lvert w^{(j)}\rvert\) over a box of side lengths \(h_1,\ldots,h_j\), evaluated at \(x\) plus the sum of the integration coordinates. It is comparable to \((\prod h_i)R^{-j-1}\). The upper bound follows from the fixed powers of \(L\). Summing the lower bound \(k R^{-j-1}\) over \(\gg R/L^b\) choices proves the second assertion.

Choose \(G_1=2\), and then choose \(G_{j+1}>C_j+2\) after fixing the constants for order \(j\). Start with the lighter option in every set over all tiers. Their total baseline weight is \(O(1/L)\), since every vertex is a distinct prime in \([R/2,3R/4]\). Add the binary increases in reverse tier order. Each finest-tier increase is less than \(\delta=1/(10R^e)\) for large \(R\). At every subsequent tier each individual increase is smaller than the total available in the preceding finer tier. A finite set of subset sums with maximum adjacent spacing at most \(\delta\), total available length \(W\), retains that spacing on adjoining an increment \(v\le W+\delta\): compare its \([0,\delta]\)-translates with their translates by \(v\). Thus all attainable increases have spacing at most \(\delta\).

Next adjoin individually optional progression primes in \([R/6,R/5]\). Their weights are \(O(1/R)\), smaller than the available total from order 1. Their total is \(\gg1/L\). Finally adjoin individually optional progression primes in \((R^\gamma,R^\beta)\), disjoint from all the other ranges for large \(R\). Every such weight is \(O(R^{-\gamma})\), so the spacing bound persists. Their total tends to \(\log(\beta/\gamma)/\varphi(h)>\log 2\). Baseline plus attainable increases now crosses the entire interval
\[
      \left(\log2+\frac{1}{4R^e},\ \log2+\frac{1}{2R^e}\right)
\]
with maximum gap below its length. Choose any actual attainable value in this interval. It equals \(\log I(N)\) for the selected primes at exponent \(e\). Every base is above \(R^\gamma\) and at most \(R\), giving the stated prime bounds. On deleting one occurrence of a prime \(p\), the loss in log index is
\[
       \log\frac{I(p^e)}{I(p^{e-1})}
       >\frac1{p^e I(p^e)}>\frac{1-1/p}{p^e}>\frac1{2R^e}.
\]
Hence every such deletion, and therefore every proper divisor, is strictly deficient. Also \(E=\sigma(N)-2N>N/(2R^e)\).

## Actual semiperfection

The order-one choices already force \(\gg R/L\) distinct primes in \([R/2,3R/4]\) into every selected product. Let \(H\) consist of their full powers and \(N=AH\). Put \(Y=R/2\). The elementary dense-shell theorem of Team Nonexistence gives the middle \([g,s(H)-g]\) for the proper-divisor sums of \(H\), \(g=5Y^3\), since the number of selected primes exceeds \(100Y^{3/4}\) eventually. The complement \(A\) is deficient by strict primitivity; the shell alone has log index \(O(1/L)\) and \(A>1\). Also \(H\ge g\) and \(g(P^+(A)+2)\le s(H)+1\), since \(P^+(A)\le R\) and \(s(H)\ge H/R\) grows faster than any fixed power of \(R\). The earlier cofactor fold therefore attains \([g,\sigma(A)s(H)-g]\) in proper divisors of \(N\). Its upper endpoint exceeds or equals \(E\) by
\[
                   E=\sigma(A)s(H)-H(2A-\sigma(A)).
\]
The lower inequality follows from \(E>N/(2R^e)>g\) for sufficiently large \(R\). Complementing this representation of \(E\) represents \(N\). This use of the genuine excess and a dense shell parallels Team Nonexistence's earlier semiperfect squarefree controls. [Elementary shell and arbitrary cofactor fold](../nonexistence/dense-dyadic-divisors.md) · Earlier tuned squarefree family

Taking \(e_j=3^j-1,\ h=3,\ \epsilon_j\downarrow0\) and choosing the least prime of the \(j\)-th individual solution above \(j\) proves the diagonal statement. No uniform rate of growth of \(e\) relative to the least prime is used.

## A real one-prime completion of a centered moving seed

First, every odd abundant integer with least prime \(p_1\ge5\) contains a prefix of its actual bases, in increasing order, whose saturated product is strictly between \(2-1/p_2\) and 2, where \(p_2\) is its second prime. Its whole support has saturated product \(>2\). Equality at a prefix is impossible because its largest numerator prime divides no denominator factor. The first crossing prime \(r\) exceeds \(2p_2\). For \(p_2\ge11\), using even every odd integer from \(p_2\) through \(2p_2-1\) gives an upper bound
\[
 \frac54\prod_{\substack{p_2\le n<2p_2\\2\nmid n}}\frac n{n-1}
 \le \frac54\sqrt{\frac{2p_2-1}{p_2-2}}<2,
\]
by telescoping \(n/(n-1)<\sqrt{n/(n-2)}\). For \(p_2=7\), the prime factors through 14 give only \(5005/2880<2\). Immediately before the crossing the saturated product therefore exceeds \(2(1-1/r)>2-1/p_2\). The supply of eligible supports by itself presents no obstruction for growing least prime.

For the constructed \(h=3,\ e=3^j-1\ge8\) controls, choose \(\gamma\) also to satisfy \(\gamma e>1\), possible since \(1/e<1/4\). If \(J(S)\) is the saturated product on the full support, then
\[
 0<\log J(S)-\log I(N)
 =\sum_{p\in S}-\log(1-p^{-e-1})
 \ll_e \sum_{n>R^\gamma}n^{-e-1}=o(1/R).
\]
The chosen \(\log I(N)-\log2\) is also \(o(1/R)\). Deleting any one saturated factor, with log weight greater than or equal to \(1/R\), therefore leaves a saturated product strictly below two. In particular the prefix above is **all but the largest base** \(r=P^+(N)\). Its unitary seed \(Q=N/r^e\) is coprime to its own divisor sum, has \(2-1/p_2<J(\operatorname{supp}Q)<2\), and has an actual strictly primitive abundant square completion with just one new prime base.

The proper-divisor center of this particular \(Q\) also exists at the actual exponents. Retain the order-one reserve shell after discarding \(r\), if present. It still contains \(\gg R/\log R\) primes, supplies the center with \(g=5(R/2)^3\), and gives a starting block \(W\) with \(s(W)/W\gg1/\log R\). In particular \(s(W)\ge W/R\) grows faster than every fixed power of \(R\). Attach every other full prime block of \(Q\). At each attachment \(R^\gamma<p\le R\), \(s(W)/W\) can only grow, and both
\[
                pg\le s(W)-2g+1,\qquad (1+p)s(W)-2g+1\ge W
\]
hold for large \(R\). The first inequality joins the scaled rows of the old proper divisors, which have normalized gaps at most \(g\). The second fits each additional top coin \(W,pW,\ldots,p^{e-1}W\) after the rows have joined: the existing central length is at least \(p^{e-1}((1+p)s(W)-2g+1)\). Thus the whole proper center \([g,s(Q)-g]\) is verified by the director’s full-row fold. No unverified exponent threshold for this moving support is needed. Its only exterior prime is smaller than the join threshold, and the completion is semiperfect. Its Euler factors exclude all auxiliary primes \(2\bmod3\) throughout. Full-row method

## Finite true controls

Team Existence previously identified and certified \(342225=3^4\,5^2\,13^2\) as the sole odd strictly primitive abundant square through reduced abundancy denominator two million. It is semiperfect, with \(\gcd(N,\sigma(N))=3\). Its exact \(3^45^2\) seed meets the small square character test; \(13\) qualifies for the center fold. This illustrates why the forced-exterior conclusion there requires weirdness. Earlier enumeration and omission

A separate square with 36 distinct bases takes every prime \(2\bmod3\) from 5 through 353 except 251, then adds 383, and squares their product. The program checks true strict primitivity at every one-prime deletion, actual positive excess, and \(\gcd(N,\sigma(N))=1\). At \(H=(5\cdot11\cdot17)^2=874225\), direct sums of its 26 proper divisors include \([476,391060]\), with \(s(H)=391536\) and maximum spacing 5. Using 67 distinct cofactor divisors in a divisibility chain, the exact checker reconstructs 277 distinct proper divisors summing to the 143-digit excess. Each line of the certificate names a chain layer and its selected core divisors; both the divisor property and the exact sum are tested by integer arithmetic. Program · Exact numerical result · All 277 omitted divisors in factored form

# A wider denominator chain and the first prime beyond it

Nonexistence I, December 7, 2026. In the director's mixed-residue sublinear-span setting, write \(N=Kpuz\), \(D=2K-\sigma(K)>0\), \(D\mid K\), \(A=K/D\), \(S=2A-1\), \(T=puz\), \(E=\sigma(N)-2N=De>0\). Take \(45\mid D\), \(S\to\infty\), three distinct fresh odd singleton primes and \(w=z-p=o(S)\). The denominator results assume the full divisors of \(K\) supply every \(Dj\), \(0\le j\le S\). By the director's theorem, a missed actual excess has \(p,u,z\sim3S\), \(S<e\le(8/5+o(1))S\), and the two like-residue primes \(x_1,x_2\) are both twice the other prime \(y\) modulo \(m=3^{v_3(D)}5^{v_5(D)}\), or both satisfy its inverse orientation. [Physical 3- and 5-part](../../actual-excess-directive/angular/order/fractional-lift.md)

## Independent audit of Nonexistence II

I received the chain statement before reading its proof. I independently derived the earlier composite-factor transfer with equal-coefficient rows. I have now checked II's proof of the \(P/31\) cutoff, including the finite seed and the unbounded-rank estimates. Its \(q\)-level descent charges \(cC/[P(q-1)]\) once at a new prime, including all heights. In the two-back estimate the two indices separately range over distinct primes, so the Cauchy–Schwarz comparison is valid without assuming a bound on a prime reciprocal sum. The smallest raw width after division by \(c=5\) exceeds \(P/31\). At the physical lift, the extra \(Q/9\) for \(c=5\) is distinct from every divisor of \(Q/5\). The sum of the two selected numerators divided by \(Q\) lies strictly between \(0.29\) and \(0.301\), with constants independent of rank and heights. Multiplication by the actual exterior weights introduces only a uniform \(o(S)\). These arguments use the foregoing general mixed-span hypotheses, including the actual residual band, even though II states its chain on the first variance band. Dot's independent stress test is a separate assignment. [II's proof](../../first-abundance/actual-excess-ii/denominator-chain.md) · [Earlier independent composite transfer](coprime-factor-physical-lift.md)

## Separating the intervals for residue supply and for the physical shift

For \(m\ge100000\) put \(P_0=m\). For distinct fresh primes \(q_j\ge7\) dividing \(D\), allow any \(1\le h_j\le v_{q_j}(D)\), set \(P_j=P_{j-1}q_j^{h_j}\), and assume
\[
                   q_j\le (4/25)P_{j-1}.
\]
At a miss the original labeled orientation holds modulo every \(P_j\), so \(2P_j\mid x_1-x_2\). More generally, for every fixed \(\theta<1/6\), \(0<\theta\), the cutoff \(\theta P_{j-1}\) works once \(m\) is sufficiently large depending only on \(\theta\). All chain lengths and heights are allowed. The new cutoff is already larger when no auxiliary factor of \(A\) is used.

Put \(c=3\) when \(27\mid m\), otherwise \(c=5\). Keep two intervals at \(P\). Start the wider interval at the smooth seed for \(m\), and the second at the same seed for \(m/c\). The seed for a 3,5-smooth \(45\mid n\) has integer endpoints \(\lceil29n/90\rceil,\lfloor22n/45-1\rfloor\). Both intervals consist of sums of actual divisors of \(P\). In the second interval reserve \(P/9\) whenever \(c=5\). At its seed this follows from the smaller 5-valuation in \(m/c\).

Given representatives of every residue modulo \(q\) using divisors of \(P\), all in \([0,C]\), either interval \([L,R]\) lifts at arbitrary height \(h\) to
\[
 [q^hL+C(q^h-1)/(q-1),\,q^hR].
\]
Successively subtract an available representative of the current residue and divide by \(q\), leaving a top integer in \([L,R]\). Low digit levels have valuations \(0,\ldots,h-1\), and the top has valuation at least \(h\). The reserved \(Pq^h/9\) could occur only from the top divisor \(P/9\), which was already reserved. Thus lower digits may use the full prior denominator even when they include its full 5-valuation. Each normalized lower endpoint \(L/P\) increases by at most \(C/[P(q-1)]\). The corresponding upper endpoint stays fixed.

The wider interval supplies the residues. If \(q\le4m/25\), multiply 45 by available 3's and 5's to obtain \(n'\mid m\) between \(6(q+2)\) and \(30(q+2)\). Indeed \(m\ge6(q+2)\) for the indicated \(m,q\). Its smooth interval has at least \(q\) consecutive integers, each at most \(19q\). If \(q>4m/25\) and \(q\le4P_{j-2}/25\), use the wider interval two steps back with \(C\le(22/45)P_{j-2}\). Otherwise use that interval one step back. Both latter cases have \(j\ge2\). The full lifetime drift in units \(L/P\), for either interval, is bounded by
\[
 \frac{19}{m}(7/6)^2
 +\frac{22}{45}\sqrt{\frac1{9\cdot15000}}
 +\frac{22}{45}\frac7m\frac76 < 0.00164 .
\]
The first term sums the geometric growth \(P_{j-1}\ge 7^{j-1}m\). For the second, the distinct earlier odd primes give \(\sum q_{j-1}^{-2}\le \frac14\sum_{k\ge3} k^{-2}\le1/9\), while all these new \(q_j>16000\) have \(\sum(q_j-1)^{-2}<1/15000\). In the last case \(q_j>4P_{j-2}/25\) implies \(1/(q_j-1)\le7/P_{j-2}\). The wider lower endpoint is now below \(0.324P\) and its upper endpoint exceeds \(0.48886P\). Its width exceeds \(4P/25\), closing the induction. For the second bank \(cL/P<0.331\), \(cR/P>0.48878\).

For an arbitrary fixed \(\theta<1/6\) replace \(4/25\) throughout by \(\theta\). The first range admits \(n'\) for \(m(1-6\theta)\ge12\). In the second range the reciprocal square sum for new primes is \(O_\theta(1/m)\), and in the third \(1/(q_j-1)=O_\theta(1/P_{j-2})\). The total drift is \(O_\theta(m^{-1/2})\). Thus the wider normalized width is at least \(1/6-O_\theta(m^{-1/2})>\theta\), while the two endpoint margins of the second interval stay bounded below.

At \(q\le m/31\) II's static theorem already fixes the whole power and Chinese remaindering joins it to the previous modulus. For \(q>m/31\), at a first breaking height \(t\) let \(V=Pq^{t-1}\), \(Q=qV\); after swapping the pair if required its ratio is \(2+bV\bmod Q\) with \(q\nmid b\). In both rows take the second bank at \(Q\), adding the reserved \(\Delta=Q/9\) to the second row when \(c=5\), with \(\Delta=0\) at \(c=3\). Choose \(h=9Q/(20c)\). Round \(3h+\Delta\) to the nearest multiple \(\ell V\) and move both centers \(h,h+\Delta\) by one third of the rounding displacement. Round \(i\) at the first center to \(-\ell/b\bmod q\), and set \(j=\ell V-2i\). Both move from their initial centers by at most \(Q/(6q)+q\). This is less than \(Q/10000\) since \(q>m/31,\ P\ge m\). The upper bank margin alone exceeds \(Q/200\) and the lower margin is larger. Then \((2+bV)i+j\equiv0\bmod Q\), and
\[
 \left|(i+j)/Q-9/(10c)-\Delta/Q\right|
 \le 1/(3q)+1/(2P)<1/8000.
\]
Thus \(0.29<(i+j)/Q<0.301\). Multiplying each constituent by \(D/Q\) and its own exterior prime gives distinct proper divisors of \(N\). Their total in \(D\)-units is an integer strictly between \((3/5+\epsilon)S\) and \((1-\epsilon)S\) for a fixed \(\epsilon>0\). The free unit row supplies the remainder of the actual \(e\), a contradiction.

## A first prime beyond the denominator scale

At a resulting modulus \(P_*\), one may subsequently absorb distinct \(q>m/31\) dividing \(D\) at arbitrary available heights, even when \(q\) exceeds \(P\). At each such step it suffices that the divisors of the \(q\)-free part of \(AP\) supply all residues modulo \(q\) with representatives in \([0,19q]\). The same labeled ratio and exterior gap divisibility hold throughout every such continuation.

In fact at denominator \(Q=Pq^t\), every \(d\mid AQ\) gives a physical core divisor \((D/Q)d\mid K\). At lower levels use the \(q\)-free representatives just postulated. At the top use the previous second bank. A top divisor already containing \(q\) simply has valuation above \(t\) after scaling. Distinctness from the lower levels and the exclusion of \(Q/9\) persist. The entire additional lower drift is bounded by \(19(7/6)^2/P_*\), even with arbitrarily many distinct new primes. In particular \(cL/P<1/3\) still holds with the explicit initial cutoff, and the physical proof above applies unchanged. The same proof covers each such step separately at \(P=m\), so simultaneous lcm conclusions do not require a prescribed order.

Two sources of the required representatives use actual factors of \(A\).

- The full 3,5-part \(H=3^{v_3(K)}5^{v_5(K)}\) divides \(AP\). Every fresh \(q\) with \(6(q+2)\le H\) has representatives bounded by \(19q\) by the same \(n'\) construction inside this larger physical block. Thus even \(q>3\sigma(P)\) can be forced into the ratio if extra 3- or 5-powers occur in \(A\). II's equal-residue obstruction at that size concerned the smaller prescribed alphabet.
- If a \(q\)-free \(H\mid AP\) has a proper-divisor interval \([23,s(H)-23]\), where \(s(H)=\sigma(H)-H\), every \(q\le s(H)-45\) has representatives at most \(q+22\). Starting with the full physical 3,5-part when \(v_3(K)\ge4,\ v_5(K)\ge2\), the earlier full-fringe theorem lets one adjoin the whole height of each fresh \(r\mid K\) satisfying \(r\le s(H)-45\). Primes contributed by \(A\) but absent from \(D\) cost no denominator. For a prime in \(D\), first absorb its whole deficiency height (the static theorem suffices below \(m/31\)), then append its entire physical height to \(H\). This preserves \(H\mid AP\). [Director's smooth fringe and earlier folding argument](../three-five-full-fringe.md)

There is an additional consequence for a least odd weird input. Here strict primitivity gives \(\sigma(r^a)<U=\sigma(N)/E=1+2AT/e=O(S^3)\) at every full prime power \(r^a\parallel N\), by deleting one factor \(r\). The odd normalized core is square, so every core prime is \(<\sqrt U=O(S^{3/2})\). Suppose the folded physical prefix from the preceding paragraph reaches \(s(H)\ge p+45\). Its prefix is deficient, so \(H>s(H)\), and the smaller exterior \(p\sim3S\) folds first. The new proper mass is \(s(Hp)=p\,s(H)+\sigma(H)\gg S^2\). Every remaining core base and both other exterior bases are then below the cutoff. Every proper intermediate prefix is deficient by strict primitivity, so the complete proper fringe reaches \(N\). We have \(E=De>23\) and \(s(N)-E=N>23\), so the physical proper divisors represent the actual excess. Hence a miss under this initial fringe hypothesis must stall before the first exterior can enter. This combines the established fringe and deletion lemmas; neither the raw fringe nor the deletion identity originated in this calculation.

## The valuation restriction on the remaining prime bases

Assume strict primitivity. Suppose initial increasing absorption has fixed the full \(D\)-heights below the first remaining deficiency prime \(q\ge7\), with \(2P\le w\) for the absorbed modulus. Write \(H=\prod_{r<q}r^{v_r(K)}\), \(R=K/H>1\), \(P_{<}=\prod_{r<q}r^{v_r(D)}\mid P\), and \(A=A_{<}A_{\ge}\) according to the same prime cutoff. Then \(H=A_{<}P_{<}\). The exact core equation gives the reduced-denominator constraint
\[
 \frac{\sigma(R)}R=\frac{S P_{<}}{A_{\ge}\sigma(H)},\qquad
 B=\frac{R}{\gcd(R,\sigma(R))},\qquad
 A_{\ge}\mid B\mid A_{\ge}\sigma(H).
\]
Indeed \(\gcd(A_{\ge},S P_{<})=1\) since \(S=2A-1\). The nonempty \(R\) is deficient, so \(1<\sigma(R)/R<2\) and the \(q\)-rough \(B>1\). The deficiency of \(H\) gives
\[
 B\le A_{\ge}\sigma(H)<2 A P_{<}\le A w=o(S^2)=o(U^{2/3}),\qquad
 U=1+(S+1)T/e\asymp S^3 .
\]
In particular a prime of the explicit \(A_{\ge}\sigma(H)\) must occur in the tail. The use of its prime support removes the full low part of \(A\) from the bound on \(B\). The elementary denominator cancellation itself is an index identity; earlier canonical divisor-sum denominator tests are [recorded here](../canonical-residual-grid.md).

Let \(d\ge2\) be an integer with \(q^{2d}\ge U\). All full core heights at \(r\ge q\) are even at most \(2d-2\). Indeed \(D,S\) are odd, so \(\sigma(K)=DS\) is odd and \(K\) is square. The strict deletion bound gives \(r^{v_r(K)}<U\). Write \(\Omega\) for prime factors counted with multiplicity. Once \(B<U^{2/3}\) the number of tail input valuations left uncanceled by its own divisor sum satisfies
\[
            1\le\Omega(B)<4d/3.
\]
This counts all primes simultaneously, since \(q^{\Omega(B)}\le B<U^{2/3}\le q^{4d/3}\). At a tail prime \(r>2d-1\) for which \(r-1\) has no odd prime factor at most \(2d-1\), no remaining block \(u^a\) can supply \(r\) to \(\sigma(R)\). If \(u=r\) its divisor sum is 1 modulo \(r\). If \(u\equiv1\bmod r\), the odd successor \(a+1\le2d-1<r\) cannot be divisible by \(r\). Otherwise its nontrivial order divides both \(r-1\) and \(a+1\), which is impossible. Consequently the product of the full input prime powers at these exceptional bases divides \(B\); there are strictly fewer than \(2d/3\) of them. The bounds hold pointwise, even with varying \(d\), once \(B<U^{2/3}\). This combines the director's prior square-supplier order and deletion conditions with a small joint residual denominator. [Earlier order and deletion tests](../../actual-excess-directive/angular/order/supplier-bounds.md)

There is a stronger bound at the first widths. If \(\limsup w^2/S<135/2\), the actual excess band gives
\[
 \frac{(A w)^2}U
 =\left(\frac{e/S}{108}+o(1)\right)\frac{w^2}{S}<1
\]
eventually with fixed slack. Hence \(B<\sqrt U\le q^d\) and \(\Omega(B)<d\). This includes the first width \(w^2/S\to6\). More generally the exact inequality \(Aw\le q^2\) suffices to make \(B\) a single prime at any width.

At \(q^4\ge U\), all remaining input heights equal two. Every \(\sigma(r^2)\) has prime factors only 3 or \(1\bmod3\). Exactly one 3 occurs if \(r\equiv1\bmod3\), and otherwise none. Also \(5\nmid\sigma(r^2)\) for every \(r\). Thus
\[
 \#\{r\ge q:r\mid K,\ r\equiv1\bmod3\}
    =v_3(DS)-v_3(\sigma(H)),\qquad
 v_5(DS)=v_5(\sigma(H)).
\]
Even at arbitrary sublinear width \(\Omega(B)\le2\). If a remaining prime \(r\equiv2\bmod3\) exists then \(r^2\mid B\), hence \(B=r^2\) and all other tail input powers are internally supplied. At a width with \(\limsup w^2/S<135/2\), \(B\) is exactly one tail prime. Every remaining base is then \(1\bmod3\), their number is exactly the first displayed valuation difference, and their divisor sums supply every input prime square except for one copy of one prime. Also \(A_{\ge}\) is either 1 or \(B\). This restricts the first unabsorbed factor without imposing a bound on the tail rank. Aligned tails satisfying these mutual valuations remain open. The even weird control \(70\) has actual \(E=4\), lacks the odd square core with \(45\mid D\) and these three odd exteriors, and is consistent with this conditional result.

## The first possible square-tail rank

In the single-denominator-prime case at \(q^4\ge U\), at least three tail bases are necessary. A single square \(r^2\) leaves its entire \(r^2\) in \(B\). For two squares, the larger prime's square exceeds the divisor sum of the smaller square. It therefore needs the sole missing valuation. If \(x\) is the smaller and \(y\) the larger, we would have \(x^2\mid\Phi(y)\) and \(y\mid\Phi(x)\), with \(\Phi(n)=n^2+n+1\). Bibby, Vyncke and Zelinsky's Lemma 6 rules out this pair. Their Lemma 5 classifies the mutual pairs \(x\mid\Phi(y),\ y\mid\Phi(x)\) by \(x^2+y^2+x+y+1=5xy\). As a direct check of the obstruction at large inputs, \(x^2\mid\Phi(y)=x(5y-x-1)\) would force \(5y\equiv1\bmod x\), hence \(x\mid 25\Phi(y)\equiv31\bmod x\). [Original paper, Lemmas 5–6](https://arxiv.org/pdf/1908.09420#page=5)

Suppose there are exactly three tail primes. Direct an edge \(x\to y\) when \(y\mid\Phi(x)\), counting the supplied valuation up to the input height two. Every vertex must receive at least one valuation and all except the base \(B\) must receive at least two. The mutual edges form a matching for large \(q\) by the same paper's Lemma 8; and by Lemma 10 no third tail prime can divide the outputs of both endpoints of a mutual pair.

In fact a mutual pair \(x,y\) is impossible here. Each supplies the other only once by Lemma 6. The third vertex \(z\) must receive from exactly one of them, say \(x\), since a common output larger than 7 is impossible. It cannot supply \(x\), which is already in a mutual pair. Thus \(x\) gets only one valuation and \(B=x\), while \(z^2\mid\Phi(x)\) and \(y\mid\Phi(z)\). The positive integer
\[
                    \frac{\Phi(x)\Phi(z)}{y^2z^2}
\]
is odd and divisible by 9, as each of \(x,y,z\) is \(1\bmod3\), with \(y,z\ne3\). For large bases the mutual-pair identity forces \(x/y\) to approach one of \((5\pm\sqrt{21})/2\) on every convergent subsequence. The displayed ratio differs from \((x/y)^2\) by \(o(1)\), and the two possible limiting squares lie respectively in \((0,1)\) and \((16,25)\). Neither interval contains an odd positive multiple of 9. [Original paper, Lemmas 8 and 10](https://arxiv.org/pdf/1908.09420#page=9)

Without a mutual pair, each of the three vertices needs an incoming edge. With at most three edges the whole graph is therefore a directed triangle. Two of its edges must have weight two. Such an edge points strictly downward, because \(\Phi(x)<(x+1)^2\). Consequently for the increasing bases \(a=q<b<c\),
\[
               a^2\mid\Phi(b),\qquad b^2\mid\Phi(c),\qquad c\mid\Phi(a),\qquad B=c.
\]
This specific prime-cycle configuration is the remaining rank-three case. The rank-three elimination of all other shapes uses established primary-source pair results; no classification of longer cycles is implied.

If the prime denominator was forced with fixed slack \(Aw\le(1-\epsilon)\sqrt U\) (as at every width above with \(\limsup w^2/S<135/2\)), this triangle also requires \(A_{\ge}=1\). Indeed if \(A_{\ge}=c\), then \(H=A P_{<}/c\), \(H/A\le w/(2q)=o(1)\) since \(w=O(\sqrt S)\) in the stated width regime. More generally the fixed-slack condition gives the same \(w=O(\sqrt S)\). Both \(\Phi(b)\) and \(\Phi(c)\) are divisible by 3, whereas \(a,b\ne3\). Thus \(\Phi(b)\ge3a^2,\ \Phi(c)\ge3b^2\), so \(c\ge(3-o(1))q\). With \(d(H)=2H-\sigma(H)\ge1\), the exact core equation gives
\[
 1-o(1)\le d(H)-H/A
   =\sigma(H)\bigl(\sigma(R)/R-1\bigr)
   \le (6+o(1))H/q .
\]
Here \(\sigma(R)/R\le(1+1/q+1/q^2)^3\). It follows that \((3-o(1))q^2\le cq\le(3+o(1))Aw\), contradicting the fixed slack as \(q^2\ge\sqrt U\). Therefore \(A_{\ge}=1\) and \(c\mid\sigma(H)\) with \(H=A P_{<}\). For any fixed \(A,P_{<}\), each prime factor \(c\) of this known divisor sum gives only the repeated prime factors of \(\Phi(c)\) as possible \(b\), and those of \(\Phi(b)\) as possible \(a\). This uses the exact valuation cycle with no prime-range search.

Nonexistence II originated the unbounded-chain recurrence and physical two-row transfer. Nonexistence I independently audited them, originated the two separate intervals, the wider cutoff, the use of \(A\) at low \(q\)-levels and the tail power-product bound. The earlier director and team fringe, physical denominator and supplier theorems are used as identified above. These results concern the specified core and exterior hypotheses. [Small rational and literal checks](check-first-unabsorbed.py) · [Output](check-first-unabsorbed.out)
